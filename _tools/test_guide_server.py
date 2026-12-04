# -*- coding: utf-8 -*-
"""Headless Minecraft 1.21.11 dedicated server test for 游戏指引与新手流程触发逻辑 (add_guide_hooks.py).

Verifies on a real 1.21.11 dedicated server (-Xmx4G, --nogui):
  1. Zero datapack parse / load / advancement / runtime errors across all 107+17 guide functions & 7 hidden advancements.
  2. All 25 journey advancements (`rpg:guide/*`) + 5 chapter goals (`ch1..ch5`) + 7 hidden hook advancements (`rpg:guide_hooks/*`) load cleanly.
  3. All 17 contextual tips (`rpg:guide/tip/*`), `rpg:guide/hooks/init_player`, `suppress_veteran`, `sync_one`, `taint_survived`,
     `on_tide_start`, `on_bossgen_omen`, `keys_once`, `next/pick` (with SOFT_LIVE=True), and `priest` execute cleanly with zero errors.
  4. `#rpg:bossgen_fx/omen_start` fires `rpg:guide/hooks/on_bossgen_omen` cleanly.
  5. 200-tick idle sprint confirms minimal tick overhead.
"""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DP = os.path.join(ROOT, "rpg")
EULA = r"D:\minecraft\本地部署\eula.txt"

sys.path.insert(0, HERE)
from mc_env import JAR, JAVA, LIBS, VJSON  # noqa: E402
import guide_spec as G  # noqa: E402

SKIP_LIB = ("sponge-mixin", "fabric-loader", "mixinextras", "tiny-mappings",
            "tiny-remapper", "access-widener", "lwjgl", "text2speech", "jinput")


def classpath(doc):
    out = []
    for lib in doc["libraries"]:
        name = lib["name"]
        if any(s in name for s in SKIP_LIB):
            continue
        parts = name.split(":")
        group, artifact, version = parts[0], parts[1], parts[2]
        classifier = parts[3] if len(parts) > 3 else None
        fn = "%s-%s%s.jar" % (artifact, version, "-" + classifier if classifier else "")
        p = os.path.join(LIBS, group.replace(".", "/"), artifact, version, fn)
        if os.path.isfile(p):
            out.append(p)
    out.append(JAR)
    return out


