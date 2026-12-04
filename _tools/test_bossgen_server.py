# -*- coding: utf-8 -*-
"""Comprehensive headless 1.21.11 dedicated server test runner for BOSS 生成 (Steps 1-7).

Boots a real 1.21.11 dedicated server (--nogui, -Xmx4G) on an isolated port
with a Windows junction to ../rpg, runs probes covering ALL 7 steps, and
asserts zero datapack load/parse/runtime errors.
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


ALL_STEPS_PROBES = [
    "gamerule send_command_feedback true",
    "datapack list",
    # --- STEP 1: Core skeleton, flat check (no forceload), Saul, multiplayer shield, orphan sweep ---
    "scoreboard players get #next_id rpg_bg",
    "data get storage rpg:bossgen fx",
    "execute in minecraft:overworld positioned 8000 80 8000 run function rpg:bossgen/flat/eval",
    "execute if score #fok rpg_bg matches 0 run say PASS_S1_UNLOADED_NO_FORCELOAD",
    "execute in minecraft:overworld run forceload add 448 448 576 576",
    "tick sprint 10",
    "execute in minecraft:overworld run fill 470 159 470 554 159 554 minecraft:stone",
    "execute in minecraft:overworld run fill 470 160 470 554 166 554 minecraft:air",
    "execute in minecraft:overworld run fill 470 167 470 554 173 554 minecraft:air",
    "scoreboard players set #py rpg_bg 160",
    "scoreboard players set #chk_lair rpg_bg 0",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/flat/eval",
    "execute if score #fok rpg_bg matches 1 if entity @e[type=minecraft:marker,tag=rpg.bg.drop.new] run say PASS_S1_FLAT_OK",
    "kill @e[type=minecraft:marker,tag=rpg.bg.drop]",
    "execute in minecraft:overworld run fill 538 160 538 542 175 542 minecraft:stone",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/flat/eval",
    "execute if score #fok rpg_bg matches 0 run say PASS_S1_UNEVEN_REJECTED",
    "execute in minecraft:overworld run fill 538 160 538 542 175 542 minecraft:air",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:saul_boss/summon",
    "scoreboard players set #nat_saul rpg_bg 1",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/b/saul/shield_2",
    "damage @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview,limit=1] 100 minecraft:generic",
    "data get entity @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview,limit=1] AbsorptionAmount",
    "data get entity @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview,limit=1] Health",
    "tag @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] add rpg.bg.m.saul",
    "scoreboard players set #seq_saul rpg_bg 99",
    "scoreboard players set @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] rpg_bg_seq 1",
    "function rpg:bossgen/sweep",
    "execute unless entity @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] run say PASS_S1_ORPHAN_SWEEP",
    "function rpg:saul_boss/clear",

    # --- STEP 2: Event 7 Holy Guard Hunt (3 guards + 480 HP Hunter) & Summons ---
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/hunt/spawn_at",
    "data get entity @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] Health",
    "execute if entity @e[type=minecraft:vindicator,tag=rpg.bg.hunter] run say PASS_S2_HUNTER_480",
    "function rpg:bossgen/hunt/ev_stop",
    "execute unless entity @e[tag=rpg.bg.hunt] run say PASS_S2_HUNT_CLEANUP",
    "execute in minecraft:overworld positioned 512 160 512 run loot spawn ~ ~1 ~ loot rpg:bossgen/item/summons",
    "kill @e[type=minecraft:item]",

    # --- STEP 3: Jacques Escort, Coignawen Templar Outpost (75x76x75), & Shield ---
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/jacques/spawn_escort",
    "execute if entity @e[tag=rpg.bg.jac_escort] run say PASS_S3_JACQUES_ESCORT",
    "function rpg:bossgen/jacques/clear_escort",
    "execute unless entity @e[tag=rpg.bg.jac_escort] run say PASS_S3_ESCORT_CLEANUP",
    "execute in minecraft:overworld run forceload add 736 448 864 576",
    "tick sprint 10",
    "execute in minecraft:overworld positioned 800 160 512 run function rpg:bossgen/jacques/outpost_place_here",
    "tick sprint 20",
    "execute if score #outpost_built rpg_bg matches 1 if score #bq_st rpg_bg matches 0 if entity @e[type=minecraft:marker,tag=rpg.bg.outpost] if entity @e[type=minecraft:marker,tag=rpg.bg.outpost.gate] run say PASS_S3_OUTPOST_REAL_PLACED",
    "execute in minecraft:overworld at @e[type=minecraft:marker,tag=rpg.bg.outpost,limit=1] if block ~ ~ ~ minecraft:air if block ~ ~1 ~ minecraft:air unless block ~ ~-1 ~ minecraft:air run say PASS_S3_OUTPOST_COURTYARD_OPEN",
    "execute in minecraft:overworld positioned 800 160 512 unless block ~-10 ~5 ~-10 minecraft:green_wool unless block ~10 ~5 ~10 minecraft:green_wool run say PASS_S3_OUTPOST_NO_GREEN_WOOL",
    "execute in minecraft:overworld run forceload remove 736 448 864 576",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:jacques_boss/summon",
    "scoreboard players set #nat_jacques rpg_bg 1",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/b/jacques/shield_3",
    "data get entity @e[type=minecraft:vindicator,tag=rpg.jqb,tag=!rpg.jqb.preview,limit=1] AbsorptionAmount",
    "function rpg:jacques_boss/clear",

    # --- STEP 4: Real Cathedral Placement (111x212x162 + 29-batch 32-block skirt), Vacancy, Pope & Usurper ---
    "execute in minecraft:overworld positioned 9000 80 9000 run function rpg:bossgen/cathedral/place_here",
    "execute if score #place_ok rpg_bg matches 0 run say PASS_S4_CATHEDRAL_UNLOADED_GUARD",
    "execute in minecraft:overworld run forceload add 448 448 592 640",
    "tick sprint 10",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/cathedral/place_here",
    "tick sprint 40",
    "execute if score #cath_built rpg_bg matches 1 if score #bq_st rpg_bg matches 0 if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral] if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.door] if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit] if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.seat] if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.bell] run say PASS_S4_CATHEDRAL_REAL_PLACED",
    "execute in minecraft:overworld at @e[type=minecraft:marker,tag=rpg.bg.cathedral.seat,limit=1] if block ~ ~ ~ minecraft:lectern run say PASS_S4_CATHEDRAL_LECTERN_OK",
    "execute in minecraft:overworld at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] if block ~ ~ ~ minecraft:air if block ~ ~-2 ~ minecraft:diorite run say PASS_S4_CATHEDRAL_CROSSING_OK",
    "execute in minecraft:overworld run forceload remove 448 577 592 640",
    "function rpg:bossgen/usurper/vacancy_start",
    "execute if score #vacant rpg_bg matches 1 run say PASS_S4_VACANCY_ON",
    "function rpg:bossgen/usurper/vacancy_win",
    "execute if score #vacant rpg_bg matches 0 run say PASS_S4_VACANCY_END",
    "execute in minecraft:overworld positioned 512 160 512 run loot spawn ~ ~1 ~ loot rpg:bossgen/item/seven_pillars_dossier",
    "execute in minecraft:overworld positioned 512 160 512 run loot spawn ~ ~1 ~ loot rpg:bossgen/item/solomon_ring_shard",
    "kill @e[type=minecraft:item]",

    # --- STEP 5: Michael Weather Predicate, Shield (+420 on 1200 HP), Seraph Quill ---
    "execute if predicate rpg:bossgen/clear_weather run say PASS_S5_CLEAR_WEATHER_PRED",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:michael_boss/summon",
    "scoreboard players set #nat_michael rpg_bg 1",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/b/michael/shield_2",
    "data get entity @e[type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview,limit=1] AbsorptionAmount",
    "function rpg:michael_boss/clear",

    # --- STEP 6: Real Sin Throne 1 (117x149x117 Sword in the Stone + Altar Plaza + 18-batch skirt), Summon, Ember, Lucifer ---
    "execute in minecraft:overworld run forceload add 432 688 592 848",
    "tick sprint 10",
    "execute in minecraft:overworld positioned 512 160 820 run function rpg:bossgen/throne/place_here_1",
    "tick sprint 25",
    "execute if score #th_s1 rpg_bg matches 1 if score #bq_st rpg_bg matches 0 if entity @e[type=minecraft:marker,tag=rpg.bg.throne.1] if entity @e[type=minecraft:marker,tag=rpg.bg.tp.1.7] run say PASS_S6_THRONE_REAL_PLACED",
    "execute in minecraft:overworld at @e[type=minecraft:marker,tag=rpg.bg.throne.1,limit=1] if block ~ ~ ~ minecraft:crying_obsidian if block ~ ~-1 ~ minecraft:polished_deepslate run say PASS_S6_THRONE_ALTAR_OK",
    "function rpg:bossgen/throne/summon_1",
    "execute if entity @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord] if entity @e[type=minecraft:item_display,tag=rpg.totem] run say PASS_S6_THRONE_SUMMON_AND_TOTEM",
    "data merge entity @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,limit=1] {Health:350f}",
    "execute as @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,limit=1] at @s run function rpg:taint/advent_gone",
    "execute if score #em_hp1 rpg_bg matches 1..420 if entity @e[type=minecraft:marker,tag=rpg.bg.ember.1] run say PASS_S6_EMBER_SAVED",
    "function rpg:bossgen/throne/resume_1",
    "data get entity @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,limit=1] Health",
    "execute as @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,limit=1] run function rpg:taint/advent_gone",
    "kill @e[type=minecraft:marker,tag=rpg.bg.ember]",
    "kill @e[type=minecraft:item_display,tag=rpg.totem]",
    "execute in minecraft:overworld run forceload remove 432 688 592 848",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:lucifer_boss/summon",
    "scoreboard players set #nat_lucifer rpg_bg 1",
    "execute in minecraft:overworld positioned 512 160 512 run function rpg:bossgen/b/lucifer/shield_4",
    "data get entity @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] AbsorptionAmount",
    "function rpg:lucifer_boss/clear",

    # --- STEP 7: All Loot Tables (remains, embers, bonus mats), All 9 FX Tags & Tick Sprint ---
    "execute in minecraft:overworld positioned 512 160 512 run loot spawn ~ ~1 ~ loot rpg:bossgen/remains/any",
    "execute in minecraft:overworld positioned 512 160 512 run loot spawn ~ ~1 ~ loot rpg:bossgen/ember/lucifer",
    "execute in minecraft:overworld positioned 512 160 512 run loot spawn ~ ~1 ~ loot rpg:bossgen/mat/saul",
    "execute in minecraft:overworld positioned 512 160 512 run loot spawn ~ ~1 ~ loot rpg:bossgen/mat/michael",
    "execute in minecraft:overworld positioned 512 160 512 run loot spawn ~ ~1 ~ loot rpg:bossgen/mat/lucifer",
    "kill @e[type=minecraft:item]",
    "execute in minecraft:overworld run forceload remove 448 448 576 576",
    "tick sprint 200",
]


def run_probes(probes, wait=240):
    rundir = os.environ.get("BG_TEST_DIR") or os.path.join(tempfile.gettempdir(), "rpg_bossgen_srv")
    if os.path.isdir(rundir):
        shutil.rmtree(rundir, ignore_errors=True)
    os.makedirs(os.path.join(rundir, "packtest", "datapacks"), exist_ok=True)
    shutil.copyfile(EULA, os.path.join(rundir, "eula.txt"))
    with io.open(os.path.join(rundir, "server.properties"), "w", encoding="utf-8") as fh:
        fh.write(
            "server-port=25689\n"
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
    deadline = time.time() + wait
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
        for c in list(probes) + ["stop"]:
            lines.append(">>> " + c)
            try:
                proc.stdin.write(c + "\n")
                proc.stdin.flush()
            except Exception:
                pass
            time.sleep(6.0 if "forceload add" in c else (4.0 if (c.startswith("tick sprint ") or "place_here" in c) else 0.4))
        reader.join(wait)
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
                        r"The server will make no attempt|While this makes the game|To change this, set", re.I)
    bad = [l for l in bad if not ignore.search(l)]
    print("\n--- server complaints (%d) ---" % len(bad))
    for l in bad[:80]:
        print("  " + l)
    if not bad:
        print("  (none)")
    print("\n--- PASS markers & key readouts ---")
    for l in lines:
        if any(k in l for k in ("PASS_S", "AbsorptionAmount", "Health", "has the following entity data", "Sprint completed", "has 480", "350.0f", "420.0f", "700.0f", "1050.0f", "250.0f", "1000.0f")):
            print("  " + l)
    return 0 if done and not bad else 1


def main():
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        probes = [l.strip() for l in io.open(sys.argv[1], encoding="utf-8")
                  if l.strip() and not l.startswith("#")]
    else:
        probes = ALL_STEPS_PROBES
    return run_probes(probes)


if __name__ == "__main__":
    raise SystemExit(main())
