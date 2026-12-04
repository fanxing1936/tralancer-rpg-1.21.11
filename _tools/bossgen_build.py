# -*- coding: utf-8 -*-
"""BOSS 生成建筑转换脚本（一次性，供用户交付结构后运行）：
_tools/bossgen_ref/raw/<键>.(litematic|schem|schematic|nbt|zip)
  → _tools/bossgen_ref/struct/<键>.nbt + meta.json

沿用 town_build.py / town_intake.py 转换管线，按 2026-12-03 规范把地基裙边深度设为 32 格：
  - cathedral          圣城大教堂（教皇 / 篡夺者；支持世界存档 zip）
  - lone_fort_outpost  圣殿前哨（雅克；独立新增，保留原孤堡；支持自然地形衔接转换）
  - throne / throne_1..7  七罪王座（支持世界存档 zip 或原理图）

用法：
    python bossgen_build.py                  转换 raw/ 中所有已放入的建筑
    python bossgen_build.py cathedral        只转换指定键
"""
import collections
import json
import os
import shutil
import sys
import tempfile
import zipfile

import town_build as TB
import town_intake as TI

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "bossgen_ref", "raw")
OUT = os.path.join(HERE, "bossgen_ref", "struct")
SKIRT_DEPTH = 32

EXPECTED_KEYS = [
    "cathedral",
    "lone_fort_outpost",
    "throne",
] + ["throne_%d" % i for i in range(1, 8)]

DEFAULT_BASE = {k: 1 for k in EXPECTED_KEYS}

# 1.21.11 旧版方块 ID 兼容映射（DataVersion=4671 不会再跑旧版 DataFixer）
BLOCK_REMAP = {
    "minecraft:grass": "minecraft:short_grass",
    "minecraft:chain": "minecraft:iron_chain",
}

NON_OPAQUE_ABOVE = (
    TB.PLANTS
    | {"short_grass", "tall_grass", "fern", "large_fern", "dead_bush"}
)

HILL_PLACEHOLDERS = {"green_wool", "terracotta", "brown_terracotta"}
ROCK_CLIFF_PALETTE = ("stone", "stone", "andesite", "cobblestone", "stone", "tuff")
EARTH_PALETTE = ("dirt", "dirt", "coarse_dirt", "dirt")


def _hash3(x, y, z):
    h = (x * 374761393 + y * 668265263 + z * 2147483647) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return h ^ (h >> 16)


def rects_of(cells):
    """贪心把 (x, z) 格集合并为尽量少的矩形 [(x0, z0, x1, z1)]，每块面积 <= 3600（8 格高也远小于 32768 上限）。"""
    left = set(cells)
    out = []
    for (x, z) in sorted(cells, key=lambda q: (q[1], q[0])):
        if (x, z) not in left:
            continue
        x1 = x
        while (x1 + 1, z) in left and (x1 - x + 1) < 32:
            x1 += 1
        z1 = z
        while (z1 - z + 1) < 32 and all((xx, z1 + 1) in left for xx in range(x, x1 + 1)):
            z1 += 1
        for xx in range(x, x1 + 1):
            for zz in range(z, z1 + 1):
                left.discard((xx, zz))
        out.append([x, z, x1, z1])
    return out


def find_raw(key):
    if not os.path.isdir(RAW):
        return None
    for fname in sorted(os.listdir(RAW)):
        full = os.path.join(RAW, fname)
        if os.path.isdir(full) and fname == key:
            return full
        stem = fname.rsplit(".", 1)[0]
        if stem == key and fname.lower().endswith((".litematic", ".schem", ".schematic", ".nbt", ".zip")):
            return full
    return None


def _locate_save_root(root_dir):
    for r, _ds, fs in os.walk(root_dir):
        if "level.dat" in fs:
            return r
    raise SystemExit("世界存档压缩包里未找到 level.dat: %s" % root_dir)


