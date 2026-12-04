# -*- coding: utf-8 -*-
"""打 BOSS 时战场周围不自然刷怪（用户 2026-12-05「打boss的时候不让boss周围自然生成怪物」）。

原版没法按区域关刷怪，所以在「第一次见到一只新怪」的地方拦：elite/roll 每秒对新出现的敌对怪跑一次
（type=#rpg:elite_pool, tag=!rpg.el.seen）。这里在它最前面插一行：
  是自然生成的（没有本包的标签、没名字、有 AI）而且 64 格内正在打 BOSS → 悄悄丢到世界底下（不掉落、不给经验、不算击杀）。
「正在打 BOSS」认各场战斗自己的场地中心 marker（rpg.<boss>.center）和七罪领主降临的载体（rpg.advent）。
本包召唤的怪（罪仆、圣卫、守望者、精英……）都带标签，不受影响。

    python add_boss_calm.py ../rpg        （排在 add_explore.py 之后：它也往 elite/roll 开头插东西）
"""
import io
import os
import re
import sys

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
FUNC = os.path.join(DP, "data", "rpg", "function")
P = "rpg:boss_calm"
O = "rpg_bc"
RADIUS = 64
CENTERS = ["rpg.slb.center", "rpg.jqb.center", "rpg.mkb.center", "rpg.lub.center", "rpg.usb.center", "rpg.pf.center"]
CARRIERS = [("minecraft:vindicator", "rpg.advent")]       # 七罪领主降临（含 BOSS 生成的王座领主）


def fn(rel, lines):
    path = os.path.join(FUNC, "boss_calm", rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


def main():
    roll_path = os.path.join(FUNC, "elite", "roll.mcfunction")
    roll = io.open(roll_path, encoding="utf-8").read()
    # 「自然生成」的判法照抄 elite/roll：这些标签是给自然怪打的，不算「本包召唤」
    free = re.findall(r"execute if entity @s\[tag=([\w.]+)\] run scoreboard players remove #nt rpg_el 1", roll)
    assert "rpg.drop_policy.v1" in free, "elite/roll 的自然怪判法变了"
    # 见闻录的怪物定级（explore/mob、explore/sec）也给自然怪打标签，而且可能比这里先跑
    free += [t for t in ("rpg.ow.s", "rpg.ow.deep", "rpg.ow.lv", "rpg.ow.weak", "rpg.el.seen") if t not in free]
    fn("load", ["scoreboard objectives add %s dummy" % O])
    fn("natural", ["# 是不是自然生成的怪（as 它）：返回 1 / 0",
                   "execute if data entity @s CustomName run return 0",
                   "execute if data entity @s {NoAI:1b} run return 0",
                   "execute store result score #nt %s run data get entity @s Tags" % O] +
       ["execute if entity @s[tag=%s] run scoreboard players remove #nt %s 1" % (t, O) for t in free] +
       ["execute if score #nt %s matches 1.. run return 0" % O, "return 1"])
    fn("near", ["# %d 格内是不是正在打 BOSS（at 它）：返回 1 / 0" % RADIUS] +
       ["execute if entity @e[type=minecraft:marker,tag=%s,distance=..%d] run return 1" % (t, RADIUS) for t in CENTERS] +
       ["execute if entity @e[type=%s,tag=%s,distance=..%d] run return 1" % (ty, t, RADIUS) for ty, t in CARRIERS] +
       ["return 0"])
    fn("remove", ["# 战场附近刚刷出来的自然怪：丢到世界底下（不掉落、不给经验）", "tp @s ~ -400 ~", "kill @s"])
    line = "execute if function %s/natural if function %s/near run return run function %s/remove\n" % (P, P, P)
    if line not in roll:
        io.open(roll_path, "w", encoding="utf-8", newline="\n").write("# 打 BOSS 时战场周围不自然刷怪（add_boss_calm.py）\n" + line + roll)
    from display_mob import hook_tag
    hook_tag(DP, "load", P + "/load", False)
    print("boss_calm: %d arena centres + %d carriers, radius %d; %d natural-mob tags copied from elite/roll" % (len(CENTERS), len(CARRIERS), RADIUS, len(free)))


if __name__ == "__main__":
    main()
