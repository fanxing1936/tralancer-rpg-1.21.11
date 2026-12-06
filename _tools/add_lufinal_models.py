# -*- coding: utf-8 -*-
"""路西法终战的四个原作模型（GPT 2026-12-05 交付，_tools/<key>_dungeons_ref/）接进游戏。

    python add_lufinal_models.py ../resourcepack ../rpg

  satan_heart  三阶段「撒旦」：复仇末影之心·未完成形态（+ GPT 补的 pounce/burrow/emerge/stagger）
  eschaton     四阶段「艾斯卡顿」：复仇形态，原作 26 段动作，星空贴图 8 帧动画
  whisperer    二阶段召唤：低语者
  leaper       二阶段召唤：跃叶

给逻辑（Antigravity，lucifer_final_*.py）的接口和 _tools/lufinal_ref/HOOKS.md 的「模型」表一致：

  rpg:<key>/summon（撒旦另有 summon_clone）  在执行位置生成一个载体（缩小的隐身卫道士，不挡玩家的攻击）
                                             并穿上模型；逻辑随后给它打 rig 标签、负责 tp
  rpg:<key>/anim/<动作>（as 载体）           逻辑用的动作名 -> 模型的原作片段（见 SPECS 的 alias）

原作片段名有大写（函数名不许），这里在临时目录里写一份改名的 .bbmodel 再烘焙；GPT 的原文件不动。
复仇形态的「起手 / 循环 / 收手」三段：逻辑只叫一次招式名，这里播起手，起手播完接循环；
逻辑叫 walk / idle（招式结束）时，正在循环的先播收手再回站立。
必须排在 add_lufinal_hooks.py 之前（它只给还不存在的函数写空壳）。
"""

import io
import re
import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dungeons_variant  # noqa: E402
from display_mob import Mob, build, playsound, snbt_components, wf, wj, write_rig_runtime  # noqa: E402

CARRIER_SCALE = 0.0625      # 载体缩到最小：碰撞箱藏在受击体里；过场里玩家是旁观模式，看得见隐身生物的半透明身形（同序章演员）
SEAT = 2.0 * CARRIER_SCALE  # 卫道士的乘客座位随体型缩放（add_lucifer_p2_model.py 实测 2.0 x 倍数）


def steps(*names):
    return ["DLC_Mob_Leaper_%s.ogg" % n for n in names]