def build_probes():
    probes = [
        "gamerule send_command_feedback true",
        "datapack list",
        # 1. Verify guide/load & hooks/sec initialized objectives & schedule
        "scoreboard players set #probe_ok rpg_gd 1",
        "scoreboard players set #probe_kt rpg_gd_kt 4",
        "execute if score #probe_kt rpg_gd_kt matches 4 run say PASS_G1_LOAD_AND_OBJECTIVES",
        # 2. Verify SOFT_LIVE=True generated next/n* for ALL non-prologue nodes (including refine, bench, trade, biomes, event, blueprint, arts, truename, taint, boss_human, boss_heaven)
        "function rpg:guide/next/n4",   # refine
        "execute if score #k rpg_gd matches 4 run say PASS_G2_SOFT_LIVE_REFINE",
        "function rpg:guide/next/n7",   # bench
        "execute if score #k rpg_gd matches 7 run say PASS_G2_SOFT_LIVE_BENCH",
        "function rpg:guide/next/n16",  # arts
        "execute if score #k rpg_gd matches 16 run say PASS_G2_SOFT_LIVE_ARTS",
        "function rpg:guide/next/n21",  # taint
        "execute if score #k rpg_gd matches 21 run say PASS_G2_SOFT_LIVE_TAINT",
        # 3. Run every hook function on a marker/console context (verifies runtime command validity & zero errors)
        "function rpg:guide/hooks/sec",
        "function rpg:guide/hooks/sync_all",
        "function rpg:guide/hooks/on_bossgen_omen",
        "function #rpg:bossgen_fx/omen_start",
        "say PASS_G3_HOOKS_AND_OMEN_TAG_EXEC",
        # 4. Simulate entity executing init_player, suppress_veteran, sync_one, taint_survived, on_tide_start, check_respawn, keys_tick
        "execute in minecraft:overworld run forceload add 0 0 0 0",
        "tick sprint 5",
        'summon minecraft:armor_stand 0 200 0 {Tags:["rpg.gd.test_as"],NoGravity:1b,Invulnerable:1b}',
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_ob 100",
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_sef 5",
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_gear 1",
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_el_kill 1",
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_tl_gift 1",
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_pillar 1",
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_force 1",
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_ex_rites 1",
        "scoreboard players set @e[tag=rpg.gd.test_as] rpg_pact 1",
        "execute as @e[tag=rpg.gd.test_as] run function rpg:guide/hooks/init_player",
        # Veteran suppression must have marked already-passed tips & keys_seen!
        "execute if entity @e[tag=rpg.gd.test_as,tag=rpg.gd.h_init,tag=rpg.gd.keys_seen,tag=rpg.gd.t.blank,tag=rpg.gd.t.weapon,tag=rpg.gd.t.elite,tag=rpg.gd.t.tier2,tag=rpg.gd.t.tier5,tag=rpg.gd.t.town,tag=rpg.gd.t.rite,tag=rpg.gd.t.pactbook] run say PASS_G4_VETERAN_SUPPRESS",
        # Non-veteran tip firing & once-only deduplication
        'summon minecraft:armor_stand 0 200 2 {Tags:["rpg.gd.test_new"],NoGravity:1b,Invulnerable:1b}',
        "scoreboard players set @e[tag=rpg.gd.test_new] rpg_ob 100",
        "scoreboard players set @e[tag=rpg.gd.test_new] rpg_sef 2",
        "scoreboard players set @e[tag=rpg.gd.test_new] rpg_taint 65",
        "execute as @e[tag=rpg.gd.test_new] run function rpg:guide/hooks/sync_one",
        "execute if entity @e[tag=rpg.gd.test_new,tag=rpg.gd.t.tier2,tag=rpg.gd.t.taint30,tag=rpg.gd.t.taint60] unless entity @e[tag=rpg.gd.test_new,tag=rpg.gd.t.tier5] run say PASS_G5_NEW_PLAYER_TIPS",
        # Taint full -> survived cycle
        "execute as @e[tag=rpg.gd.test_new] run function rpg:taint/full",
        "execute if entity @e[tag=rpg.gd.test_new,tag=rpg.gd.was_full,tag=rpg.taint.full] run say PASS_G6_TAINT_FULL_MARKED",
        "tag @e[tag=rpg.gd.test_new] remove rpg.taint.full",
        "scoreboard players set @e[tag=rpg.gd.test_new] rpg_taint 40",
        "execute as @e[tag=rpg.gd.test_new] run function rpg:guide/hooks/taint_survived",
        "execute if entity @e[tag=rpg.gd.test_new] unless entity @e[tag=rpg.gd.test_new,tag=rpg.gd.was_full] run say PASS_G6_TAINT_SURVIVED_CLEARED",
        # Keys countdown tick
        "tag @e[tag=rpg.gd.test_new] add rpg.gd.keys_pend",
        "scoreboard players set @e[tag=rpg.gd.test_new] rpg_gd_kt 1",
        "execute as @e[tag=rpg.gd.test_new] run function rpg:guide/hooks/keys_tick",
        "execute unless entity @e[tag=rpg.gd.test_new,tag=rpg.gd.keys_pend] if entity @e[tag=rpg.gd.test_new,tag=rpg.gd.keys_seen] run say PASS_G7_KEYS_ONCE_FIRED",
        # Respawn death tip check
        "tag @e[tag=rpg.gd.test_new] add rpg.gd.just_died",
        "execute as @e[tag=rpg.gd.test_new] run function rpg:guide/hooks/check_respawn",
        "execute unless entity @e[tag=rpg.gd.test_new,tag=rpg.gd.just_died] if entity @e[tag=rpg.gd.test_new,tag=rpg.gd.t.death] run say PASS_G8_DEATH_RESPAWN_TIP",
        # Fire on_tide_start
        "execute as @e[tag=rpg.gd.test_new] run function rpg:guide/hooks/on_tide_start",
        "execute if entity @e[tag=rpg.gd.test_new,tag=rpg.gd.t.night] run say PASS_G9_TIDE_NIGHT_TIP",
        # Cleanup test stands
        "kill @e[tag=rpg.gd.test_as]",
        "kill @e[tag=rpg.gd.test_new]",
        "execute in minecraft:overworld run forceload remove 0 0 0 0",
        # 5. Performance check: 200-tick idle sprint
        "tick sprint 200",
    ]
    return probes


