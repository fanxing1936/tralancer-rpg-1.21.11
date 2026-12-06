# -*- coding: utf-8 -*-
"""城镇世界生成的运行时部分（rpg:town/w/...）：开服普查、激活、地基、土径。

- 普查（一次）：从一圈圈固定的探测点 locate #rpg:towns，三点测距算出每座镇的中心（区块角），
  每环挑 10 座分给 10 个国家，写 #x<i> #z<i> #s<i>（1 有镇、4 没有），#sv 2。
- 激活：镇的四角区块都在（玩家走近），种子 marker 把锚点贴到地面、换成正式标签，
  再一栋一栋补地基、清树，铺土径，最后 #s<i> 3、跑 #rpg:town_built。不 forceload。
"""
import math
import os

O = "rpg_tw"
P = "rpg:town/w"
MAXF = 32          # 普查最多记几个镇位（结构集 26 个）
RING_SPLIT = 2500  # 内外环分界（格）
PROBE_R = (1000, 1400, 1800, 3100, 3500, 3900)
PROBE_DEG = 10
PER_TICK = 2       # 每刻处理几个探测点
PAVE_N = 300       # 每刻铺几格土径
BOX = 128          # 激活时找镇上 marker 的半宽
CORNER = 120       # 四角区块都加载着才激活
ROLES_AT = ["church", "granary", "farm", "house", "rent", "elder", "keep", "street", "priest", "tavern",
            "plaza", "grave", "spawn", "bench", "board"]
ROLES_IN = ["granary", "church", "tavern", "rent", "elder", "priest", "keep", "center"]
KINDS = ["P", "C", "G", "M"]
NEAR = 160         # town/w/near 的半宽


class Out:
    def __init__(self, root):
        self.root = root
        self.n = 0

    def fn(self, name, lines):
        path = os.path.join(self.root, "data", "rpg", "function", "town", "w", name + ".mcfunction")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(lines) + "\n")
        self.n += 1


def sc(a, op, b):
    return "scoreboard players operation %s %s %s %s %s" % (a, O, op, b, O)


def setc(a, v):
    return "scoreboard players set %s %s %d" % (a, O, v)


def box(cmd):
    """在镇中心（种子）周围的盒子里执行（盒子从 y=-64 到顶）。"""
    return "execute positioned ~-%d -64 ~-%d run %s" % (BOX, BOX, cmd)


SEL = "dx=%d,dy=1100,dz=%d" % (2 * BOX, 2 * BOX)