SPECS = {
    "satan_heart": dict(
        label="撒旦", tag="rpg.lsh", size=1.8, turn=0,      # 原点在头上，身子往后拖约 16 格（turn 0 = 头朝载体前方 +z）
        rename={}, keep=["idle", "walk", "pounce", "burrow", "emerge", "stagger"],
        hold={"burrow"}, bulk=False,
        alias={c: c for c in ["idle", "walk", "pounce", "burrow", "emerge", "stagger"]},
        sounds={"step": (("撒旦：爬行", "Satan crawls"), ["D6_sfx_mob_imperfectFormSteps-00%d.ogg" % i for i in range(1, 5)]),
                "whoosh": (("撒旦：扑击", "Satan lunges"), ["D6_sfx_mob_imperfectFormWhoosh-00%d.ogg" % i for i in range(1, 5)])},
        cues={"walk": [(0.0, "step", 1.0, 0.8), (0.54, "step", 1.0, 0.8)],
              "pounce": [(0.25, "whoosh", 1.4, 0.8)], "burrow": [(0.3, "whoosh", 1.2, 0.6)],
              "emerge": [(0.2, "whoosh", 1.2, 0.6), (1.2, "step", 1.4, 0.7)]},
    ),
    "eschaton": dict(
        label="艾斯卡顿", tag="rpg.lec", size=None,   # 用 model_config 的 effective_model_scale（含原作 1.3 倍）
        rename={}, keep=None,                         # 原作 26 段全留
        hold={"voidpool_enter", "death"}, bulk=False,
        alias={"spawn": "intro", "charge": "charge_in", "void_spew": "voidspew_in", "void_pool": "voidpool_enter",
               "void_pull": "voidpull_in", "laser_pinwheel": "laserpinwheel_in",
               "endermite_scatter": "endermitescatter_in", "endermite_feast": "endermitefeast_in", "death": "death"},
        chain={"charge_in": "charge", "voidspew_in": "voidspew_loop", "voidpull_in": "voidpull_loop",
               "laserpinwheel_in": "laserpinwheel_loop", "endermitescatter_in": "endermitescatter_loop",
               "endermitefeast_in": "endermitefeast_loop"},
        outro={"voidspew_in": "voidspew_out", "voidspew_loop": "voidspew_out",
               "voidpull_in": "voidpull_out", "voidpull_loop": "voidpull_out",
               "laserpinwheel_in": "laserpinwheel_out", "laserpinwheel_loop": "laserpinwheel_out",
               "endermitescatter_in": "endermitescatter_out", "endermitescatter_loop": "endermitescatter_out",
               "endermitefeast_in": "endermitefeast_out", "endermitefeast_loop": "endermitefeast_out",
               "voidpool_enter": "voidpool_exit"},
        sounds={"step": (("艾斯卡顿：脚步", "Eschaton steps"), ["D6_sfx_mob_imperfectFormSteps-00%d.ogg" % i for i in range(1, 5)]),
                "whoosh": (("艾斯卡顿：冲锋", "Eschaton charges"), ["D6_sfx_mob_imperfectFormWhoosh-00%d.ogg" % i for i in range(1, 5)]),
                "pool_in": (("艾斯卡顿：沉入虚空池", "Eschaton sinks into the void"), ["D6_sfx_mob_finalFormVoidPoolSpawn-001.ogg"]),
                "pool_out": (("艾斯卡顿：跃出虚空池", "Eschaton bursts from the void"), ["D6_sfx_mob_finalFormVoidPoolExit-001.ogg"]),
                "arrive": (("艾斯卡顿：降临", "Eschaton arrives"), ["sfx_boss_ArchvesselTeleIn.ogg"]),
                "impact": (("艾斯卡顿：重击", "Eschaton strikes"), ["sfx_boss_ArchillagerMagicImpact-001.ogg"])},
        cues={"walk": [(0.0, "step", 1.4, 0.6), (0.37, "step", 1.4, 0.6)],
              "intro": [(0.0, "arrive", 2.0, 0.7), (1.2, "impact", 2.0, 0.6)],
              "charge_in": [(0.3, "whoosh", 2.0, 0.6)],
              "voidpool_enter": [(0.0, "pool_in", 2.0, 1.0)], "voidpool_exit": [(0.0, "pool_out", 2.0, 1.0)],
              "death": [(0.0, "impact", 2.0, 0.5)]},
    ),
    "whisperer": dict(
        label="低语者", tag="rpg.lwh", size=None,
        rename={"whispererIdle": "idle", "whispererWalk": "walk", "whispererBasicAttack": "attack",
                "whispererSummon": "teleport", "whispererSummon_grappleVines": "vines"},
        keep=["idle", "walk", "attack", "teleport", "vines"], hold=set(), bulk=False,
        alias={c: c for c in ["idle", "walk", "attack", "teleport"]},
        sounds={"step": (("低语者：脚步", "Whisperer steps"), ["D5_sfx_mob_waveWhispererStep-00%d.ogg" % i for i in range(1, 5)]),
                "attack": (("低语者：抽打", "Whisperer lashes"), ["D5_sfx_mob_waveWhispererAttack-00%d.ogg" % i for i in range(1, 4)]),
                "grapple": (("低语者：藤蔓缠绕", "Vines grasp"), ["D5_sfx_mob_waveWhispererGrapple-001.ogg"]),
                "idle": (("低语者：低语", "Whisperer whispers"), ["D5_sfx_mob_waveWhispererIdle-00%d.ogg" % i for i in range(1, 4)])},
        cues={"walk": [(0.0, "step", 0.6, 1.0), (0.6, "step", 0.6, 1.0)], "attack": [(0.4, "attack", 1.0, 1.0)],
              "teleport": [(0.1, "grapple", 1.0, 1.2)], "vines": [(0.5, "grapple", 1.0, 1.0)]},
    ),
    "leaper": dict(
        label="跃叶", tag="rpg.llp", size=None, step=3,
        rename={"Leaper_Idle": "idle", "Leaper_Walk": "walk", "Leaper_basicAttack": "attack",
                "Leaper_Leap": "leap", "Leaper_heavyAttack": "slam", "Leaper_Charge": "charge"},
        keep=["idle", "walk", "attack", "leap", "slam", "charge"], hold=set(), bulk=False,
        alias={c: c for c in ["idle", "walk", "attack", "leap", "slam"]},
        sounds={"step": (("跃叶：脚步", "Leapleaf steps"), steps("Walk1_Foley", "Walk2_Foley", "Walk3_Foley", "Walk4_Foley")),
                "attack": (("跃叶：挥击", "Leapleaf swings"), steps("BasickAttack1_Vocal", "BasickAttack2_Vocal", "BasickAttack3_Vocal")),
                "leap": (("跃叶：起跳", "Leapleaf leaps"), steps("Leap1_Vocal", "Leap2_Vocal", "Leap3_Vocal")),
                "slam": (("跃叶：砸地", "Leapleaf slams"), steps("Charge1_Foley", "Charge2_Foley")),
                "idle": (("跃叶：低吼", "Leapleaf growls"), steps("Idle1_Vocal", "Idle2_Vocal", "Idle3_Vocal"))},
        cues={"walk": [(0.0, "step", 0.8, 1.0), (0.48, "step", 0.8, 1.0)], "attack": [(0.3, "attack", 1.0, 1.0)],
              "leap": [(0.1, "leap", 1.2, 1.0)], "slam": [(0.5, "slam", 1.4, 0.9)]},
    ),
}