def _load_save_grid(key, save_dir):
    """按建筑类型从世界存档裁切主体网格，去掉超平坦世界底板。"""
    if key == "cathedral":
        # 找最大非自然方块团，自动去掉 y <= -61 的超平坦草/土层
        pts = {}
        for cx, cz, ch in TI.all_chunks(save_dir):
            for x, y, z, st in TI.chunk_blocks(ch):
                if TB.short(st[0]) not in TI.NATURAL:
                    pts[(cx * 16 + x, y, cz * 16 + z)] = st
        cols = collections.defaultdict(list)
        for x, y, z in pts:
            cols[(x, z)].append(y)
        seen, best = set(), None
        for c in cols:
            if c in seen:
                continue
            st, cl = [c], []
            seen.add(c)
            while st:
                u = st.pop()
                cl.append(u)
                for dx in range(-4, 5):
                    for dz in range(-4, 5):
                        v = (u[0] + dx, u[1] + dz)
                        if v in cols and v not in seen:
                            seen.add(v)
                            st.append(v)
            nblk = sum(len(cols[p]) for p in cl)
            if best is None or nblk > best[0]:
                best = (nblk, cl)
        cl = best[1]
        xs = [p[0] for p in cl]
        zs = [p[1] for p in cl]
        ys = [y for p in cl for y in cols[p]]
        box = (min(xs), min(ys), min(zs), max(xs), max(ys), max(zs))
        return TI.from_save(save_dir, box)

    if key == "throne" or key.startswith("throne_"):
        # 自动识别超平坦底板（覆盖整片区域的低层），仅切底板之上的雕塑
        y_counts = collections.Counter()
        raw_pts = {}
        sx, sz = TI.level_spawn(save_dir)
        for cx, cz, ch in TI.iter_chunks(save_dir, sx >> 4, sz >> 4, 12):
            for x, y, z, st in TI.chunk_blocks(ch):
                y_counts[y] += 1
                raw_pts[(cx * 16 + x, y, cz * 16 + z)] = st
        # 超平坦层每层方块数动辄数万；雕塑单层远小于 20000
        flat_ys = [y for y, cnt in y_counts.items() if cnt > 20000]
        cut_y = (max(flat_ys) + 1) if flat_ys else min(y_counts)
        pts = {p: st for p, st in raw_pts.items() if p[1] >= cut_y}
        x0, y0, z0 = min(p[0] for p in pts), min(p[1] for p in pts), min(p[2] for p in pts)
        x1, y1, z1 = max(p[0] for p in pts), max(p[1] for p in pts), max(p[2] for p in pts)
        grid = {(x - x0, y - y0, z - z0): st for (x, y, z), st in pts.items()}
        return (x1 - x0 + 1, y1 - y0 + 1, z1 - z0 + 1), grid

    box = TI.find_build(save_dir)
    if not box:
        raise SystemExit("%s: 存档里找不到建筑" % key)
    return TI.from_save(save_dir, box)


def load_source(key, path):
    if os.path.isdir(path):
        return _load_save_grid(key, _locate_save_root(path))
    if path.lower().endswith(".zip"):
        tmp = tempfile.mkdtemp(prefix="bossgen_save_")
        try:
            with zipfile.ZipFile(path) as zf:
                zf.extractall(tmp)
            return _load_save_grid(key, _locate_save_root(tmp))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    return TI.load_any(path)


def normalize_state(st):
    n, props = st
    n = BLOCK_REMAP.get(n, n)
    return n, props


