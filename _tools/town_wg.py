# -*- coding: utf-8 -*-
"""城镇改成原版式世界生成（2026-12-06，用户「直接写成原版那种生成方式，只要房子在地里都好说」）。

每座镇 = 一个 jigsaw 结构：
- 中心块（hub，terrain_matching）：只有 jigsaw 接口和 marker，不放任何方块，所以生成时不读远处区块。
  命名接口 rpg:center 在镇中心，结构因此正好落在区块角上（locate 返回的距离就是到镇中心的距离）。
- 每栋房子是 hub 的子块（rigid），高度取它接口那一列的地面（WORLD_SURFACE_WG）。
- terrain_adaptation 一律 none（这片 1024 格高的地形用任何自适应都会爆内存）。
- 地基、清树、土径、营火：玩家走近、镇上的区块都加载着的时候再做（town/act），不 forceload。

用法：python town_wg.py OUT_DATAPACK_DIR [--m0]
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "fortress_ref"))
import nbt  # noqa: E402
import town_wg_rt as RT  # noqa: E402

import town_layout as T  # noqa: E402

DATA_VERSION = 4671
DOWN = 96          # hub 底部在镇中心地面以下多少格：房子所在地面可以比镇中心低这么多（减去 lift）
H = 300            # hub 高度：上方还要装下地势抬升 + 最高的教堂（83）
VARS = ["", "_snow", "_desert"]
VAR_NAME = {"": "n", "_snow": "s", "_desert": "d"}
TYPES = ["wheat", "fief", "ferry"]
NLAYOUT = 3
IN_ROLES = ("granary", "church", "tavern", "rent", "elder", "priest", "keep", "center")
NO_VARIANT = ("angel_statue", "orc_camp", "lone_fort", "castle_nicolae", "lake_mansion")

META = json.load(open(os.path.join(T.STRUCT, "meta.json"), encoding="utf-8"))

# 能落镇的群系（宽口径：除了崖壁、海、河、火山、冰川、深渊之外的陆地）
TOWN_LAND = ["rpg:plains", "rpg:forest", "rpg:wildfield", "rpg:maple_forest", "rpg:lavender_forest", "rpg:golden_forest",
             "rpg:geyser_taiga", "rpg:snowfield", "rpg:desert", "rpg:eroded_desert", "rpg:mesa_valley", "rpg:stone_forest",
             "rpg:ashwood", "rpg:alpine", "rpg:alpine_slope", "rpg:warped_plateau", "rpg:beach", "rpg:snowy_beach"]
TOWN_SNOW = ["rpg:snowfield", "rpg:geyser_taiga", "rpg:snowy_beach"]
# 林中营地与地标：各自一个 random_spread 结构集，都避开城镇（exclusion_zone，按区块）。
# 营地离镇至少 EXCL 个区块（用户 2026-11-28「林中祭坛要远离，离村庄 200 格左右」）。lm = 标题/见闻录用的编号（旧表 21 孤堡、23 尼古拉城堡、24 湖畔庄园）
EXCL = 12
SITES = {
    "orc_camp": dict(spacing=48, separation=20, salt=7340101, biomes="#rpg:town_land", lm=None),
    "lone_fort": dict(spacing=112, separation=56, salt=7340102, biomes="#rpg:lm_1", lm=21),
    "castle_nicolae": dict(spacing=160, separation=80, salt=7340103, biomes="#rpg:lm_2", lm=23),
    "lake_mansion": dict(spacing=128, separation=64, salt=7340104, biomes="#rpg:lm_3", lm=24),
}
TOWN_DESERT = ["rpg:desert", "rpg:eroded_desert", "rpg:mesa_valley"]


# ---------------------------------------------------------------------------- NBT 小工具
def I(v):
    return nbt.Int(v)


def ilist(vals):
    return nbt.List(nbt.TAG_INT, [nbt.Int(v) for v in vals])


def dlist(vals):
    return nbt.List(nbt.TAG_DOUBLE, [nbt.Double(float(v)) for v in vals])


def flist(vals):
    return nbt.List(nbt.TAG_FLOAT, [nbt.Float(float(v)) for v in vals])


def S(v):
    return nbt.String(v)


def compound(**kw):
    c = nbt.Compound()
    for k, v in kw.items():
        c[k] = v
    return c


def jigsaw_nbt(name, target, pool, final_state):
    return compound(id=S("minecraft:jigsaw"), name=S(name), target=S(target), pool=S(pool), joint=S("aligned"),
                    final_state=S(final_state), placement_priority=I(0), selection_priority=I(0))


def marker(x, y, z, tags, data=None):
    n = compound(id=S("minecraft:marker"), Tags=nbt.List(nbt.TAG_STRING, [S(t) for t in tags]), Rotation=flist([0, 0]))
    if data:
        d = nbt.Compound()
        for k, v in data.items():
            d[k] = S(v) if isinstance(v, str) else I(v)
        n["data"] = d
    return compound(pos=dlist([x + 0.5, y, z + 0.5]), blockPos=ilist([x, int(math.floor(y)), z]), nbt=n)


def state_str(pal):
    p = nbt.unwrap(pal)
    props = p.get("Properties")
    return p["Name"] + ("[%s]" % ",".join("%s=%s" % kv for kv in sorted(props.items())) if props else "")


def write_nbt(out, rel, root):
    path = os.path.join(out, "data", "rpg", "structure", rel + ".nbt")
    nbt.write_file(path, root)


def wj(out, rel, doc):
    path = os.path.join(out, "data", rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------------------- 房子
def house_jigsaw_xz(key, src):
    """房子模板里 down 接口的位置：底层（y = lift）离占地中心最近、原本是空气或空着的那一格。"""
    sx, _sy, sz = META[key]["size"]
    lift = META[key]["lift"]
    pal = src["palette"]
    at = {}
    for b in src["blocks"]:
        p = nbt.unwrap(b["pos"])
        if p[1] == lift:
            at[(p[0], p[2])] = b
    best = None
    for x in range(sx):
        for z in range(sz):
            b = at.get((x, z))
            if b is not None and (b.get("nbt") is not None or nbt.unwrap(pal[b["state"].value])["Name"] != "minecraft:air"):
                continue
            d = (x - sx // 2) ** 2 + (z - sz // 2) ** 2
            if best is None or d < best[0]:
                best = (d, x, z, "minecraft:structure_void" if b is None else "minecraft:air", b)
    if best is None:            # 底层全是方块：取正中，接口变回原来的方块
        x, z = sx // 2, sz // 2
        b = at.get((x, z))
        return x, z, state_str(pal[b["state"].value]) if b is not None else "minecraft:structure_void", b
    return best[1], best[2], best[3], best[4]


def house_template(out, key, sfx, role, fixed=None):
    src = nbt.read_file(os.path.join(T.STRUCT, key + sfx + ".nbt"))
    lift = META[key]["lift"]
    jx, jz, final, replaced = house_jigsaw_xz(key, src)
    if fixed and fixed != (jx, jz):          # 材质版本：接口与原版同一格（hub 只有一份接口位置）
        jx, jz = fixed
        replaced = next((b for b in src["blocks"] if nbt.unwrap(b["pos"]) == [jx, lift, jz]), None)
        final = "minecraft:structure_void" if replaced is None else state_str(src["palette"][replaced["state"].value])
        if replaced is not None and replaced.get("nbt") is not None:
            raise SystemExit("town_wg: %s%s 接口那格有方块实体" % (key, sfx))
    pal = list(src["palette"].value)
    blocks = [b for b in src["blocks"].value if b is not replaced]
    pal.append(compound(Name=S("minecraft:jigsaw"), Properties=compound(orientation=S("down_north"))))
    blocks.append(compound(pos=ilist([jx, lift, jz]), state=I(len(pal) - 1),
                           nbt=jigsaw_nbt("rpg:house", "rpg:none", "minecraft:empty", final)))
    ents = list(src.get("entities", nbt.List(nbt.TAG_COMPOUND)).value)
    sx, _sy, sz = META[key]["size"]
    # 房子锚：模板原点（落点），朝向随结构旋转（yaw 0/90/180/-90），激活时据此补地基、清树
    ents.append(marker(0, 0, 0, ["rpg.tw.r", "rpg.tw.r.h"], {"k": key}))
    if role in IN_ROLES and role != "center":
        ents.append(marker(sx // 2, lift, sz // 2, ["rpg.tw.r", "rpg.tw.r.in." + role]))
    if role == "center":
        ents.append(marker(sx // 2, lift, sz // 2, ["rpg.tw.r", "rpg.tw.r.in.center"]))
    root = compound(DataVersion=I(DATA_VERSION), size=src["size"], palette=nbt.List(nbt.TAG_COMPOUND, pal),
                    blocks=nbt.List(nbt.TAG_COMPOUND, blocks), entities=nbt.List(nbt.TAG_COMPOUND, ents))
    write_nbt(out, "town/h/%s%s" % (key, sfx), root)
    wj(out, "rpg/worldgen/template_pool/town/h/%s%s.json" % (key, sfx), {"fallback": "minecraft:empty", "elements": [
        {"weight": 1, "element": {"element_type": "minecraft:single_pool_element", "location": "rpg:town/h/%s%s" % (key, sfx),
                                  "projection": "rigid", "processors": "minecraft:empty"}}]})
    return jx, jz


# ---------------------------------------------------------------------------- 营地、地标（单块结构）
def site_template(out, key, spec):
    """一整块（rigid）：落点高度取包围盒正中那一列的地面；模板里带三种 marker，加载了各自处理（town/w/second）：
    rpg.st.h 原点（补地基、清树，跟镇上的房子同一套）、rpg.st.c 地标门前（复活点锚、标题、孤堡的站岗）、rpg.st.camp 营地正中（女巫、兜帽人、祭坛）。"""
    src = nbt.read_file(os.path.join(T.STRUCT, key + ".nbt"))
    sx, sy, sz = META[key]["size"]
    lift = META[key]["lift"]
    ents = list(src.get("entities", nbt.List(nbt.TAG_COMPOUND)).value)
    ents.append(marker(0, 0, 0, ["rpg.st.h"], {"k": key}))
    size = [sx, sy, sz]
    if spec["lm"]:
        dx, dz = T.door_point(dict(key=key, rect=(0, 0, sx, sz), rot=0), META)
        assert 0 <= dx < sx and dz >= 0, (key, dx, dz)
        size[2] = max(sz, dz + 1)            # 门前那格也装进包围盒（模板里没有方块的格子不放东西）
        ents.append(marker(dx, lift, dz, ["rpg.st.c"], {"i": spec["lm"], "k": key}))
    else:
        ents.append(marker(sx // 2, lift, sz // 2, ["rpg.st.camp"]))
    root = compound(DataVersion=I(DATA_VERSION), size=ilist(size), palette=src["palette"], blocks=src["blocks"],
                    entities=nbt.List(nbt.TAG_COMPOUND, ents))
    write_nbt(out, "site/%s" % key, root)
    wj(out, "rpg/worldgen/template_pool/site/%s.json" % key, {"fallback": "minecraft:empty", "elements": [
        {"weight": 1, "element": {"element_type": "minecraft:single_pool_element", "location": "rpg:site/%s" % key,
                                  "projection": "rigid", "processors": "minecraft:empty"}}]})
    # 没有起始接口：起始块底面 = 起始高度 + 正中那列的地面 - 1，所以 1 - lift 让底层（y = lift）正好落在地面上一格
    wj(out, "rpg/worldgen/structure/site/%s.json" % key, {
        "type": "minecraft:jigsaw", "biomes": spec["biomes"], "step": "surface_structures", "terrain_adaptation": "none",
        "start_pool": "rpg:site/%s" % key, "size": 1, "start_height": {"absolute": 1 - lift},
        "project_start_to_heightmap": "WORLD_SURFACE_WG", "max_distance_from_center": 128,
        "use_expansion_hack": False, "spawn_overrides": {}})
    wj(out, "rpg/worldgen/structure_set/site/%s.json" % key, {
        "structures": [{"structure": "rpg:site/%s" % key, "weight": 1}],
        "placement": {"type": "minecraft:random_spread", "salt": spec["salt"], "spacing": spec["spacing"], "separation": spec["separation"],
                      "exclusion_zone": {"other_set": "rpg:towns", "chunk_count": EXCL}}})
    return "rpg:site/%s" % key


# ---------------------------------------------------------------------------- 中心块（hub）
def town_layout(ti, l):
    town = dict(i=200 + ti * 10 + l, type=TYPES[ti], zh="%s_%d" % (TYPES[ti], l))
    placed, plaza, grave, rects = T.layout(town, META)
    cells, _R = T.paths(town, placed, plaza, grave, rects, META)
    return town, placed, plaza, grave, rects, cells


def hub_template(out, ti, l, sfx, jig_of, report):
    town, placed, plaza, grave, rects, cells = town_layout(ti, l)
    lid = "%s_%d" % (TYPES[ti], l)
    pts = []        # 需要装进 hub 的点（相对镇中心）
    slots = []
    ents = []
    for b in placed:
        key = b["key"]
        mx, mz, wx, wz = b["rect"]
        px, pz = T.pivot(b["rot"], mx, mz, wx, wz)
        jx, jz = jig_of[key]
        rx, rz = T.rot_pt(b["rot"], jx, jz)
        s = "" if key in NO_VARIANT else sfx
        slots.append((px + rx, pz + rz, T.DIRS[b["rot"]], "rpg:town/h/%s%s" % (key, s)))
        pts += [(mx, mz), (mx + wx - 1, mz + wz - 1)]
        if b["role"] != "center":
            dx, dz = T.door_point(b, META)
            ents.append((dx, dz, ["rpg.tw.r", "rpg.tw.r.g", "rpg.tw.r.at." + b["role"]]))
    c = placed[0]["rect"]
    spawn = (c[0] + c[2] // 2, c[1] + c[3] + 3)
    anchors = {"plaza": (plaza[0] + plaza[2] // 2, plaza[1] + plaza[3] // 2), "grave": (grave[0] + grave[2] // 2, grave[1] + grave[3] // 2),
               "spawn": spawn, "bench": (c[0] - 3, c[1] + c[3] // 2), "board": (c[0] + c[2] + 2, c[1] + c[3] // 2)}
    for role, (x, z) in anchors.items():
        ents.append((x, z, ["rpg.tw.r", "rpg.tw.r.g", "rpg.tw.r.at." + role]))
    ents.append((spawn[0], spawn[1], ["rpg.tw.r", "rpg.tw.r.g", "rpg.tw.r.c"]))
    pts += [(x, z) for x, z, _t in ents]
    E = max(max(abs(x), abs(z)) for x, z in pts) + 2
    assert E <= 127, (lid, E)
    pal = [compound(Name=S("minecraft:jigsaw"), Properties=compound(orientation=S("up_" + d))) for d in T.DIRS]
    pal.append(compound(Name=S("minecraft:jigsaw"), Properties=compound(orientation=S("up_north"))))
    blocks = [compound(pos=ilist([E, DOWN, E]), state=I(4), nbt=jigsaw_nbt("rpg:center", "rpg:none", "minecraft:empty", "minecraft:structure_void"))]
    for x, z, top, pool in slots:
        blocks.append(compound(pos=ilist([E + x, DOWN + 1, E + z]), state=I(T.DIRS.index(top)),
                               nbt=jigsaw_nbt("rpg:slot", "rpg:house", pool, "minecraft:structure_void")))
    entl = [marker(E, DOWN + 1, E, ["rpg.tw.r", "rpg.tw.seed"], {"l": lid, "t": TYPES[ti], "v": VAR_NAME[sfx], "n": len(placed)})]
    entl += [marker(E + x, DOWN + 1, E + z, tags) for x, z, tags in ents]
    root = compound(DataVersion=I(DATA_VERSION), size=ilist([2 * E + 1, H, 2 * E + 1]), palette=nbt.List(nbt.TAG_COMPOUND, pal),
                    blocks=nbt.List(nbt.TAG_COMPOUND, blocks), entities=nbt.List(nbt.TAG_COMPOUND, entl))
    name = "town/hub/%s%s" % (lid, sfx)
    write_nbt(out, name, root)
    wj(out, "rpg/worldgen/template_pool/%s.json" % name, {"fallback": "minecraft:empty", "elements": [
        {"weight": 1, "element": {"element_type": "minecraft:single_pool_element", "location": "rpg:" + name, "projection": "terrain_matching",
                                  "processors": {"processors": [{"processor_type": "minecraft:block_ignore",
                                                                 "blocks": [{"Name": "minecraft:structure_void"}]}]}}}]})
    report.append("%s%s: E=%d houses=%d cells=%d" % (lid, sfx, E, len(placed), len(cells)))
    return dict(lid=lid, placed=placed, cells=cells, anchors=anchors, E=E, n=len(placed))


def structure(out, lid, sfx, biomes):
    name = "town/%s%s" % (lid, sfx)
    wj(out, "rpg/worldgen/structure/%s.json" % name, {
        "type": "minecraft:jigsaw", "biomes": biomes, "step": "surface_structures", "terrain_adaptation": "none",
        "start_pool": "rpg:town/hub/%s%s" % (lid, sfx), "size": 1, "start_height": {"absolute": -DOWN},
        "project_start_to_heightmap": "WORLD_SURFACE_WG", "max_distance_from_center": 128, "start_jigsaw_name": "rpg:center",
        "use_expansion_hack": False, "spawn_overrides": {}})
    return "rpg:" + name


def roles_of_keys():
    out = {}
    for ty, spec in T.LAYOUTS.items():
        for key, role in spec:
            r = role if role in IN_ROLES else "house"
            assert out.get(key, r) == r, (key, out.get(key), r)
            out[key] = r
    return out


def build(out, m0=False):
    """写进数据包 out（add_towns.py 调用；--m0 只出一座麦田镇的原型）。返回报告行。"""
    import shutil
    for rel in ("rpg/structure/town", "rpg/structure/site", "rpg/worldgen/structure/town", "rpg/worldgen/structure/site",
                "rpg/worldgen/template_pool/town", "rpg/worldgen/template_pool/site", "rpg/worldgen/structure_set/site",
                "rpg/function/town/w"):
        if os.path.isdir(os.path.join(out, "data", rel)):
            shutil.rmtree(os.path.join(out, "data", rel))
    roles = roles_of_keys()
    jig_of = {}
    for key in sorted(roles):
        for sfx in ([""] if key in NO_VARIANT else VARS):
            jig_of[key] = house_template(out, key, sfx, roles[key], jig_of.get(key))
    report = []
    structs = []
    pave = {}
    lays = [(0, 0)] if m0 else [(ti, l) for ti in range(3) for l in range(NLAYOUT)]
    for ti, l in lays:
        for sfx in ([""] if m0 else VARS):
            info = hub_template(out, ti, l, sfx, jig_of, report)
            pave[info["lid"]] = info["cells"]
            bt = "#rpg:town_land" if m0 else {"": "#rpg:town_plain", "_snow": "#rpg:town_snowy", "_desert": "#rpg:town_sandy"}[sfx]
            structs.append(structure(out, info["lid"], sfx, bt))
    # 三种材质的群系合起来正好是 town_land：环上的镇位落在哪个能落镇的群系里，都有一种变体接得住
    assert set(TOWN_SNOW) <= set(TOWN_LAND) and set(TOWN_DESERT) <= set(TOWN_LAND) and not set(TOWN_SNOW) & set(TOWN_DESERT)
    wj(out, "rpg/tags/worldgen/biome/town_land.json", {"values": TOWN_LAND})
    wj(out, "rpg/tags/worldgen/biome/town_snowy.json", {"values": TOWN_SNOW})
    wj(out, "rpg/tags/worldgen/biome/town_sandy.json", {"values": TOWN_DESERT})
    wj(out, "rpg/tags/worldgen/biome/town_plain.json", {"values": [b for b in TOWN_LAND if b not in TOWN_SNOW and b not in TOWN_DESERT]})
    wj(out, "rpg/tags/worldgen/structure/towns.json", {"values": structs})
    wj(out, "rpg/worldgen/structure_set/towns.json", {
        "structures": [{"structure": s, "weight": 1} for s in structs],
        "placement": {"type": "minecraft:concentric_rings", "salt": 0, "distance": 22, "spread": 13, "count": 26,
                      "preferred_biomes": "#rpg:town_land"}})
    sites = []
    if not m0:
        for k, v in T.LM_BIOMES.items():
            wj(out, "rpg/tags/worldgen/biome/lm_%d.json" % k, {"values": v})
        for key, spec in SITES.items():
            sites.append(site_template(out, key, spec))
        wj(out, "rpg/tags/worldgen/structure/sites.json", {"values": sites})
    o = RT.Out(out)
    RT.survey(o)
    RT.activation(o, pave, set(roles) | (set(SITES) if not m0 else set()), META, T)
    wj(out, "rpg/tags/function/town_surveyed.json", {"values": []})
    if m0:
        wj(out, "minecraft/tags/function/load.json", {"values": ["rpg:town/w/load"]})
        wj(out, "minecraft/tags/function/tick.json", {"values": ["rpg:town/w/tick"]})
    report += ["functions: %d" % o.n, "structures: %d towns + %d sites" % (len(structs), len(sites))]
    return report


if __name__ == "__main__":
    print("\n".join(build(sys.argv[1], "--m0" in sys.argv)))