def renamed_bbmodel(key, spec, cache):
    """GPT 的 .bbmodel 改片段名（小写、对上逻辑），只留要的片段；写到临时目录。"""
    src = HERE / ("%s_dungeons_ref" % key) / ("%s.bbmodel" % key)
    doc = json.loads(src.read_text(encoding="utf-8"))
    out = []
    for a in doc["animations"]:
        name = a["name"].removeprefix("animation.")
        name = spec["rename"].get(name, name)
        if spec["keep"] is not None and name not in spec["keep"]:
            continue
        if name != name.lower():
            raise SystemExit("%s: clip %s still has upper case (add it to rename)" % (key, name))
        a = dict(a, name="animation." + name)
        out.append(a)
    if spec["keep"] is not None and sorted(a["name"][10:] for a in out) != sorted(spec["keep"]):
        raise SystemExit("%s: clips missing from the model: %s" % (key, spec["keep"]))
    # idle、walk 排在最前（display_mob 的 id 0/1 走「走动 <-> 站立」的自动切换）
    out.sort(key=lambda a: {"animation.idle": 0, "animation.walk": 1}.get(a["name"], 2))
    doc["animations"] = out
    if len(doc.get("textures", [])) != 1:
        raise SystemExit("%s: the model must carry exactly one texture (the atlas)" % key)
    path = os.path.join(cache, key + ".bbmodel")
    with io.open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh)
    return path, [(a["name"][10:], a["loop"]) for a in out]


