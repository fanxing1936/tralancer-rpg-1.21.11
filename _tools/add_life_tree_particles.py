# -*- coding: utf-8 -*-
"""Generate a persistent, ground-flat Tree of Life (textures, same look as the Da'at trial's tree).

Each Sephirah is a one-block diameter ring.  The ten visible Sephiroth, the
dashed Daath ring and the traditional twenty-two paths are redrawn every ten
ticks from a marker whose yaw is copied from the placing player.
"""

import io
import math
import os
import sys

import rpg_ui_style as ui


DP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "../rpg")
FUNC = os.path.join(DP, "data/rpg/function")

NODES = {
    "kether": (0.00, -3.60, (1.00, 0.98, 0.88), "王冠"),
    "chokmah": (1.45, -2.55, (0.62, 0.64, 0.68), "智慧"),
    "binah": (-1.45, -2.55, (0.08, 0.08, 0.10), "理解"),
    "daath": (0.00, -1.58, (0.42, 0.56, 0.68), "知识"),
    "chesed": (1.45, -0.86, (0.12, 0.52, 0.82), "慈悲"),
    "geburah": (-1.45, -0.86, (0.78, 0.15, 0.18), "严厉"),
    "tiphareth": (0.00, 0.00, (0.96, 0.78, 0.23), "美丽"),
    "netzach": (1.45, 1.28, (0.25, 0.68, 0.28), "胜利"),
    "hod": (-1.45, 1.28, (0.92, 0.38, 0.16), "光辉"),
    "yesod": (0.00, 2.43, (0.52, 0.22, 0.68), "基础"),
    "malkuth": (0.00, 3.86, (0.48, 0.27, 0.19), "王国"),
}

# The canonical 22 paths.  Daath is shown as the hidden circle but is not a
# separate path endpoint, matching the reference diagram's translucent ring.
PATHS = [
    ("kether", "chokmah"), ("kether", "binah"), ("kether", "tiphareth"),
    ("chokmah", "binah"), ("chokmah", "chesed"), ("chokmah", "tiphareth"),
    ("binah", "geburah"), ("binah", "tiphareth"),
    ("chesed", "geburah"), ("chesed", "tiphareth"), ("chesed", "netzach"),
    ("geburah", "tiphareth"), ("geburah", "hod"),
    ("tiphareth", "netzach"), ("tiphareth", "hod"), ("tiphareth", "yesod"),
    ("netzach", "hod"), ("netzach", "yesod"), ("netzach", "malkuth"),
    ("hod", "yesod"), ("hod", "malkuth"), ("yesod", "malkuth"),
]


def fpath(rel):
    return os.path.join(FUNC, rel.replace("/", os.sep))


def read(rel):
    with io.open(fpath(rel), encoding="utf-8") as handle:
        return handle.read()


def write(rel, content):
    target = fpath(rel)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with io.open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(content.rstrip("\n") + "\n")


def fmt(value):
    if abs(value) < 0.0005:
        value = 0.0
    return "%.3f" % value


def dust(color, x, z, scale=0.72, y=0.07):
    rgb = ",".join("%.2f" % channel for channel in color)
    return "particle dust{color:[%s],scale:%.2f} ^%s ^%.3f ^%s 0 0 0 0 1" % (rgb, scale, fmt(x), y, fmt(z))


def path_color(a, b):
    ax, _, _, _ = NODES[a]
    bx, _, _, _ = NODES[b]
    if ax == 0 and bx == 0:
        return (0.96, 0.76, 0.30)
    if ax > 0 and bx > 0:
        return (0.20, 0.66, 0.86)
    if ax < 0 and bx < 0:
        return (0.76, 0.18, 0.25)
    return (0.72, 0.72, 0.78)


# 2026-12-06（用户：卡巴拉血契「改成贴图的形式和达阿特一样」）：粒子树换成达阿特试炼那棵树的画法——
# 每个源质一张原质法阵贴图（rpg:daath/seal_<键>，达阿特只是一圈淡影）垫一层同色光晕，
# 二十二条路径用扫罗突进那条预警线贴图（usurper_fx/beam，0x8C96A2）。比例按这棵树缩：法阵直径 1 格。
NL = chr(10)
SEAL, GLOW, PATH_W, GAP = 1.0, 1.16, 0.14, 0.50
PLANE_TAG = "rpg.ritual.life_tree.plane"
COLOURS = {"kether": 0xFFF8E0, "chokmah": 0xA0A3AD, "binah": 0x6A6A78, "daath": 0x6A7280, "chesed": 0x1F85D1,
           "geburah": 0xC7262E, "tiphareth": 0xF4C73B, "netzach": 0x40AD48, "hod": 0xEB6129, "yesod": 0x8538AD,
           "malkuth": 0x7A4630}


