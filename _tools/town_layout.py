# -*- coding: utf-8 -*-
"""城镇的离线表与布局（从旧 add_towns.py 拆出来，2026-12-06 结构改世界生成）。

- 二十座镇与地标的名字、国家（towns()）；三种镇型的建筑表（LAYOUTS）。
- 一座镇的摆法（layout）与蜿蜒土径（paths）：town_wg.py 用它们生成 jigsaw 模板。
- 建筑脚下的土坡（emb_lines）、长方形合并（rects_of）：town_wg_rt.py 生成地基函数时用。
只读表、不写文件。
"""
import heapq
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
STRUCT = os.path.join(HERE, "town_ref", "struct")
GAP = 8
CENTER_CLEAR = 16   # 房子离天使像至少这么远：中间是土径广场
NATIONS = ["犹大王国", "以色列北国", "以东公国", "摩押王国", "亚扪联邦", "非利士五城同盟", "亚兰帝国", "推罗海商共和国", "基列边境领", "圣城教廷领"]
# (国家序号, 内圈镇, 外圈镇)：圣经地名
NAMES = [("伯利恒", "Bethlehem", "希伯仑", "Hebron"), ("撒玛利亚", "Samaria", "示剑", "Shechem"), ("波斯拉", "Bozrah", "提幔", "Teman"),
         ("底本", "Dibon", "基珥", "Kir"), ("拉巴", "Rabbah", "雅谢", "Jazer"), ("迦特", "Gath", "亚实基伦", "Ashkelon"),
         ("哈马", "Hamath", "但城", "Dan"), ("西顿", "Sidon", "撒勒法", "Zarephath"), ("拉末", "Ramoth", "雅比", "Jabesh"),
         ("伯大尼", "Bethany", "以马忤斯", "Emmaus")]