def configured(key, spec, cache):
    ref = HERE / ("%s_dungeons_ref" % key)
    cfg = json.loads((ref / "model_config.json").read_text(encoding="utf-8"))
    parts = json.loads((ref / "parts.json").read_text(encoding="utf-8"))
    path, clips = renamed_bbmodel(key, spec, cache)
    # 2026-12-06 实测（用户：本地玩一卡一卡）：逐刻批量姿态每个部件 3 次 NBT 读写 + 一次宏解析，
    # 艾斯卡顿一只 4.3 ms/刻、跃叶 3.9 ms。改成每 2 刻一帧（跃叶每 3 刻），见 compact_frames
    step = spec.get("step", 2)
    scale = cfg.get("effective_model_scale", cfg["model_scale"]) * (spec["size"] or 1.0)
    mob = Mob(key=key, label=spec["label"], generator=Path(__file__).name, bbmodel=path, parts=[],
              glow=json.loads((ref / "glow_bones.json").read_text(encoding="utf-8")),
              seat=SEAT, tag=spec["tag"], score=spec["tag"].replace(".", "_"),
              clips=[(name, step, loop == "loop") for name, loop in clips], model_scale=scale,
              sounds={e: (sub, files, None) for e, (sub, files) in spec["sounds"].items()},
              sound_dir=str(ref / "sounds"), cues=spec["cues"],
              ambient=("idle", 0.004) if "idle" in spec["sounds"] else None,
              face_rotation=True, hold_clips=tuple(spec["hold"]), bulk_pose=spec["bulk"], tick_rounding="ceil")
    mob.turn = spec.get("turn", cfg.get("turn", 0))
    rows = dungeons_variant.fold(mob, parts, cfg.get("merge", {}))
    mob.parts = [(p["name"], p["bones"]) for p in rows]
    if len(mob.parts) > 100:
        raise SystemExit("%s: %d parts (> 100)" % (key, len(mob.parts)))
    return mob, cfg


FRAME_LINE = re.compile(r'^execute on passengers if entity @s\[tag=([^\]]+)\] run (data merge entity @s .*)$')


def compact_frames(mob):
    """display_mob 的每帧是「每个部件一行 execute on passengers if entity @s[tag=…] run data merge …」：
    N 个部件 × N 个乘客的遍历。改成一次 on passengers，每个乘客在一张表里按自己的标签找到那一行就返回：
    每个部件只写一次 NBT、不走宏。帧文件 f<t> 留着声音提示等其它行，部件行挪到 g<t>。"""
    n = 0
    for clip, _, _ in mob.clips:
        d = os.path.join(mob.anim, clip)
        for name in os.listdir(d):
            if not (name.startswith("f") and name.endswith(".mcfunction")):
                continue
            path = os.path.join(d, name)
            with io.open(path, encoding="utf-8") as fh:
                lines = fh.read().rstrip("\n").split("\n")
            keep, table = [], []
            for ln in lines:
                m = FRAME_LINE.match(ln)
                if m:
                    table.append("execute if entity @s[tag=%s] run return run %s" % (m.group(1), m.group(2)))
                else:
                    keep.append(ln)
            if not table:
                continue
            g = name.replace("f", "g", 1)
            wf(os.path.join(d, g), table)
            keep.append("execute on passengers if entity @s[type=minecraft:item_display] run function %s/anim/%s/%s"
                        % (mob.fn, clip, g[:-len(".mcfunction")]))
            wf(path, keep)
            n += 1
    return n