# ============================================================================ 普查
def survey(o):
    probes = []
    for r in PROBE_R:
        for k in range(360 // PROBE_DEG):
            a = math.radians(k * PROBE_DEG)
            x, z = round(r * math.sin(a)), round(-r * math.cos(a))
            probes.append("{x:%d,z:%d,x1:%d,z1:%d}" % (x, z, x + 128, z + 128))
    o.fn("sv/start", ["# 开服普查：把 %d 个探测点装进队列（新世界只跑一次；#sv 1 进行中 2 完成）" % len(probes),
                      setc("#sv", 1), setc("#fn", 0), setc("#c256", 256), setc("#c16", 16), setc("#c4000", 4000),
                      setc("#c1000", 1000), setc("#c10", 10), setc("#cm1", -1), setc("#c16384", 16384),
                      "data modify storage rpg:town sv.p set value [%s]" % ",".join(probes)] +
          [setc("#on%d" % k, 0) for k in range(MAXF)])
    o.fn("sv/tick", ["# 每刻处理 %d 个探测点；探完了排序分国" % PER_TICK] +
          ["execute if data storage rpg:town sv.p[0] run function %s/sv/one" % P] * PER_TICK +
          ["execute unless data storage rpg:town sv.p[0] run function %s/sv/finish" % P])
    o.fn("sv/one", ["function %s/sv/probe with storage rpg:town sv.p[0]" % P, "data remove storage rpg:town sv.p[0]"])
    o.fn("sv/probe", [
        "# 一个探测点（宏 x z x1=x+128 z1=z+128）：三点测距估出最近那座镇，已经记下的就跳过",
        "$execute positioned $(x) 0 $(z) store success score #ok %s store result score #d0 %s run locate structure #rpg:towns" % (O, O),
        "execute if score #ok %s matches 0 run return 0" % O,
        "$execute positioned $(x1) 0 $(z) store result score #d1 %s run locate structure #rpg:towns" % O,
        "$execute positioned $(x) 0 $(z1) store result score #d2 %s run locate structure #rpg:towns" % O,
        "$scoreboard players set #px %s $(x)" % O, "$scoreboard players set #pz %s $(z)" % O,
        "function %s/sv/solve" % P,
        "function %s/sv/near" % P,
        "execute if score #dup %s matches 1 run return 0" % O,
        setc("#it", 0),
        "function %s/sv/ref" % P])
    # 解：x - px = (d0² - d1² + 128²) / 256
    solve = ["# (#px #pz #d0 #d1 #d2) → 估计的镇中心 #ex #ez"]
    for c, d in (("x", "#d1"), ("z", "#d2")):
        solve += [sc("#a", "=", "#d0"), sc("#a", "*=", "#d0"), sc("#t", "=", d), sc("#t", "*=", d), sc("#a", "-=", "#t"),
                  sc("#a", "+=", "#c16384"), sc("#a", "/=", "#c256"), sc("#e" + c, "=", "#p" + c), sc("#e" + c, "+=", "#a")]
    o.fn("sv/solve", solve)
    near = ["# #ex #ez 离已经记下的镇位 96 格以内 → #dup 1", setc("#dup", 0)]
    for k in range(MAXF):
        near += [sc("#t", "=", "#ex"), sc("#t", "-=", "#fx%d" % k), sc("#u", "=", "#ez"), sc("#u", "-=", "#fz%d" % k),
                 "execute if score #fn %s matches %d.. if score #t %s matches -96..96 if score #u %s matches -96..96 run scoreboard players set #dup %s 1"
                 % (O, k + 1, O, O, O)]
    o.fn("sv/near", near)
    o.fn("sv/ref", ["# 对齐到区块角，从那一点再测：距离 0 就是镇中心；否则再解一次（最多 4 次）",
                    sc("#sx", "=", "#ex"), "scoreboard players add #sx %s 8" % O, sc("#sx", "/=", "#c16"), sc("#sx", "*=", "#c16"),
                    sc("#sz", "=", "#ez"), "scoreboard players add #sz %s 8" % O, sc("#sz", "/=", "#c16"), sc("#sz", "*=", "#c16"),
                    "execute store result storage rpg:town sv.e.x int 1 run scoreboard players get #sx %s" % O,
                    "execute store result storage rpg:town sv.e.z int 1 run scoreboard players get #sz %s" % O,
                    "execute store result storage rpg:town sv.e.x1 int 1 run scoreboard players add #sx %s 128" % O,
                    "execute store result storage rpg:town sv.e.z1 int 1 run scoreboard players add #sz %s 128" % O,
                    "scoreboard players remove #sx %s 128" % O, "scoreboard players remove #sz %s 128" % O,
                    "function %s/sv/at with storage rpg:town sv.e" % P])
    o.fn("sv/at", [
        "$execute positioned $(x) 0 $(z) store success score #ok %s store result score #d0 %s run locate structure #rpg:towns" % (O, O),
        "execute if score #ok %s matches 1 if score #d0 %s matches 0 run return run function %s/sv/add" % (O, O, P),
        "$execute positioned $(x1) 0 $(z) store result score #d1 %s run locate structure #rpg:towns" % O,
        "$execute positioned $(x) 0 $(z1) store result score #d2 %s run locate structure #rpg:towns" % O,
        "$scoreboard players set #px %s $(x)" % O, "$scoreboard players set #pz %s $(z)" % O,
        "function %s/sv/solve" % P,
        "scoreboard players add #it %s 1" % O,
        "execute if score #it %s matches ..3 run function %s/sv/ref" % (O, P)])
    add = ["# 记下镇位 #sx #sz（不重复）", setc("#dup", 0)]
    for k in range(MAXF):
        add += [sc("#t", "=", "#sx"), sc("#t", "-=", "#fx%d" % k), sc("#u", "=", "#sz"), sc("#u", "-=", "#fz%d" % k),
                "execute if score #fn %s matches %d.. if score #t %s matches 0 if score #u %s matches 0 run scoreboard players set #dup %s 1" % (O, k + 1, O, O, O)]
    add.append("execute if score #dup %s matches 1 run return 0" % O)
    for k in range(MAXF):
        add.append("execute if score #fn %s matches %d run return run function %s/sv/put%d" % (O, k, P, k))
    o.fn("sv/add", add)
    for k in range(MAXF):
        o.fn("sv/put%d" % k, [sc("#fx%d" % k, "=", "#sx"), sc("#fz%d" % k, "=", "#sz"), setc("#on%d" % k, 1),
                              "scoreboard players add #fn %s 1" % O])
    # ---- 收尾：方位角、内外环、每环留 10 座、分国
    fin = ["# 探完：算每个镇位的方位（伪角 0–4000，北起顺时针）和内外环", setc("#sv", 3), setc("#n0", 0), setc("#n1", 0)]
    for k in range(MAXF):
        fin += ["execute if score #on%d %s matches 1 run function %s/sv/geo%d" % (k, O, P, k)]
        o.fn("sv/geo%d" % k, [sc("#u", "=", "#fx%d" % k), sc("#v", "=", "#fz%d" % k), sc("#v", "*=", "#cm1"),
                              "function %s/sv/pa" % P, sc("#pa%d" % k, "=", "#pa"),
                              sc("#t", "=", "#fx%d" % k), sc("#t", "*=", "#fx%d" % k), sc("#w", "=", "#fz%d" % k), sc("#w", "*=", "#fz%d" % k),
                              sc("#t", "+=", "#w"), setc("#rg%d" % k, 0),
                              "execute if score #t %s matches %d.. run scoreboard players set #rg%d %s 1" % (O, RING_SPLIT * RING_SPLIT, k, O),
                              "execute if score #rg%d %s matches 0 run scoreboard players add #n0 %s 1" % (k, O, O),
                              "execute if score #rg%d %s matches 1 run scoreboard players add #n1 %s 1" % (k, O, O)])
    o.fn("sv/finish", fin)
    o.fn("sv/pa", ["# (#u 东, #v 北) → #pa（菱形角，北 0、东 1000、南 2000、西 3000）",
                   sc("#au", "=", "#u"), "execute if score #au %s matches ..-1 run %s" % (O, sc("#au", "*=", "#cm1")),
                   sc("#av", "=", "#v"), "execute if score #av %s matches ..-1 run %s" % (O, sc("#av", "*=", "#cm1")),
                   sc("#den", "=", "#au"), sc("#den", "+=", "#av"),
                   "execute if score #u %s matches 0.. if score #v %s matches 1.. run return run function %s/sv/pq0" % (O, O, P),
                   "execute if score #u %s matches 1.. if score #v %s matches ..0 run return run function %s/sv/pq1" % (O, O, P),
                   "execute if score #u %s matches ..0 if score #v %s matches ..-1 run return run function %s/sv/pq2" % (O, O, P),
                   "function %s/sv/pq3" % P])
    # pq0 用 #au 作分子（东北），pq1 #av（东南），pq2 #au（西南），pq3 #av（西北）
    for q, num in enumerate(["#au", "#av", "#au", "#av"]):
        o.fn("sv/pq%d" % q, [sc("#pa", "=", num), sc("#pa", "*=", "#c1000"), sc("#pa", "/=", "#den"),
                             "scoreboard players add #pa %s %d" % (O, 1000 * q)])
    # 挤：同环里离前后两个镇最近的那个先去掉，直到只剩 10 座（每刻去一个）
    o.fn("sv/tick3", ["# 每环多于 10 座：每刻去掉最挤的一座",
                      "execute if score #n0 %s matches 11.. run return run function %s/sv/cull {r:0}" % (O, P),
                      "execute if score #n1 %s matches 11.. run return run function %s/sv/cull {r:1}" % (O, P),
                      "function %s/sv/assign" % P])
    cull = ["$scoreboard players set #r %s $(r)" % O, setc("#best", 99999), setc("#bk", -1)]
    for k in range(MAXF):
        cull.append("execute if score #on%d %s matches 1 if score #rg%d %s = #r %s run function %s/sv/cr%d" % (k, O, k, O, O, P, k))
        cr = [setc("#pv", 9999), setc("#nx", 9999)]
        for j in range(MAXF):
            if j == k:
                continue
            cr += [sc("#t", "=", "#pa%d" % k), sc("#t", "-=", "#pa%d" % j), sc("#t", "+=", "#c4000"), sc("#t", "%=", "#c4000"),
                   sc("#w", "=", "#c4000"), sc("#w", "-=", "#t"),
                   "execute if score #on%d %s matches 1 if score #rg%d %s = #r %s if score #t %s < #pv %s run %s" % (j, O, j, O, O, O, O, sc("#pv", "=", "#t")),
                   "execute if score #on%d %s matches 1 if score #rg%d %s = #r %s if score #w %s < #nx %s run %s" % (j, O, j, O, O, O, O, sc("#nx", "=", "#w"))]
        cr += [sc("#pv", "+=", "#nx"), "execute if score #pv %s < #best %s run scoreboard players set #bk %s %d" % (O, O, O, k),
               "execute if score #pv %s < #best %s run %s" % (O, O, sc("#best", "=", "#pv"))]
        o.fn("sv/cr%d" % k, cr)
    for k in range(MAXF):
        cull.append("execute if score #bk %s matches %d run scoreboard players set #on%d %s 0" % (O, k, k, O))
    cull += ["$scoreboard players remove #n$(r) %s 1" % O]
    o.fn("sv/cull", cull)
    # 分国：内环按方位排名 = 国家序号；外环每国挑方位最近、还没分走的
    asg = ["# 内环排名 → 国家；外环就近配对；写 #x #z #s（1 有镇 4 没有）"]
    for k in range(MAXF):
        asg += [setc("#rk%d" % k, 0), setc("#as%d" % k, -1)]
        for j in range(MAXF):
            if j != k:
                asg.append("execute if score #on%d %s matches 1 if score #rg%d %s matches 0 if score #on%d %s matches 1 if score #rg%d %s matches 0 if score #pa%d %s < #pa%d %s run scoreboard players add #rk%d %s 1"
                           % (k, O, k, O, j, O, j, O, j, O, k, O, k, O))
    for i in range(1, 21):
        asg.append(setc("#s%d" % i, 4))
    # 两环都满 10 座：整环转一个角度对齐（总角差最小），比逐国贪心配得匀
    asg.append("execute if score #n0 %s matches 10 if score #n1 %s matches 10 run return run function %s/sv/cyc" % (O, O, P))
    cyc = ["# 两环各 10 座：外环按方位排名，找让总角差最小的错位 #bs，外环第 (m+#bs)%10 名配给国家 m"]
    for k in range(MAXF):
        cyc.append(setc("#ok%d" % k, 0))
        for j in range(MAXF):
            if j != k:
                cyc.append("execute if score #on%d %s matches 1 if score #rg%d %s matches 1 if score #on%d %s matches 1 if score #rg%d %s matches 1 if score #pa%d %s < #pa%d %s run scoreboard players add #ok%d %s 1"
                           % (k, O, k, O, j, O, j, O, j, O, k, O, k, O))
    for m in range(10):
        for k in range(MAXF):
            cyc.append("execute if score #on%d %s matches 1 if score #rg%d %s matches 0 if score #rk%d %s matches %d run function %s/sv/inner {k:%d,i:%d}"
                       % (k, O, k, O, k, O, m, P, k, m + 1))
            cyc.append("execute if score #on%d %s matches 1 if score #rg%d %s matches 0 if score #rk%d %s matches %d run %s" % (k, O, k, O, k, O, m, sc("#ip%d" % m, "=", "#pa%d" % k)))
            cyc.append("execute if score #on%d %s matches 1 if score #rg%d %s matches 1 if score #ok%d %s matches %d run %s" % (k, O, k, O, k, O, m, sc("#op%d" % m, "=", "#pa%d" % k)))
    cyc += [setc("#best", 999999), setc("#bs", 0)]
    for s in range(10):
        cyc.append(setc("#cs", 0))
        for m in range(10):
            cyc += [sc("#t", "=", "#ip%d" % m), sc("#t", "-=", "#op%d" % ((m + s) % 10)), sc("#t", "+=", "#c4000"), sc("#t", "%=", "#c4000"),
                    "execute if score #t %s matches 2001.. run function %s/sv/flip" % (O, P), sc("#cs", "+=", "#t")]
        cyc += ["execute if score #cs %s < #best %s run scoreboard players set #bs %s %d" % (O, O, O, s),
                "execute if score #cs %s < #best %s run %s" % (O, O, sc("#best", "=", "#cs"))]
    for m in range(10):
        cyc += [sc("#tr", "=", "#bs"), "scoreboard players add #tr %s %d" % (O, m), "scoreboard players operation #tr %s %%= #c10 %s" % (O, O)]
        for k in range(MAXF):
            cyc.append("execute if score #on%d %s matches 1 if score #rg%d %s matches 1 if score #ok%d %s = #tr %s run function %s/sv/outer {k:%d,i:%d}"
                       % (k, O, k, O, k, O, O, P, k, m + 11))
    cyc += [setc("#sv", 2), "function #rpg:town_surveyed"]
    o.fn("sv/cyc", cyc)
    for m in range(10):
        asg.append("function %s/sv/nat%d" % (P, m))
        nat = [setc("#ipa", -1)]
        for k in range(MAXF):
            nat.append("execute if score #on%d %s matches 1 if score #rg%d %s matches 0 if score #rk%d %s matches %d run function %s/sv/inner {k:%d,i:%d}"
                       % (k, O, k, O, k, O, m, P, k, m + 1))
        nat += ["execute if score #ipa %s matches -1 run return 0" % O, setc("#best", 99999), setc("#bj", -1)]
        for j in range(MAXF):
            nat += [sc("#t", "=", "#pa%d" % j), sc("#t", "-=", "#ipa"), sc("#t", "+=", "#c4000"), sc("#t", "%=", "#c4000"),
                    "execute if score #t %s matches 2001.. run function %s/sv/flip" % (O, P),
                    "execute if score #on%d %s matches 1 if score #rg%d %s matches 1 if score #as%d %s matches -1 if score #t %s < #best %s run scoreboard players set #bj %s %d"
                    % (j, O, j, O, j, O, O, O, O, j),
                    "execute if score #on%d %s matches 1 if score #rg%d %s matches 1 if score #as%d %s matches -1 if score #t %s < #best %s run %s"
                    % (j, O, j, O, j, O, O, O, sc("#best", "=", "#t"))]
        for j in range(MAXF):
            nat.append("execute if score #bj %s matches %d run function %s/sv/outer {k:%d,i:%d}" % (O, j, P, j, m + 11))
        o.fn("sv/nat%d" % m, nat)
    # 内环不满 10 座时，剩下的外环镇按方位排给没有外环镇的国家
    for m in range(10):
        lo = ["execute if score #s%d %s matches 1 run return 0" % (m + 11, O)]
        for j in range(MAXF):
            lo.append("execute if score #on%d %s matches 1 if score #rg%d %s matches 1 if score #as%d %s matches -1 run return run function %s/sv/outer {k:%d,i:%d}"
                      % (j, O, j, O, j, O, P, j, m + 11))
        o.fn("sv/left%d" % m, lo)
        asg.append("function %s/sv/left%d" % (P, m))
    asg += [setc("#sv", 2), "function #rpg:town_surveyed"]
    o.fn("sv/assign", asg)
    o.fn("sv/flip", [sc("#w", "=", "#c4000"), sc("#w", "-=", "#t"), sc("#t", "=", "#w")])
    o.fn("sv/inner", ["$scoreboard players operation #ipa %s = #pa$(k) %s" % (O, O),
                      "$scoreboard players operation #x$(i) %s = #fx$(k) %s" % (O, O),
                      "$scoreboard players operation #z$(i) %s = #fz$(k) %s" % (O, O),
                      "$scoreboard players set #s$(i) %s 1" % O])
    o.fn("sv/outer", ["$scoreboard players set #as$(k) %s 0" % O,
                      "$scoreboard players operation #x$(i) %s = #fx$(k) %s" % (O, O),
                      "$scoreboard players operation #z$(i) %s = #fz$(k) %s" % (O, O),
                      "$scoreboard players set #s$(i) %s 1" % O])
    # 调试：控制台列出普查结果
    o.fn("sv/report", ["$say 镇 $(i)：$(s) @ $(x) $(z)"])
    rep = []
    for i in range(1, 21):
        rep += ["execute store result storage rpg:town sv.r.i int 1 run scoreboard players set #t %s %d" % (O, i),
                "execute store result storage rpg:town sv.r.s int 1 run scoreboard players get #s%d %s" % (i, O),
                "execute store result storage rpg:town sv.r.x int 1 run scoreboard players get #x%d %s" % (i, O),
                "execute store result storage rpg:town sv.r.z int 1 run scoreboard players get #z%d %s" % (i, O),
                "function %s/sv/report with storage rpg:town sv.r" % P]
    o.fn("sv/list", ["# 管理员：控制台列出 20 座镇的普查结果"] + rep)


def open_lines(o, name):
    path = os.path.join(o.root, "data", "rpg", "function", "town", "w", name + ".mcfunction")
    return open(path, encoding="utf-8").read().splitlines()


# ============================================================================ 激活
def activation(o, layouts, house_keys, META, T):
    o.fn("tick", ["# 每刻：普查、激活排队、地基、土径",
                  "execute if score #sv %s matches 1 run function %s/sv/tick" % (O, P),
                  "execute if score #sv %s matches 3 run function %s/sv/tick3" % (O, P),
                  setc("#did", 0),
                  "execute as @e[type=minecraft:marker,tag=rpg.tw.fq] at @s if score #did %s matches 0 run function %s/house" % (O, P),
                  "execute if score #busy %s matches 1 if score #did %s matches 0 run scoreboard players set #busy %s 2" % (O, O, O),
                  "execute if score #busy %s matches 2 run function %s/pave_tick" % (O, P),
                  "scoreboard players add #wt %s 1" % O,
                  "execute if score #wt %s matches 20.. run function %s/second" % (O, P)])
    o.fn("second", [setc("#wt", 0),
                    "execute if score #sv %s matches 2 if score #busy %s matches 0 as @e[type=minecraft:marker,tag=rpg.tw.seed] at @s run function %s/try" % (O, O, P),
                    "# 激活时还没加载的锚点：加载了再贴地、换标签",
                    "execute as @e[type=minecraft:marker,tag=rpg.tw.r,tag=!rpg.tw.seed,tag=!rpg.tw.r.h] at @s if entity @e[type=minecraft:marker,tag=rpg.tw.ctr,tag=!rpg.tw.pave,distance=..200] run function %s/late" % P,
                    "# 激活时还没加载的房子：加载了再排进地基队列",
                    "execute as @e[type=minecraft:marker,tag=rpg.tw.r.h,tag=!rpg.tw.fq] at @s if entity @e[type=minecraft:marker,tag=rpg.tw.ctr,distance=..200] run function %s/late_h" % P,
                    "execute as @e[type=minecraft:marker,tag=rpg.tw.wb] run function %s/wb" % P,
                    "# 营地、地标（单块结构）的 marker：加载了就处理",
                    "execute as @e[type=minecraft:marker,tag=rpg.st.h] run function %s/st/h" % P,
                    "execute as @e[type=minecraft:marker,tag=rpg.st.c] at @s run function %s/st/c" % P,
                    "execute as @e[type=minecraft:marker,tag=rpg.st.camp] at @s run function %s/st/camp" % P,
                    "execute as @e[type=minecraft:marker,tag=rpg.tw.ctr,tag=!rpg.tw.pave] if data entity @s data.late[0] at @s run function %s/lp" % P])
    o.fn("load", ["scoreboard objectives add %s dummy" % O,
                  "execute unless score #busy %s matches 0.. run scoreboard players set #busy %s 0" % (O, O),
                  "execute unless score #sv %s matches 1.. run function %s/sv/start" % (O, P)])
    o.fn("try", ["# as 种子 at 镇中心：每栋房子的 marker 都加载了（或等了 10 秒）就激活；房子各自等自己那块区块",
                 "execute if score #busy %s matches 1.. run return 0" % O,
                 "function %s/try2" % P])
    o.fn("try2", ["execute store result score #n %s run data get entity @s data.n" % O,
                  "execute store result score #hc %s run %s" % (O, box("execute if entity @e[type=minecraft:marker,tag=rpg.tw.r.h,%s]" % SEL)),
                  "scoreboard players add @s %s 1" % O,
                  "execute if score #hc %s < #n %s if score @s %s matches ..9 run return 0" % (O, O, O),
                  "function %s/go" % P])
    # go
    rot = ["execute store result score #yw %s run data get entity @s Rotation[0]" % O, setc("#R", 0),
           "execute if score #yw %s matches 80..100 run scoreboard players set #R %s 1" % (O, O),
           "execute if score #yw %s matches 170..190 run scoreboard players set #R %s 2" % (O, O),
           "execute if score #yw %s matches -190..-170 run scoreboard players set #R %s 2" % (O, O),
           "execute if score #yw %s matches 260..280 run scoreboard players set #R %s 3" % (O, O),
           "execute if score #yw %s matches -100..-80 run scoreboard players set #R %s 3" % (O, O)]
    go = ["# 激活（as 种子 at 镇中心）：#R 旋转、#var 材质、#id 普查编号（0 = 普查外的空镇）"] + rot + [
        setc("#var", 0),
        "execute if data entity @s {data:{v:\"s\"}} run scoreboard players set #var %s 1" % O,
        "execute if data entity @s {data:{v:\"d\"}} run scoreboard players set #var %s 2" % O,
        "execute store result score #cx %s run data get entity @s Pos[0] 2" % O,
        "execute store result score #cz %s run data get entity @s Pos[2] 2" % O,
        "scoreboard players remove #cx %s 1" % O, "scoreboard players remove #cz %s 1" % O,
        sc("#cx", "/=", "#c2"), sc("#cz", "/=", "#c2"), setc("#id", 0)]
    go.insert(1, setc("#c2", 2))
    for i in range(1, 21):
        go.append("execute if score #s%d %s matches 1..3 if score #cx %s = #x%d %s if score #cz %s = #z%d %s run scoreboard players set #id %s %d"
                  % (i, O, O, i, O, O, i, O, O, i))
    go += [sc("#wcur", "=", "#id"),
           box("tag @e[type=minecraft:marker,tag=rpg.tw.r.h,%s] add rpg.tw.fq" % SEL),
           box("scoreboard players set @e[type=minecraft:marker,tag=rpg.tw.r.h,%s] %s 0" % (SEL, O)),
           "tag @s remove rpg.tw.seed", "tag @s add rpg.tw.ctr", "tag @s add rpg.tw.pave",
           "scoreboard players operation @s %s_id = #id %s" % (O, O),
           "data modify storage rpg:town pv set value {}"]
    for lid in layouts:
        for R in range(4):
            go.append("execute if score #R %s matches %d if data entity @s {data:{l:\"%s\"}} run function %s/pv/%s_%d" % (O, R, lid, P, lid, R))
    go += [setc("#pt", 0), setc("#busy", 1)]
    o.fn("go", go)
    # 土径数据
    for lid, cells in layouts.items():
        for R in range(4):
            by = {k: [] for k in KINDS}
            for (x, z), m in sorted(cells.items()):
                rx, rz = T.rot_pt(R, x, z)
                by[m].append("{x:%d,z:%d}" % (rx, rz))
            o.fn("pv/%s_%d" % (lid, R), ["data modify storage rpg:town pv.%s set value [%s]" % (k, ",".join(v)) for k, v in by.items()])
    # 铺土径：每刻 PAVE_N 格；种子（镇中心）不在了（区块卸载）就等，等太久放弃
    pt = ["execute unless entity @e[type=minecraft:marker,tag=rpg.tw.pave] run scoreboard players add #pt %s 1" % O,
          "execute if score #pt %s matches 600.. run return run function %s/done_drop" % (O, P),
          setc("#pb", PAVE_N)]
    for k in KINDS:
        pt.append("execute if score #pb %s matches 1.. as @e[type=minecraft:marker,tag=rpg.tw.pave,limit=1] at @s run function %s/pave_%s" % (O, P, k.lower()))
    pt.append("execute unless data storage rpg:town pv.P[0] unless data storage rpg:town pv.C[0] unless data storage rpg:town pv.G[0] unless data storage rpg:town pv.M[0] "
              "as @e[type=minecraft:marker,tag=rpg.tw.pave,limit=1] at @s run function %s/done" % P)
    o.fn("pave_tick", pt)
    for k in KINDS:
        kl = k.lower()
        o.fn("pave_%s" % kl, ["execute unless data storage rpg:town pv.%s[0] run return 0" % k,
                              "function %s/pp_%s with storage rpg:town pv.%s[0]" % (P, kl, k),
                              "data remove storage rpg:town pv.%s[0]" % k,
                              "scoreboard players remove #pb %s 1" % O,
                              "execute if score #pb %s matches 1.. run function %s/pave_%s" % (O, P, kl)])
        o.fn("pp_%s" % kl, ["# 一格土径（as/at 镇中心）；那格的区块没加载就记到镇中心 marker 的 data.late，以后每秒再试",
                             "$execute positioned ~$(x) 0 ~$(z) unless loaded ~ ~ ~ run return run data modify entity @s data.late append value {x:$(x),z:$(z),k:\"%s\"}" % k,
                             "$execute positioned ~$(x) 0 ~$(z) positioned over motion_blocking_no_leaves run function %s/p/%s" % (P, kl)])
    mats = {"P": ("dirt_path", "calcite", "sandstone"), "C": ("coarse_dirt", "snow_block", "coarse_dirt"),
            "G": ("gravel", "gravel", "smooth_sandstone"), "M": ("moss_block", "snow_block", "sand")}
    for k, (a, b, c) in mats.items():
        o.fn("p/%s" % k.lower(), ["# 土径的一格（positioned 地表上一格）：只换地表那一层；#var 0 普通、1 雪原、2 沙漠",
                                  "execute unless block ~ ~-1 ~ #rpg:town_pathable run return 0",
                                  "execute if block ~ ~ ~ #rpg:town_plant run setblock ~ ~ ~ minecraft:air",
                                  "execute if score #var %s matches 1 run return run setblock ~ ~-1 ~ minecraft:%s" % (O, b),
                                  "execute if score #var %s matches 2 run return run setblock ~ ~-1 ~ minecraft:%s" % (O, c),
                                  "setblock ~ ~-1 ~ minecraft:%s" % a])
    # 收尾（as 镇中心）：锚点贴地、换正式标签、营火、清掉落物、#s 3、#rpg:town_built
    done = ["# 镇建好（as 镇中心 marker）：已加载的锚点贴地、换正式标签；清掉落物；#s 3、#rpg:town_built",
            "tag @s remove rpg.tw.pave", setc("#busy", 0),
            box("kill @e[type=minecraft:item,%s]" % SEL),
            box("execute as @e[type=minecraft:marker,tag=rpg.tw.r,tag=!rpg.tw.r.h,%s] at @s run function %s/late" % (SEL, P))]
    late = ["# 一个原始锚点（as 它 at 它）：贴地、跟最近的镇中心同号、换正式标签",
            "execute if entity @s[tag=rpg.tw.r.g] positioned ~ 0 ~ positioned over motion_blocking_no_leaves run tp @s ~ ~ ~",
            "scoreboard players operation @s %s_id = @e[type=minecraft:marker,tag=rpg.tw.ctr,sort=nearest,limit=1] %s_id" % (O, O),
            "tag @s remove rpg.tw.r",
            "execute if score @s %s_id matches 0 if entity @s[tag=rpg.tw.r.c] run tag @s add rpg.tw.ec" % O,
            "execute if score @s %s_id matches 0 run return run tag @s add rpg.tw.empty" % O,
            "tag @s add rpg.tw.a",
            "execute if entity @s[tag=rpg.tw.r.c] run tag @s add rpg.tw.c",
            "execute if entity @s[tag=rpg.tw.r.at.bench] run setblock ~ ~ ~ minecraft:soul_campfire[lit=true]"]
    for r in ROLES_AT:
        late.append("execute if entity @s[tag=rpg.tw.r.at.%s] run tag @s add rpg.tw.at.%s" % (r, r))
    for r in ROLES_IN:
        late.append("execute if entity @s[tag=rpg.tw.r.in.%s] run tag @s add rpg.tw.in.%s" % (r, r))
    late += ["# 镇早就建好了（#s 3）才加载到的锚点：只给它放人", setc("#l3", 0)]
    late += ["execute if score @s %s_id matches %d if score #s%d %s matches 3 run scoreboard players set #l3 %s 1" % (O, i, i, O, O) for i in range(1, 21)]
    late.append("execute if score #l3 %s matches 1 run function %s/late_ppl" % (O, P))
    o.fn("late", late)
    o.fn("late_h", ["tag @s add rpg.tw.fq", setc("@s", 0)])
    # 给别的模块用：执行位置离哪座普查过的镇中心不到 NEAR 格（方框）就返回 1（BOSS 巢穴选址避开城镇，镇还没激活也算）
    o.fn("near", ["# execute if function rpg:town/w/near：执行位置在某座镇 ±%d 格以内" % NEAR, setc("#near", 0),
                  "execute summon minecraft:marker run function %s/near_m" % P,
                  "return run scoreboard players get #near %s" % O])
    o.fn("near_m", ["execute store result score #npx %s run data get entity @s Pos[0]" % O,
                    "execute store result score #npz %s run data get entity @s Pos[2]" % O, "kill @s"] +
         ["execute if score #s%d %s matches 1..3 run function %s/near_t/%d" % (i, O, P, i) for i in range(1, 21)])
    for i in range(1, 21):
        o.fn("near_t/%d" % i, [sc("#ndx", "=", "#x%d" % i), sc("#ndx", "-=", "#npx"), sc("#ndz", "=", "#z%d" % i), sc("#ndz", "-=", "#npz"),
                               "execute if score #ndx %s matches -%d..%d if score #ndz %s matches -%d..%d run scoreboard players set #near %s 1"
                               % (O, NEAR, NEAR, O, NEAR, NEAR, O)])
    o.fn("st/h", ["# 营地、地标的原点：排进地基队列（跟镇上的房子同一套 town/w/house）",
                  "tag @s remove rpg.st.h", "tag @s add rpg.tw.fq", setc("@s", 0)])
    o.fn("st/c", ["# 地标门前（as/at 它）：贴地，变成复活点锚（标题、见闻录按 rpg_tw_id）；孤堡门前放站岗的",
                  "execute positioned ~ 0 ~ positioned over motion_blocking_no_leaves run tp @s ~ ~ ~",
                  "tag @s remove rpg.st.c", "tag @s add rpg.tw.a", "tag @s add rpg.tw.c", "tag @s add rpg.tw.lm",
                  "execute store result score @s %s_id run data get entity @s data.i" % O,
                  "execute if data entity @s {data:{k:\"lone_fort\"}} at @s run function rpg:town/lm/fort"])
    o.fn("st/camp", ["# 营地正中（as/at 它）：变成营地锚点，跑 #rpg:camp_built（临时 -2 号，只放这一处）",
                     "tag @s remove rpg.st.camp", "tag @s add rpg.tw.a", "tag @s add rpg.tw.at.camp",
                     "scoreboard players set @s %s_id -2" % O, setc("#built", -2),
                     "function #rpg:camp_built",
                     "scoreboard players set @e[distance=..12,scores={%s_id=-2}] %s_id 0" % (O, O)])
    o.fn("late_ppl", ["# as 这个锚点：同镇别的锚点临时改成 -1 号，#rpg:town_built 就只在它这里放人；放完改回来",
                      "scoreboard players operation #built %s = @s %s_id" % (O, O),
                      "tag @s add rpg.tw.lone",
                      "execute as @e[type=minecraft:marker,tag=rpg.tw.a,tag=!rpg.tw.lone] if score @s %s_id = #built %s run tag @s add rpg.tw.hide" % (O, O),
                      "scoreboard players set @e[type=minecraft:marker,tag=rpg.tw.hide] %s_id -1" % O,
                      "function #rpg:town_built",
                      "scoreboard players operation @e[type=minecraft:marker,tag=rpg.tw.hide] %s_id = #built %s" % (O, O),
                      "tag @e[type=minecraft:marker,tag=rpg.tw.hide] remove rpg.tw.hide",
                      "tag @s remove rpg.tw.lone"])
    done += ["# 复活点锚（c）可能还没加载：等它加载了再算建好（second → wb）", "tag @s add rpg.tw.wb", "function %s/wb" % P]
    o.fn("done", done)
    wb = ["# 等复活点锚（as 镇中心）：同号的 c 在了 → #s 3、#rpg:town_built",
          "scoreboard players operation #wcur %s = @s %s_id" % (O, O),
          "execute if score #wcur %s matches 0 run return run tag @s remove rpg.tw.wb" % O,
          setc("#hc", 0),
          "execute as @e[type=minecraft:marker,tag=rpg.tw.c] if score @s %s_id = #wcur %s run scoreboard players set #hc %s 1" % (O, O, O),
          "execute if score #hc %s matches 0 run return 0" % O,
          "tag @s remove rpg.tw.wb"]
    for i in range(1, 21):
        wb.append("execute if score #wcur %s matches %d run return run function %s/built {i:%d}" % (O, i, P, i))
    o.fn("wb", wb)
    o.fn("lp", ["# 补铺（as/at 镇中心，每秒）：先前没加载的土径格，一次最多 %d 格" % PAVE_N,
                setc("#var", 0),
                "execute if data entity @s {data:{v:\"s\"}} run scoreboard players set #var %s 1" % O,
                "execute if data entity @s {data:{v:\"d\"}} run scoreboard players set #var %s 2" % O,
                "execute store result score #ln %s run data get entity @s data.late" % O,
                "execute if score #ln %s matches %d.. run scoreboard players set #ln %s %d" % (O, PAVE_N + 1, O, PAVE_N),
                "function %s/lp1" % P])
    o.fn("lp1", ["data modify storage rpg:town lc set from entity @s data.late[0]",
                 "data remove entity @s data.late[0]",
                 "function %s/lp2 with storage rpg:town lc" % P,
                 "scoreboard players remove #ln %s 1" % O,
                 "execute if score #ln %s matches 1.. run function %s/lp1" % (O, P)])
    o.fn("lp2", ["$execute positioned ~$(x) 0 ~$(z) unless loaded ~ ~ ~ run return run data modify entity @s data.late append value {x:$(x),z:$(z),k:\"$(k)\"}"] +
         ['$execute if data storage rpg:town {lc:{k:"%s"}} positioned ~$(x) 0 ~$(z) positioned over motion_blocking_no_leaves run function %s/p/%s' % (k, P, k.lower()) for k in KINDS])
    o.fn("done_drop", ["# 镇中心一直没加载回来：放弃铺剩下的土径", "data modify storage rpg:town pv set value {}", setc("#busy", 0), setc("#pt", 0)])
    o.fn("built", ["$scoreboard players set #s$(i) %s 3" % O,
                   "$execute as @e[type=minecraft:marker,tag=rpg.tw.c] if score @s %s_id matches $(i) store result score #sx$(i) %s run data get entity @s Pos[0]" % (O, O),
                   "$execute as @e[type=minecraft:marker,tag=rpg.tw.c] if score @s %s_id matches $(i) store result score #sy$(i) %s run data get entity @s Pos[1]" % (O, O),
                   "$execute as @e[type=minecraft:marker,tag=rpg.tw.c] if score @s %s_id matches $(i) store result score #sz$(i) %s run data get entity @s Pos[2]" % (O, O),
                   "# 镇型（标题用）：#ty<i> 0 乡村 1 小城 2 渡口",
                   "$scoreboard players set #ty$(i) %s 0" % O,
                   "$execute if data entity @s {data:{t:\"fief\"}} run scoreboard players set #ty$(i) %s 1" % O,
                   "$execute if data entity @s {data:{t:\"ferry\"}} run scoreboard players set #ty$(i) %s 2" % O,
                   "$scoreboard players set #built %s $(i)" % O,
                   "function #rpg:town_built"])
    # 一栋房子：地基、清树（as 房子 marker，在模板原点）
    hd = ["# 一栋房子（as 房子 marker at 模板原点）：按朝向挑函数", "execute store result score #hy %s run data get entity @s Rotation[0]" % O,
          setc("#hr", 0),
          "execute if score #hy %s matches 80..100 run scoreboard players set #hr %s 1" % (O, O),
          "execute if score #hy %s matches 170..190 run scoreboard players set #hr %s 2" % (O, O),
          "execute if score #hy %s matches -190..-170 run scoreboard players set #hr %s 2" % (O, O),
          "execute if score #hy %s matches 260..280 run scoreboard players set #hr %s 3" % (O, O),
          "execute if score #hy %s matches -100..-80 run scoreboard players set #hr %s 3" % (O, O)]
    for key in sorted(house_keys):
        hd.append("execute if data entity @s {data:{k:\"%s\"}} run function %s/f/%s" % (key, P, key))
        o.fn("f/%s" % key, ["execute if score #hr %s matches %d run return run function %s/f/%s/%s" % (O, r, P, key, rn) for r, rn in enumerate(["none", "cw", "180", "ccw"])])
    o.fn("house", hd)
    for key in sorted(house_keys):
        for r, rn in enumerate(["none", "cw", "180", "ccw"]):
            meta = META[key]
            wx, wz = T.footprint(meta, r)
            ax, az = [(0, 0), (-(wx - 1), 0), (-(wx - 1), -(wz - 1)), (0, -(wz - 1))][r]
            e = 5           # 占地外一圈（清树那圈）；土坡更外面的格子没加载时那几条 fill 只是做不了
            guard = " ".join("unless block ~%d -64 ~%d minecraft:structure_void" % (x, z)
                             for x in (ax - e, ax + wx - 1 + e) for z in (az - e, az + wz - 1 + e))
            o.fn("f/%s/%s" % (key, rn), ["# 占地连同外面一圈都加载着才做（否则下次再试）",
                                         "execute %s run function %s/f/%s/%s_do" % (guard, P, key, rn)])
            parts = split_parts(found_lines(meta, r, T))
            o.fn("f/%s/%s_do" % (key, rn), ["# 分 %d 段，每刻一段（房子 marker 的 %s 分数记到第几段）" % (len(parts), O), setc("#did", 1)] +
                 ["execute if score @s %s matches %d run return run function %s/f/%s/%s/p%d" % (O, n, P, key, rn, n) for n in range(len(parts))])
            for n, part in enumerate(parts):
                o.fn("f/%s/%s/p%d" % (key, rn, n), part + (["kill @s"] if n == len(parts) - 1 else ["scoreboard players add @s %s 1" % O]))
            PARTS[(key, r)] = len(parts)


PARTS = {}
VOL = 12000        # 每刻最多处理多少格（fill 的体积；约 1 微秒一格）


def fill_vol(line):
    w = line.split()
    a = [int(v.lstrip("~") or 0) for v in w[1:7]]
    return (abs(a[3] - a[0]) + 1) * (abs(a[4] - a[1]) + 1) * (abs(a[5] - a[2]) + 1)


def slice_fill(line):
    """体积超过 VOL 的 fill 按 y 切成几条。"""
    w = line.split()
    a = [int(v.lstrip("~") or 0) for v in w[1:7]]
    if not line.startswith("fill ") or fill_vol(line) <= VOL:
        return [line]
    y0, y1 = min(a[1], a[4]), max(a[1], a[4])
    layer = (abs(a[3] - a[0]) + 1) * (abs(a[5] - a[2]) + 1)
    step = max(1, VOL // layer)
    out = []
    for y in range(y0, y1 + 1, step):
        ya, yb = y, min(y + step - 1, y1)
        out.append(" ".join([w[0], w[1], "~%d" % ya, w[3], w[4], "~%d" % yb, w[6]] + w[7:]))
    return out


def split_parts(lines):
    parts, cur, vol = [], [], 0
    for l in [x for line in lines for x in slice_fill(line)]:
        v = fill_vol(l) if l.startswith("fill ") else 1
        if cur and vol + v > VOL:
            parts.append(cur)
            cur, vol = [], 0
        cur.append(l)
        vol += v
    if cur:
        parts.append(cur)
    return parts


def found_lines(meta, rot, T):
    """原来 building_fns 里放结构之外的部分：清树、脚下土坡、地基裙边（positioned 模板原点，y = 原点）。"""
    sx, sy, sz = meta["size"]
    wx, wz = T.footprint(meta, rot)
    ax, az = [(0, 0), (-(wx - 1), 0), (-(wx - 1), -(wz - 1)), (0, -(wz - 1))][rot]
    out = []
    # 清树：房子已经放好了（模板里可能有原木、树叶），所以占地里只清自然长的树叶（persistent=false），
    # 占地外一圈 5 格清原木和树叶；没了原木的残叶会自己掉光
    y0, y1 = -2, sy + 12
    M = 5
    for (bx0, bz0, bx1, bz1, what) in [(ax - M, az - M, ax + wx - 1 + M, az + wz - 1 + M, "#minecraft:leaves[persistent=false]"),
                                       (ax - M, az - M, ax + wx - 1 + M, az - 1, "#minecraft:logs"),
                                       (ax - M, az + wz, ax + wx - 1 + M, az + wz - 1 + M, "#minecraft:logs"),
                                       (ax - M, az, ax - 1, az + wz - 1, "#minecraft:logs"),
                                       (ax + wx, az, ax + wx - 1 + M, az + wz - 1, "#minecraft:logs")]:
        for x in range(bx0, bx1 + 1, 32):
            for z in range(bz0, bz1 + 1, 32):
                x2, z2 = min(x + 31, bx1), min(z + 31, bz1)
                h = max(1, 32768 // ((x2 - x + 1) * (z2 - z + 1)))
                for y in range(y0, y1 + 1, h):
                    out.append("fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:air replace %s" % (x, y, z, x2, min(y + h - 1, y1), z2, what))
    # 脚下土坡：只要模板底面以下的几层（模板里面的方块不动）
    out += [l for l in T.emb_lines(meta, rot) if int(l.split()[2].lstrip("~")) < 0]
    groups = {}
    for x, z, lo, mat in meta["skirt"]:
        if any(t in mat for t in T.WOODISH):
            mat = "cobblestone"
        rx, rz = T.rot_pt(rot, x, z)
        groups.setdefault((lo, mat), set()).add((rx, rz))
    for (lo, mat), cells in sorted(groups.items()):
        for x0, z0, x1, z1 in T.rects_of(cells):
            for top in range(lo - 1, lo - T.SKIRT - 1, -16):
                out.append("fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:%s replace #rpg:town_soft" % (x0, top, z0, x1, max(top - 15, lo - T.SKIRT), z1, mat))
    return out