def blend_castle_hill(grid):
    """按用户「自然衔接」要求，把 Coignawen Castle 底座（y<=25）的羊毛/陶瓦占位山丘转为原版自然地形。"""
    # 找出每个 (x, z) 上处于 y<=25 的最高占位山丘层，以及是否有高架庭院盖在正上方
    hill_top = {}
    has_roof_above = set()
    for (x, y, z), st in grid.items():
        b = TB.short(st[0])
        if y <= 25 and b in HILL_PLACEHOLDERS:
            if y > hill_top.get((x, z), -1):
                hill_top[(x, z)] = y
        elif y >= 26:
            has_roof_above.add((x, z))

    out = {}
    for (x, y, z), st in grid.items():
        b = TB.short(st[0])
        if y > 25 or b not in HILL_PLACEHOLDERS:
            out[(x, y, z)] = st
            continue
        above = grid.get((x, y + 1, z))
        ab_b = TB.short(above[0]) if above else None
        plant_above = ab_b in NON_OPAQUE_ABOVE
        air_above = ab_b is None
        depth = hill_top.get((x, z), y) - y
        side_exposed = any((x + dx, y, z + dz) not in grid for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        hv = _hash3(x, y, z)

        if b == "green_wool":
            if plant_above:
                out[(x, y, z)] = ("minecraft:grass_block", (("snowy", "false"),))
            elif air_above and (x, z) not in has_roof_above:
                out[(x, y, z)] = ("minecraft:grass_block", (("snowy", "false"),))
            elif depth <= 3:
                mat = EARTH_PALETTE[hv % len(EARTH_PALETTE)]
                out[(x, y, z)] = ("minecraft:" + mat, ())
            else:
                mat = ROCK_CLIFF_PALETTE[hv % len(ROCK_CLIFF_PALETTE)] if side_exposed else "stone"
                out[(x, y, z)] = ("minecraft:" + mat, ())
        elif b == "terracotta":
            if plant_above:
                out[(x, y, z)] = ("minecraft:grass_block", (("snowy", "false"),))
            elif air_above and (x, z) not in has_roof_above:
                out[(x, y, z)] = ("minecraft:coarse_dirt", ())
            elif side_exposed:
                mat = ROCK_CLIFF_PALETTE[hv % len(ROCK_CLIFF_PALETTE)]
                out[(x, y, z)] = ("minecraft:" + mat, ())
            else:
                out[(x, y, z)] = ("minecraft:stone", ())
        else:  # brown_terracotta
            if plant_above:
                out[(x, y, z)] = ("minecraft:grass_block", (("snowy", "false"),))
            elif depth <= 2 or side_exposed:
                mat = "coarse_dirt" if (hv % 3 != 0) else "dirt"
                out[(x, y, z)] = ("minecraft:" + mat, ())
            else:
                out[(x, y, z)] = ("minecraft:stone", ())
    return out


def convert_one(key, path):
    _raw_size, raw_grid = load_source(key, path)
    # 1.21.11 方块名规范化 + 剔除禁用方块
    grid = {}
    for pos, st in raw_grid.items():
        st = normalize_state(st)
        if TB.short(st[0]) in TB.DROP:
            continue
        grid[pos] = st

    # 针对各建筑的专属预处理
    base_txt = os.path.join(RAW, key + ".base.txt")
    if os.path.isfile(base_txt):
        base = int(open(base_txt, encoding="utf-8").read().strip())
    elif key == "cathedral":
        base = 0
    elif key == "throne" or key.startswith("throne_"):
        base = 0
    elif key == "lone_fort_outpost":
        grid = blend_castle_hill(grid)
        base = 5
    else:
        base = DEFAULT_BASE.get(key, 1)

    g = {}
    stripped = set()
    # 只有普通原理图需要剥草土底板；存档切出来的 cathedral/throne 和自然山丘城堡已经精准裁好
    strip_ground = key not in ("cathedral", "throne", "lone_fort_outpost") and not key.startswith("throne_")
    for (x, y, z), st in grid.items():
        b = TB.short(st[0])
        if strip_ground and y < base and b in TB.GROUND:
            stripped.add((x, z, y))
            continue
        g[(x, y, z)] = st
    if strip_ground:
        for (x, y, z), st in list(g.items()):
            if TB.short(st[0]) in TB.PLANTS and ((x, z, y - 1) in stripped or y <= base):
                del g[(x, y, z)]
    if not g:
        raise SystemExit("%s: 去完地面层后无方块" % key)

    ymin = min(p[1] for p in g)
    xs = [p[0] for p in g]
    zs = [p[2] for p in g]
    x0, z0 = min(xs), min(zs)
    g = {(x - x0, y - ymin, z - z0): st for (x, y, z), st in g.items()}
    sx = max(p[0] for p in g) + 1
    sy = max(p[1] for p in g) + 1
    sz = max(p[2] for p in g) + 1
    lift = base - ymin

    cols = collections.defaultdict(list)
    for (x, y, z) in g:
        cols[(x, z)].append(y)

    # 室内空气保留（仅清地面附近树木/地形凸起，避免百米高尖塔塞入几十万无用高空空气）
    air_cap = {"cathedral": 36, "lone_fort_outpost": 48, "throne": 16}.get(key, 48)
    air = {}
    for (x, z), ys in cols.items():
        lo, hi = min(ys), max(ys)
        if key == "throne" and lo > 2:
            continue
        top_air = min(hi, lift + air_cap)
        have = set(ys)
        for y in range(lo + 1, top_air):
            if y not in have:
                air[(x, y, z)] = ("minecraft:air", ())

    # 地基裙边：按实际占地轮廓合并成矩形列表（每块 <= 32×32，绝对不超过 fill 32768 上限）
    skirt_cells = collections.defaultdict(set)
    counts = collections.Counter()
    lo_limit = 2 if (key == "throne" or key.startswith("throne_")) else lift
    for (x, z), ys in cols.items():
        lo = min(ys)
        b = TB.short(g[(x, lo, z)][0])
        if lo <= lo_limit and b not in TB.PLANTS:
            skirt_cells[lo].add((x, z))
            if TB.solid(b):
                counts[b] += 1
    default_mat = {"cathedral": "diorite", "throne": "stone", "lone_fort_outpost": "stone"}.get(
        key, counts.most_common(1)[0][0] if counts else "stone_bricks"
    )
    skirt_rects = []
    for lo, cells in sorted(skirt_cells.items()):
        for r in rects_of(cells):
            skirt_rects.append([r[0], r[1], r[2], r[3], lo, default_mat])

    # 关键语义锚点（本地模板坐标，供 add_bossgen.py 对齐触发区、传送出口与前端标记）
    anchors = {}
    place_offset = None
    if key == "cathedral":
        # 十字厅正中 (55, 3, 55)、南正门台阶 (55, 3, 154)、门外逐出点 (55, 3, 159)、圣坛讲台 (55, 4, 29)、钟楼 (55, 84, 55)
        anchors = {
            "arena": [55, 3, 55],
            "door": [55, 3, 154],
            "exit": [55, 3, 159],
            "seat": [55, 4, 29],
            "bell": [55, 84, 55],
        }
    elif key == "throne" or key.startswith("throne_"):
        # 祭坛坪在 (0, 0, 0)（±10 格清空），石中剑雕塑坐落在祭坛正北方，零重叠
        place_offset = [-58, 0, -118]
        anchors = {"altar_rel": [58, 0, 118]}
    elif key == "lone_fort_outpost":
        # 上层开阔庭院中心 (24, 32, 47)、东侧上山入口道路脚下 (70, 9, 10)
        anchors = {
            "courtyard": [24, 32, 47],
            "gate": [70, 9, 10],
        }

    os.makedirs(OUT, exist_ok=True)
    gg = dict(g)
    gg.update(air)
    TI.write_structure(os.path.join(OUT, key + ".nbt"), (sx, sy, sz), gg)

    return {
        "size": [sx, sy, sz],
        "lift": lift,
        "skirt_depth": SKIRT_DEPTH,
        "skirt_mat": default_mat,
        "skirt_rects": skirt_rects,
        "anchors": anchors,
        "place_offset": place_offset,
        "blocks": len(g),
        "air": len(air),
    }


def main():
    keys = sys.argv[1:] or EXPECTED_KEYS
    os.makedirs(OUT, exist_ok=True)
    meta_path = os.path.join(OUT, "meta.json")
    meta = json.load(open(meta_path, encoding="utf-8")) if os.path.isfile(meta_path) else {}
    converted = 0
    for key in keys:
        src = find_raw(key)
        if not src:
            continue
        meta[key] = convert_one(key, src)
        m = meta[key]
        converted += 1
        nbt_kb = os.path.getsize(os.path.join(OUT, key + ".nbt")) / 1024.0
        print("%-20s size=%-15s lift=%d skirt_rects=%-3d(%s,d=%d) blocks=%-7d air=%-7d nbt=%.1fKB"
              % (key, m["size"], m["lift"], len(m["skirt_rects"]), m["skirt_mat"], m["skirt_depth"],
                 m["blocks"], m["air"], nbt_kb))
    if converted:
        with open(meta_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(meta, fh, ensure_ascii=False, separators=(",", ":"))
    else:
        print("bossgen_build: no raw schematics found in %s (awaiting user delivery)" % RAW)


if __name__ == "__main__":
    main()