def runtime(mob, spec, first, dp):
    fn, t = mob.fn, mob.tag
    ids = {name: i for i, (name, _, _) in enumerate(mob.clips)}
    S, NX = mob.clip_score, mob.score + "_nx"
    carrier = "type=minecraft:vindicator,tag=%s" % t
    # ---- 生成：载体 + 换装
    summon = [
        "# %s：生成载体并穿上模型（at 生成点）。逻辑之后给它打 rig 标签、每刻 tp。由 %s 生成。" % (mob.label, mob.generator),
        'summon minecraft:vindicator ~ ~ ~ {Tags:["rpg.luf.model","%s.new"],NoAI:1b,Silent:1b,Invulnerable:1b,'
        'PersistenceRequired:1b,DeathLootTable:"minecraft:empty",attributes:[{id:"minecraft:scale",base:%gf}],'
        'active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}' % (t, CARRIER_SCALE),
        "execute as @e[type=minecraft:vindicator,tag=%s.new,limit=1,sort=nearest] at @s run function %s/dress" % (t, fn),
    ]
    wf(os.path.join(mob.func, "summon.mcfunction"), summon)
    if mob.key == "satan_heart":
        wf(os.path.join(mob.func, "summon_clone.mcfunction"),
           ["# 虚妄分身：同一个模型（真身另有影子贴花，见 rpg:lufinal/fx/shadow_on）。",
            "function %s/summon" % fn])
    dress = ["# %s换装（as/at 新载体）。部件只带 %s.* 标签。" % (mob.label, t),
             "tag @s remove %s.new" % t, "tag @s add %s" % t]
    for part, comp in first:
        dress.append(
            'summon minecraft:item_display ~ ~ ~ {Tags:["%s.part","%s.p.%s","%s.pnew"],'
            'item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:%s/%s",'
            '"minecraft:custom_data":{part:"%s"}}},item_display:"none",teleport_duration:2,interpolation_duration:1,'
            'view_range:%s,transformation:%s}' % (t, t, part, t, mob.key, part, part,
                                                  "4f" if mob.key in ("satan_heart", "eschaton") else "1.5f",
                                                  snbt_components(mob, comp)))
    dress += [
        "execute as @e[type=minecraft:item_display,tag=%s.pnew,distance=..1] run ride @s mount @e[%s,limit=1,sort=nearest]" % (t, carrier),
        "tag @e[type=minecraft:item_display,tag=%s.pnew] remove %s.pnew" % (t, t),
        "function %s/anim/init" % fn,
        "scoreboard players set @s %s -1" % NX,
    ]
    wf(os.path.join(mob.func, "dress.mcfunction"), dress)
    write_rig_runtime(mob, [
        "# %s每刻：跟随与动画（as/at 载体）。" % mob.label,
        "execute if entity @e[%s,limit=1] as @e[%s] at @s run function %s/follow" % (carrier, carrier, fn),
    ])
    hook_load = os.path.join(mob.func, "load.mcfunction")
    with io.open(hook_load, encoding="utf-8") as fh:
        load = fh.read().rstrip("\n").split("\n")
    wf(hook_load, load + ["scoreboard objectives add %s dummy" % NX])

    # ---- 片段播完：先看逻辑排好的下一段（NX），再看固定的「起手 -> 循环」，都没有就回站立
    nxt = ["# 一段非循环片段播完（as 载体）：接下一段。由 %s 生成。" % mob.generator,
           "execute if score @s %s matches 0.. run return run function %s/anim/goto" % (NX, fn)]
    for a, b in spec.get("chain", {}).items():
        nxt.append("execute if score @s %s matches %d run return run function %s/anim/enter/%s" % (S, ids[a], fn, b))
    nxt.append("function %s/anim/enter/idle" % fn)
    goto = ["scoreboard players operation #nx %s = @s %s" % (mob.score, NX), "scoreboard players set @s %s -1" % NX]
    goto += ["execute if score #nx %s matches %d run return run function %s/anim/enter/%s" % (mob.score, i, fn, n)
             for n, i in ids.items()]
    for name, _, loop in mob.clips:
        if loop or name in spec["hold"]:
            continue
        p = os.path.join(mob.anim, name, "tick.mcfunction")
        with io.open(p, encoding="utf-8") as fh:
            s = fh.read()
        old = "run return run function %s/anim/enter/idle" % fn
        if old not in s:
            raise SystemExit("%s/%s: display_mob changed its end-of-clip line" % (mob.key, name))
        wf(p, s.replace(old, "run return run function %s/anim/next" % fn).rstrip("\n").split("\n"))
    wf(os.path.join(mob.anim, "next.mcfunction"), nxt)
    wf(os.path.join(mob.anim, "goto.mcfunction"), goto)

    # ---- 逻辑用的动作名
    outro = spec.get("outro", {})
    for logic, clip in list(spec["alias"].items()) + [("idle", "idle"), ("walk", "walk")]:
        lines = ["# 逻辑的「%s」-> 模型片段 %s（as 载体）。由 %s 生成。" % (logic, clip, mob.generator),
                 "scoreboard players set @s %s -1" % NX]
        if logic in ("idle", "walk"):
            lines += ["execute if score @s %s matches %d run return run function %s/anim/enter/%s" % (S, ids[a], fn, b)
                      for a, b in outro.items()]
        elif clip in ("voidpull_in", "laserpinwheel_in") and "voidpool_enter" in ids:
            # 正沉在虚空池里：先跃出，跃出播完接这一招的起手
            lines += ["execute if score @s %s matches %d run scoreboard players set @s %s %d" % (S, ids["voidpool_enter"], NX, ids[clip]),
                      "execute if score @s %s matches %d run return run function %s/anim/enter/voidpool_exit" % (S, ids["voidpool_enter"], fn)]
        lines.append("function %s/anim/enter/%s" % (fn, clip))
        wf(os.path.join(mob.anim, logic + ".mcfunction"), lines)
    # 调试
    wf(os.path.join(mob.func, "debug", "summon.mcfunction"), [
        "# 调试：在脚下放一只%s（站着不动）。清掉用 /function %s/debug/clear" % (mob.label, fn),
        "function %s/summon" % fn])
    wf(os.path.join(mob.func, "debug", "clear.mcfunction"), [
        "execute as @e[%s] run function %s/debug/clear_one" % (carrier, fn)])
    wf(os.path.join(mob.func, "debug", "clear_one.mcfunction"), ["execute on passengers run kill @s", "tp @s ~ -256 ~", "kill @s"])
    for logic in list(spec["alias"]) + ["idle", "walk"]:
        wf(os.path.join(mob.func, "debug", "play", logic + ".mcfunction"), [
            "execute as @e[%s] run function %s/anim/%s" % (carrier, fn, logic)])


