# -*- coding: utf-8 -*-
"""Structural audit for the Tree of Life (Da'at-style textures since 2026-12-06)."""

import io
import os
import re
import sys


ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "../rpg")
FUNC = os.path.join(ROOT, "data/rpg/function")
problems = []


def read(rel):
    path = os.path.join(FUNC, rel.replace("/", os.sep))
    if not os.path.isfile(path):
        problems.append("missing function: " + rel)
        return ""
    with io.open(path, encoding="utf-8") as handle:
        return handle.read()


score = read("command/soreboard.mcfunction")
if "scoreboard objectives add rpg_lt_tick dummy" not in score:
    problems.append("missing life-tree clock objective")

runtime = read("exorcism.mcfunction")
if "if entity @e[type=minecraft:marker,tag=rpg.ritual.life_tree,limit=1] run function rpg:ritual/life_tree/tick" not in runtime:
    problems.append("missing type-guarded runtime hook")

tick = read("ritual/life_tree/tick.mcfunction")
if "matches 10.." not in tick or "execute as @e[type=minecraft:marker,tag=rpg.ritual.life_tree]" not in tick:
    problems.append("tree is not batched to ten-tick marker redraws")

place = read("ritual/life_tree/place.mcfunction")
for needle in ("@s[type=minecraft:player]", "Rotation[0]", "Rotation[1] set value 0.0f", "function rpg:ritual/life_tree/draw"):
    if needle not in place:
        problems.append("place function lacks: " + needle)
if "distance=..2,limit=1" not in place:
    problems.append("place function lacks duplicate-anchor guard")

clear = read("ritual/life_tree/clear.mcfunction")
clear_all = read("ritual/life_tree/clear_all.mcfunction")
if "type=minecraft:marker,tag=rpg.ritual.life_tree,distance=..12" not in clear:
    problems.append("nearby clear is not safely scoped")
if "kill @e[type=minecraft:marker,tag=rpg.ritual.life_tree]" not in clear_all:
    problems.append("global clear command missing")

planes = read("ritual/life_tree/planes.mcfunction")
nodes = re.findall(r"^# NODE (\w+) / .* diameter=([0-9.]+)$", planes, re.M)
paths = re.findall(r"^# PATH (\w+) -> (\w+) length=([0-9.]+)$", planes, re.M)
if len(nodes) != 11:
    problems.append("expected 10 Sephiroth plus Daath, found %d" % len(nodes))
if any(abs(float(d) - 1.0) > 0.001 for _, d in nodes):
    problems.append("one or more seal diameters differ from one block")
if len(paths) != 22:
    problems.append("expected canonical 22 paths, found %d" % len(paths))
seals = re.findall(r'"minecraft:item_model":"rpg:daath/seal_(\w+)"', planes)
if sorted(seals) != sorted(k for k, _ in nodes):
    problems.append("every node needs exactly one Da'at seal texture")
if planes.count("rpg:usurper_fx/beam") != 22:
    problems.append("paths must use the Da'at path texture (usurper_fx/beam)")
summons = [ln for ln in planes.splitlines() if "summon minecraft:item_display" in ln]
if any("execute positioned ^" not in ln for ln in summons):
    problems.append("one or more planes are not anchor-local/orientable")
if planes.count("positioned as @s run tp @s ~ ~ ~ ~") != len(summons):
    problems.append("every plane must be turned to the anchor's yaw")
if "function rpg:ritual/life_tree/planes" not in place:
    problems.append("place does not lay the textures")
if "rpg.ritual.life_tree.plane,distance=..12" not in clear or "rpg.ritual.life_tree.plane]" not in clear_all:
    problems.append("clear functions leave the textures behind")
draw = read("ritual/life_tree/draw.mcfunction")
glints = [ln for ln in draw.splitlines() if ln.startswith("particle ")]
if len(glints) > 60:
    problems.append("ten-tick glints escaped budget: %d" % len(glints))

if problems:
    print("LIFE TREE AUDIT: FAIL")
    for problem in problems:
        print(" - " + problem)
    raise SystemExit(1)

print("LIFE TREE AUDIT: PASS")
print("  Da'at-style textures: 10 Sephiroth + Daath seal / 22 beam paths / 1-block seals / %d planes" % len(summons))
print("  player-yaw placement, local clear, global clear and guarded runtime present")