def plane(model, x, z, dy, sx, sz, color, yaw_off):
    """在阵心局部坐标 (x, z) 放一块朝上的平面；朝向 = 阵心朝向 + yaw_off。由阵心执行（as/at 它）。"""
    return [
        "execute positioned ^%s ^%.3f ^%s run summon minecraft:item_display ~ ~ ~ {Tags:[\"%s\",\"rpg.lt.pnew\"],"
        "item:{id:\"minecraft:paper\",count:1,components:{\"minecraft:item_model\":\"%s\",\"minecraft:custom_model_data\":{colors:[%d]}}},"
        "brightness:{sky:15,block:15},view_range:0.8f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],"
        "scale:[%gf,1f,%gf],right_rotation:[0f,0f,0f,1f]}}" % (fmt(x), dy, fmt(z), PLANE_TAG, model, color, sx, sz),
        "execute as @e[type=minecraft:item_display,tag=rpg.lt.pnew,limit=1] positioned as @s run tp @s ~ ~ ~ ~%.2f 0" % yaw_off,
        "tag @e[type=minecraft:item_display,tag=rpg.lt.pnew] remove rpg.lt.pnew",
    ]


def build_draw():
    lines = ["# 卡巴拉生命之树（贴图版，同达阿特试炼）：由阵心执行（as/at，俯仰为零）；放一次，不重画。"]
    for start, end in PATHS:
        x1, z1, _, _ = NODES[start]
        x2, z2, _, _ = NODES[end]
        dx, dz = x2 - x1, z2 - z1
        length = math.hypot(dx, dz)
        lines.append("# PATH %s -> %s length=%.2f" % (start, end, length - 2 * GAP))
        lines += plane("rpg:usurper_fx/beam", (x1 + x2) / 2, (z1 + z2) / 2, 0.03, PATH_W, length - 2 * GAP, 0x8C96A2,
                       math.degrees(math.atan2(-dx, dz)))
    for key, (cx, cz, _color, label) in NODES.items():
        lines.append("# NODE %s / %s center=(%s,%s) diameter=%.2f" % (key, label, fmt(cx), fmt(cz), SEAL))
        if key != "daath":
            lines += plane("rpg:usurper_fx/glow", cx, cz, 0.02, GLOW, GLOW, COLOURS[key], 180)
        lines += plane("rpg:daath/seal_%s" % key, cx, cz, 0.06, SEAL, SEAL, 0xFFFFFF, 180)
    write("ritual/life_tree/planes.mcfunction", NL.join(lines))
    # 每十刻：源质上冒一点微光（不再重画整棵树）；已归位源质的额外辉光由 add_kabbalah_covenant.py 追加在这里
    glints = ["# 生命之树的微光（每十刻，as/at 阵心）"]
    for key, (cx, cz, color, _label) in NODES.items():
        if key == "daath":
            continue
        rgb = ",".join("%.2f" % c for c in color)
        glints.append("particle dust{color:[%s],scale:0.60} ^%s ^0.12 ^%s 0.20 0.02 0.20 0 1" % (rgb, fmt(cx), fmt(cz)))
    write("ritual/life_tree/draw.mcfunction", NL.join(glints))


def patch_runtime():
    rel = "command/soreboard.mcfunction"
    src = "\n".join(line for line in read(rel).splitlines() if "rpg_lt_tick" not in line).rstrip()
    src += "\nscoreboard objectives add rpg_lt_tick dummy"
    write(rel, src)

    rel = "exorcism.mcfunction"
    lines = [line for line in read(rel).splitlines() if "生命之树粒子阵" not in line and "function rpg:ritual/life_tree/tick" not in line]
    lines += [
        "",
        "# 生命之树粒子阵：有锚点时才推进十刻刷新。",
        "execute if entity @e[type=minecraft:marker,tag=rpg.ritual.life_tree,limit=1] run function rpg:ritual/life_tree/tick",
    ]
    write(rel, "\n".join(lines))