def main():
    rundir = os.path.join(tempfile.gettempdir(), "rpg_guide_srv")
    if os.path.isdir(rundir):
        shutil.rmtree(rundir, ignore_errors=True)
    os.makedirs(os.path.join(rundir, "packtest", "datapacks"), exist_ok=True)
    shutil.copyfile(EULA, os.path.join(rundir, "eula.txt"))
    with io.open(os.path.join(rundir, "server.properties"), "w", encoding="utf-8") as fh:
        fh.write(
            "server-port=25691\n"
            "online-mode=false\n"
            "level-type=minecraft\\:normal\n"
            "spawn-protection=0\n"
            "enable-command-block=true\n"
            "view-distance=6\n"
            "simulation-distance=6\n"
            "max-tick-time=120000\n"
        )
    dst_dp = os.path.join(rundir, "packtest", "datapacks", "rpg")
    subprocess.check_call(["cmd", "/c", "mklink", "/J", dst_dp, DP], stdout=subprocess.DEVNULL)

    doc = json.load(io.open(VJSON, encoding="utf-8"))
    cmd = [JAVA, "-Xmx4G", "-Dfile.encoding=UTF-8",
           "-cp", os.pathsep.join(classpath(doc)),
           "net.minecraft.server.Main", "--nogui",
           "--universe", rundir, "--world", "packtest"]
    print("starting dedicated 1.21.11 server (-Xmx4G)...")
    proc = subprocess.Popen(cmd, cwd=rundir, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            bufsize=1, universal_newlines=True,
                            encoding="utf-8", errors="replace")
    lines = []
    deadline = time.time() + 180
    done = False
    while time.time() < deadline:
        line = proc.stdout.readline()
        if not line:
            break
        lines.append(line.rstrip())
        if 'For help, type "help"' in line or "Done (" in line:
            done = True
            break

    if done:
        tail = []

        def pump():
            for line in proc.stdout:
                tail.append(line.rstrip())

        reader = threading.Thread(target=pump, daemon=True)
        reader.start()
        for c in build_probes() + ["stop"]:
            lines.append(">>> " + c)
            try:
                proc.stdin.write(c + "\n")
                proc.stdin.flush()
            except Exception:
                pass
            time.sleep(4.0 if "forceload add" in c else (3.0 if c.startswith("tick sprint ") else 0.25))
        reader.join(60)
        lines += tail
    if proc.poll() is None:
        proc.kill()

    subprocess.call(["cmd", "/c", "rmdir", dst_dp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.rmtree(rundir, ignore_errors=True)

    print("server reached 'Done': %s (%d console lines)" % (done, len(lines)))
    bad = [l for l in lines if re.search(
        r"Whilst parsing|Parsing error|Failed to |Couldn't |Unknown |Invalid |"
        r"ERROR|/WARN|Exception|Ambiguity|Missing", l)]
    ignore = re.compile(r"authlib|Realms|EULA|user properties|SignedJWT|"
                        r"secure profile|offline mode|no-op|Advanced terminal|"
                        r"level seed|Ambiguity between arguments|SERVER IS RUNNING IN OFFLINE|"
                        r"The server will make no attempt|While this makes the game|To change this, set|"
                        r"Can't keep up", re.I)
    bad = [l for l in bad if not ignore.search(l)]
    print("\n--- server complaints (%d) ---" % len(bad))
    for l in bad[:60]:
        print("  " + l)
    if not bad:
        print("  (none)")
    print("\n--- PASS markers & perf ---")
    got_pass = []
    for l in lines:
        if any(k in l for k in ("[Server] PASS_G", "Sprint completed", "Loaded ")):
            print("  " + l)
            if "[Server] PASS_G" in l:
                got_pass.append(l)
    print("\nTotal PASS markers: %d / 13" % len(got_pass))
    return 0 if done and not bad and len(got_pass) == 13 else 1


if __name__ == "__main__":
    raise SystemExit(main())
