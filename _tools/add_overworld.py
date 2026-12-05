# -*- coding: utf-8 -*-
"""主世界重做：20 个自定义群系的破碎大陆（10000×10000，外面是海），纯装饰地形。

用户决定（2026-11-26）：只生成这些群系、不保留任何原版结构（要塞也去掉）、没有矿物和任何洞穴、
主世界高度上限 1024、设世界边界、直接覆盖老存档的主世界。
地形与群系：overworld_world.py；大树（Planet Minecraft 公开树包，署名见 tree_ref/CREDITS.md）：overworld_trees.py。

用法：python add_overworld.py ../rpg ../resourcepack
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import overworld_world as OW  # noqa: E402

NS = "rpg"


def hook_load(rpg, entry):
    p = os.path.join(rpg, "data", "minecraft", "tags", "function", "load.json")
    doc = json.load(io.open(p, encoding="utf-8")) if os.path.exists(p) else {"replace": False, "values": []}
    if entry not in doc["values"]:
        doc["values"].append(entry)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with io.open(p, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def abyss_fns(rpg):
    """无底坑坑心坐标（世界生成写死）：BOSS 生成直接定位到这里，不用现场搜索。"""
    cx, cz = int(round(OW.ABYSS[0] * 1000)), int(round(OW.ABYSS[1] * 1000))
    fr, rr, br = (int(round(v * 1000)) for v in (OW.AB_FLOOR, OW.AB_RIM, OW.AB_BIO))
    lines = ["# 无底坑（rpg:abyss / rpg:abyss_pit）坑心：站在坑底正中的坐标。由 add_overworld.py 按 overworld_world.ABYSS 生成，别手改",
             "data modify storage rpg:abyss center set value {x:%d,y:%d,z:%d,floor_r:%d,rim_r:%d,biome_r:%d}" % (cx, OW.AB_FLOOR_Y, cz, fr, rr, br),
             "scoreboard objectives add rpg_abyss dummy",
             "scoreboard players set #cx rpg_abyss %d" % cx, "scoreboard players set #cy rpg_abyss %d" % OW.AB_FLOOR_Y,
             "scoreboard players set #cz rpg_abyss %d" % cz, "scoreboard players set #floor_r rpg_abyss %d" % fr]
    p = os.path.join(rpg, "data", NS, "function", "abyss", "const.mcfunction")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with io.open(p, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    # 管理员测试用：传送到坑心
    with io.open(os.path.join(rpg, "data", NS, "function", "abyss", "tp_center.mcfunction"), "w", encoding="utf-8") as fh:
        fh.write("# 管理员测试：传送到无底坑坑底正中\nexecute in minecraft:overworld run tp @s %d.5 %d %d.5\n" % (cx, OW.AB_FLOOR_Y, cz))


def main(rpg, rp=None):
    n = OW.write(rpg)
    hook_load(rpg, "%s:overworld/border" % NS)
    abyss_fns(rpg)
    hook_load(rpg, "%s:abyss/const" % NS)
    msg = "overworld: %d worldgen files + grove templates; load hooks rpg:overworld/border, rpg:abyss/const" % n
    if rp:
        import overworld_trees, mc_env
        overworld_trees.yellow_leaves(rp, mc_env.JAR)
        msg += "; pale_oak_leaves -> yellow"
    print(msg)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