def build_controls():
    write("ritual/life_tree/tick.mcfunction", """scoreboard players add #life_tree rpg_lt_tick 1
execute if score #life_tree rpg_lt_tick matches 10.. run scoreboard players set #life_tree rpg_lt_tick 0
execute if score #life_tree rpg_lt_tick matches 0 run execute as @e[type=minecraft:marker,tag=rpg.ritual.life_tree] at @s run function rpg:ritual/life_tree/draw
# 老存档里的粒子树阵心：第一次扫到时补铺贴图（2026-12-06 改成贴图版）
execute if score #life_tree rpg_lt_tick matches 0 run execute as @e[type=minecraft:marker,tag=rpg.ritual.life_tree,tag=!rpg.lt.v2] at @s run function rpg:ritual/life_tree/upgrade
""")
    write("ritual/life_tree/place.mcfunction", """# 由玩家执行：阵心落在脚下，美丽/Tiphereth 位于中心，朝玩家视线前方展开。
execute unless entity @s[type=minecraft:player] run return 0
execute if entity @e[type=minecraft:marker,tag=rpg.ritual.life_tree,distance=..2,limit=1] run tellraw @s %(EXISTS)s
execute if entity @e[type=minecraft:marker,tag=rpg.ritual.life_tree,distance=..2,limit=1] run return 0
summon minecraft:marker ~ ~0.02 ~ {Tags:["rpg.ritual.life_tree","rpg.ritual.life_tree.new","rpg.lt.v2"],CustomName:'{"text":"生命之树 · 阵锚","color":"#D596F2","italic":false}'}
execute store result entity @e[type=minecraft:marker,tag=rpg.ritual.life_tree.new,distance=..2,limit=1,sort=nearest] Rotation[0] float 1 run data get entity @s Rotation[0] 1
data modify entity @e[type=minecraft:marker,tag=rpg.ritual.life_tree.new,distance=..2,limit=1,sort=nearest] Rotation[1] set value 0.0f
tag @e[type=minecraft:marker,tag=rpg.ritual.life_tree.new,distance=..2,limit=1,sort=nearest] remove rpg.ritual.life_tree.new
scoreboard players set #life_tree rpg_lt_tick 0
execute as @e[type=minecraft:marker,tag=rpg.ritual.life_tree,distance=..2,limit=1,sort=nearest] at @s run function rpg:ritual/life_tree/planes
execute as @e[type=minecraft:marker,tag=rpg.ritual.life_tree,distance=..2,limit=1,sort=nearest] at @s run function rpg:ritual/life_tree/draw
playsound minecraft:block.beacon.activate ambient @s ~ ~ ~ 0.55 1.35
tellraw @s %(PLACED)s
""" % {
        "EXISTS": ui.prefix_message("[秘仪] ", ui.RITUAL,
                                    "此处已有生命之树阵心。"),
        "PLACED": ui.prefix_message("[秘仪] ", ui.RITUAL,
                                    "生命之树已沿你的朝向平铺于地面。",
                                    ui.HOLY_LIGHT),
    })
    write("ritual/life_tree/clear.mcfunction", """# 清除执行位置十二格内的阵心与贴图。
kill @e[type=minecraft:item_display,tag=rpg.ritual.life_tree.plane,distance=..12]
kill @e[type=minecraft:marker,tag=rpg.ritual.life_tree,distance=..12]
tellraw @s %(CLEARED)s
""" % {"CLEARED": ui.prefix_message("[秘仪] ", ui.RITUAL,
                                           "附近的生命之树归于沉寂。",
                                           ui.GRAY)})
    write("ritual/life_tree/upgrade.mcfunction", """tag @s add rpg.lt.v2
function rpg:ritual/life_tree/planes
""")
    write("ritual/life_tree/clear_all.mcfunction", """kill @e[type=minecraft:item_display,tag=rpg.ritual.life_tree.plane]
kill @e[type=minecraft:marker,tag=rpg.ritual.life_tree]
""")


def main():
    patch_runtime()
    build_draw()
    build_controls()
    print("life tree: Da'at-style textures — 10 Sephiroth + Daath seal / 22 beam paths / 1-block seals")


if __name__ == "__main__":
    main()