KIND = {"wheat": "乡村", "fief": "小城", "ferry": "渡口"}
RING = (1800, 3400)
TYPES_A = ["wheat", "fief", "ferry", "wheat", "fief", "wheat", "ferry", "fief", "wheat", "fief"]
TYPES_B = ["fief", "ferry", "wheat", "ferry", "wheat", "fief", "wheat", "ferry", "fief", "wheat"]
LAYOUTS = {   # (建筑, 角色)：第一栋是镇中心
    "wheat": [("angel_statue", "center"), ("church_white", "church"), ("barn", "granary"), ("rustic_house", "farm"), ("folk_house", "house"),
              ("tutorial_house", "rent"), ("meadow_house", "elder"), ("green_house_big", "house"), ("green_house_medium", "house"),
              ("green_house_small", "house"), ("survival_2", "house"), ("survival_6", "house"), ("cottage_1000", "house")],
    "fief": [("angel_statue", "center"), ("church_glimmerhall", "church"), ("barn", "granary"), ("old_fiefdom", "keep"), ("medieval_street", "street"),
             ("cozy_manor", "priest"), ("serene_manor", "elder"), ("half_timbered", "house"), ("roadside_tavern", "tavern"), ("tutorial_house", "rent"),
             ("survival_9", "house"), ("green_house_small", "house")],
    "ferry": [("angel_statue", "center"), ("church_gothic", "church"), ("barn", "granary"), ("fisherman_house", "elder"), ("roadside_tavern", "tavern"),
              ("tutorial_house", "rent"), ("survival_1", "house"), ("survival_3", "house"), ("survival_5", "house"), ("survival_8", "house"),
              ("survival_10", "house"), ("survival_4", "house")],
}
RESERVED = {"plaza": (15, 15), "grave": (19, 13)}       # 刑台广场、墓地：只是空地，道具（地下城模型）摆在上面
ROT_OF = {"none": 0, "clockwise_90": 1, "180": 2, "counterclockwise_90": 3}
ROTS = ["none", "clockwise_90", "180", "counterclockwise_90"]
DIRS = ["north", "east", "south", "west"]                # 顺时针
STEP = {"north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}
WOODISH = ("planks", "_log", "_wood")
PAD = 112          # 一座镇的房子尽量摆在镇中心 ±PAD 以内


# 地标按群系挑地方（用户 2026-11-28）：#lmk = 1 孤堡（边地高处）、2 尼古拉城堡（阴暗的林子）、3 湖畔庄园（平地，町地外有水）
LM_BIOMES = {1: ["rpg:stone_forest", "rpg:wildfield", "rpg:maple_forest", "rpg:snowfield", "rpg:geyser_taiga"],
             2: ["rpg:ashwood", "rpg:lavender_forest", "rpg:geyser_taiga"],
             3: ["rpg:plains", "rpg:forest", "rpg:golden_forest", "rpg:wildfield", "rpg:maple_forest"]}
LM_KIND = {"lone_fort": 1, "castle_nicolae": 2, "lake_mansion": 3}
LANDMARKS = [  # (编号, 名, 英文, 结构, 半径, 角度, 副标题)
    (21, "孤堡", "Lone Fort", "lone_fort", 2600, 54, "教廷前哨 · 审判官驻地"),
    (22, "孤堡", "Lone Fort", "lone_fort", 2600, 234, "教廷前哨 · 审判官驻地"),
    (23, "尼古拉城堡", "Castle Nicolae", "castle_nicolae", 4300, 126, "无人的古堡"),
    (24, "湖畔庄园", "Lake Mansion", "lake_mansion", 2600, 306, "边缘者的网络藏在这里"),
]


def towns():
    out = []
    for ring, r in enumerate(RING):
        for k in range(10):
            a = math.radians(36 * k + 18)
            zh, en = NAMES[k][ring * 2], NAMES[k][ring * 2 + 1]
            out.append(dict(i=ring * 10 + k + 1, nation=k, ring=ring, zh=zh, en=en, type=(TYPES_A, TYPES_B)[ring][k],
                            x=round(r * math.sin(a)), z=round(-r * math.cos(a))))
    for i, zh, en, key, r, deg, sub in LANDMARKS:
        a = math.radians(deg)
        out.append(dict(i=i, nation=0, ring=2, zh=zh, en=en, type="lm", key=key, sub=sub, lm=True,
                        x=round(r * math.sin(a)), z=round(-r * math.cos(a))))
    return out


# ============================================================================ 布局
def rot_pt(r, x, z):
    return [(x, z), (-z, x), (-x, -z), (z, -x)][r]


def footprint(meta, rot):
    sx, _sy, sz = meta["size"]
    return (sx, sz) if rot in (0, 2) else (sz, sx)


def pivot(rot, mx, mz, wx, wz):
    """place template 的落点：让旋转后的建筑正好占 [mx, mx+wx-1] × [mz, mz+wz-1]。"""
    return [(mx, mz), (mx + wx - 1, mz), (mx + wx - 1, mz + wz - 1), (mx, mz + wz - 1)][rot]


def overlap(a, b, gap):
    return not (a[0] + a[2] + gap <= b[0] or b[0] + b[2] + gap <= a[0] or a[1] + a[3] + gap <= b[1] or b[1] + b[3] + gap <= a[1])


def layout(town, META, v1=False):
    if town.get("lm"):
        wx, wz = footprint(META[town["key"]], 0)
        c = dict(key=town["key"], role="center", rot=0, rect=(-(wx // 2), -(wz // 2), wx, wz))
        return [c], None, None, [c["rect"]]
    best = None
    for salt in range(40):
        got = _layout(town, META, salt, v1)
        ext = max(max(abs(q[0]), abs(q[0] + q[2]), abs(q[1]), abs(q[1] + q[3])) for q in got[3])
        if best is None or ext < best[0]:
            best = (ext, got)
        if ext <= PAD - 4:
            break
    return best[1]


def _layout(town, META, salt, v1=False):
    rng = random.Random(9177 + town["i"] * 131 + salt * 7919)
    spec = LAYOUTS[town["type"]]
    placed = []      # dict(key, role, rot, rect=(mx, mz, wx, wz))
    rects = []
    m0 = META[spec[0][0]]
    wx, wz = footprint(m0, 0)
    c = dict(key=spec[0][0], role="center", rot=0, rect=(-(wx // 2), -(wz // 2), wx, wz))
    placed.append(c)
    rects.append(c["rect"])
    # 刑台广场在天使像正面（用户 2026-11-28：「断头台是对着天使的正面」）
    a0 = math.atan2(STEP[m0["front"]][1], STEP[m0["front"]][0])
    r0 = rng.random()
    if v1:                              # 2026-11-28 之前的布局：广场随机绕在天使像四周（重修旧存档时要知道旧房子在哪）
        a0 = r0 * 2 * math.pi
    pw, pd = RESERVED["plaza"]
    px, pz = round(math.cos(a0) * (wx // 2 + pw // 2 + 3)), round(math.sin(a0) * (wz // 2 + pd // 2 + 3))
    plaza = (px - pw // 2, pz - pd // 2, pw, pd)
    rects.append(plaza)
    order = sorted(spec[1:], key=lambda kr: -(META[kr[0]]["size"][0] * META[kr[0]]["size"][2]))
    base_a = rng.random() * 2 * math.pi
    for n, (key, role) in enumerate(order):
        meta = META[key]
        ok = None
        r = 14
        while ok is None and r < 260:
            angles = [base_a + 2 * math.pi * (k + rng.random() * 0.5) / 16 for k in range(16)]
            rng.shuffle(angles)
            for a in angles:
                cx, cz = r * math.cos(a), r * math.sin(a)
                want = ("west" if cx > 0 else "east") if abs(cx) > abs(cz) else ("north" if cz > 0 else "south")
                rot = (DIRS.index(want) - DIRS.index(meta["front"])) % 4
                bw, bd = footprint(meta, rot)
                rect = (round(cx - bw / 2), round(cz - bd / 2), bw, bd)
                # 天使像四周留出一片空地当广场（用户 2026-11-28「天使雕塑附近土径的范围大一点，就像一个广场」）；旧布局（v1）不变
                if all(not overlap(rect, q, GAP) for q in rects) and (v1 or not overlap(rect, c["rect"], CENTER_CLEAR)):
                    ok = dict(key=key, role=role, rot=rot, rect=rect)
                    break
            r += 3
        if ok is None:
            raise SystemExit("towns: %s 放不下 %s" % (town["zh"], key))
        placed.append(ok)
        rects.append(ok["rect"])
    ext = max(max(abs(q[0]), abs(q[0] + q[2]), abs(q[1]), abs(q[1] + q[3])) for q in rects)
    gw, gd = RESERVED["grave"]
    grave = None
    for r in range(ext - 6, ext + 60, 3):
        for k in range(24):
            a = a0 + math.pi + 2 * math.pi * k / 24 * (1 if k % 2 else -1) / 2
            rect = (round(r * math.cos(a) - gw / 2), round(r * math.sin(a) - gd / 2), gw, gd)
            if all(not overlap(rect, q, GAP) for q in rects):
                grave = rect
                break
        if grave:
            break
    rects.append(grave)
    return placed, plaza, grave, rects


def door_point(b, META):
    """门外两格（世界偏移，相对镇中心）。"""
    meta = META[b["key"]]
    mx, mz, wx, wz = b["rect"]
    px, pz = pivot(b["rot"], mx, mz, wx, wz)
    front = DIRS[(DIRS.index(meta["front"]) + b["rot"]) % 4]
    sx, sz = STEP[front]
    if meta["doors"]:
        pts = [(px + rot_pt(b["rot"], d[0], d[2])[0], pz + rot_pt(b["rot"], d[0], d[2])[1]) for d in meta["doors"]]
        dx, dz = min(pts, key=lambda q: q[0] * q[0] + q[1] * q[1])
    else:
        dx, dz = mx + wx // 2, mz + wz // 2
        dx, dz = {"north": (dx, mz), "south": (dx, mz + wz - 1), "west": (mx, dz), "east": (mx + wx - 1, dz)}[front]
    # 从门往外走到包围盒外两格
    while mx <= dx < mx + wx and mz <= dz < mz + wz:
        dx, dz = dx + sx, dz + sz
    return dx + sx, dz + sz


def noise(x, z, seed, size):
    def h(i, j):
        n = (i * 374761393 + j * 668265263 + seed * 1274126177) & 0xFFFFFFFF
        n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
        return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0
    fx, fz = x / float(size), z / float(size)
    i, j = math.floor(fx), math.floor(fz)
    u, v = fx - i, fz - j
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v


def paths(town, placed, plaza, grave, rects, META):
    """蜿蜒土径：{(x, z): 'P'|'C'|'G'|'M'}（P 土径、C 粗土、G 碎石、M 苔藓）。"""
    seed = town["i"] * 7 + 3
    rng = random.Random(seed)
    span = lambda q: max(abs(q[0]), abs(q[0] + q[2]), abs(q[1]), abs(q[1] + q[3]))
    ext = max(span(q) for q in rects)
    R = ext + 62
    RF = R                                          # 林中营地另外单独 forceload（见 job/camp）
    blocked = set()
    near = set()
    for b in placed:
        mx, mz, wx, wz = b["rect"]
        for x in range(mx - 1, mx + wx + 1):
            for z in range(mz - 1, mz + wz + 1):
                (blocked if mx <= x < mx + wx and mz <= z < mz + wz else near).add((x, z))
    gx, gz, gw, gd = grave
    for x in range(gx, gx + gw):
        for z in range(gz, gz + gd):
            near.add((x, z))
    used = set()

    def route(start, goal_test, goal_pt):
        dist = {start: 0.0}
        pq = [(0.0, start)]
        prev = {}
        while pq:
            d, cur = heapq.heappop(pq)
            if d > dist.get(cur, 1e18):
                continue
            if goal_test(cur):
                out = [cur]
                while cur in prev:
                    cur = prev[cur]
                    out.append(cur)
                return out[::-1]
            x, z = cur
            for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nb = (x + dx, z + dz)
                if nb in blocked or abs(nb[0]) > R + 4 or abs(nb[1]) > R + 4:
                    continue
                w = 1.0 + 2.6 * noise(nb[0], nb[1], seed, 9) + (5.0 if nb in near else 0.0)
                if nb in used:
                    w *= 0.35
                nd = d + w + 0.15 * (abs(nb[0] - goal_pt[0]) + abs(nb[1] - goal_pt[1]) - abs(x - goal_pt[0]) - abs(z - goal_pt[1]))
                if nd < dist.get(nb, 1e18):
                    dist[nb] = nd
                    prev[nb] = cur
                    heapq.heappush(pq, (nd, nb))
        return []

    c = placed[0]["rect"]
    ring = lambda q: c[0] - 3 <= q[0] <= c[0] + c[2] + 2 and c[1] - 3 <= q[1] <= c[1] + c[3] + 2
    lines = []
    for b in placed[1:]:
        if b["role"] == "camp":
            continue
        dp = door_point(b, META)
        blocked.discard(dp)
        lines.append(route(dp, ring, (0, 0)))
        used.update(lines[-1])
    # 广场、墓地也接上
    for rect in (plaza, grave):
        pt = (rect[0] + rect[2] // 2, rect[1] + rect[3] // 2)
        lines.append(route(pt, ring, (0, 0)))
        used.update(lines[-1])
    # 三条出镇的小路
    a0 = rng.random() * 2 * math.pi
    for k in range(3):
        a = a0 + 2 * math.pi * k / 3 + rng.uniform(-0.3, 0.3)
        goal = (round(R * math.cos(a)), round(R * math.sin(a)))
        lines.append(route((c[0] + c[2] // 2, c[1] - 3), lambda q, g=goal: abs(q[0] - g[0]) + abs(q[1] - g[1]) <= 2, goal))
        used.update(lines[-1])
    cells = {}
    for ln in lines:
        for n, (x, z) in enumerate(ln):
            d = math.hypot(x, z)
            fade = max(0.0, (d - ext) / 62.0)
            if fade > 0 and rng.random() < fade * 0.85:
                continue
            w = 1 if fade > 0.4 else 1 + int(noise(x, z, seed + 11, 7) * 2.999)
            nx, nz = (ln[min(n + 1, len(ln) - 1)][0] - ln[max(n - 1, 0)][0], ln[min(n + 1, len(ln) - 1)][1] - ln[max(n - 1, 0)][1])
            px, pz = (0, 1) if abs(nx) >= abs(nz) else (1, 0)
            pts = [(x, z)] + ([(x + px, z + pz)] if w >= 2 else []) + ([(x - px, z - pz)] if w >= 3 else [])
            for q in pts:
                if q in blocked:
                    continue
                r = rng.random()
                cells[q] = "P" if r < 0.78 - fade * 0.4 else ("C" if r < 0.9 else "G")
    # 天使像四周铺开一片土径，像个广场（用户 2026-11-28「天使雕塑附近土径的范围大一点，就像一个广场」）：
    # 离雕像底座 9–15 格以内（随方向起伏），边上再由下面的毛边打散
    cx0, cz0, cw, cd = c
    for x in range(cx0 - 21, cx0 + cw + 21):
        for z in range(cz0 - 21, cz0 + cd + 21):
            if (x, z) in blocked:
                continue
            gx = max(cx0 - x, 0, x - (cx0 + cw - 1))
            gz = max(cz0 - z, 0, z - (cz0 + cd - 1))
            th = math.atan2(z - (cz0 + cd / 2.0), x - (cx0 + cw / 2.0))
            lim = 12 + 8 * noise(4 * math.cos(th) + 7, 4 * math.sin(th) + 7, seed + 23, 1)
            if math.hypot(gx, gz) <= lim:
                r = rng.random()
                cells[(x, z)] = "P" if r < 0.8 else ("C" if r < 0.93 else "G")
    for (x, z) in list(cells):
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, z + dz)
            if q not in cells and q not in blocked and rng.random() < 0.22:
                cells[q] = rng.choice("CCGM")
    for x in range(plaza[0], plaza[0] + plaza[2]):          # 广场中间留给刑台
        for z in range(plaza[1], plaza[1] + plaza[3]):
            if abs(x - (plaza[0] + plaza[2] // 2)) < 4 and abs(z - (plaza[1] + plaza[3] // 2)) < 4:
                cells.pop((x, z), None)
    return cells, RF


# ============================================================================ 土坡
SKIRT = 32          # 地基裙边往下垫多少格（只填空气、水、花草；落到实地就停在那里）
EMB_EDGE = 24       # 用户 2026-12-04「直接悬空」：放每栋建筑前在脚下先垫一座土坡（每往下一层向外扩一格，最多扩这么多）
EMB_DEPTH = 24      # 土坡最深垫到地面下多少格（只填空气、水、花草，碰到实地就停）


def emb_lines(meta, rot):
    """建筑脚下的土坡（positioned 结构原点）：地面一格 y = lift-1，往下每层外扩一格，1:1 落到实地。
    原因：町地边缘的建筑可能有一侧悬在缓坡上（伯利恒的镇长塔），原来的裙边是建筑底层材料一路往下的直柱。"""
    wx, wz = footprint(meta, rot)
    ax, az = [(0, 0), (-(wx - 1), 0), (-(wx - 1), -(wz - 1)), (0, -(wz - 1))][rot]
    g = meta["lift"] - 1
    out = []
    for d in range(EMB_DEPTH):
        e = min(d, EMB_EDGE)
        out.append("fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:grass_block replace #rpg:town_soft"
                   % (ax - e, g - d, az - e, ax + wx - 1 + e, g - d, az + wz - 1 + e))
    return out


def rot_name(rot):
    return ["none", "cw", "180", "ccw"][rot]


def rects_of(cells):
    """把格子并成长方形（贪心）。"""
    left = set(cells)
    out = []
    for (x, z) in sorted(cells, key=lambda q: (q[1], q[0])):
        if (x, z) not in left:
            continue
        x1 = x
        while (x1 + 1, z) in left:
            x1 += 1
        z1 = z
        while all((xx, z1 + 1) in left for xx in range(x, x1 + 1)):
            z1 += 1
        for xx in range(x, x1 + 1):
            for zz in range(z, z1 + 1):
                left.discard((xx, zz))
        out.append((x, z, x1, z1))
    return out