def starfield(rp, key, cfg):
    """复仇形态的星空：GPT 烘好的 8 帧整图集动画条。每帧缩到 1024（2048 x 8 帧太占显存）。"""
    from PIL import Image
    ref = HERE / ("%s_dungeons_ref" % key)
    mc = json.loads((ref / "material_config.json").read_text(encoding="utf-8"))
    strip = Image.open(ref / mc["atlas_runtime"]).convert("RGBA")
    w, h = mc["frame_size"]
    n = mc["frames"]
    side = 1024
    out = Image.new("RGBA", (side, side * n))
    for i in range(n):
        frame = strip.crop((0, i * h, w, (i + 1) * h)).resize((side, side), Image.NEAREST)
        out.paste(frame, (0, i * side))
    tex = os.path.join(rp, "assets", "rpg", "textures", "item", key, "atlas.png")
    out.save(tex)
    wj(tex + ".mcmeta", {"animation": {"frametime": mc["frametime"], "interpolate": False}})
    return "%dx%d x %d frames" % (side, side, n)


def main(rp, dp):
    report = []
    with tempfile.TemporaryDirectory(prefix="lufinal_models_") as cache:
        for key, spec in SPECS.items():
            mob, cfg = configured(key, spec, cache)
            baked, first = build(mob, rp, dp)
            runtime(mob, spec, first, dp)
            if not mob.bulk_pose:
                compact_frames(mob)
            extra = ""
            if key == "eschaton":
                extra = ", starfield " + starfield(rp, key, cfg)
            report.append("%s %d parts %d clips%s" % (key, len(mob.parts), len(baked), extra))
    print("lufinal models: " + "; ".join(report))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../resourcepack", sys.argv[2] if len(sys.argv) > 2 else "../rpg")
