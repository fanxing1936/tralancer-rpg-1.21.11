# -*- coding: utf-8 -*-
"""BOSS 自然生成与首领调度（rpg:bossgen/*，2026-12-03 策划书与分工交接书）。

    python add_bossgen.py ../rpg

按七步实装顺序构建：
  步 1：首领调度骨架（宿主筛选、平地检查、排队、三层冷却、预兆三段、排除名单、
        孤儿清扫、全服并发上限 2、多人护盾加成）+ 疯人王扫罗跑通
  步 2：异端值、世界事件 7「圣卫追猎」、审判传票
  步 3：圣殿大团长雅克（孤堡巢穴、世界事件 8「火刑审判」）
  步 4：圣城大教堂地块、教皇两条入口、圣座空缺 7 游戏日、篡夺者与所罗门指环残片
  步 5：天使长米迦勒（坠星升级、高山羽毛仪式）
  步 6：七罪王座、罪仆遗骸、罪潮领主、七罪余烬、路西法火山口献祭
  步 7：领主原质首杀、自然生成加成掉落、见闻录首遇、旅程/手记面板显示、失乐园补齐

视觉对接约定：
  逻辑层不写粒子、全屏标题或自定义贴图；在每个演出节点先写 storage rpg:bossgen fx
  （boss / via / t / n），再调用空函数标签 #rpg:bossgen_fx/<事件>。
  Claude 的 add_bossgen_fx.py 排在本脚本之后往标签里填画面。
"""
import glob
import io
import json
import math
import os
import re
import shutil
import sys

import rpg_ui_style as ui
from display_mob import hook_tag

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(DP, "data")
FUNC = os.path.join(DATA, "rpg", "function")
LOOT = os.path.join(DATA, "rpg", "loot_table")
ADV = os.path.join(DATA, "rpg", "advancement")
PRED = os.path.join(DATA, "rpg", "predicate")
IMOD = os.path.join(DATA, "rpg", "item_modifier")
TAGS = os.path.join(DATA, "rpg", "tags")
STRUCT_DST = os.path.join(DATA, "rpg", "structure", "bossgen")
STRUCT_SRC = os.path.join(HERE, "bossgen_ref", "struct")
P = "rpg:bossgen"
O = "rpg_bg"

# 时间常量（全部按游戏刻 gametime，睡觉跳不掉）
DAY = 24000
HALF_DAY = 12000
VACANCY_TICKS = 7 * DAY
# 七罪王座消散余烬续打窗口（策划书写「24 刻」，默认给 24000 刻 = 1 游戏日以防 1.2 秒内走不回祭坛；
# 可由计分板 #ember_ttl rpg_bg 运行时覆盖，供验收测试或调整）
THRONE_EMBER_TTL = 24000

# 视觉钩子事件清单（与交接书一致）
FX_HOOKS = (
    "omen_start",
    "omen_tick",
    "omen_cancel",
    "announce",
    "spawn",
    "retreat",
    "altar_step",
    "item_use",
    "state",
)

# 入口编码（队列里用整数存 via，弹出时还原为字符串写进 storage）
VIA_CODE = {"advent": 1, "event": 2, "lair": 3, "item": 4, "ritual": 5}

# 全部 6 位人级 / 天级指令 BOSS 的统一调度规格
BOSSES = {
    "saul": dict(
        idx=1, zh="疯人王扫罗", tag="扫罗", col=ui.BROADCAST_NAME, rec=4,
        omen_s=40, lock=("#fight", "rpg_sl", "1"),
        summon="rpg:saul_boss/summon", clear="rpg:saul_boss/clear",
        lose="rpg:saul_boss/lose", victory="rpg:saul_boss/victory",
        lose_rel="saul_boss/lose.mcfunction", vic_rel="saul_boss/victory.mcfunction",
        stage_hooks=[("saul_boss/stage/begin2.mcfunction", "type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview")],
        center="rpg.slb.center",
        unit="type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview",
        max_hp=1000, g_cd=DAY, p_cd=2 * DAY, r_cd=HALF_DAY,
        retreat_line="「今天的课就到这里。」",
        announce_line="焦土上的风声停住了——旧元帅拔出了剑。",
        global_bc=False, flat_mode="ground",
        mat_id="thousand_blades_shard", mat_zh="千刃碎片", mat_base="minecraft:quartz",
        mat_col=ui.tier_colour("legend"), mat_lore="从疯人王扫罗的千刃上崩落的碎锋。",
        cur_bonus=4,
    ),
    "jacques": dict(
        idx=2, zh="圣殿大团长雅克", tag="圣殿", col=ui.WARN, rec=5,
        omen_s=40, lock=("#fight", "rpg_jq", "1"),
        summon="rpg:jacques_boss/summon", clear="rpg:jacques_boss/clear",
        lose="rpg:jacques_boss/lose", victory="rpg:jacques_boss/victory",
        lose_rel="jacques_boss/lose.mcfunction", vic_rel="jacques_boss/victory.mcfunction",
        stage_hooks=[("jacques_boss/stage/begin2.mcfunction", "type=minecraft:vindicator,tag=rpg.jqb,tag=!rpg.jqb.preview")],
        center="rpg.jqb.center",
        unit="type=minecraft:vindicator,tag=rpg.jqb,tag=!rpg.jqb.preview",
        max_hp=1000, g_cd=DAY, p_cd=3 * DAY, r_cd=DAY,
        retreat_line="「异端已判有罪。圣殿不会遗忘。」",
        announce_line="以圣殿之誓，审判此人。",
        global_bc=False, flat_mode="ground",
        mat_id="templar_cinder", mat_zh="圣殿余烬铁", mat_base="minecraft:iron_ingot",
        mat_col=ui.tier_colour("legend"), mat_lore="从火刑柱灰烬里淬出的圣殿残铁。",
        cur_bonus=5,
    ),
    "pope": dict(
        idx=3, zh="教皇", tag="教廷", col=ui.HOLY, rec=6,
        omen_s=40, lock=("#stage", "rpg_pf", "1.."),
        summon="rpg:pope_fight/summon", clear="rpg:pope_fight/clear",
        lose="rpg:pope_fight/fail", victory="rpg:pope_fight/victory",
        lose_rel="pope_fight/fail.mcfunction", vic_rel="pope_fight/victory.mcfunction",
        stage_hooks=[
            ("pope_fight/stage2_enter.mcfunction", "type=minecraft:vindicator,tag=rpg.pf.boss"),
            ("pope_fight/stage4_enter.mcfunction", "type=minecraft:vindicator,tag=rpg.pf.heart"),
        ],
        center="rpg.pf.center",
        unit="type=minecraft:vindicator,tag=rpg.pf.boss",
        max_hp=1000, g_cd=0, p_cd=2 * DAY, r_cd=DAY,
        retreat_line="「逐出圣座。审判尚未结束。」",
        announce_line="被传唤至圣座前。",
        global_bc=True, announce_with_host=True, flat_mode="lair",
        mat_id="see_gilt", mat_zh="圣座残金", mat_base="minecraft:gold_ingot",
        mat_col=ui.HOLY, mat_lore="教廷圣座崩裂后留下的镀金残片。",
        cur_bonus=6,
    ),
    "usurper": dict(
        idx=4, zh="篡夺者 达里奥·所罗门", tag="篡夺者", col=ui.RITUAL, rec=8,
        omen_s=40, lock=("#fight", "rpg_ub", "1"),
        summon="rpg:usurper_boss/summon", clear="rpg:usurper_boss/clear",
        lose="rpg:usurper_boss/lose", victory="rpg:usurper_boss/victory",
        lose_rel="usurper_boss/lose.mcfunction", vic_rel="usurper_boss/victory.mcfunction",
        stage_hooks=[("usurper_boss/stage/begin2.mcfunction", "type=minecraft:vindicator,tag=rpg.usb")],
        center="rpg.usb.center",
        unit="type=minecraft:vindicator,tag=rpg.usb",
        max_hp=1000, g_cd=0, p_cd=2 * DAY, r_cd=DAY,
        retreat_line="「这把椅子，还是归我。」",
        announce_line="「这把椅子没有人坐。」",
        global_bc=False, flat_mode="lair",
        mat_id="solomon_mithril", mat_zh="所罗门秘银", mat_base="minecraft:amethyst_shard",
        mat_col=ui.RITUAL, mat_lore="镌刻着七十二柱残纹的篡夺者秘银。",
        cur_bonus=6,
    ),
    "michael": dict(
        idx=5, zh="天使长米迦勒", tag="天使长", col=ui.HOLY_LIGHT, rec=8,
        omen_s=40, lock=("#fight", "rpg_mk", "1"),
        summon="rpg:michael_boss/summon", clear="rpg:michael_boss/clear",
        lose="rpg:michael_boss/lose", victory="rpg:michael_boss/victory",
        lose_rel="michael_boss/lose.mcfunction", vic_rel="michael_boss/victory.mcfunction",
        stage_hooks=[("michael_boss/stage/begin2.mcfunction", "type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview")],
        center="rpg.mkb.center",
        unit="type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview",
        max_hp=1200, g_cd=2 * DAY, p_cd=3 * DAY, r_cd=DAY,
        retreat_line="「你还不配被审判。」",
        announce_line="「在天上就有了争战。」",
        global_bc=False, flat_mode="michael", prologue_guard=True,
        mat_id="seraph_quill", mat_zh="炽天羽骨", mat_base="minecraft:feather",
        mat_col=ui.HOLY_LIGHT, mat_lore="从炽天使六翼间落下的灼白羽骨。",
        cur_bonus=8,
    ),
    "lucifer": dict(
        idx=6, zh="路西法（最终）", tag="撒旦出坑", col=ui.pillar(1)["lit"], rec=10,
        omen_s=60, lock=("#fight", "rpg_lub", "1"),
        summon="rpg:lucifer_boss/summon", clear="rpg:lucifer_boss/clear",
        lose="rpg:lucifer_boss/lose", victory="rpg:lucifer_boss/victory",
        lose_rel="lucifer_boss/lose.mcfunction", vic_rel="lucifer_boss/victory.mcfunction",
        stage_hooks=[],
        center="rpg.lub.center",
        unit="type=minecraft:vindicator,tag=rpg.lub",
        max_hp=1000, g_cd=0, p_cd=3 * DAY, r_cd=DAY,
        retreat_line="「你还会回来的，你们都会。」",
        announce_line="无底坑深处传来了晨星的回响。",
        global_bc=True, flat_mode="abyss",
        mat_id="morningstar_core", mat_zh="晨星余烬核", mat_base="minecraft:blaze_powder",
        mat_col=ui.pillar(1)["lit"], mat_lore="从无底坑终战里凝出的漆黑晨星余核。",
        cur_bonus=10,
    ),
}

# 七罪王座群系绑定（步 6）
THRONE_BIOMES = {
    1: ["rpg:golden_forest"],
    2: ["rpg:sea_cliffs", "rpg:beach", "rpg:snowy_beach"],
    3: ["rpg:ashwood"],
    4: ["rpg:lavender_forest"],
    5: ["rpg:volcano"],
    6: ["rpg:eroded_desert"],
    7: ["rpg:mesa_valley"],
}

# 见闻录首遇完整名单（6 人/天级 + 7 领主 + 达阿特 + 失乐园 3 首领 = 17 条）
JOURNAL_ENTRIES = (
    [(b, cfg["zh"], "原质 %d 阶" % cfg["rec"], cfg["col"]) for b, cfg in BOSSES.items()]
    + [("lord%d" % p["n"], "七罪领主 · %s" % p["who"], p["sin"], p["lit"]) for p in ui.PILLARS]
    + [
        ("daath", "达阿特 · 影子", "原质 7 阶试炼", ui.CYAN),
        ("pl_cherub", "失乐园 · 游荡基路伯", "失乐园外圈", ui.HOLY_LIGHT),
        ("pl_warden", "失乐园 · 河庭守关者", "河庭第 5 层", ui.WARN),
        ("pl_castellan", "失乐园 · 黑石堡主", "黑石堡垒", ui.WARN),
    ]
)

ALL_CENTERS = (
    "rpg.slb.center", "rpg.jqb.center", "rpg.pf.center",
    "rpg.usb.center", "rpg.mkb.center", "rpg.lub.center",
)

COUNT = [0]


# ============================================================================ 工具函数
def fn(rel, lines):
    path = os.path.join(FUNC, "bossgen", rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    COUNT[0] += 1


def fn_abs(rel, lines):
    path = os.path.join(FUNC, rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    COUNT[0] += 1


def X(rel):
    return "%s/%s" % (P, rel)


def wj(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def hook_rpg_tag(tag_name, fn_id):
    p = os.path.join(TAGS, "function", tag_name + ".json")
    doc = json.load(io.open(p, encoding="utf-8")) if os.path.isfile(p) else {"values": []}
    if fn_id not in doc.get("values", []):
        doc.setdefault("values", []).append(fn_id)
        wj(p, doc)


def J(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def read_fn(rel):
    return io.open(os.path.join(FUNC, rel), encoding="utf-8").read()


def write_fn(rel, text):
    with io.open(os.path.join(FUNC, rel), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def patch_fn(rel, guard, snippet, where="end", after=False):
    s = read_fn(rel)
    if guard in s:
        return
    if where == "end":
        s = s.rstrip("\n") + "\n" + snippet.rstrip("\n") + "\n"
    elif where == "start":
        s = snippet.rstrip("\n") + "\n" + s
    else:
        assert where in s, ("patch_fn needle missing", rel, where)
        if after:
            s = s.replace(where, where + snippet, 1)
        elif where.startswith("\n"):
            s = s.replace(where, "\n" + snippet.rstrip("\n") + where, 1)
        else:
            s = s.replace(where, snippet + where, 1)
    write_fn(rel, s)


def seg(text, color=ui.BROADCAST_BODY, bold=False, italic=False):
    return ui.comp(text, color, bold, italic)


def say_sys(who, tag_text, body_text, tag_col=ui.BROADCAST_HOLY):
    return "tellraw %s %s" % (
        who,
        ui.row(seg("〖%s〗" % tag_text, tag_col, True), seg(ui.GAP + body_text, ui.BROADCAST_BODY)),
    )


def say_host_bc(who, tag_text, body_text, tag_col=ui.BROADCAST_HOLY):
    return "tellraw %s %s" % (
        who,
        ui.row(
            seg("〖%s〗" % tag_text, tag_col, True),
            seg(ui.GAP, ui.BROADCAST_BODY),
            {"selector": "@s", "color": ui.BROADCAST_NAME, "bold": True, "italic": False},
            seg(body_text, ui.BROADCAST_BODY),
        ),
    )


def fx_lines(hook, boss, via="advent", t_score=None, n_val=0, n_score=None):
    out = [
        'data modify storage rpg:bossgen fx set value {boss:"%s",via:"%s",t:0,n:%d}' % (boss, via, n_val),
    ]
    if t_score:
        out.append("execute store result storage rpg:bossgen fx.t int 1 run scoreboard players get %s" % t_score)
    if n_score:
        out.append("execute store result storage rpg:bossgen fx.n int 1 run scoreboard players get %s" % n_score)
    out.append("function #rpg:bossgen_fx/%s" % hook)
    return out


def fx_via_lines(hook, boss, via_score, t_score=None, n_val=0, n_score=None):
    out = [
        'data modify storage rpg:bossgen fx set value {boss:"%s",via:"advent",t:0,n:%d}' % (boss, n_val),
    ]
    for name, code in VIA_CODE.items():
        if name != "advent":
            out.append('execute if score %s matches %d run data modify storage rpg:bossgen fx.via set value "%s"'
                       % (via_score, code, name))
    if t_score:
        out.append("execute store result storage rpg:bossgen fx.t int 1 run scoreboard players get %s" % t_score)
    if n_score:
        out.append("execute store result storage rpg:bossgen fx.n int 1 run scoreboard players get %s" % n_score)
    out.append("function #rpg:bossgen_fx/%s" % hook)
    return out


def make_loot_item(path, base_id, prefix, name, prefix_col, lore_rows, custom_data_dict,
                   max_stack=1, glint=False, consumable=False, rarity="rare"):
    comps = {
        "minecraft:custom_name": ui.row_value(ui.comp(prefix, prefix_col, True), ui.comp(name, ui.WHITE, False)),
        "minecraft:lore": ui.lore_value(lore_rows),
        "minecraft:max_stack_size": max_stack,
        "minecraft:rarity": rarity,
        "minecraft:custom_data": custom_data_dict,
    }
    if glint:
        comps["minecraft:enchantment_glint_override"] = True
    if consumable:
        comps["minecraft:consumable"] = {
            "consume_seconds": 100120.0,
            "animation": "bow",
            "sound": "minecraft:intentionally_empty",
            "has_consume_particles": False,
            "on_consume_effects": [],
        }
    wj(path, {
        "type": "minecraft:generic",
        "pools": [{
            "rolls": 1,
            "entries": [{
                "type": "minecraft:item",
                "name": base_id,
                "functions": [{"function": "minecraft:set_components", "components": comps}],
            }],
        }],
    })


def has_struct(key):
    return os.path.isfile(os.path.join(STRUCT_SRC, key + ".nbt"))


def load_struct_meta():
    p = os.path.join(STRUCT_SRC, "meta.json")
    return json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else {}


SKIRT_BATCHES = {}
SKIRT_KEY_ID = {}


def build_skirt_batches(meta):
    """为 meta.json 中每个已转换结构生成分帧 32 格深裙边批次函数（每条 fill <= 8192 格，每刻 <= 16384 格）。"""
    SKIRT_BATCHES.clear()
    SKIRT_KEY_ID.clear()
    top_dispatch = []
    for kid, (key, m) in enumerate(sorted(meta.items()), 1):
        SKIRT_KEY_ID[key] = kid
        rects = m.get("skirt_rects") or []
        depth = int(m.get("skirt_depth", 32))
        cmds = []
        for x0, z0, x1, z1, lo, mat in rects:
            area = (x1 - x0 + 1) * (z1 - z0 + 1)
            step = max(1, min(depth, 8192 // max(1, area)))
            d = 0
            while d < depth:
                y_hi = lo - 1 - d
                h = min(step, depth - d)
                y_lo = y_hi - h + 1
                cmds.append((
                    area * h,
                    "fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:%s replace #rpg:town_soft"
                    % (x0, y_lo, z0, x1, y_hi, z1, mat),
                ))
                d += h
        # 七罪王座：顺手给前方 15x15 献祭祭坛坪补 32 格深板岩裙边（相对模板原点）
        if (key == "throne" or key.startswith("throne_")) and m.get("anchors", {}).get("altar_rel"):
            ax, ay, az = m["anchors"]["altar_rel"]
            for y_lo, y_hi in ((ay - 16, ay - 1), (ay - 32, ay - 17)):
                cmds.append((
                    17 * 17 * 16,
                    "fill ~%d ~%d ~%d ~%d ~%d ~%d minecraft:polished_deepslate replace #rpg:town_soft"
                    % (ax - 8, y_lo, az - 8, ax + 8, y_hi, az + 8),
                ))
        batches = []
        cur, cur_blk = [], 0
        for vol, cmd in cmds:
            if cur and (len(cur) >= 16 or cur_blk + vol > 16384):
                batches.append(cur)
                cur, cur_blk = [], 0
            cur.append(cmd)
            cur_blk += vol
        if cur:
            batches.append(cur)
        key_disp = []
        for bi, blines in enumerate(batches):
            fn("q/sk/%s/b%d" % (key, bi), blines)
            key_disp.append("execute if score #bq_i %s matches %d run return run function %s"
                            % (O, bi, X("q/sk/%s/b%d" % (key, bi))))
        fn("q/sk/%s/dispatch" % key, key_disp)
        SKIRT_BATCHES[key] = len(batches)
        top_dispatch.append("execute if score #bq_k %s matches %d run return run function %s"
                            % (O, kid, X("q/sk/%s/dispatch" % key)))
    fn("q/dispatch", top_dispatch)


def corner_loaded_guards(ox, oz, sx, sz):
    """返回确保模板四角均已加载的守卫命令（绝不 forceload）。"""
    x0, x1 = ox, ox + sx - 1
    z0, z1 = oz, oz + sz - 1
    return [
        "execute unless loaded ~%d ~ ~%d run return 0" % (x0, z0),
        "execute unless loaded ~%d ~ ~%d run return 0" % (x1, z0),
        "execute unless loaded ~%d ~ ~%d run return 0" % (x0, z1),
        "execute unless loaded ~%d ~ ~%d run return 0" % (x1, z1),
    ]


def copy_user_structs():
    if not os.path.isdir(STRUCT_SRC):
        return
    os.makedirs(STRUCT_DST, exist_ok=True)
    for f in os.listdir(STRUCT_SRC):
        if f.endswith(".nbt"):
            shutil.copyfile(os.path.join(STRUCT_SRC, f), os.path.join(STRUCT_DST, f))


# ============================================================================ 视觉钩子空标签
def write_fx_tags():
    for hook in FX_HOOKS:
        wj(os.path.join(TAGS, "function", "bossgen_fx", hook + ".json"), {"values": []})


# ============================================================================ 核心骨架（步 1）
def build_core():
    hook_tag(DP, "load", X("load"), False)
    hook_tag(DP, "tick", X("tick"), True)

    objs = [
        O,                # 全局状态、冷却时间戳、队列与临时变量
        "rpg_bg_id",      # 玩家唯一编号（1, 2, 3...），用于队列与宿主归属
        "rpg_bg_u",       # 长按道具去抖刻数
        "rpg_bg_seq",     # 实体场次号（孤儿部件清扫）
        "rpg_bg_th",      # 王座领主柱号标记（1..7）
        "rpg_bg_unfin",   # 未竟记录位掩码
        "rpg_bg_met",     # 见闻录首遇计数
        "rpg_heresy",     # 异端值（步 2）
        "rpg_heresy_lv",  # 异端值档位缓存（0 无 / 1 被注意 / 2 被通缉）
        "rpg_bg_cd_hunt", # 圣卫追猎个人冷却到期 gametime
        "rpg_bg_exm",     # 七柱驱魔完成位掩码（bits 0..6 → 127 = 七柱结案记录）
        "rpg_bg_exc",     # 七柱已结案计数（0..7）
        "rpg_bg_slm",     # 七柱「封印」裁决位掩码（bits 0..6）
        "rpg_bg_slc",     # 七柱已封印计数（>=3 → 所罗门指环残片）
    ]
    for b in BOSSES:
        objs.append("rpg_bg_cd_%s" % b)     # 个人冷却到期 gametime
        objs.append("rpg_bg_nd_%s" % b)     # 自然生成额外掉落上次领取的游戏日
    for n in range(1, 8):
        objs.append("rpg_bg_cd_l%d" % n)    # 王座领主个人冷却
        objs.append("rpg_bk_lord%d" % n)    # 原质七罪领主首杀计数（步 7）

    load = ["# 首领调度初始化（add_bossgen.py）"]
    load += ["scoreboard objectives add %s dummy" % o for o in objs]
    load += [
        "scoreboard players set #20 %s 20" % O,
        "scoreboard players set #24000 %s 24000" % O,
        "scoreboard players set #2 %s 2" % O,
        "scoreboard players set #3 %s 3" % O,
        "scoreboard players set #4 %s 4" % O,
        "scoreboard players set #35 %s 35" % O,
        "scoreboard players set #100 %s 100" % O,
        "execute unless score #next_id %s matches 1.. run scoreboard players set #next_id %s 1" % (O, O),
        "execute unless score #seq %s matches 1.. run scoreboard players set #seq %s 1" % (O, O),
        "execute unless score #omen_ov %s matches 0.. run scoreboard players set #omen_ov %s 0" % (O, O),
        "execute unless score #retry_ov %s matches 0.. run scoreboard players set #retry_ov %s 0" % (O, O),
        "execute unless score #qwait_ov %s matches 0.. run scoreboard players set #qwait_ov %s 0" % (O, O),
        "execute unless score #ember_ttl %s matches 1.. run scoreboard players set #ember_ttl %s %d" % (O, O, THRONE_EMBER_TTL),
        "execute unless score #vacant %s matches 0.. run scoreboard players set #vacant %s 0" % (O, O),
        "execute unless score #vacant_end %s matches 0.. run scoreboard players set #vacant_end %s 0" % (O, O),
        "execute unless score #cath_built %s matches 0.. run scoreboard players set #cath_built %s 0" % (O, O),
        "execute unless score #cath_pending %s matches 0.. run scoreboard players set #cath_pending %s 0" % (O, O),
        "execute unless score #outpost_built %s matches 0.. run scoreboard players set #outpost_built %s 0" % (O, O),
        "execute unless score #bq_st %s matches 0.. run scoreboard players set #bq_st %s 0" % (O, O),
        "execute unless score #cd_tide_lord %s matches 0.. run scoreboard players set #cd_tide_lord %s 0" % (O, O),
        "bossbar add rpg:bossgen_hunter %s" % J(ui.row_value(seg("追猎官", ui.HOLY, True))),
        "bossbar set rpg:bossgen_hunter color yellow",
        "bossbar set rpg:bossgen_hunter style notched_10",
        "bossbar set rpg:bossgen_hunter max 480",
        "bossbar set rpg:bossgen_hunter visible false",
        'execute unless data storage rpg:bossgen fx run data modify storage rpg:bossgen fx set value {boss:"",via:"",t:0,n:0}',
        'execute unless data storage rpg:bossgen q run data modify storage rpg:bossgen q set value {x:0,y:70,z:0,r:6,key:"",i:0}',
    ]
    for b in BOSSES:
        load += [
            "execute unless score #st_%s %s matches 0.. run scoreboard players set #st_%s %s 0" % (b, O, b, O),
            "execute unless score #cd_%s %s matches 0.. run scoreboard players set #cd_%s %s 0" % (b, O, b, O),
            "execute unless score #nat_%s %s matches 0.. run scoreboard players set #nat_%s %s 0" % (b, O, b, O),
            "execute unless score #q1_%s %s matches 0.. run scoreboard players set #q1_%s %s 0" % (b, O, b, O),
            "execute unless score #q2_%s %s matches 0.. run scoreboard players set #q2_%s %s 0" % (b, O, b, O),
            "execute unless score #q3_%s %s matches 0.. run scoreboard players set #q3_%s %s 0" % (b, O, b, O),
            "execute unless score #qw_%s %s matches 0.. run scoreboard players set #qw_%s %s 0" % (b, O, b, O),
            "execute unless score #seq_%s %s matches 0.. run scoreboard players set #seq_%s %s 0" % (b, O, b, O),
            "execute unless score #fxn_%s %s matches 0.. run scoreboard players set #fxn_%s %s 0" % (b, O, b, O),
        ]
    for n in range(1, 8):
        load += [
            "execute unless score #th_s%d %s matches 0.. run scoreboard players set #th_s%d %s 0" % (n, O, n, O),
            "execute unless score #th_cd%d %s matches 0.. run scoreboard players set #th_cd%d %s 0" % (n, O, n, O),
            "execute unless score #th_lit%d %s matches 0.. run scoreboard players set #th_lit%d %s 0" % (n, O, n, O),
            "execute unless score #em_hp%d %s matches 0.. run scoreboard players set #em_hp%d %s 0" % (n, O, n, O),
            "execute unless score #em_exp%d %s matches 0.. run scoreboard players set #em_exp%d %s 0" % (n, O, n, O),
        ]
    load.append("schedule function %s 20t" % X("sec"))
    load.append("execute if score #bq_st %s matches 1.. run schedule function %s 1t" % (O, X("q/tick")))
    fn("load", load)

    # 每刻：只维护正在使用道具的去抖计数器（零开销）
    fn("tick", [
        "execute as @a[scores={rpg_bg_u=1..}] run scoreboard players remove @s rpg_bg_u 1",
    ])

    # 每秒主调度（1 Hz）
    sec = [
        "# 首领调度每秒主循环（1 Hz）",
        "schedule function %s 20t" % X("sec"),
        "execute store result score #now %s run time query gametime" % O,
        "scoreboard players operation #day %s = #now %s" % (O, O),
        "scoreboard players operation #day %s /= #24000 %s" % (O, O),
        "execute store result score #daytime %s run time query daytime" % O,
        "execute as @a unless score @s rpg_bg_id matches 1.. run function %s" % X("assign_id"),
        "# 兼容旧存档：主手持旧版无 consumable 的米迦勒之羽时自动补上长按组件",
        "execute as @a if items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{rpg_pr_feather:1b},!minecraft:consumable] run item modify entity @s weapon.mainhand rpg:bossgen/upgrade_feather",
        "# 圣座空缺 7 游戏日到期检查",
        "execute if score #vacant %s matches 1 if score #now %s >= #vacant_end %s run function %s" % (O, O, O, X("usurper/vacancy_expire")),
        "# 统计当前全服自然生成的人级/天级 BOSS 场数（上限 2）",
        "function %s" % X("count_active"),
        "# 推进全部 6 位 BOSS 的预兆 / 排队 / 活跃监控状态机",
    ]
    for b in BOSSES:
        sec.append("function %s" % X("b/%s/tick_sec" % b))
    sec += [
        "# 每 5 秒清扫一次孤儿部件",
        "scoreboard players add #sweep_t %s 1" % O,
        "execute if score #sweep_t %s matches 5.. run function %s" % (O, X("sweep")),
        "# 步 1：扫罗自然触发（每 30 秒判定一次）",
        "scoreboard players add #saul_scan %s 1" % O,
        "execute if score #saul_scan %s matches 30.. run function %s" % (O, X("saul/scan")),
        "# 步 3：雅克孤堡与圣殿前哨触发（夜间走近 24–28 格）+ 圣殿前哨延迟放置",
        "function %s" % X("jacques/lair_scan"),
        "# 步 4：大教堂进场触发（教皇七柱结案 / 圣座空缺篡夺者）+ 待落成大教堂重试",
        "function %s" % X("cathedral/scan"),
        "execute if score #cath_pending %s matches 1 if score #cath_built %s matches 0 if score #bq_st %s matches 0 if score #sweep_t %s matches 1 run function %s"
        % (O, O, O, O, X("cathedral/try_pending")),
        "# 步 6：七罪王座逐根点燃 / 余烬续打 / 延迟选址放置（同节奏尝试圣殿前哨）",
        "function %s" % X("throne/tick_sec"),
        "scoreboard players add #th_scan %s 1" % O,
        "execute if score #th_scan %s matches 10.. run function %s" % (O, X("throne/scan_place")),
        "execute if score #outpost_built %s matches 0 if score #th_scan %s matches 5 run function %s"
        % (O, O, X("jacques/outpost_scan_place")),
        "# 步 7：失乐园三位守关者见闻录首遇扫描",
        "function %s" % X("pl/met_scan"),
    ]
    fn("sec", sec)

    fn("assign_id", [
        "scoreboard players operation @s rpg_bg_id = #next_id %s" % O,
        "scoreboard players add #next_id %s 1" % O,
        "scoreboard players add @s rpg_heresy 0",
        "scoreboard players add @s rpg_heresy_lv 0",
        "scoreboard players add @s rpg_bg_exm 0",
        "scoreboard players add @s rpg_bg_exc 0",
        "scoreboard players add @s rpg_bg_slm 0",
        "scoreboard players add @s rpg_bg_slc 0",
        "scoreboard players add @s rpg_bg_met 0",
        "scoreboard players add @s rpg_bg_unfin 0",
    ])

    cnt = ["scoreboard players set #active_nat %s 0" % O]
    for b in BOSSES:
        cnt.append("execute if score #nat_%s %s matches 1 run scoreboard players add #active_nat %s 1" % (b, O, O))
        cnt.append("execute if score #st_%s %s matches 1..4 if score #via_%s %s matches 1..3 run scoreboard players add #active_nat %s 1"
                   % (b, O, b, O, O))
    fn("count_active", cnt)

    # 通用排除名单检查（序章/达阿特/失乐园非主世界、新手、旁观、出生点 128 格、他场 64 格、城镇内、阶位差 >=3、全服并发上限 2）
    excl = [
        "scoreboard players set #ok %s 1" % O,
        "execute unless dimension minecraft:overworld run return run scoreboard players set #ok %s 0" % O,
        "execute unless score @s rpg_ob matches 100 run return run scoreboard players set #ok %s 0" % O,
        "execute if entity @s[gamemode=spectator] run return run scoreboard players set #ok %s 0" % O,
        "execute if score #chk_lair %s matches 0 positioned 0 ~ 0 if entity @s[distance=..128] run return run scoreboard players set #ok %s 0" % (O, O),
    ]
    for c in ALL_CENTERS:
        excl.append("execute if entity @e[type=minecraft:marker,tag=%s,distance=..64] run return run scoreboard players set #ok %s 0" % (c, O))
    excl += [
        "execute if score #chk_lair %s matches 0 if entity @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=1..20},distance=..112] run return run scoreboard players set #ok %s 0" % (O, O),
        "execute if score #chk_item %s matches 0 if score #active_nat %s matches 2.. run return run scoreboard players set #ok %s 0" % (O, O, O),
        "scoreboard players operation #min_tier %s = #chk_rec %s" % (O, O),
        "scoreboard players remove #min_tier %s 2" % O,
        "execute if score #min_tier %s matches ..0 run scoreboard players set #min_tier %s 1" % (O, O),
        "scoreboard players add @s rpg_sef 0",
        "execute if score #chk_item %s matches 0 if score @s rpg_sef < #min_tier %s run return run scoreboard players set #ok %s 0" % (O, O, O),
    ]
    fn("check_excl", excl)

    # ======================================================================== 平地检查（绝不 forceload）
    dirs = [(24, 0), (17, 17), (0, 24), (-17, 17), (-24, 0), (-17, -17), (0, -24), (17, -17)]
    fn("flat/sample_y", [
        "execute store result score #fy %s run data get entity @s Pos[1]" % O,
        "scoreboard players operation #fmn %s < #fy %s" % (O, O),
        "scoreboard players operation #fmx %s > #fy %s" % (O, O),
        "kill @s",
    ])
    fn("flat/sample_pt", [
        "execute unless loaded ~ ~ ~ run return run scoreboard players set #fok %s 0" % O,
        "execute positioned over motion_blocking_no_leaves run function %s" % X("flat/sample_pt2"),
    ])
    fn("flat/sample_pt2", [
        "execute if block ~ ~-1 ~ #rpg:town_wet run return run scoreboard players set #fok %s 0" % O,
        "execute summon minecraft:marker run function %s" % X("flat/sample_y"),
    ])
    eval_lines = [
        "scoreboard players set #fok %s 1" % O,
        "scoreboard players set #fmn %s 9999" % O,
        "scoreboard players set #fmx %s -9999" % O,
        "execute unless loaded ~ ~ ~ run return run scoreboard players set #fok %s 0" % O,
        "execute if score #chk_lair %s matches 0 if entity @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=1..20},distance=..112] run return run scoreboard players set #fok %s 0" % (O, O),
    ]
    for c in ALL_CENTERS:
        eval_lines.append("execute if entity @e[type=minecraft:marker,tag=%s,distance=..64] run return run scoreboard players set #fok %s 0" % (c, O))
    for dx in (-28, 0, 28):
        for dz in (-28, 0, 28):
            eval_lines.append("execute if score #fok %s matches 1 positioned ~%d ~ ~%d run function %s" % (O, dx, dz, X("flat/sample_pt")))
    eval_lines += [
        "execute if score #fok %s matches 0 run return 0" % O,
        "scoreboard players operation #fsp %s = #fmx %s" % (O, O),
        "scoreboard players operation #fsp %s -= #fmn %s" % (O, O),
        "execute if score #fsp %s matches 7.. run return run scoreboard players set #fok %s 0" % (O, O),
        "execute positioned over motion_blocking_no_leaves summon minecraft:marker run function %s" % X("flat/center_y"),
        "scoreboard players operation #fdy %s = #fcy %s" % (O, O),
        "scoreboard players operation #fdy %s -= #py %s" % (O, O),
        "execute if score #fdy %s matches 25.. run return run scoreboard players set #fok %s 0" % (O, O),
        "execute if score #fdy %s matches ..-25 run return run scoreboard players set #fok %s 0" % (O, O),
        "execute positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
    ]
    fn("flat/eval", eval_lines)
    fn("flat/center_y", [
        "execute store result score #fcy %s run data get entity @s Pos[1]" % O,
        "kill @s",
    ])
    for i, (dx, dz) in enumerate(dirs):
        fn("flat/dir_%d" % i, [
            "execute if score #fok %s matches 1 run return 0" % O,
            "execute positioned ~%d ~ ~%d run function %s" % (dx, dz, X("flat/eval")),
        ])
    find_lines = [
        "execute store result score #py %s run data get entity @s Pos[1]" % O,
        "scoreboard players set #fok %s 0" % O,
        "execute store result score #fdir %s run random value 0..7" % O,
    ]
    for step in range(4):
        for i in range(len(dirs)):
            d_idx = (i + step * 2) % len(dirs)
            find_lines.append("execute if score #fok %s matches 0 if score #fdir %s matches %d run function %s"
                              % (O, O, i, X("flat/dir_%d" % d_idx)))
    fn("flat/find", find_lines)

    # 米迦勒专用选址（会飞：优先平地，高处找不到直接落在宿主所在高度附近）
    fn("flat/find_michael", [
        "function %s" % X("flat/find"),
        "execute if score #fok %s matches 1 run return 0" % O,
        "execute if loaded ~ ~ ~ run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
        "execute if entity @e[type=minecraft:marker,tag=rpg.bg.drop.new] run scoreboard players set #fok %s 1" % O,
    ])
    # 路西法终战无底坑定位：直接取 storage rpg:abyss center，不现场搜索、不强加载区块
    fn("flat/find_abyss", [
        "scoreboard players set #fok %s 0" % O,
        "kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]",
        "function %s with storage rpg:abyss center" % X("flat/place_abyss_m"),
    ])
    fn("flat/place_abyss_m", [
        "$execute in minecraft:overworld positioned $(x) $(y) $(z) if loaded ~ ~ ~ run function %s" % X("flat/place_fallback"),
    ])
    # 兼容别名（旧火山口入口转无底坑）
    fn("flat/find_volcano", [
        "function %s" % X("flat/find_abyss"),
    ])
    fn("flat/place_fallback", [
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
        "scoreboard players set #fok %s 1" % O,
    ])

    # ======================================================================== 建筑分帧地基队列（32 格深裙边）
    # #bq_st=1：占位方形裙边；#bq_st=2：按建筑实际轮廓分帧填 32 格深裙边（单条 fill <= 8192 格）
    fn("q/tick", [
        "execute unless score #bq_st %s matches 1.. run return 0" % O,
        "schedule function %s 1t" % X("q/tick"),
        "execute if score #bq_st %s matches 1 run return run function %s with storage rpg:bossgen q" % (O, X("q/skirt_step")),
        "execute if score #bq_st %s matches 2 run return run function %s with storage rpg:bossgen q" % (O, X("q/run_batch")),
        "scoreboard players set #bq_st %s 0" % O,
    ])
    fn("q/skirt_step", [
        "$execute in minecraft:overworld positioned $(x) $(y) $(z) run fill ~-$(r) ~-2 ~-$(r) ~$(r) ~-1 ~$(r) minecraft:stone_bricks replace #rpg:town_soft",
        "scoreboard players remove #bq_y %s 2" % O,
        "scoreboard players add #bq_d %s 2" % O,
        "execute store result storage rpg:bossgen q.y int 1 run scoreboard players get #bq_y %s" % O,
        "execute if score #bq_d %s matches 32.. run scoreboard players set #bq_st %s 0" % (O, O),
    ])
    fn("q/run_batch", [
        "$execute in minecraft:overworld positioned $(x) $(y) $(z) run function %s" % X("q/dispatch"),
        "scoreboard players add #bq_i %s 1" % O,
        "execute if score #bq_i %s >= #bq_n %s run scoreboard players set #bq_st %s 0" % (O, O, O),
    ])
    build_skirt_batches(load_struct_meta())

    # ======================================================================== 孤儿部件清扫
    sweep = [
        "scoreboard players set #sweep_t %s 0" % O,
    ]
    for b, cfg in BOSSES.items():
        l_who, l_obj, l_val = cfg["lock"]
        pg = "unless score #pro rpg_mk matches 1 " if cfg.get("prologue_guard") else ""
        sweep += [
            "execute %sunless score %s %s matches %s as @e[tag=rpg.bg.m.%s,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] run function %s"
            % (pg, l_who, l_obj, l_val, b, X("sweep_ent")),
            "execute %sif score %s %s matches %s as @e[tag=rpg.bg.m.%s,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] unless score @s rpg_bg_seq = #seq_%s %s run function %s"
            % (pg, l_who, l_obj, l_val, b, b, O, X("sweep_ent")),
        ]
    fn("sweep", sweep)
    fn("sweep_ent", [
        "tp @s ~ -400 ~",
        "kill @s",
    ])


# ============================================================================ 单 BOSS 通用调度状态机
def build_boss_machine(b, cfg):
    bp = "b/%s" % b
    l_who, l_obj, l_val = cfg["lock"]
    drop_tag = "rpg.bg.drop.%s" % b
    m_tag = "rpg.bg.m.%s" % b
    cd_obj = "rpg_bg_cd_%s" % b
    nd_obj = "rpg_bg_nd_%s" % b
    idx = cfg["idx"]
    bit = 1 << (idx - 1)
    pro_g = "execute if score #pro rpg_mk matches 1 run return 0" if cfg.get("prologue_guard") else None
    center_sel = "type=minecraft:marker,tag=%s,limit=1%s" % (
        cfg["center"], ",predicate=!rpg:in_prologue" if cfg.get("prologue_guard") else ""
    )

    fn("%s/request" % bp, [
        "scoreboard players set #req_ok %s 0" % O,
        "scoreboard players operation #chk_lair %s = #req_lair %s" % (O, O),
        "scoreboard players operation #chk_item %s = #req_item %s" % (O, O),
        "scoreboard players set #chk_rec %s %d" % (O, cfg["rec"]),
        "function %s" % X("check_excl"),
        "execute if score #ok %s matches 0 run return 0" % O,
        "execute if score #cd_%s %s > #now %s run return run function %s" % (b, O, O, X("%s/msg_cd" % bp)),
        "scoreboard players add @s %s 0" % cd_obj,
        "execute if score @s %s > #now %s run return run function %s" % (cd_obj, O, X("%s/msg_pcd" % bp)),
        "scoreboard players set #busy %s 0" % O,
        "execute if score %s %s matches %s run scoreboard players set #busy %s 1" % (l_who, l_obj, l_val, O),
        "execute if score #st_%s %s matches 1..4 run scoreboard players set #busy %s 1" % (b, O, O),
        "execute if score #busy %s matches 1 run return run function %s" % (O, X("%s/enqueue" % bp)),
        "scoreboard players set #req_ok %s 1" % O,
        "scoreboard players operation #h_%s %s = @s rpg_bg_id" % (b, O),
        "scoreboard players operation #via_%s %s = #req_via %s" % (b, O, O),
        "scoreboard players operation #lair_%s %s = #req_lair %s" % (b, O, O),
        "scoreboard players operation #item_%s %s = #req_item %s" % (b, O, O),
        "scoreboard players operation #fxn_%s %s = #req_fxn %s" % (b, O, O),
        "scoreboard players set #req_fxn %s 0" % O,
        "scoreboard players set #retry_%s %s 0" % (b, O),
        "execute if score #req_at_mark %s matches 1 run return run function %s" % (O, X("%s/omen_from_mark" % bp)),
        "function %s" % X("%s/try_place" % bp),
    ])
    fn("%s/omen_from_mark" % bp, [
        "scoreboard players set #req_at_mark %s 0" % O,
        "kill @e[type=minecraft:marker,tag=%s]" % drop_tag,
        "function %s" % X("%s/omen_begin" % bp),
    ])
    fn("%s/msg_cd" % bp, [
        "execute if score #req_item %s matches 1 run %s"
        % (O, say_sys("@s", "首领调度", "%s刚刚现身过，尚在全服冷却中。" % cfg["zh"])),
    ])
    fn("%s/msg_pcd" % bp, [
        "execute if score #req_item %s matches 1 run %s"
        % (O, say_sys("@s", "首领调度", "你与%s的个人冷却尚未结束。" % cfg["zh"])),
    ])

    fn("%s/enqueue" % bp, [
        "execute if score @s rpg_bg_id = #h_%s %s run return 0" % (b, O),
        "execute if score @s rpg_bg_id = #q1_%s %s run return 0" % (b, O),
        "execute if score @s rpg_bg_id = #q2_%s %s run return 0" % (b, O),
        "execute if score @s rpg_bg_id = #q3_%s %s run return 0" % (b, O),
        "execute if score #q1_%s %s matches 0 run return run function %s" % (b, O, X("%s/enq1" % bp)),
        "execute if score #q2_%s %s matches 0 run return run function %s" % (b, O, X("%s/enq2" % bp)),
        "execute if score #q3_%s %s matches 0 run return run function %s" % (b, O, X("%s/enq3" % bp)),
        "execute if score #req_item %s matches 1 run %s"
        % (O, say_sys("@s", "首领调度", "%s队列已满（3/3），请稍后再试。" % cfg["zh"], ui.WARN)),
    ])
    for slot in (1, 2, 3):
        fn("%s/enq%d" % (bp, slot), [
            "scoreboard players set #req_ok %s 2" % O,
            "scoreboard players operation #q%d_%s %s = @s rpg_bg_id" % (slot, b, O),
            "scoreboard players operation #qv%d_%s %s = #req_via %s" % (slot, b, O, O),
            "scoreboard players operation #ql%d_%s %s = #req_lair %s" % (slot, b, O, O),
            "scoreboard players operation #qi%d_%s %s = #req_item %s" % (slot, b, O, O),
            say_sys("@s", "首领调度", "当前已有一场%s战，你已进入队列（第 %d / 3 位）。" % (cfg["zh"], slot)),
        ])

    flat_fn = {"michael": "flat/find_michael", "volcano": "flat/find_volcano", "abyss": "flat/find_abyss"}.get(cfg.get("flat_mode"), "flat/find")
    fn("%s/try_place" % bp, [
        "kill @e[type=minecraft:marker,tag=%s]" % drop_tag,
        "scoreboard players operation #chk_lair %s = #lair_%s %s" % (O, b, O),
        "function %s" % X(flat_fn),
        "execute if score #fok %s matches 1 run return run function %s" % (O, X("%s/omen_begin" % bp)),
        "scoreboard players add #retry_%s %s 1" % (b, O),
        "execute if score #retry_%s %s matches 3.. run return run function %s" % (b, O, X("%s/place_abort" % bp)),
        "scoreboard players set #st_%s %s 1" % (b, O),
        "scoreboard players set #tm_%s %s 30" % (b, O),
        "execute if score #retry_ov %s matches 1.. run scoreboard players operation #tm_%s %s = #retry_ov %s" % (O, b, O, O),
        "execute if score #item_%s %s matches 1 run %s"
        % (b, O, say_sys("@s", "首领调度", "附近暂时找不到足够的平地，30 秒后重试。")),
    ])
    fn("%s/place_abort" % bp, [
        "scoreboard players set #st_%s %s 0" % (b, O),
        "scoreboard players set #h_%s %s 0" % (b, O),
        "kill @e[type=minecraft:marker,tag=%s]" % drop_tag,
        say_sys("@s", "首领调度", "三次均未找到合适平地，本次%s生成作废（未进入冷却）。" % cfg["zh"]),
    ])

    fn("%s/omen_begin" % bp, [
        "tag @e[type=minecraft:marker,tag=rpg.bg.drop.new] add %s" % drop_tag,
        "tag @e[type=minecraft:marker,tag=rpg.bg.drop.new] remove rpg.bg.drop.new",
        "scoreboard players set #st_%s %s 2" % (b, O),
        "scoreboard players set #el_%s %s 0" % (b, O),
        "scoreboard players set #tm_%s %s %d" % (b, O, cfg["omen_s"]),
        "execute if score #omen_ov %s matches 1.. run scoreboard players operation #tm_%s %s = #omen_ov %s" % (O, b, O, O),
        "execute if score @s rpg_sef matches ..%d run %s"
        % (cfg["rec"] - 1, say_sys("@s", cfg["tag"], "它比你强很多（建议原质 %d 阶）。离开落点 64 格可避开。" % cfg["rec"], ui.WARN)),
    ] + fx_via_lines("omen_start", b, "#via_%s %s" % (b, O), n_score="#fxn_%s %s" % (b, O)))

    omen_tick_lines = fx_via_lines("omen_tick", b, "#via_%s %s" % (b, O),
                                   t_score="#el_%s %s" % (b, O), n_score="#fxn_%s %s" % (b, O))
    if b == "lucifer":
        # 路西法 60 秒预兆期间，每隔 7 秒依次升起 7 根余烬柱（altar_step n=1..7）
        for k in range(1, 8):
            omen_tick_lines.append(
                "execute if score #el_lucifer %s matches %d run function %s" % (O, k * 140, X("lucifer/pillar_%d" % k))
            )
            fn("lucifer/pillar_%d" % k, fx_lines("altar_step", "lucifer", "ritual", t_score="#el_lucifer %s" % O, n_val=k))
    fn("%s/omen_tick_at" % bp, omen_tick_lines)

    cancel_lines = [
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] run function %s" % (drop_tag, X("%s/omen_cancel_fx" % bp)),
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]" % drop_tag,
        "kill @e[type=minecraft:marker,tag=%s]" % drop_tag,
        "execute as @a if score @s rpg_bg_id = #h_%s %s if score #item_%s %s matches 0 run function %s" % (b, O, b, O, X("%s/half_cd" % bp)),
        "execute as @a if score @s rpg_bg_id = #h_%s %s run %s" % (b, O, say_sys("@s", cfg["tag"], "你走远了，预兆散去。")),
    ]
    if b == "michael":
        # 羽毛仪式中途取消：返还羽毛
        cancel_lines.append("execute as @a[tag=rpg.bg.mic_feather] if score @s rpg_bg_id = #h_michael %s run function %s" % (O, X("michael/return_feather")))
    elif b == "lucifer":
        cancel_lines.append("execute as @a[tag=rpg.bg.luc_sacrifice] if score @s rpg_bg_id = #h_lucifer %s run tag @s remove rpg.bg.luc_sacrifice" % O)
    cancel_lines += [
        "scoreboard players set #st_%s %s 0" % (b, O),
        "scoreboard players set #h_%s %s 0" % (b, O),
    ]
    fn("%s/omen_cancel" % bp, cancel_lines)
    fn("%s/omen_cancel_fx" % bp, fx_via_lines("omen_cancel", b, "#via_%s %s" % (b, O), t_score="#el_%s %s" % (b, O)))
    fn("%s/half_cd" % bp, [
        "scoreboard players operation @s %s = #now %s" % (cd_obj, O),
        "scoreboard players add @s %s %d" % (cd_obj, cfg["p_cd"] // 2),
    ])

    bc_who = "@a" if cfg["global_bc"] else "@a[distance=..64]"
    bc_cmd = say_host_bc(bc_who, cfg["tag"], cfg["announce_line"], cfg["col"]) if cfg.get("announce_with_host") else say_sys(bc_who, cfg["tag"], cfg["announce_line"], cfg["col"])
    fn("%s/announce_begin" % bp, [
        "scoreboard players set #st_%s %s 3" % (b, O),
        "scoreboard players set #tm_%s %s 5" % (b, O),
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] run %s" % (drop_tag, bc_cmd),
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] run function %s" % (drop_tag, X("%s/announce_fx" % bp)),
    ])
    fn("%s/announce_fx" % bp, fx_via_lines("announce", b, "#via_%s %s" % (b, O), n_score="#fxn_%s %s" % (b, O)))

    fn("%s/do_spawn" % bp, [
        "execute if score %s %s matches %s run return run function %s" % (l_who, l_obj, l_val, X("%s/spawn_busy" % bp)),
        "execute unless entity @e[type=minecraft:marker,tag=%s] run return run function %s" % (drop_tag, X("%s/omen_cancel" % bp)),
        "scoreboard players add #seq %s 1" % O,
        "scoreboard players operation #seq_%s %s = #seq %s" % (b, O, O),
        "scoreboard players set #nat_%s %s 1" % (b, O),
        "scoreboard players set #st_%s %s 5" % (b, O),
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] run function %s" % (drop_tag, X("%s/spawn_fx" % bp)),
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] run function %s" % (drop_tag, cfg["summon"]),
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] run function %s" % (drop_tag, X("%s/post_spawn" % bp)),
        "kill @e[type=minecraft:marker,tag=%s]" % drop_tag,
    ])
    fn("%s/spawn_fx" % bp, fx_via_lines("spawn", b, "#via_%s %s" % (b, O), n_score="#fxn_%s %s" % (b, O)))
    fn("%s/spawn_busy" % bp, [
        "kill @e[type=minecraft:marker,tag=%s]" % drop_tag,
        "scoreboard players set #st_%s %s 0" % (b, O),
        "execute as @a if score @s rpg_bg_id = #h_%s %s run function %s" % (b, O, X("%s/requeue" % bp)),
        "scoreboard players set #h_%s %s 0" % (b, O),
    ])
    fn("%s/requeue" % bp, [
        "scoreboard players operation #req_via %s = #via_%s %s" % (O, b, O),
        "scoreboard players operation #req_lair %s = #lair_%s %s" % (O, b, O),
        "scoreboard players operation #req_item %s = #item_%s %s" % (O, b, O),
        "function %s" % X("%s/enqueue" % bp),
    ])

    post = [
        "tag @e[%s] add %s" % (cfg["unit"], m_tag),
        "execute as @e[%s] run scoreboard players operation @s rpg_bg_seq = #seq_%s %s" % (cfg["unit"], b, O),
        "tag @e[%s] add %s" % (center_sel, m_tag),
        "execute as @e[%s] run scoreboard players operation @s rpg_bg_seq = #seq_%s %s" % (center_sel, b, O),
        "function %s" % X("%s/apply_shield" % bp),
        "execute as @a[distance=..64,gamemode=!spectator] run function %s" % X("met/%s" % b),
    ]
    if b == "jacques":
        post.append("execute if score #via_jacques %s matches %d run function %s" % (O, VIA_CODE["event"], X("jacques/spawn_escort")))
    if cfg["g_cd"] > 0:
        post += [
            "scoreboard players operation #cd_%s %s = #now %s" % (b, O, O),
            "scoreboard players add #cd_%s %s %d" % (b, O, cfg["g_cd"]),
        ]
    post.append("execute as @a if score @s rpg_bg_id = #h_%s %s run function %s" % (b, O, X("%s/set_pcd" % bp)))
    fn("%s/post_spawn" % bp, post)
    fn("%s/set_pcd" % bp, [
        "scoreboard players operation @s %s = #now %s" % (cd_obj, O),
        "scoreboard players add @s %s %d" % (cd_obj, cfg["p_cd"]),
    ])

    s2 = int(round(cfg["max_hp"] * 0.35))
    s3 = int(round(cfg["max_hp"] * 0.70))
    s4 = int(round(cfg["max_hp"] * 1.05))
    sh_head = ([pro_g] if pro_g else []) + (
        ["# 路西法终战四阶段采用多人减伤（-10% ~ -40%），不再叠吸收护盾。", "return 0"]
        if b == "lucifer" else [
            "execute unless score #nat_%s %s matches 1 run return 0" % (b, O),
            "scoreboard players set #pc %s 0" % O,
            "execute as @a[distance=..40,gamemode=!spectator,gamemode=!creative] run scoreboard players add #pc %s 1" % O,
            "execute if score #pc %s matches ..1 run return run function %s" % (O, X("%s/shield_0" % bp)),
            "execute if score #pc %s matches 2 run return run function %s" % (O, X("%s/shield_2" % bp)),
            "execute if score #pc %s matches 3 run return run function %s" % (O, X("%s/shield_3" % bp)),
            "function %s" % X("%s/shield_4" % bp),
        ]
    )
    fn("%s/apply_shield" % bp, sh_head)
    for n_p, amt in ((0, 0), (2, s2), (3, s3), (4, s4)):
        sh_lines = [
            "execute as @e[%s] run attribute @s minecraft:max_absorption base set %d" % (cfg["unit"], amt),
            "execute as @e[%s] run data merge entity @s {AbsorptionAmount:%df}" % (cfg["unit"], amt),
        ]
        if b == "pope":
            sh_lines += [
                "execute as @e[type=minecraft:vindicator,tag=rpg.pf.heart] run attribute @s minecraft:max_absorption base set %d" % amt,
                "execute as @e[type=minecraft:vindicator,tag=rpg.pf.heart] run data merge entity @s {AbsorptionAmount:%df}" % amt,
            ]
        fn("%s/shield_%d" % (bp, n_p), sh_lines)

    fn("%s/tick_sec" % bp, [
        "execute if score #st_%s %s matches 1 run return run function %s" % (b, O, X("%s/st_retry" % bp)),
        "execute if score #st_%s %s matches 2 run return run function %s" % (b, O, X("%s/st_omen" % bp)),
        "execute if score #st_%s %s matches 3 run return run function %s" % (b, O, X("%s/st_announce" % bp)),
        "execute if score #st_%s %s matches 5 run return run function %s" % (b, O, X("%s/st_active" % bp)),
        "execute if score %s %s matches %s run return 0" % (l_who, l_obj, l_val),
        "execute if score #qw_%s %s matches 1.. run return run scoreboard players remove #qw_%s %s 1" % (b, O, b, O),
        "execute if score #q1_%s %s matches 1.. run function %s" % (b, O, X("%s/pop_queue" % bp)),
    ])
    fn("%s/st_retry" % bp, [
        "scoreboard players set #found %s 0" % O,
        "execute as @a if score @s rpg_bg_id = #h_%s %s run scoreboard players set #found %s 1" % (b, O, O),
        "execute if score #found %s matches 0 run return run function %s" % (O, X("%s/omen_cancel" % bp)),
        "scoreboard players remove #tm_%s %s 1" % (b, O),
        "execute if score #tm_%s %s matches 1.. run return 0" % (b, O),
        "execute as @a if score @s rpg_bg_id = #h_%s %s at @s run function %s" % (b, O, X("%s/try_place" % bp)),
    ])
    fn("%s/st_omen" % bp, [
        "scoreboard players set #keep %s 0" % O,
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] as @a[distance=..64,gamemode=!spectator] if score @s rpg_bg_id = #h_%s %s if dimension minecraft:overworld run scoreboard players set #keep %s 1"
        % (drop_tag, b, O, O),
        "execute if score #keep %s matches 0 run return run function %s" % (O, X("%s/omen_cancel" % bp)),
        "scoreboard players add #el_%s %s 20" % (b, O),
        "execute as @a if score @s rpg_bg_id = #h_%s %s at @e[type=minecraft:marker,tag=%s,limit=1] run function %s"
        % (b, O, drop_tag, X("%s/omen_tick_at" % bp)),
        "scoreboard players remove #tm_%s %s 1" % (b, O),
        "execute if score #tm_%s %s matches ..0 as @a if score @s rpg_bg_id = #h_%s %s run function %s"
        % (b, O, b, O, X("%s/announce_begin" % bp)),
    ])
    fn("%s/st_announce" % bp, [
        "scoreboard players remove #tm_%s %s 1" % (b, O),
        "execute if score #tm_%s %s matches 1.. run return 0" % (b, O),
        "execute as @a if score @s rpg_bg_id = #h_%s %s run return run function %s" % (b, O, X("%s/do_spawn" % bp)),
        "execute at @e[type=minecraft:marker,tag=%s,limit=1] if entity @a[distance=..64,gamemode=!spectator] run return run function %s"
        % (drop_tag, X("%s/do_spawn" % bp)),
        "function %s" % X("%s/omen_cancel" % bp),
    ])
    arena_r = 62 if b == "lucifer" else 40
    cut_g = ["execute unless score #cut rpg_lufinal matches 0 run return 0"] if b == "lucifer" else []
    fn("%s/st_active" % bp, ([pro_g] if pro_g else []) + cut_g + [
        "execute unless score %s %s matches %s run return run function %s" % (l_who, l_obj, l_val, X("%s/fight_end" % bp)),
        "scoreboard players set #hon %s 0" % O,
        "execute as @a if score @s rpg_bg_id = #h_%s %s run scoreboard players set #hon %s 1" % (b, O, O),
        "execute if score #hon %s matches 1 run return 0" % O,
        "execute at @e[%s] unless entity @a[distance=..%d,gamemode=!spectator,gamemode=!creative] run function %s"
        % (center_sel, arena_r, cfg["lose"]),
    ])
    fend = [
        "scoreboard players set #st_%s %s 0" % (b, O),
        "scoreboard players set #nat_%s %s 0" % (b, O),
        "scoreboard players set #h_%s %s 0" % (b, O),
        "execute if score #q1_%s %s matches 1.. run scoreboard players set #qw_%s %s 60" % (b, O, b, O),
        "execute if score #q1_%s %s matches 1.. if score #qwait_ov %s matches 1.. run scoreboard players operation #qw_%s %s = #qwait_ov %s"
        % (b, O, O, b, O, O),
    ]
    if b == "jacques":
        fend.append("function %s" % X("jacques/clear_escort"))
    fn("%s/fight_end" % bp, fend)

    fn("%s/pop_queue" % bp, [
        "scoreboard players operation #pop_id %s = #q1_%s %s" % (O, b, O),
        "scoreboard players operation #req_via %s = #qv1_%s %s" % (O, b, O),
        "scoreboard players operation #req_lair %s = #ql1_%s %s" % (O, b, O),
        "scoreboard players operation #req_item %s = #qi1_%s %s" % (O, b, O),
        "scoreboard players operation #q1_%s %s = #q2_%s %s" % (b, O, b, O),
        "scoreboard players operation #qv1_%s %s = #qv2_%s %s" % (b, O, b, O),
        "scoreboard players operation #ql1_%s %s = #ql2_%s %s" % (b, O, b, O),
        "scoreboard players operation #qi1_%s %s = #qi2_%s %s" % (b, O, b, O),
        "scoreboard players operation #q2_%s %s = #q3_%s %s" % (b, O, b, O),
        "scoreboard players operation #qv2_%s %s = #qv3_%s %s" % (b, O, b, O),
        "scoreboard players operation #ql2_%s %s = #ql3_%s %s" % (b, O, b, O),
        "scoreboard players operation #qi2_%s %s = #qi3_%s %s" % (b, O, b, O),
        "scoreboard players set #q3_%s %s 0" % (b, O),
        "execute as @a if score @s rpg_bg_id = #pop_id %s at @s run function %s" % (O, X("%s/request" % bp)),
    ])

    # 退场回调
    on_lose = ([pro_g] if pro_g else []) + [
        "execute unless score #nat_%s %s matches 1 run return 0" % (b, O),
        "execute at @e[%s] run %s" % (center_sel, say_sys("@a[distance=..64]", cfg["tag"], cfg["retreat_line"], cfg["col"])),
        "execute at @e[%s] run function %s" % (center_sel, X("%s/retreat_fx" % bp)),
        "execute at @e[%s] run kill @e[tag=rpg.bg.fx,distance=..64]" % center_sel,
        "execute as @a if score @s rpg_bg_id = #h_%s %s run function %s" % (b, O, X("%s/host_lose" % bp)),
        "function %s" % X("%s/fight_end" % bp),
    ]
    fn("%s/on_lose" % bp, on_lose)
    fn("%s/retreat_fx" % bp, fx_via_lines("retreat", b, "#via_%s %s" % (b, O)))

    hlose = [
        "scoreboard players operation @s %s = #now %s" % (cd_obj, O),
        "scoreboard players add @s %s %d" % (cd_obj, cfg["r_cd"]),
        "execute unless entity @s[tag=rpg.bg.unfin.%s] run scoreboard players add @s rpg_bg_unfin %d" % (b, bit),
        "tag @s add rpg.bg.unfin.%s" % b,
    ]
    if b == "jacques":
        hlose.append("function %s" % X("heresy/add_2"))
    elif b == "pope":
        hlose += [
            "execute if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit] at @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit,limit=1] run tp @s ~ ~ ~",
            "execute unless entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit] at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run tp @s ~ ~1 ~24",
        ]
    elif b == "michael":
        hlose.append("execute if entity @s[tag=rpg.bg.mic_feather] run function %s" % X("michael/return_feather"))
    elif b == "lucifer":
        hlose.append("tag @s remove rpg.bg.luc_sacrifice")
    fn("%s/host_lose" % bp, hlose)

    make_loot_item(
        os.path.join(LOOT, "bossgen", "mat", "%s.json" % b),
        cfg["mat_base"], "[锻造]", cfg["mat_zh"], cfg["mat_col"],
        [[seg(cfg["mat_lore"], ui.GRAY)], [seg("自然生成首领战的胜利加成材料。", ui.MUTED)]],
        {"rpg_bg_id": cfg["mat_id"], "rpg_bg_mat": b},
        max_stack=64, glint=True, rarity="epic",
    )

    on_vic = ([pro_g] if pro_g else []) + [
        "execute at @e[%s] run kill @e[tag=rpg.bg.fx,distance=..64]" % center_sel,
    ]
    if b == "jacques":
        on_vic.append("execute at @e[%s] as @a[distance=..48,gamemode=!spectator] run function %s" % (center_sel, X("heresy/sub_5")))
    elif b == "pope":
        on_vic.append("execute at @e[%s] as @a[distance=..48,gamemode=!spectator] run function %s" % (center_sel, X("heresy/clear")))
        on_vic.append("function %s" % X("usurper/vacancy_start"))
    elif b == "usurper":
        on_vic.append("execute if score #vacant %s matches 1 run function %s" % (O, X("usurper/vacancy_win")))
    elif b == "michael":
        on_vic.append("tag @a remove rpg.bg.mic_feather")
        on_vic.append("execute at @e[%s] as @a[distance=..48,gamemode=!spectator] run function %s" % (center_sel, X("michael/on_victory_player")))
    elif b == "lucifer":
        on_vic.append("execute at @e[%s] run function %s" % (center_sel, X("lucifer/on_victory_extra")))

    vic_r = 96 if b == "lucifer" else 48
    on_vic += [
        "execute unless score #nat_%s %s matches 1 run return 0" % (b, O),
        "execute at @e[%s] as @a[distance=..%d,gamemode=!spectator] run function %s" % (center_sel, vic_r, X("%s/nat_bonus" % bp)),
        "function %s" % X("%s/fight_end" % bp),
    ]
    fn("%s/on_victory" % bp, on_vic)

    fn("%s/nat_bonus" % bp, [
        "tag @s remove rpg.bg.unfin.%s" % b,
        "execute unless score @s %s matches 0.. run scoreboard players set @s %s -1" % (nd_obj, nd_obj),
        "execute if score @s %s = #day %s run return 0" % (nd_obj, O),
        "scoreboard players operation @s %s = #day %s" % (nd_obj, O),
        "loot give @s loot rpg:bossgen/mat/%s" % b,
    ] + ["loot give @s loot rpg:world/currency"] * cfg["cur_bonus"] + [
        say_sys("@s", cfg["tag"], "自然生成胜利加成：%s ×1、货币 ×%d。" % (cfg["mat_zh"], cfg["cur_bonus"]), cfg["col"]),
    ])

    # 挂接至现有 BOSS 产物（全部插在 clear 之前）
    patch_fn(cfg["lose_rel"], X("%s/on_lose" % bp),
             "# 首领调度：退场钩子（add_bossgen.py）\nfunction %s\n" % X("%s/on_lose" % bp),
             where="function %s" % cfg["clear"])
    patch_fn(cfg["vic_rel"], X("%s/on_victory" % bp),
             "# 首领调度：胜利钩子（add_bossgen.py）\nfunction %s\n" % X("%s/on_victory" % bp),
             where="function %s" % cfg["clear"])
    for rel, _u in cfg.get("stage_hooks", []):
        patch_fn(rel, X("%s/apply_shield" % bp),
                 "# 首领调度：切段多人护盾（add_bossgen.py）\n"
                 "execute at @e[%s] run function %s\n" % (center_sel, X("%s/apply_shield" % bp)),
                 where="end")


# ============================================================================ 步 1：疯人王扫罗
def build_saul():
    wj(os.path.join(TAGS, "worldgen", "biome", "bossgen", "saul_biomes.json"), {
        "values": ["rpg:war_front", "rpg:ashwood"],
    })
    medal_lore = [
        [seg("焦土里拾得的旧徽章，背面刻着斯塔福德的营号。", ui.GRAY)],
        [seg("在战线或灰烬林平地长按使用，引出疯人王扫罗。", ui.MUTED)],
    ]
    make_loot_item(
        os.path.join(LOOT, "bossgen", "item", "crusader_medal.json"),
        "minecraft:iron_nugget", "[史诗]", "十字军旧勋章", ui.tier_colour("epic"),
        medal_lore, {"rpg_bg_id": "crusader_medal", "rpg_bg_medal": True},
        max_stack=1, glint=True, consumable=True, rarity="epic",
    )
    fn("give/crusader_medal", ["loot give @s loot rpg:bossgen/item/crusader_medal"])

    wj(os.path.join(ADV, "bossgen", "use_medal.json"), {
        "criteria": {
            "use": {
                "trigger": "minecraft:using_item",
                "conditions": {"item": {"predicates": {"minecraft:custom_data": "{rpg_bg_medal:1b}"}}},
            }
        },
        "rewards": {"function": X("saul/use_medal")},
    })
    fn("saul/use_medal", [
        "advancement revoke @s only rpg:bossgen/use_medal",
        "execute if score @s rpg_bg_u matches 1.. run return 0",
        "scoreboard players set @s rpg_bg_u 10",
        "execute unless dimension minecraft:overworld run return run %s"
        % say_sys("@s", "扫罗", "只能在主世界的战线或灰烬林使用十字军旧勋章。", ui.WARN),
        "execute unless biome ~ ~ ~ #rpg:bossgen/saul_biomes run return run %s"
        % say_sys("@s", "扫罗", "旧勋章毫无反应——需在战线或灰烬林的平地使用。", ui.WARN),
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["item"]),
        "scoreboard players set #req_lair %s 0" % O,
        "scoreboard players set #req_item %s 1" % O,
        "function %s" % X("b/saul/request"),
        "execute unless score #req_ok %s matches 1..2 run return 0" % O,
        "clear @s minecraft:iron_nugget[minecraft:custom_data~{rpg_bg_medal:1b}] 1",
    ] + fx_lines("item_use", "saul", "item"))

    fn("saul/scan", [
        "scoreboard players set #saul_scan %s 0" % O,
        "execute unless score #daytime %s matches 12000..18000 run return 0" % O,
        "execute if score #st_saul %s matches 1.. run return 0" % O,
        "execute if score #cd_saul %s > #now %s run return 0" % (O, O),
        "execute as @a[scores={rpg_ob=100,rpg_sef=4..},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/saul_biomes run function %s"
        % X("saul/roll_player"),
    ])
    fn("saul/roll_player", [
        "execute if score #st_saul %s matches 1.. run return 0" % O,
        "execute if score @s rpg_bg_cd_saul > #now %s run return 0" % O,
        'execute unless predicate {condition:"minecraft:random_chance",chance:0.02} run return 0',
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["advent"]),
        "scoreboard players set #req_lair %s 0" % O,
        "scoreboard players set #req_item %s 0" % O,
        "function %s" % X("b/saul/request"),
    ])

    patch_fn(
        "events/bt/reward.mcfunction",
        "rpg:bossgen/item/crusader_medal",
        '# 首领调度：悬赏有概率给十字军旧勋章（add_bossgen.py）\n'
        'execute if predicate {condition:"minecraft:random_chance",chance:0.15} run loot give @s loot rpg:bossgen/item/crusader_medal\n',
        where="end",
    )

    import add_merchants as M
    medal_offer = M.offer(M.cost_badge(12), M.sell("rpg:bossgen/item/crusader_medal"), uses=1)
    for pillar in range(1, 8):
        rel = "merchant/spawn_travel_%d.mcfunction" % pillar
        patch_fn(
            rel,
            "rpg_bg_medal",
            '# 首领调度：迷途商人低概率带十字军旧勋章（add_bossgen.py）\n'
            'execute if predicate {condition:"minecraft:random_chance",chance:0.25} run data modify entity @e[type=minecraft:villager,tag=rpg.mer.new,limit=1] Offers.Recipes append value %s\n'
            % medal_offer,
            where="tag @e[type=minecraft:villager,tag=rpg.mer.new] remove rpg.mer.new",
        )


# ============================================================================ 步 2：异端值、圣卫追猎（事件 7）与审判传票
def build_heresy_and_hunt():
    for d in (1, 2, 3, 5):
        fn("heresy/add_%d" % d, [
            "scoreboard players add @s rpg_heresy %d" % d,
            "function %s" % X("heresy/sync"),
        ])
    for d in (3, 5):
        fn("heresy/sub_%d" % d, [
            "scoreboard players remove @s rpg_heresy %d" % d,
            "execute if score @s rpg_heresy matches ..-1 run scoreboard players set @s rpg_heresy 0",
            "function %s" % X("heresy/sync"),
        ])
    fn("heresy/clear", [
        "scoreboard players set @s rpg_heresy 0",
        "function %s" % X("heresy/sync"),
    ])
    fn("heresy/sync", [
        "execute if score @s rpg_heresy matches ..-1 run scoreboard players set @s rpg_heresy 0",
        "scoreboard players set #hlv %s 0" % O,
        "execute if score @s rpg_heresy matches 5..19 run scoreboard players set #hlv %s 1" % O,
        "execute if score @s rpg_heresy matches 20.. run scoreboard players set #hlv %s 2" % O,
        "scoreboard players add @s rpg_heresy_lv 0",
        "execute if score #hlv %s = @s rpg_heresy_lv run return 0" % O,
        "scoreboard players operation @s rpg_heresy_lv = #hlv %s" % O,
        "execute if score #hlv %s matches 0 run %s" % (O, say_sys("@s", "教廷", "你的异端值已消退（无）。", ui.HOLY)),
        "execute if score #hlv %s matches 1 run %s" % (O, say_sys("@s", "教廷", "教廷注意到了你的行迹（被注意）。", ui.HOLY)),
        "execute if score #hlv %s matches 2 run %s" % (O, say_sys("@s", "教廷", "你已被圣殿列入火刑通缉名单（被通缉）。", ui.WARN)),
    ] + fx_lines("state", "hunt", "advent", n_score="#hlv %s" % O))

    wj(os.path.join(ADV, "bossgen", "kill_hg.json"), {
        "criteria": {
            "kill": {
                "trigger": "minecraft:player_killed_entity",
                "conditions": {
                    "entity": [{
                        "condition": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {"nbt": '{Tags:["rpg.hg"]}'},
                    }]
                },
            }
        },
        "rewards": {"function": X("heresy/on_kill_hg")},
    })
    fn("heresy/on_kill_hg", [
        "advancement revoke @s only rpg:bossgen/kill_hg",
        "function %s" % X("heresy/add_1"),
    ])

    patch_fn(
        "pact/up_done.mcfunction",
        X("heresy/add_2"),
        "# 首领调度：深契异端值 +2（add_bossgen.py）\n"
        "execute if score @s rpg_pact_lv matches 2.. run function %s\n" % X("heresy/add_2"),
        where="end",
    )

    fn("heresy/check_advent_witness", [
        "execute unless dimension minecraft:overworld run return 0",
        "execute unless entity @e[type=minecraft:villager,tag=rpg.tnpc,distance=..32] run return 0",
        "scoreboard players set #cw %s 0" % O,
        "execute if entity @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=10},distance=..130] run scoreboard players set #cw %s 1" % O,
        "execute if entity @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=20},distance=..130] run scoreboard players set #cw %s 1" % O,
        "execute if score #cw %s matches 1 run function %s" % (O, X("heresy/add_3")),
    ])
    patch_fn(
        "taint/advent.mcfunction",
        X("heresy/check_advent_witness"),
        "# 首领调度：教廷城镇 NPC 撞见降临，异端值 +3（add_bossgen.py）\n"
        "execute at @s run function %s\n" % X("heresy/check_advent_witness"),
        where="end",
    )
    patch_fn(
        "pope_fight/stage2_enter.mcfunction",
        X("heresy/add_5"),
        "# 首领调度：打赢教皇战圣卫战，异端值 +5（add_bossgen.py）\n"
        "execute at @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] as @a[distance=..48,gamemode=!spectator] run function %s\n"
        % X("heresy/add_5"),
        where="end",
    )

    # 旅程页：异端值行
    patch_fn(
        "events/jr/open.mcfunction",
        "v.heresy",
        'scoreboard players add @s rpg_heresy 0\n'
        'execute store result storage rpg:events v.heresy int 1 run scoreboard players get @s rpg_heresy\n'
        'data modify storage rpg:events v.heresy_lv set value "无"\n'
        'execute if score @s rpg_heresy matches 5..19 run data modify storage rpg:events v.heresy_lv set value "被注意"\n'
        'execute if score @s rpg_heresy matches 20.. run data modify storage rpg:events v.heresy_lv set value "被通缉"\n',
        where="function rpg:events/jr/body with storage rpg:events v",
    )
    heresy_row = (
        "$data modify storage rpg:panel ui.body append value "
        + J({
            "text": "",
            "extra": [
                seg("异端值　", ui.BROADCAST_BODY, True),
                seg("$(heresy)", ui.BROADCAST_NAME, True),
                seg("（$(heresy_lv)）\n\n", ui.HOLY),
            ],
        })
        + "\n"
    )
    patch_fn(
        "events/jr/body.mcfunction",
        "$(heresy)",
        heresy_row,
        where='data modify storage rpg:panel ui.body append value {"text":"","extra":[{"text":"今日悬赏',
    )

    summons_lore = [
        [seg("盖有圣城教廷铅印的异端传票，字迹冷硬如铁。", ui.GRAY)],
        [seg("在圣城大教堂门前长按使用，接受教皇的异端审判。", ui.MUTED)],
    ]
    make_loot_item(
        os.path.join(LOOT, "bossgen", "item", "summons.json"),
        "minecraft:paper", "[教廷]", "审判传票", ui.HOLY,
        summons_lore, {"rpg_bg_id": "summons", "rpg_bg_summons": True},
        max_stack=1, glint=True, consumable=True, rarity="epic",
    )
    fn("give/summons", ["loot give @s loot rpg:bossgen/item/summons"])

    # 世界事件 7（圣卫追猎）& 8（火刑审判）接入 events/*
    s_roll = read_fn("events/roll.mcfunction")
    if "random value 1..8" not in s_roll:
        s_roll = re.sub(r"random value 1\.\.\d+", "random value 1..8", s_roll)
        write_fn("events/roll.mcfunction", s_roll)

    patch_fn(
        "events/try.mcfunction",
        "#k rpg_ev 7",
        "execute if score #r rpg_ev matches 7 if score @s rpg_heresy matches 5.. if score @s rpg_sef matches 1.. unless score @s rpg_bg_cd_hunt > #now rpg_bg run scoreboard players set #k rpg_ev 7\n"
        "execute if score #r rpg_ev matches 8 if score @s rpg_heresy matches 20.. if score @s rpg_sef matches 3.. unless score @s rpg_bg_cd_jacques > #now rpg_bg run scoreboard players set #k rpg_ev 8\n",
        where="execute if score #k rpg_ev matches 1 run return run",
    )
    patch_fn(
        "events/try.mcfunction",
        X("hunt/ev_start"),
        "execute if score #k rpg_ev matches 7 run return run function %s\n"
        "execute if score #k rpg_ev matches 8 run return run function %s\n" % (X("hunt/ev_start"), X("jacques/ev_start")),
        where="end",
    )
    patch_fn(
        "events/run.mcfunction",
        X("hunt/ev_sec"),
        "execute if score #ev rpg_ev matches 7 run function %s\n"
        "execute if score #ev rpg_ev matches 8 run function %s\n" % (X("hunt/ev_sec"), X("jacques/ev_sec")),
        where="execute if score #ev rpg_ev matches 1.. if score #left",
    )
    patch_fn(
        "events/end.mcfunction",
        X("hunt/ev_stop"),
        "execute if score #ev rpg_ev matches 7 run function %s\n"
        "execute if score #ev rpg_ev matches 8 run function %s\n" % (X("hunt/ev_stop"), X("jacques/ev_stop")),
        where="scoreboard players set #ev rpg_ev 0",
    )

    fn("hunt/ev_start", [
        "function rpg:events/place_near",
        "scoreboard players set #ev rpg_ev 7",
        "scoreboard players operation #end rpg_ev = #now rpg_ev",
        "scoreboard players add #end rpg_ev 4200",
        'data modify storage rpg:events cur.n set value "圣卫追猎"',
        "execute store result storage rpg:events cur.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] Pos[0]",
        "execute store result storage rpg:events cur.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] Pos[2]",
        "scoreboard players operation #h_hunt %s = @s rpg_bg_id" % O,
        "scoreboard players set #hunt_st %s 1" % O,
        "scoreboard players set #hunt_el %s 0" % O,
        "scoreboard players set #hunt_tm %s 30" % O,
        "execute if score #omen_ov %s matches 1.. run scoreboard players operation #hunt_tm %s = #omen_ov %s" % (O, O, O),
        "scoreboard players operation @s rpg_bg_cd_hunt = #now %s" % O,
        "scoreboard players add @s rpg_bg_cd_hunt %d" % (2 * DAY),
        "title @s actionbar %s" % ui.row(seg("教廷的人在找你", ui.HOLY, True)),
        say_sys("@a[distance=..64]", "事件" + ui.TAG_JOIN + "圣卫追猎", "远处传来低沉的三声钟响——圣卫追猎队正在逼近。", ui.HOLY),
    ] + fx_lines("omen_start", "hunt", "event"))

    fn("hunt/ev_sec", [
        "execute if score #hunt_st %s matches 1 run return run function %s" % (O, X("hunt/omen_sec")),
        "execute if score #hunt_st %s matches 2 run return run function %s" % (O, X("hunt/chase_sec")),
    ])
    fn("hunt/omen_sec", [
        "scoreboard players add #hunt_el %s 20" % O,
        "execute as @a if score @s rpg_bg_id = #h_hunt %s at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] run function %s"
        % (O, X("hunt/omen_fx")),
        "scoreboard players remove #hunt_tm %s 1" % O,
        "execute if score #hunt_tm %s matches 5 as @a if score @s rpg_bg_id = #h_hunt %s at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] run function %s"
        % (O, O, X("hunt/announce_fx")),
        "execute if score #hunt_tm %s matches ..0 run function %s" % (O, X("hunt/spawn")),
    ])
    fn("hunt/omen_fx", fx_lines("omen_tick", "hunt", "event", t_score="#hunt_el %s" % O))
    fn("hunt/announce_fx", fx_lines("announce", "hunt", "event"))

    fn("hunt/spawn", [
        "execute as @a if score @s rpg_bg_id = #h_hunt %s at @s run tp @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] ~4 ~ ~4" % O,
        "execute at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] positioned over motion_blocking_no_leaves run function %s" % X("hunt/spawn_at"),
        "scoreboard players set #hunt_st %s 2" % O,
        "scoreboard players set #hunt_tm %s 180" % O,
    ])
    hunter_name = J(ui.row_value(seg("追猎官", ui.HOLY, True)))
    fn("hunt/spawn_at", fx_lines("spawn", "hunt", "event") + [
        "execute positioned ~2 ~ ~ run function rpg:tower_guard/summon",
        "execute positioned ~-2 ~ ~ run function rpg:royal_guard/summon",
        "execute positioned ~ ~ ~2 run function rpg:end_illager/summon",
        "tag @e[type=minecraft:vindicator,tag=rpg.hg,distance=..8] add rpg.bg.hunt",
        "function rpg:royal_guard/summon",
        "tag @e[type=minecraft:vindicator,tag=rpg.rg,tag=!rpg.bg.hunt,distance=..4,limit=1,sort=nearest] add rpg.bg.hunter",
        "tag @e[type=minecraft:vindicator,tag=rpg.bg.hunter] add rpg.bg.hunt",
        "attribute @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] minecraft:max_health base set 480",
        "data merge entity @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] {Health:480f,CustomName:%s,CustomNameVisible:1b}" % hunter_name,
        "bossbar set rpg:bossgen_hunter max 480",
        "bossbar set rpg:bossgen_hunter value 480",
        "bossbar set rpg:bossgen_hunter visible true",
        say_sys("@a[distance=..64]", "圣卫追猎", "追猎官与三名圣卫落地了！击败追猎官或逃出 96 格即可脱身。", ui.HOLY),
    ])

    fn("hunt/chase_sec", [
        "execute unless entity @e[type=minecraft:vindicator,tag=rpg.bg.hunter] run return run function %s" % X("hunt/win_fallback"),
        "execute store result score #hhp %s run data get entity @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] Health 1" % O,
        "execute store result bossbar rpg:bossgen_hunter value run scoreboard players get #hhp %s" % O,
        "execute at @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] run bossbar set rpg:bossgen_hunter players @a[distance=..48]",
        "scoreboard players set #hnear %s 0" % O,
        "execute at @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] as @a[distance=..96,gamemode=!spectator] if score @s rpg_bg_id = #h_hunt %s run scoreboard players set #hnear %s 1"
        % (O, O),
        "execute if score #hnear %s matches 0 run return run function %s" % (O, X("hunt/escape")),
        "scoreboard players remove #hunt_tm %s 1" % O,
        "execute if score #hunt_tm %s matches ..0 run return run function %s" % (O, X("hunt/escape")),
    ])

    wj(os.path.join(ADV, "bossgen", "kill_hunter.json"), {
        "criteria": {
            "kill": {
                "trigger": "minecraft:player_killed_entity",
                "conditions": {
                    "entity": [{
                        "condition": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {"nbt": '{Tags:["rpg.bg.hunter"]}'},
                    }]
                },
            }
        },
        "rewards": {"function": X("hunt/on_kill_hunter")},
    })
    fn("hunt/on_kill_hunter", [
        "advancement revoke @s only rpg:bossgen/kill_hunter",
        "scoreboard players set #hunt_won %s 1" % O,
        "loot give @s loot rpg:bossgen/item/summons",
        "loot give @s loot rpg:elite/badge",
        "loot give @s loot rpg:elite/badge",
        "function %s" % X("heresy/sub_3"),
        say_sys("@s", "圣卫追猎", "追猎官倒下了！你拾起了一张审判传票、精英徽记 ×2（异端值 −3）。", ui.HOLY),
        "function rpg:events/end",
    ])
    fn("hunt/win_fallback", [
        "execute if score #hunt_won %s matches 1 run return run function rpg:events/end" % O,
        "execute as @a if score @s rpg_bg_id = #h_hunt %s run function %s" % (O, X("hunt/on_kill_hunter")),
        "function rpg:events/end",
    ])
    fn("hunt/escape", [
        "execute at @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] run function %s" % X("hunt/retreat_fx"),
        "execute as @a if score @s rpg_bg_id = #h_hunt %s run %s"
        % (O, say_sys("@s", "圣卫追猎", "追猎队撤走了，但教廷仍未忘记你的名字（异端值不变）。", ui.HOLY)),
        "function rpg:events/end",
    ])
    fn("hunt/retreat_fx", fx_lines("retreat", "hunt", "event"))
    fn("hunt/ev_stop", [
        "scoreboard players set #hunt_st %s 0" % O,
        "scoreboard players set #hunt_won %s 0" % O,
        "bossbar set rpg:bossgen_hunter visible false",
        "bossbar set rpg:bossgen_hunter players",
        "execute as @e[type=minecraft:vindicator,tag=rpg.bg.hunt,tag=rpg.tg] run function rpg:tower_guard/ai/remove",
        "execute as @e[type=minecraft:vindicator,tag=rpg.bg.hunt,tag=rpg.rg] run function rpg:royal_guard/ai/remove",
        "execute as @e[type=minecraft:vindicator,tag=rpg.bg.hunt,tag=rpg.ei] run function rpg:end_illager/ai/remove",
        "kill @e[tag=rpg.bg.hunt]",
        "execute at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]",
    ])


# ============================================================================ 步 3：圣殿大团长雅克（含独立圣殿前哨）
def build_jacques():
    meta = load_struct_meta()
    wj(os.path.join(TAGS, "worldgen", "biome", "bossgen", "outpost_biomes.json"), {
        "values": ["rpg:stone_forest", "rpg:wildfield", "rpg:snowfield", "rpg:geyser_taiga", "rpg:ashwood"],
    })
    fn("jacques/lair_scan", [
        "execute unless score #daytime %s matches 13000..23000 run return 0" % O,
        "execute if score #st_jacques %s matches 1.. run return 0" % O,
        "execute if score #fight rpg_jq matches 1 run return 0" % (),
        "execute if score #cd_jacques %s > #now %s run return 0" % (O, O),
        "execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=21..22}] at @s run function %s"
        % X("jacques/lair_check_at"),
        "execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.bg.outpost] at @s run function %s"
        % X("jacques/lair_check_outpost"),
    ])
    fn("jacques/lair_check_at", [
        "execute if score #st_jacques %s matches 1.. run return 0" % O,
        "execute as @a[distance=..24,scores={rpg_ob=100},gamemode=!spectator,limit=1,sort=nearest] run function %s"
        % X("jacques/lair_check_player"),
    ])
    fn("jacques/lair_check_outpost", [
        "execute if score #st_jacques %s matches 1.. run return 0" % O,
        "execute as @a[distance=..28,scores={rpg_ob=100},gamemode=!spectator,limit=1,sort=nearest] run function %s"
        % X("jacques/lair_check_player"),
    ])

    # 独立新增圣殿前哨（Coignawen Castle，保留原 21/22 号孤堡；延迟在已加载区块选址，绝不 forceload）
    fn("jacques/outpost_scan_place", [
        "execute if score #outpost_built %s matches 1.. run return 0" % O,
        "execute if score #bq_st %s matches 1.. run return 0" % O,
        "execute as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/outpost_biomes run function %s"
        % X("jacques/outpost_try_place"),
    ])
    fn("jacques/outpost_try_place", [
        "execute if score #outpost_built %s matches 1.. run return 0" % O,
        "execute positioned 0 ~ 0 if entity @s[distance=..256] run return 0",
        "scoreboard players set #chk_lair %s 0" % O,
        "function %s" % X("flat/find"),
        "execute if score #fok %s matches 0 run return 0" % O,
        "execute at @e[type=minecraft:marker,tag=rpg.bg.drop.new,limit=1] run function %s" % X("jacques/outpost_place_here"),
        "kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]",
    ])
    opl = []
    if has_struct("lone_fort_outpost") and "lone_fort_outpost" in meta:
        om = meta["lone_fort_outpost"]
        sx, _sy, sz = om["size"]
        lift = om["lift"]
        ox, oy, oz = -(sx // 2), -lift, -(sz // 2)
        anc = om.get("anchors") or {}
        cx, cy, cz = anc.get("courtyard", [sx // 2, lift + 1, sz // 2])
        gx, gy, gz = anc.get("gate", [sx - 4, lift + 1, sz // 2])
        opl += [
            "scoreboard players set #place_ok %s 0" % O,
        ] + corner_loaded_guards(ox, oz, sx, sz) + [
            "kill @e[type=minecraft:marker,tag=rpg.bg.outpost]",
            "kill @e[type=minecraft:marker,tag=rpg.bg.outpost.gate]",
            "place template rpg:bossgen/lone_fort_outpost ~%d ~%d ~%d none none 1 0" % (ox, oy, oz),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.outpost"]}' % (ox + cx, oy + cy, oz + cz),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.outpost.gate"]}' % (ox + gx, oy + gy, oz + gz),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.tmp_orig"]}' % (ox, oy, oz),
            "execute store result score #out_x %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.outpost,limit=1] Pos[0]" % O,
            "execute store result score #out_y %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.outpost,limit=1] Pos[1]" % O,
            "execute store result score #out_z %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.outpost,limit=1] Pos[2]" % O,
            "execute store result storage rpg:bossgen q.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[0]",
            "execute store result storage rpg:bossgen q.y int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[1]",
            "execute store result storage rpg:bossgen q.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[2]",
            "kill @e[type=minecraft:marker,tag=rpg.bg.tmp_orig]",
            "scoreboard players set #bq_k %s %d" % (O, SKIRT_KEY_ID.get("lone_fort_outpost", 0)),
            "scoreboard players set #bq_i %s 0" % O,
            "scoreboard players set #bq_n %s %d" % (O, SKIRT_BATCHES.get("lone_fort_outpost", 0)),
            "scoreboard players set #bq_st %s %d" % (O, 2 if SKIRT_BATCHES.get("lone_fort_outpost", 0) > 0 else 0),
            "execute if score #bq_st %s matches 2 run schedule function %s 1t" % (O, X("q/tick")),
            "scoreboard players set #outpost_built %s 1" % O,
            "scoreboard players set #place_ok %s 1" % O,
            say_sys("@a[distance=..128]", "圣殿前哨", "远方山丘上矗立着一座圣殿骑士团前哨要塞。", ui.WARN),
        ]
    else:
        opl += [
            "kill @e[type=minecraft:marker,tag=rpg.bg.outpost]",
            'summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.outpost"]}',
            "scoreboard players set #outpost_built %s 1" % O,
        ]
    fn("jacques/outpost_place_here", opl)
    fn("jacques/lair_check_player", [
        "scoreboard players set #jok %s 0" % O,
        "execute if score @s rpg_heresy matches 10.. run scoreboard players set #jok %s 1" % O,
        "execute if items entity @s container.* minecraft:paper[minecraft:custom_data~{rpg_bg_summons:1b}] run scoreboard players set #jok %s 1" % O,
        "execute if items entity @s weapon.offhand minecraft:paper[minecraft:custom_data~{rpg_bg_summons:1b}] run scoreboard players set #jok %s 1" % O,
        "execute if score #jok %s matches 0 run return 0" % O,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["lair"]),
        "scoreboard players set #req_lair %s 1" % O,
        "scoreboard players set #req_item %s 0" % O,
        "scoreboard players set #req_at_mark %s 1" % O,
        "function %s" % X("b/jacques/request"),
        "execute unless score #req_ok %s matches 1 run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]" % O,
    ])

    fn("jacques/ev_start", [
        "function rpg:events/place_near",
        "scoreboard players set #ev rpg_ev 8",
        "scoreboard players operation #end rpg_ev = #now rpg_ev",
        "scoreboard players add #end rpg_ev 2400",
        'data modify storage rpg:events cur.n set value "火刑审判"',
        "execute store result storage rpg:events cur.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] Pos[0]",
        "execute store result storage rpg:events cur.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] Pos[2]",
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["event"]),
        "scoreboard players set #req_lair %s 0" % O,
        "scoreboard players set #req_item %s 0" % O,
        "function %s" % X("b/jacques/request"),
    ])
    fn("jacques/ev_sec", [
        "execute if score #st_jacques %s matches 0 unless score #fight rpg_jq matches 1 run function rpg:events/end" % O,
    ])
    fn("jacques/ev_stop", [])

    fn("jacques/spawn_escort", [
        "execute positioned ~4 ~ ~ run function rpg:holy_guard/summon",
        "execute positioned ~-4 ~ ~ run function rpg:holy_guard/summon",
        "tag @e[type=minecraft:vindicator,tag=rpg.hg,distance=..8] add rpg.bg.jac_escort",
    ])
    fn("jacques/clear_escort", [
        "execute as @e[type=minecraft:vindicator,tag=rpg.bg.jac_escort,tag=rpg.tg] run function rpg:tower_guard/ai/remove",
        "execute as @e[type=minecraft:vindicator,tag=rpg.bg.jac_escort,tag=rpg.rg] run function rpg:royal_guard/ai/remove",
        "execute as @e[type=minecraft:vindicator,tag=rpg.bg.jac_escort,tag=rpg.ei] run function rpg:end_illager/ai/remove",
        "kill @e[tag=rpg.bg.jac_escort]",
    ])

    write_fn(
        "jacques_ally/reward.mcfunction",
        "# 雅克战胜利（at 战场中心）：首杀必掉圣殿誓约，重复击杀 10% 掉落（add_bossgen.py）\n"
        "execute as @a[distance=..48,gamemode=!spectator,scores={rpg_bk_jacques=1}] run function rpg:jacques_ally/reward_one\n"
        'execute as @a[distance=..48,gamemode=!spectator,scores={rpg_bk_jacques=2..}] if predicate {condition:"minecraft:random_chance",chance:0.1} run function rpg:jacques_ally/reward_one\n',
    )


# ============================================================================ 步 4：大教堂地块、教皇与篡夺者
def build_cathedral_pope_usurper():
    meta = load_struct_meta()
    hook_rpg_tag("town_built", X("cathedral/on_town_built"))
    fn("cathedral/on_town_built", [
        "execute unless score #built rpg_tw matches 10 run return 0",
        "execute if score #cath_built %s matches 1 run return 0" % O,
        "scoreboard players operation #cath_tx %s = #x10 rpg_tw" % O,
        "scoreboard players operation #cath_tz %s = #z10 rpg_tw" % O,
        "scoreboard players remove #cath_tx %s 160" % O,
        "scoreboard players remove #cath_tz %s 120" % O,
        "scoreboard players set #cath_pending %s 1" % O,
        "function %s" % X("cathedral/try_pending"),
    ])
    fn("cathedral/try_pending", [
        "execute if score #cath_built %s matches 1 run return 0" % O,
        "execute unless score #cath_pending %s matches 1 run return 0" % O,
        "execute store result storage rpg:bossgen cath.x int 1 run scoreboard players get #cath_tx %s" % O,
        "execute store result storage rpg:bossgen cath.z int 1 run scoreboard players get #cath_tz %s" % O,
        "function %s with storage rpg:bossgen cath" % X("cathedral/place_macro"),
    ])
    fn("cathedral/place_macro", [
        "$execute in minecraft:overworld positioned $(x) 100 $(z) if loaded ~ ~ ~ positioned over motion_blocking_no_leaves run function %s"
        % X("cathedral/place_here"),
    ])

    place_lines = ["scoreboard players set #place_ok %s 0" % O]
    if has_struct("cathedral") and "cathedral" in meta:
        cm = meta["cathedral"]
        sx, _sy, sz = cm["size"]
        lift = cm["lift"]
        anc = cm.get("anchors") or {}
        ax, ay, az = anc.get("arena", [sx // 2, lift + 3, sz // 2])
        dx, dy, dz = anc.get("door", [sx // 2, lift + 3, sz - 6])
        ex, ey, ez = anc.get("exit", [sx // 2, lift + 3, sz - 2])
        tx, ty, tz = anc.get("seat", [sx // 2, lift + 4, 29])
        bx, by, bz = anc.get("bell", [sx // 2, 84, sz // 2])
        ox, oy, oz = -ax, -lift, -az
        place_lines += corner_loaded_guards(ox, oz, sx, sz) + [
            "kill @e[type=minecraft:marker,tag=rpg.bg.cathedral]",
            "kill @e[type=minecraft:marker,tag=rpg.bg.cathedral.door]",
            "kill @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit]",
            "kill @e[type=minecraft:marker,tag=rpg.bg.cathedral.seat]",
            "kill @e[type=minecraft:marker,tag=rpg.bg.cathedral.bell]",
            "place template rpg:bossgen/cathedral ~%d ~%d ~%d none none 1 0" % (ox, oy, oz),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.cathedral"]}' % (ox + ax, oy + ay, oz + az),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.cathedral.door"]}' % (ox + dx, oy + dy, oz + dz),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.cathedral.exit"]}' % (ox + ex, oy + ey, oz + ez),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.cathedral.seat"]}' % (ox + tx, oy + ty, oz + tz),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.cathedral.bell"]}' % (ox + bx, oy + by, oz + bz),
            'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.tmp_orig"]}' % (ox, oy, oz),
            "execute store result score #cath_x %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[0]" % O,
            "execute store result score #cath_y %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[1]" % O,
            "execute store result score #cath_z %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[2]" % O,
            "execute store result storage rpg:bossgen q.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[0]",
            "execute store result storage rpg:bossgen q.y int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[1]",
            "execute store result storage rpg:bossgen q.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[2]",
            "kill @e[type=minecraft:marker,tag=rpg.bg.tmp_orig]",
            "scoreboard players set #bq_k %s %d" % (O, SKIRT_KEY_ID.get("cathedral", 0)),
            "scoreboard players set #bq_i %s 0" % O,
            "scoreboard players set #bq_n %s %d" % (O, SKIRT_BATCHES.get("cathedral", 0)),
            "scoreboard players set #bq_st %s %d" % (O, 2 if SKIRT_BATCHES.get("cathedral", 0) > 0 else 0),
            "execute if score #bq_st %s matches 2 run schedule function %s 1t" % (O, X("q/tick")),
            "scoreboard players set #cath_built %s 1" % O,
            "scoreboard players set #cath_pending %s 0" % O,
            "scoreboard players set #place_ok %s 1" % O,
            say_sys("@a[distance=..256]", "圣城大教堂", "圣城教廷领的大教堂已落成。", ui.HOLY),
        ]
    else:
        place_lines += [
            "kill @e[type=minecraft:marker,tag=rpg.bg.cathedral]",
            'summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.cathedral"]}',
            "execute store result score #cath_x %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[0]" % O,
            "execute store result score #cath_y %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[1]" % O,
            "execute store result score #cath_z %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] Pos[2]" % O,
            "fill ~-6 ~-1 ~-6 ~6 ~-1 ~6 minecraft:polished_deepslate",
            "fill ~-5 ~-1 ~-5 ~5 ~-1 ~5 minecraft:quartz_block",
            "fill ~-6 ~ ~-6 ~6 ~4 ~6 minecraft:air",
            "setblock ~ ~ ~ minecraft:gold_block",
            "scoreboard players set #bq_r %s 6" % O,
            "execute store result storage rpg:bossgen q.x int 1 run scoreboard players get #cath_x %s" % O,
            "execute store result storage rpg:bossgen q.y int 1 run scoreboard players get #cath_y %s" % O,
            "execute store result storage rpg:bossgen q.z int 1 run scoreboard players get #cath_z %s" % O,
            "execute store result storage rpg:bossgen q.r int 1 run scoreboard players get #bq_r %s" % O,
            "scoreboard players operation #bq_y %s = #cath_y %s" % (O, O),
            "scoreboard players set #bq_d %s 0" % O,
            "scoreboard players set #bq_st %s 1" % O,
            "schedule function %s 1t" % X("q/tick"),
            "scoreboard players set #cath_built %s 1" % O,
            "scoreboard players set #cath_pending %s 0" % O,
            "scoreboard players set #place_ok %s 1" % O,
            say_sys("@a[distance=..256]", "圣城大教堂", "圣城教廷领的大教堂地块已落成。", ui.HOLY),
        ]
    fn("cathedral/place_here", place_lines)

    case7_lore = [
        [seg("七宗罪七位领主全部结案的驱魔卷宗。", ui.GRAY)],
        [seg("携卷走入圣城大教堂，教皇将以「接见」之礼迎战。", ui.MUTED)],
    ]
    make_loot_item(
        os.path.join(LOOT, "bossgen", "item", "seven_pillars_dossier.json"),
        "minecraft:book", "[档案]", "七柱结案记录", ui.HOLY_DARK,
        case7_lore, {"rpg_bg_id": "seven_pillars_dossier", "rpg_bg_case7": True},
        max_stack=1, glint=True, consumable=True, rarity="epic",
    )
    fn("give/case7", ["loot give @s loot rpg:bossgen/item/seven_pillars_dossier"])

    ring_lore = [
        [seg("封印三位不同领主后凝聚的指环残片，刻有七十二柱印记。", ui.GRAY)],
        [seg("在圣城大教堂长按使用，即使非圣座空缺期也可引出篡夺者。", ui.MUTED)],
    ]
    make_loot_item(
        os.path.join(LOOT, "bossgen", "item", "solomon_ring_shard.json"),
        "minecraft:gold_nugget", "[传说]", "所罗门指环残片", ui.tier_colour("legend"),
        ring_lore, {"rpg_bg_id": "solomon_ring_shard", "rpg_bg_ring": True},
        max_stack=1, glint=True, consumable=True, rarity="epic",
    )
    fn("give/solomon_ring", ["loot give @s loot rpg:bossgen/item/solomon_ring_shard"])

    # 驱魔裁决统一记账：七柱结案 + 指环残片 + 七罪余烬（步 6）+ 王座首胜（步 6）+ 领主原质首杀（步 7）
    for p in ui.PILLARS:
        n = p["n"]
        slug = p["slug"]
        who = p["who"]
        bit = 1 << (n - 1)
        fn("verdict/any_%d" % n, [
            "# 步 6：每位领主被亲手驱魔一次（任意裁决）掉一枚该柱七罪余烬",
            "loot give @s loot rpg:bossgen/ember/%s" % slug,
            "# 步 7：七罪领主接入原质首杀（阅历 +40，不给技能点）",
            "function rpg:sephira/boss/cr_lord%d" % n,
            "# 步 6：王座首胜额外一份专属锻造材料",
            "execute if score #vd_throne %s matches 1 unless entity @s[tag=rpg.bg.thw.%d] run function %s" % (O, n, X("throne/first_win_%d" % n)),
            "# 步 4：七柱结案记账",
            "execute if entity @s[tag=rpg.bg.ex.%d] run return 0" % n,
            "tag @s add rpg.bg.ex.%d" % n,
            "scoreboard players add @s rpg_bg_exm %d" % bit,
            "scoreboard players add @s rpg_bg_exc 1",
            "execute if score @s rpg_bg_exc matches 7 unless entity @s[tag=rpg.bg.case7] run function %s" % X("verdict/grant_case7"),
        ])
        fn("verdict/seal_%d" % n, [
            "function %s" % X("verdict/any_%d" % n),
            "execute if entity @s[tag=rpg.bg.sl.%d] run return 0" % n,
            "tag @s add rpg.bg.sl.%d" % n,
            "scoreboard players add @s rpg_bg_slm %d" % bit,
            "scoreboard players add @s rpg_bg_slc 1",
            "execute if score @s rpg_bg_slc matches 3.. unless entity @s[tag=rpg.bg.got_ring] run function %s" % X("verdict/grant_ring"),
        ])
        fn("throne/first_win_%d" % n, [
            "tag @s add rpg.bg.thw.%d" % n,
            "loot give @s loot rpg:world/sin_shard_%d" % n,
            "loot give @s loot rpg:world/sin_shard_%d" % n,
            "loot give @s loot rpg:world/sin_shard_%d" % n,
            "loot give @s loot rpg:world/sin_shard_%d" % n,
            "loot give @s loot rpg:world/currency",
            "loot give @s loot rpg:world/currency",
            "loot give @s loot rpg:world/currency",
            "loot give @s loot rpg:world/currency",
            say_sys("@s", who, "王座首胜加成：罪印碎片 ×4、货币 ×4。", p["lit"]),
        ])

    fn("verdict/grant_case7", [
        "tag @s add rpg.bg.case7",
        "loot give @s loot rpg:bossgen/item/seven_pillars_dossier",
        say_sys("@s", "档案", "七位罪业领主均已结案！你获得了【七柱结案记录】，可前往圣城大教堂面见教皇。", ui.HOLY_DARK),
    ])
    fn("verdict/grant_ring", [
        "tag @s add rpg.bg.got_ring",
        "loot give @s loot rpg:bossgen/item/solomon_ring_shard",
        say_sys("@s", "圣座", "你已亲手封印三位不同领主，获得了【所罗门指环残片】。", ui.RITUAL),
    ])

    disp_any = [
        "scoreboard players set #vd_throne %s 0" % O,
        "execute if entity @s[tag=rpg.bg.throne_lord] run scoreboard players set #vd_throne %s 1" % O,
    ]
    disp_seal = list(disp_any)
    for n in range(1, 8):
        disp_any.append("execute if score @s rpg_dm_lord matches %d as @a[tag=rpg.bg.vp] run function %s" % (n, X("verdict/any_%d" % n)))
        disp_seal.append("execute if score @s rpg_dm_lord matches %d as @a[tag=rpg.bg.vp] run function %s" % (n, X("verdict/seal_%d" % n)))
    fn("verdict/dispatch_any", disp_any + ["tag @a remove rpg.bg.vp"])
    fn("verdict/dispatch_seal", disp_seal + ["tag @a remove rpg.bg.vp"])

    patch_fn(
        "inquest/outcome/eliminate_drop.mcfunction",
        X("verdict/dispatch_any"),
        "# 首领调度：七柱结案、余烬与首杀记账（add_bossgen.py）\n"
        "tag @p[distance=..20] add rpg.bg.vp\n"
        "function %s\n" % X("verdict/dispatch_any"),
        where="function rpg:taint/demon_boom",
    )
    patch_fn(
        "inquest/outcome/pact_boss.mcfunction",
        X("verdict/dispatch_any"),
        "# 首领调度：七柱结案、余烬与首杀记账（add_bossgen.py）\n"
        "tag @a[tag=rpg.rite.chooser,distance=..14,limit=1] add rpg.bg.vp\n"
        "function %s\n" % X("verdict/dispatch_any"),
        where="\nkill @s",
        after=False,
    )
    patch_fn(
        "inquest/outcome/seal_boss.mcfunction",
        X("verdict/dispatch_seal"),
        "# 首领调度：七柱结案、余烬与封印指环记账（add_bossgen.py）\n"
        "tag @a[tag=rpg.rite.chooser,distance=..14,limit=1] add rpg.bg.vp\n"
        "function %s\n" % X("verdict/dispatch_seal"),
        where="\nkill @s",
        after=False,
    )
    patch_fn(
        "inquest/boss_success.mcfunction",
        X("verdict/dispatch_any"),
        "# 首领调度：七柱结案、余烬与首杀记账（add_bossgen.py）\n"
        "tag @a[tag=rpg.rite.chooser,distance=..14,limit=1] add rpg.bg.vp\n"
        "execute unless entity @a[tag=rpg.bg.vp] run tag @a[distance=..14,gamemode=!spectator] add rpg.bg.vp\n"
        "function %s\n" % X("verdict/dispatch_any"),
        where="\nkill @s",
        after=False,
    )

    wj(os.path.join(ADV, "bossgen", "use_summons.json"), {
        "criteria": {
            "use": {
                "trigger": "minecraft:using_item",
                "conditions": {"item": {"predicates": {"minecraft:custom_data": "{rpg_bg_summons:1b}"}}},
            }
        },
        "rewards": {"function": X("pope/use_summons")},
    })
    fn("cathedral/check_near", [
        "scoreboard players set #near_cath %s 0" % O,
        "execute if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.door,distance=..36] run scoreboard players set #near_cath %s 2" % O,
        "execute if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral,distance=..36] run scoreboard players set #near_cath %s 1" % O,
        "execute if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.seat,distance=..32] run scoreboard players set #near_cath %s 1" % O,
    ])
    fn("pope/use_summons", [
        "advancement revoke @s only rpg:bossgen/use_summons",
        "execute if score @s rpg_bg_u matches 1.. run return 0",
        "scoreboard players set @s rpg_bg_u 10",
        "execute unless dimension minecraft:overworld run return run %s"
        % say_sys("@s", "教廷", "审判传票只能在主世界的圣城大教堂门前使用。", ui.WARN),
        "function %s" % X("cathedral/check_near"),
        "execute if score #near_cath %s matches 0 run return run %s"
        % (O, say_sys("@s", "教廷", "需在圣城大教堂门前或殿内（36 格内）出示审判传票。", ui.WARN)),
        "execute if score #vacant %s matches 1 run return run %s"
        % (O, say_sys("@s", "教廷", "圣座此刻空缺，大教堂里坐着篡夺者，无人受理传票。", ui.RITUAL)),
        "execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["item"]),
        "scoreboard players set #req_lair %s 1" % O,
        "scoreboard players set #req_item %s 1" % O,
        "scoreboard players set #req_fxn %s 0" % O,
        "scoreboard players set #req_at_mark %s 1" % O,
        "function %s" % X("b/pope/request"),
        "execute unless score #req_ok %s matches 1..2 run return run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]" % O,
        "execute if score #near_cath %s matches 2 if score #req_ok %s matches 1 run %s"
        % (O, O, say_sys("@s", "圣城大教堂", "圣殿深处钟声已响——请沿主殿长廊走入十字厅迎战！", ui.HOLY)),
        "clear @s minecraft:paper[minecraft:custom_data~{rpg_bg_summons:1b}] 1",
    ] + fx_lines("item_use", "pope", "item"))

    wj(os.path.join(ADV, "bossgen", "use_case7.json"), {
        "criteria": {
            "use": {
                "trigger": "minecraft:using_item",
                "conditions": {"item": {"predicates": {"minecraft:custom_data": "{rpg_bg_case7:1b}"}}},
            }
        },
        "rewards": {"function": X("pope/use_case7")},
    })
    fn("pope/use_case7", [
        "advancement revoke @s only rpg:bossgen/use_case7",
        "execute if score @s rpg_bg_u matches 1.. run return 0",
        "scoreboard players set @s rpg_bg_u 10",
        "function %s" % X("cathedral/check_near"),
        "execute if score #near_cath %s matches 0 run return run %s"
        % (O, say_sys("@s", "教廷", "请携带七柱结案记录前往圣城大教堂门前或殿内。", ui.HOLY_DARK)),
        "execute if score #vacant %s matches 1 run return run %s"
        % (O, say_sys("@s", "教廷", "圣座此刻空缺，教皇不在座上。", ui.RITUAL)),
        "execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["lair"]),
        "scoreboard players set #req_lair %s 1" % O,
        "scoreboard players set #req_item %s 1" % O,
        "scoreboard players set #req_fxn %s 1" % O,
        "scoreboard players set #req_at_mark %s 1" % O,
        "function %s" % X("b/pope/request"),
        "execute unless score #req_ok %s matches 1..2 run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]" % O,
        "execute if score #near_cath %s matches 2 if score #req_ok %s matches 1 run %s"
        % (O, O, say_sys("@s", "圣城大教堂", "圣殿深处钟声已响——请沿主殿长廊走入十字厅面见教皇！", ui.HOLY)),
    ] + fx_lines("item_use", "pope", "lair", n_val=1))

    fn("cathedral/scan", [
        "execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] at @s run function %s"
        % X("cathedral/scan_at"),
        "execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.bg.cathedral.seat,limit=1] at @s run function %s"
        % X("cathedral/scan_at"),
    ])
    fn("cathedral/scan_at", [
        "execute if score #vacant %s matches 1 unless score #st_usurper %s matches 1.. unless score #fight rpg_ub matches 1 as @a[distance=..22,scores={rpg_ob=100,rpg_sef=6..},gamemode=!spectator,limit=1,sort=nearest] run return run function %s"
        % (O, O, X("usurper/lair_enter")),
        "execute if score #vacant %s matches 0 unless score #st_pope %s matches 1.. unless score #stage rpg_pf matches 1.. as @a[distance=..22,scores={rpg_ob=100},tag=rpg.bg.case7,gamemode=!spectator,limit=1,sort=nearest] run function %s"
        % (O, O, X("pope/lair_enter")),
    ])
    fn("pope/lair_enter", [
        "execute if score @s rpg_bg_cd_pope > #now %s run return 0" % O,
        "execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["lair"]),
        "scoreboard players set #req_lair %s 1" % O,
        "scoreboard players set #req_item %s 0" % O,
        "scoreboard players set #req_fxn %s 1" % O,
        "scoreboard players set #req_at_mark %s 1" % O,
        "function %s" % X("b/pope/request"),
        "execute unless score #req_ok %s matches 1 run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]" % O,
    ])
    fn("usurper/lair_enter", [
        "execute if score @s rpg_bg_cd_usurper > #now %s run return 0" % O,
        "execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["lair"]),
        "scoreboard players set #req_lair %s 1" % O,
        "scoreboard players set #req_item %s 0" % O,
        "scoreboard players set #req_at_mark %s 1" % O,
        "function %s" % X("b/usurper/request"),
        "execute unless score #req_ok %s matches 1 run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]" % O,
    ])

    wj(os.path.join(ADV, "bossgen", "use_ring.json"), {
        "criteria": {
            "use": {
                "trigger": "minecraft:using_item",
                "conditions": {"item": {"predicates": {"minecraft:custom_data": "{rpg_bg_ring:1b}"}}},
            }
        },
        "rewards": {"function": X("usurper/use_ring")},
    })
    fn("usurper/use_ring", [
        "advancement revoke @s only rpg:bossgen/use_ring",
        "execute if score @s rpg_bg_u matches 1.. run return 0",
        "scoreboard players set @s rpg_bg_u 10",
        "execute unless dimension minecraft:overworld run return run %s"
        % say_sys("@s", "篡夺者", "所罗门指环残片只能在主世界的圣城大教堂使用。", ui.WARN),
        "function %s" % X("cathedral/check_near"),
        "execute if score #near_cath %s matches 0 run return run %s"
        % (O, say_sys("@s", "篡夺者", "需在圣城大教堂门前或殿内（36 格内）举起所罗门指环残片。", ui.WARN)),
        "execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.bg.drop\",\"rpg.bg.drop.new\"]}",
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["item"]),
        "scoreboard players set #req_lair %s 1" % O,
        "scoreboard players set #req_item %s 1" % O,
        "scoreboard players set #req_at_mark %s 1" % O,
        "function %s" % X("b/usurper/request"),
        "execute unless score #req_ok %s matches 1..2 run return run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]" % O,
        "execute if score #near_cath %s matches 2 if score #req_ok %s matches 1 run %s"
        % (O, O, say_sys("@s", "篡夺者", "圣座深处法阵亮起——请沿主殿长廊走入十字厅！", ui.RITUAL)),
        "clear @s minecraft:gold_nugget[minecraft:custom_data~{rpg_bg_ring:1b}] 1",
    ] + fx_lines("item_use", "usurper", "item"))

    fn("usurper/vacancy_start", [
        "scoreboard players set #vacant %s 1" % O,
        "scoreboard players operation #vacant_end %s = #now %s" % (O, O),
        "scoreboard players add #vacant_end %s %d" % (O, VACANCY_TICKS),
        say_sys("@a", "圣座空缺", "教皇陨落，圣城大教堂进入为期 7 个游戏日的圣座空缺。篡夺者正踞于座上。", ui.RITUAL),
    ] + fx_lines("state", "usurper", "lair", n_val=1))

    fn("usurper/vacancy_expire", [
        "scoreboard players set #vacant %s 0" % O,
        "scoreboard players set #vacant_end %s 0" % O,
        say_sys("@a", "圣座", "七日已过，圣座空缺结束。", ui.HOLY),
    ] + fx_lines("state", "usurper", "lair", n_val=0))

    fn("usurper/vacancy_win", [
        "scoreboard players set #vacant %s 0" % O,
        "scoreboard players set #vacant_end %s 0" % O,
        say_sys("@a", "圣座", "篡夺者达里奥·所罗门已被击败，圣座空缺提前结束。", ui.HOLY),
    ] + fx_lines("state", "usurper", "lair", n_val=0))


# ============================================================================ 步 5：天使长米迦勒
def build_michael():
    wj(os.path.join(TAGS, "worldgen", "biome", "bossgen", "michael_highland.json"), {
        "values": ["rpg:alpine", "rpg:alpine_slope", "rpg:alpine_rock", "rpg:alpine_cliff", "rpg:glacier_spires"],
    })
    wj(os.path.join(PRED, "bossgen", "clear_weather.json"), {
        "condition": "minecraft:weather_check",
        "raining": False,
        "thundering": False,
    })
    # 旧版米迦勒之羽兼容补齐 consumable 组件
    wj(os.path.join(IMOD, "bossgen", "upgrade_feather.json"), {
        "function": "minecraft:set_components",
        "components": {
            "minecraft:consumable": {
                "consume_seconds": 100120.0,
                "animation": "bow",
                "sound": "minecraft:intentionally_empty",
                "has_consume_particles": False,
                "on_consume_effects": [],
            }
        },
    })

    # 给序章奖励的米迦勒之羽补上 consumable 组件（同时兼容 prologue_multi 前/后两种目录）
    consumable_snip = (
        'minecraft:consumable={consume_seconds:100120f,animation:"bow",'
        'sound:"minecraft:intentionally_empty",has_consume_particles:false,on_consume_effects:[]},'
    )
    feather_give_line = None
    for cand in ["prologue/reward.mcfunction"] + ["prologue/p%d/reward.mcfunction" % i for i in range(1, 5)]:
        full = os.path.join(FUNC, cand)
        if os.path.isfile(full):
            s = read_fn(cand)
            if "rpg_pr_feather:1b" in s and "minecraft:consumable=" not in s:
                s = s.replace("minecraft:custom_data={rpg_pr_feather:1b},",
                              "minecraft:custom_data={rpg_pr_feather:1b}," + consumable_snip, 1)
                write_fn(cand, s)
            for ln in s.splitlines():
                if ln.startswith("give @s ") and "rpg_pr_feather:1b" in ln:
                    feather_give_line = ln
                    break
    if feather_give_line is None:
        feather_give_line = (
            'give @s minecraft:paper[minecraft:item_model="rpg:prologue_feather",minecraft:max_stack_size=1,'
            'minecraft:custom_data={rpg_pr_feather:1b},' + consumable_snip +
            'minecraft:rarity="epic",minecraft:enchantment_glint_override=true,'
            'minecraft:custom_name=%s]' % ui.item_name("[序章]", "米迦勒之羽", ui.HOLY)
        )
    fn("give/michael_feather", [feather_give_line])

    # 气味判定：签第一柱（路西法）/ 带 rpg.fallen / 同化 >= 50 / 携带路西法封印遗物
    fn("michael/check_scent", [
        "scoreboard players set #scent %s 0" % O,
        "execute if score @s rpg_pact matches 1 run scoreboard players set #scent %s 1" % O,
        "execute if entity @s[tag=rpg.fallen] run scoreboard players set #scent %s 1" % O,
        "execute if score @s rpg_assim matches 50.. run scoreboard players set #scent %s 1" % O,
        "execute if items entity @s container.* minecraft:echo_shard[minecraft:custom_data~{rpg_sealed:1b,rpg_lord:1}] run scoreboard players set #scent %s 1" % O,
        "execute if items entity @s weapon.offhand minecraft:echo_shard[minecraft:custom_data~{rpg_sealed:1b,rpg_lord:1}] run scoreboard players set #scent %s 1" % O,
    ])

    # 入口 1：坠星事件（事件 2）收尾 30% 升级为「天上争战」
    patch_fn(
        "events/e2/done.mcfunction",
        X("michael/from_star"),
        "# 首领调度：坠星收尾判定是否升级为米迦勒「天上争战」（add_bossgen.py）\n"
        "function %s\n" % X("michael/from_star"),
        where="function rpg:events/end",
    )
    fn("michael/from_star", [
        "execute if score #st_michael %s matches 1.. run return 0" % O,
        "execute if score #fight rpg_mk matches 1 run return 0",
        "execute if score #cd_michael %s > #now %s run return 0" % (O, O),
        "scoreboard players set #ms_picked %s 0" % O,
        "execute as @a[distance=..48,scores={rpg_ob=100,rpg_sef=8..},gamemode=!spectator] at @s run function %s"
        % X("michael/from_star_one"),
    ])
    fn("michael/from_star_one", [
        "execute if score #ms_picked %s matches 1 run return 0" % O,
        "execute if score @s rpg_bg_cd_michael > #now %s run return 0" % O,
        "function %s" % X("michael/check_scent"),
        "execute if score #scent %s matches 0 run return 0" % O,
        'execute unless predicate {condition:"minecraft:random_chance",chance:0.3} run return 0',
        "scoreboard players set #ms_picked %s 1" % O,
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["event"]),
        "scoreboard players set #req_lair %s 0" % O,
        "scoreboard players set #req_item %s 0" % O,
        "scoreboard players set #req_fxn %s 1" % O,   # n=1 携有气味
        "function %s" % X("b/michael/request"),
    ])

    # 入口 2：米迦勒之羽仪式（高山群系 y >= 250 晴天白天）
    wj(os.path.join(ADV, "bossgen", "use_feather.json"), {
        "criteria": {
            "use": {
                "trigger": "minecraft:using_item",
                "conditions": {"item": {"predicates": {"minecraft:custom_data": "{rpg_pr_feather:1b}"}}},
            }
        },
        "rewards": {"function": X("michael/use_feather")},
    })
    fn("michael/use_feather", [
        "advancement revoke @s only rpg:bossgen/use_feather",
        "execute if score @s rpg_bg_u matches 1.. run return 0",
        "scoreboard players set @s rpg_bg_u 10",
        "execute unless dimension minecraft:overworld run return run %s"
        % say_sys("@s", "天使长", "米迦勒之羽只能在主世界的高山之巅举起。", ui.WARN),
        "execute unless biome ~ ~ ~ #rpg:bossgen/michael_highland run return run %s"
        % say_sys("@s", "天使长", "羽毛微微发凉——需在高山群系（Alpine / 冰川尖塔）举起。", ui.WARN),
        "execute store result score #my %s run data get entity @s Pos[1]" % O,
        "execute unless score #my %s matches 250.. run return run %s"
        % (O, say_sys("@s", "天使长", "还不够高——需要站在海拔 y ≥ 250 的高处。", ui.WARN)),
        "execute unless predicate rpg:bossgen/clear_weather run return run %s"
        % say_sys("@s", "天使长", "云层遮住了天光——需要晴天。", ui.WARN),
        "execute unless score #daytime %s matches 0..12000 run return run %s"
        % (O, say_sys("@s", "天使长", "天色已暗——需要在白天举起米迦勒之羽。", ui.WARN)),
        "function %s" % X("michael/check_scent"),
        "scoreboard players set #req_via %s %d" % (O, VIA_CODE["ritual"]),
        "scoreboard players set #req_lair %s 0" % O,
        "scoreboard players set #req_item %s 1" % O,
        "scoreboard players operation #req_fxn %s = #scent %s" % (O, O),
        "function %s" % X("b/michael/request"),
        "execute unless score #req_ok %s matches 1..2 run return 0" % O,
        "clear @s minecraft:paper[minecraft:custom_data~{rpg_pr_feather:1b}] 1",
        "tag @s add rpg.bg.mic_feather",
    ] + fx_lines("item_use", "michael", "ritual", n_score="#scent %s" % O))

    fn("michael/return_feather", [
        "tag @s remove rpg.bg.mic_feather",
        "function %s" % X("give/michael_feather"),
        say_sys("@s", "天使长", "炽白的羽毛从空中飘落，回到了你手中。", ui.HOLY_LIGHT),
    ])
    fn("michael/on_victory_player", [
        "function %s" % X("michael/check_scent"),
        "execute if score #scent %s matches 0 run return 0" % O,
        "scoreboard players remove @s rpg_assim 20",
        "execute if score @s rpg_assim matches ..-1 run scoreboard players set @s rpg_assim 0",
        say_sys("@s", "天使长", "天火涤去拂晓之星的余气：同化 −20。", ui.HOLY_LIGHT),
    ])


# ============================================================================ 步 6：七罪王座、罪仆遗骸、罪潮领主、七罪余烬与路西法终战
def build_thrones_and_lucifer():
    meta = load_struct_meta()

    # 1. 七罪群系标签 + 罪仆遗骸（7 种）+ 七罪余烬（7 种）
    remains_any_entries = []
    for p in ui.PILLARS:
        n = p["n"]
        slug = p["slug"]
        who = p["who"]
        sin = p["sin"]
        lit = p["lit"]

        wj(os.path.join(TAGS, "worldgen", "biome", "bossgen", "throne_%d.json" % n), {
            "values": THRONE_BIOMES[n],
        })

        # 罪仆遗骸
        make_loot_item(
            os.path.join(LOOT, "bossgen", "remains", "%s.json" % slug),
            "minecraft:bone", "[恶魔]", "罪仆遗骸 · %s" % who, lit,
            [
                [seg("%s（%s）麾下罪仆陨落后残存的焦骨。" % (who, sin), ui.GRAY)],
                [seg("在%s的罪之王座祭坛旁长按献祭，唤出该柱领主。" % who, ui.MUTED)],
            ],
            {"rpg_bg_id": "remains_%s" % slug, "rpg_bg_remains": n},
            max_stack=16, glint=True, consumable=True, rarity="rare",
        )
        fn("give/remains_%d" % n, ["loot give @s loot rpg:bossgen/remains/%s" % slug])
        remains_any_entries.append({"type": "minecraft:loot_table", "value": "rpg:bossgen/remains/%s" % slug})

        # 挂进该柱全部 5 种罪仆的掉落表（15%）
        m_dir = os.path.join(LOOT, "minion", slug)
        if os.path.isdir(m_dir):
            for jf in sorted(glob.glob(os.path.join(m_dir, "*.json"))):
                doc = json.load(io.open(jf, encoding="utf-8"))
                already = any(
                    any(e.get("value") == "rpg:bossgen/remains/%s" % slug for e in pl.get("entries", []))
                    for pl in doc.get("pools", [])
                )
                if not already:
                    doc.setdefault("pools", []).append({
                        "rolls": 1,
                        "conditions": [
                            {"condition": "minecraft:killed_by_player"},
                            {"condition": "minecraft:random_chance", "chance": 0.15},
                        ],
                        "entries": [{"type": "minecraft:loot_table", "value": "rpg:bossgen/remains/%s" % slug}],
                    })
                    wj(jf, doc)

        # 七罪余烬
        make_loot_item(
            os.path.join(LOOT, "bossgen", "ember", "%s.json" % slug),
            "minecraft:blaze_powder", "[恶魔]", "七罪余烬 · %s" % who, lit,
            [
                [seg("亲手驱魔%s（%s）后收拢的一簇不熄余烬。" % (who, sin), ui.GRAY)],
                [seg("集齐七枚余烬，在无底坑（rpg:abyss）长按献祭，开启路西法终战。", ui.MUTED)],
                [seg("只在终战胜利时消耗，判负保留。", ui.MUTED)],
            ],
            {"rpg_bg_id": "ember_%s" % slug, "rpg_bg_ember": n},
            max_stack=1, glint=True, consumable=True, rarity="epic",
        )
        fn("give/ember_%d" % n, ["loot give @s loot rpg:bossgen/ember/%s" % slug])

    wj(os.path.join(LOOT, "bossgen", "remains", "any.json"), {
        "type": "minecraft:generic",
        "pools": [{"rolls": 1, "entries": remains_any_entries}],
    })

    # 罪仆巡逻（事件 3）奖励追加该柱罪仆遗骸 ×1
    patrol_add = "\n".join(
        "execute if score #pp rpg_ev matches %d run loot give @s loot rpg:bossgen/remains/%s" % (p["n"], p["slug"])
        for p in ui.PILLARS
    )
    patch_fn("events/e3/reward.mcfunction", "rpg:bossgen/remains/", "# 首领调度：罪仆巡逻掉罪仆遗骸（add_bossgen.py）\n" + patrol_add + "\n", where="end")

    # 精英击杀 8% 概率掉随机一柱罪仆遗骸
    for ef in sorted(glob.glob(os.path.join(FUNC, "elite", "kill", "*.mcfunction"))):
        rel = os.path.relpath(ef, FUNC).replace("\\", "/")
        patch_fn(
            rel,
            "rpg:bossgen/remains/any",
            '# 首领调度：精英 8% 掉罪仆遗骸（add_bossgen.py）\n'
            'execute if predicate {condition:"minecraft:random_chance",chance:0.08} run loot give @s loot rpg:bossgen/remains/any\n',
            where="end",
        )

    # 2. 七罪王座放置（每柱 1 处，延迟在已加载区块选址，绝不 forceload）
    scan_place = [
        "scoreboard players set #th_scan %s 0" % O,
        "execute if score #bq_st %s matches 1.. run return 0" % O,
    ]
    for n in range(1, 8):
        scan_place.append(
            "execute if score #th_s%d %s matches 0 as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/throne_%d run function %s"
            % (n, O, n, X("throne/try_place_%d" % n))
        )
    fn("throne/scan_place", scan_place)

    # 7 根柱相对祭坛的圆周偏移（半径 7）
    pillar_offsets = [
        (round(7 * math.cos(2 * math.pi * k / 7)), round(7 * math.sin(2 * math.pi * k / 7)))
        for k in range(7)
    ]

    for p in ui.PILLARS:
        n = p["n"]
        who = p["who"]
        lit = p["lit"]
        fn("throne/try_place_%d" % n, [
            "execute if score #th_s%d %s matches 1.. run return 0" % (n, O),
            "scoreboard players set #chk_lair %s 0" % O,
            "function %s" % X("flat/find"),
            "execute if score #fok %s matches 0 run return 0" % O,
            "execute at @e[type=minecraft:marker,tag=rpg.bg.drop.new,limit=1] run function %s" % X("throne/place_here_%d" % n),
            "kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]",
        ])

        struct_key = "throne_%d" % n if has_struct("throne_%d" % n) else ("throne" if has_struct("throne") else None)
        pl = ["scoreboard players set #place_ok %s 0" % O]
        if struct_key and struct_key in meta:
            tm = meta[struct_key]
            sx, _sy, sz = tm["size"]
            lift = tm["lift"]
            poff = tm.get("place_offset")
            if poff:
                ox, oy, oz = poff[0], poff[1] - lift, poff[2]
            else:
                ox, oy, oz = -(sx // 2), -lift, -(sz // 2)
            pl += corner_loaded_guards(ox, oz, sx, sz) + [
                "kill @e[type=minecraft:marker,tag=rpg.bg.throne.%d]" % n,
                "kill @e[type=minecraft:marker,tag=rpg.bg.tp.%d]" % n,
                "place template rpg:bossgen/%s ~%d ~%d ~%d none none 1 0" % (struct_key, ox, oy, oz),
                # 巨岩正前方 15x15 献祭祭坛坪 + 中央哭泣黑曜石 + 7 根残柱基座
                "fill ~-8 ~-1 ~-8 ~8 ~-1 ~8 minecraft:polished_deepslate",
                "fill ~-8 ~ ~-8 ~8 ~6 ~8 minecraft:air",
                "setblock ~ ~ ~ minecraft:crying_obsidian",
            ]
            for idx_k, (px, pz) in enumerate(pillar_offsets, 1):
                pl.append("fill ~%d ~ ~%d ~%d ~3 ~%d minecraft:deepslate_bricks" % (px, pz, px, pz))
            pl += [
                'summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.throne","rpg.bg.throne.%d"]}' % n,
                'summon minecraft:marker ~%d ~%d ~%d {Tags:["rpg.bg.tmp_orig"]}' % (ox, oy, oz),
                "execute store result score #th_x%d %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] Pos[0]" % (n, O, n),
                "execute store result score #th_y%d %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] Pos[1]" % (n, O, n),
                "execute store result score #th_z%d %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] Pos[2]" % (n, O, n),
                "execute store result storage rpg:bossgen q.x int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[0]",
                "execute store result storage rpg:bossgen q.y int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[1]",
                "execute store result storage rpg:bossgen q.z int 1 run data get entity @e[type=minecraft:marker,tag=rpg.bg.tmp_orig,limit=1] Pos[2]",
                "kill @e[type=minecraft:marker,tag=rpg.bg.tmp_orig]",
                "scoreboard players set #bq_k %s %d" % (O, SKIRT_KEY_ID.get(struct_key, 0)),
                "scoreboard players set #bq_i %s 0" % O,
                "scoreboard players set #bq_n %s %d" % (O, SKIRT_BATCHES.get(struct_key, 0)),
                "scoreboard players set #bq_st %s %d" % (O, 2 if SKIRT_BATCHES.get(struct_key, 0) > 0 else 0),
                "execute if score #bq_st %s matches 2 run schedule function %s 1t" % (O, X("q/tick")),
            ]
            for idx_k, (px, pz) in enumerate(pillar_offsets, 1):
                pl.append('summon minecraft:marker ~%d ~4 ~%d {Tags:["rpg.bg.tp.%d","rpg.bg.tp.%d.%d"]}' % (px, pz, n, n, idx_k))
            pl += [
                "scoreboard players set #th_s%d %s 1" % (n, O),
                "scoreboard players set #place_ok %s 1" % O,
                say_sys("@a[distance=..96]", "罪之王座", "前方显现了%s的罪之王座。" % who, lit),
            ]
        else:
            # 占位王座：15x15 深板岩地基 + 7 根黑曜石残柱 + 中央哭泣黑曜石祭坛 + 32 格深裙边
            pl += [
                "kill @e[type=minecraft:marker,tag=rpg.bg.throne.%d]" % n,
                "kill @e[type=minecraft:marker,tag=rpg.bg.tp.%d]" % n,
                'summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.throne","rpg.bg.throne.%d"]}' % n,
                "execute store result score #th_x%d %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] Pos[0]" % (n, O, n),
                "execute store result score #th_y%d %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] Pos[1]" % (n, O, n),
                "execute store result score #th_z%d %s run data get entity @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] Pos[2]" % (n, O, n),
                "fill ~-8 ~-1 ~-8 ~8 ~-1 ~8 minecraft:polished_deepslate",
                "fill ~-7 ~ ~-7 ~7 ~5 ~7 minecraft:air",
                "setblock ~ ~ ~ minecraft:crying_obsidian",
                "scoreboard players set #bq_r %s 8" % O,
            ]
            for idx_k, (px, pz) in enumerate(pillar_offsets, 1):
                pl.append("fill ~%d ~ ~%d ~%d ~3 ~%d minecraft:deepslate_bricks" % (px, pz, px, pz))
            for idx_k, (px, pz) in enumerate(pillar_offsets, 1):
                pl.append('summon minecraft:marker ~%d ~4 ~%d {Tags:["rpg.bg.tp.%d","rpg.bg.tp.%d.%d"]}' % (px, pz, n, n, idx_k))
            pl += [
                "execute store result storage rpg:bossgen q.x int 1 run scoreboard players get #th_x%d %s" % (n, O),
                "execute store result storage rpg:bossgen q.y int 1 run scoreboard players get #th_y%d %s" % (n, O),
                "execute store result storage rpg:bossgen q.z int 1 run scoreboard players get #th_z%d %s" % (n, O),
                "execute store result storage rpg:bossgen q.r int 1 run scoreboard players get #bq_r %s" % O,
                "scoreboard players operation #bq_y %s = #th_y%d %s" % (O, n, O),
                "scoreboard players set #bq_d %s 0" % O,
                "scoreboard players set #bq_st %s 1" % O,
                "schedule function %s 1t" % X("q/tick"),
                "scoreboard players set #th_s%d %s 1" % (n, O),
                "scoreboard players set #place_ok %s 1" % O,
                say_sys("@a[distance=..96]", "罪之王座", "前方显现了%s的罪之王座。" % who, lit),
            ]
        fn("throne/place_here_%d" % n, pl)

    # 3. 王座献祭（罪仆遗骸 / 未立约契约书）、7 柱逐根点燃与余烬续打
    wj(os.path.join(ADV, "bossgen", "use_remains.json"), {
        "criteria": {
            "use": {
                "trigger": "minecraft:using_item",
                "conditions": {"item": {"predicates": {"minecraft:custom_data": "{rpg_bg_remains:1}"}}},
            },
            **{
                "u%d" % n: {
                    "trigger": "minecraft:using_item",
                    "conditions": {"item": {"predicates": {"minecraft:custom_data": "{rpg_bg_remains:%d}" % n}}},
                }
                for n in range(2, 8)
            },
        },
        "requirements": [["use"] + ["u%d" % n for n in range(2, 8)]],
        "rewards": {"function": X("throne/use_remains")},
    })
    use_rem = [
        "advancement revoke @s only rpg:bossgen/use_remains",
        "execute if score @s rpg_bg_u matches 1.. run return 0",
        "scoreboard players set @s rpg_bg_u 10",
        "execute unless entity @e[type=minecraft:marker,tag=rpg.bg.throne,distance=..8] run return run %s"
        % say_sys("@s", "罪之王座", "需站在对应领主的罪之王座祭坛 8 格内献祭罪仆遗骸。", ui.WARN),
        "scoreboard players set #offer_kind %s 1" % O,
    ]
    for n in range(1, 8):
        use_rem.append(
            "execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.%d,distance=..8] if items entity @s weapon.* minecraft:bone[minecraft:custom_data~{rpg_bg_remains:%d}] run return run function %s"
            % (n, n, X("throne/offer_%d" % n))
        )
    use_rem.append(say_sys("@s", "罪之王座", "你手持的罪仆遗骸不属于这座王座的领主。", ui.WARN))
    fn("throne/use_remains", use_rem)

    # 拦截未立约契约书在王座旁长按 → 走王座献祭而非直接签约
    patch_fn(
        "pact/trigger.mcfunction",
        X("throne/use_pact"),
        "# 首领调度：在罪之王座 8 格内举起未立约契约书 → 献祭召唤领主（add_bossgen.py）\n"
        "execute at @s if entity @e[type=minecraft:marker,tag=rpg.bg.throne,distance=..8] unless items entity @s weapon.mainhand *[minecraft:custom_data~{pact_signed:1b}] unless items entity @s weapon.offhand *[minecraft:custom_data~{pact_signed:1b}] run return run function %s\n"
        % X("throne/use_pact"),
        where="execute if entity @s[tag=rpg.pact.ui]",
    )
    use_pact = [
        "execute if score @s rpg_bg_u matches 1.. run return 0",
        "scoreboard players set @s rpg_bg_u 10",
        "scoreboard players set #offer_kind %s 2" % O,
    ]
    for n in range(1, 8):
        use_pact.append(
            "execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.%d,distance=..8] if items entity @s weapon.* minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:%d},!minecraft:custom_data~{pact_signed:1b}] run return run function %s"
            % (n, n, X("throne/offer_%d" % n))
        )
    use_pact.append(say_sys("@s", "罪之王座", "需献上与这座王座同柱的未立约契约书。", ui.WARN))
    fn("throne/use_pact", use_pact)

    # 续打血量宏函数
    fn("throne/set_hp_macro", [
        "$data modify entity @s Health set value $(hp)f",
    ])

    th_tick = []
    for p in ui.PILLARS:
        n = p["n"]
        who = p["who"]
        lit = p["lit"]
        th_tick.append("execute if score #th_lit%d %s matches 1.. run function %s" % (n, O, X("throne/lit_sec_%d" % n)))
        # 余烬自动过期清理 & 玩家靠近祭坛 6 格内自动续打
        th_tick.append(
            "execute if score #em_hp%d %s matches 1.. if score #now %s > #em_exp%d %s run function %s"
            % (n, O, O, n, O, X("throne/ember_expire_%d" % n))
        )
        th_tick.append(
            "execute if score #em_hp%d %s matches 1.. if score #now %s <= #em_exp%d %s at @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] as @a[distance=..6,gamemode=!spectator,limit=1] run function %s"
            % (n, O, O, n, O, n, X("throne/resume_%d" % n))
        )

        fn("throne/offer_%d" % n, [
            "# 若祭坛上仍有余烬且未过期：直接续打，不消耗祭品",
            "execute if score #em_hp%d %s matches 1.. if score #now %s <= #em_exp%d %s run return run function %s"
            % (n, O, O, n, O, X("throne/resume_%d" % n)),
            "execute if score #th_lit%d %s matches 1.. run return 0" % (n, O),
            "execute if score #th_cd%d %s > #now %s run return run %s"
            % (n, O, O, say_sys("@s", who, "这座王座仍在冷却中（全服冷却 1 个游戏日）。", lit)),
            "scoreboard players add @s rpg_bg_cd_l%d 0" % n,
            "execute if score @s rpg_bg_cd_l%d > #now %s run return run %s"
            % (n, O, say_sys("@s", who, "你与%s王座的个人冷却尚未结束。" % who, lit)),
            "# 消耗 1 份祭品（1 罪仆遗骸 / 2 未立约契约书）",
            "execute if score #offer_kind %s matches 1 run clear @s minecraft:bone[minecraft:custom_data~{rpg_bg_remains:%d}] 1" % (O, n),
            "execute if score #offer_kind %s matches 2 run clear @s minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:%d},!minecraft:custom_data~{pact_signed:1b}] 1" % (O, n),
            "scoreboard players set #th_lit%d %s 1" % (n, O),
            "scoreboard players operation #th_h%d %s = @s rpg_bg_id" % (n, O),
            "scoreboard players operation #th_cd%d %s = #now %s" % (n, O, O),
            "scoreboard players add #th_cd%d %s %d" % (n, O, DAY),
            "scoreboard players operation @s rpg_bg_cd_l%d = #now %s" % (n, O),
            "scoreboard players add @s rpg_bg_cd_l%d %d" % (n, DAY),
            say_sys("@a[distance=..64]", who, "祭品已被王座吞噬，七根残柱正逐根点燃……", lit),
        ] + fx_lines("item_use", "lord%d" % n, "ritual", n_val=n))

        lit_lines = []
        for step in range(1, 8):
            lit_lines.append(
                "execute if score #th_lit%d %s matches %d as @a if score @s rpg_bg_id = #th_h%d %s at @e[type=minecraft:marker,tag=rpg.bg.tp.%d.%d,limit=1] run function %s"
                % (n, O, step, n, O, n, step, X("throne/step_%d_%d" % (n, step)))
            )
            fn("throne/step_%d_%d" % (n, step), fx_lines("altar_step", "lord%d" % n, "ritual", n_val=step))
        lit_lines += [
            "scoreboard players add #th_lit%d %s 1" % (n, O),
            "execute if score #th_lit%d %s matches 8.. run function %s" % (n, O, X("throne/summon_%d" % n)),
        ]
        fn("throne/lit_sec_%d" % n, lit_lines)

        fn("throne/summon_%d" % n, [
            "scoreboard players set #th_lit%d %s 0" % (n, O),
            "execute at @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] run function %s" % (n, X("throne/summon_at_%d" % n)),
        ])
        fn("throne/summon_at_%d" % n,
           fx_lines("announce", "lord%d" % n, "ritual", n_val=n)
           + fx_lines("spawn", "lord%d" % n, "ritual", n_val=n)
           + [
               "function rpg:taint/lord%d" % n,
               "tag @e[type=minecraft:vindicator,tag=rpg.advent,distance=..8,limit=1,sort=nearest] add rpg.bg.throne_lord",
               "scoreboard players set @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,distance=..8,limit=1,sort=nearest] rpg_bg_th %d" % n,
               "# 自动在祭坛中央布好驱魔法阵图腾",
               "execute unless entity @e[type=minecraft:item_display,tag=rpg.totem,distance=..6] run function rpg:rite/place",
               "execute as @a[distance=..64,gamemode=!spectator] run function %s" % X("met/lord%d" % n),
               say_sys("@a[distance=..64]", who, "%s已降临于罪之王座！驱魔法阵已就位。" % who, lit),
           ])

        # 王座余烬续打（按消散时血量恢复）
        fn("throne/resume_%d" % n, [
            "execute store result storage rpg:bossgen em.hp int 1 run scoreboard players get #em_hp%d %s" % (n, O),
            "scoreboard players set #em_hp%d %s 0" % (n, O),
            "scoreboard players set #em_exp%d %s 0" % (n, O),
            "kill @e[type=minecraft:marker,tag=rpg.bg.ember.%d]" % n,
            "execute at @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] run function %s" % (n, X("throne/resume_at_%d" % n)),
        ])
        fn("throne/resume_at_%d" % n,
           fx_lines("spawn", "lord%d" % n, "ritual", n_val=n)
           + [
               "function rpg:taint/lord%d" % n,
               "tag @e[type=minecraft:vindicator,tag=rpg.advent,distance=..8,limit=1,sort=nearest] add rpg.bg.throne_lord",
               "scoreboard players set @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,distance=..8,limit=1,sort=nearest] rpg_bg_th %d" % n,
               "execute as @e[type=minecraft:vindicator,tag=rpg.bg.throne_lord,distance=..8,limit=1,sort=nearest] run function %s with storage rpg:bossgen em"
               % X("throne/set_hp_macro"),
               "execute unless entity @e[type=minecraft:item_display,tag=rpg.totem,distance=..6] run function rpg:rite/place",
               say_sys("@a[distance=..64]", who, "祭坛余烬重燃，%s带着残余血量再度现身！" % who, lit),
           ])
        fn("throne/ember_expire_%d" % n, [
            "scoreboard players set #em_hp%d %s 0" % (n, O),
            "scoreboard players set #em_exp%d %s 0" % (n, O),
            "kill @e[type=minecraft:marker,tag=rpg.bg.ember.%d]" % n,
        ])

    fn("throne/tick_sec", th_tick)

    # 王座领主十分钟消散 → 留下余烬（挂在 taint/advent_gone kill @s 之前）
    save_em = [
        "execute unless entity @s[tag=rpg.bg.throne_lord] run return 0",
        "execute store result score #ehp %s run data get entity @s Health 1" % O,
        "execute if score #ehp %s matches ..0 run return 0" % O,
    ]
    for p in ui.PILLARS:
        n = p["n"]
        save_em.append("execute if score @s rpg_bg_th matches %d run function %s" % (n, X("throne/save_ember_%d" % n)))
        fn("throne/save_ember_%d" % n, [
            "scoreboard players operation #em_hp%d %s = #ehp %s" % (n, O, O),
            "scoreboard players operation #em_exp%d %s = #now %s" % (n, O, O),
            "scoreboard players operation #em_exp%d %s += #ember_ttl %s" % (n, O, O),
            "execute at @e[type=minecraft:marker,tag=rpg.bg.throne.%d,limit=1] run summon minecraft:marker ~ ~1 ~ {Tags:[\"rpg.bg.ember\",\"rpg.bg.ember.%d\"]}" % (n, n),
            say_sys("@a[distance=..64]", p["who"], "%s消散并在祭坛留下余烬——在余烬熄灭前返回即可按残余血量续打。" % p["who"], p["lit"]),
        ] + fx_lines("retreat", "lord%d" % n, "ritual", n_val=n))
    fn("throne/on_despawn", save_em)
    patch_fn(
        "taint/advent_gone.mcfunction",
        X("throne/on_despawn"),
        "# 首领调度：王座领主消散留余烬（add_bossgen.py）\nfunction %s\n" % X("throne/on_despawn"),
        where="\nkill @s",
    )

    # 4. 新事件「罪潮领主」：罪潮之夜（事件 1）结束时 10% 概率升级（魔化 >= 60 或带封印遗物，全服 3 日冷却）
    patch_fn(
        "events/e1/stop.mcfunction",
        X("tide_lord/check"),
        "# 首领调度：罪潮之夜收尾判定是否升级为「罪潮领主」（add_bossgen.py）\nfunction %s\n" % X("tide_lord/check"),
        where="end",
    )
    fn("tide_lord/check", [
        "execute if score #cd_tide_lord %s > #now %s run return 0" % (O, O),
        "scoreboard players set #tl_done %s 0" % O,
        "execute as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld run function %s"
        % X("tide_lord/check_one"),
    ])
    tl_one = [
        "execute if score #tl_done %s matches 1 run return 0" % O,
        "scoreboard players set #tl_ok %s 0" % O,
        "execute if score @s rpg_taint matches 60.. run scoreboard players set #tl_ok %s 1" % O,
        "execute if items entity @s container.* minecraft:echo_shard[minecraft:custom_data~{rpg_sealed:1b}] run scoreboard players set #tl_ok %s 1" % O,
        "execute if items entity @s weapon.offhand minecraft:echo_shard[minecraft:custom_data~{rpg_sealed:1b}] run scoreboard players set #tl_ok %s 1" % O,
        "execute if score #tl_ok %s matches 0 run return 0" % O,
        'execute unless predicate {condition:"minecraft:random_chance",chance:0.1} run return 0',
        "scoreboard players set #tl_done %s 1" % O,
        "scoreboard players operation #cd_tide_lord %s = #now %s" % (O, O),
        "scoreboard players add #cd_tide_lord %s %d" % (O, 3 * DAY),
        "execute store result score #tl_p %s run random value 1..7" % O,
    ]
    for n in range(1, 8):
        tl_one.append("execute if biome ~ ~ ~ #rpg:bossgen/throne_%d run scoreboard players set #tl_p %s %d" % (n, O, n))
    for n in range(1, 8):
        tl_one.append("execute if score #tl_p %s matches %d run return run function %s" % (O, n, X("tide_lord/spawn_%d" % n)))
    fn("tide_lord/check_one", tl_one)

    for p in ui.PILLARS:
        n = p["n"]
        fn("tide_lord/spawn_%d" % n,
           fx_lines("announce", "lord%d" % n, "event", n_val=n)
           + fx_lines("spawn", "lord%d" % n, "event", n_val=n)
           + [
               "execute positioned ~4 ~ ~ run function rpg:taint/lord%d" % n,
               "execute as @a[distance=..64,gamemode=!spectator] run function %s" % X("met/lord%d" % n),
               say_sys("@a[distance=..64]", "事件" + ui.TAG_JOIN + "罪潮领主", "潮退之际，%s循着罪气降临了！" % p["who"], p["lit"]),
           ])

    # 5. 路西法（最终）无底坑七罪余烬献祭
    wj(os.path.join(ADV, "bossgen", "use_ember.json"), {
        "criteria": {
            "e%d" % n: {
                "trigger": "minecraft:using_item",
                "conditions": {"item": {"predicates": {"minecraft:custom_data": "{rpg_bg_ember:%d}" % n}}},
            }
            for n in range(1, 8)
        },
        "requirements": [["e%d" % n for n in range(1, 8)]],
        "rewards": {"function": X("lucifer/use_ember")},
    })
    use_em = [
        "advancement revoke @s only rpg:bossgen/use_ember",
        "execute if score @s rpg_bg_u matches 1.. run return 0",
        "scoreboard players set @s rpg_bg_u 10",
        "# 检查是否在主世界无底坑（rpg:abyss 或 rpg:abyss_pit）内；别处献祭播 U06",
        "scoreboard players set #in_abyss %s 0" % O,
        "execute if dimension minecraft:overworld if biome ~ ~ ~ rpg:abyss run scoreboard players set #in_abyss %s 1" % O,
        "execute if dimension minecraft:overworld if biome ~ ~ ~ rpg:abyss_pit run scoreboard players set #in_abyss %s 1" % O,
        "execute if score #in_abyss %s matches 0 run return run function rpg:lufinal/say/u06" % O,
        "# 核对是否集齐全部 7 枚不同柱位的七罪余烬（不在此刻消耗；只在胜利时消耗）",
        "scoreboard players set #em_have %s 0" % O,
    ]
    for n in range(1, 8):
        use_em += [
            "execute store result score #ec %s run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:%d}] 0" % (O, n),
            "execute if score #ec %s matches 1.. run scoreboard players add #em_have %s 1" % (O, O),
        ]
    use_em += [
        "execute unless score #em_have %s matches 7 run return run %s"
        % (O, say_sys("@s", "撒旦出坑", "七罪余烬尚未齐备（需集齐全部七位领主各一枚）。", ui.WARN)),
        "execute if score #fight rpg_lub matches 1 run return run %s"
        % say_sys("@s", "撒旦出坑", "无底坑中已经有一场终战正在进行。", ui.WARN),
        "execute unless score #cut rpg_lufinal matches 0 run return run %s"
        % say_sys("@s", "撒旦出坑", "终战过场正在进行中。", ui.WARN),
        "scoreboard players add @s rpg_bg_cd_lucifer 0",
        "execute if score @s rpg_bg_cd_lucifer > #now %s run return run function %s" % (O, X("b/lucifer/msg_pcd")),
        "# 献祭成功：记录调度状态、给无底坑群系内所有玩家 30 秒跳坑免摔伤（U05），再播过场 A（cut_end A 在坑心生成一阶段）",
        "scoreboard players add #seq %s 1" % O,
        "scoreboard players operation #seq_lucifer %s = #seq %s" % (O, O),
        "scoreboard players set #nat_lucifer %s 1" % O,
        "scoreboard players set #st_lucifer %s 5" % O,
        "scoreboard players operation #h_lucifer %s = @s rpg_bg_id" % O,
        "function %s" % X("b/lucifer/set_pcd"),
        "tag @s add rpg.bg.luc_sacrifice",
        "scoreboard players set #abyss_spawn rpg_lub 1",
        "execute as @a at @s if dimension minecraft:overworld run function %s" % X("lucifer/grant_abyss_nofall"),
        "function rpg:lufinal/cut/play {id:\"A\"}",
    ] + fx_lines("item_use", "lucifer", "ritual")
    fn("lucifer/use_ember", use_em)
    fn("lucifer/grant_abyss_nofall", [
        "execute if biome ~ ~ ~ rpg:abyss run return run function rpg:lucifer_boss/nofall/grant",
        "execute if biome ~ ~ ~ rpg:abyss_pit run return run function rpg:lucifer_boss/nofall/grant",
    ])

    # 路西法终战胜利：只在胜利时消耗 7 枚余烬 + 首杀全服播报 U15、称号与传说武器「始与终」
    consume_7 = [
        "tag @s remove rpg.bg.luc_sacrifice",
    ] + [
        "clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:%d}] 1" % n for n in range(1, 8)
    ] + [
        say_sys("@s", "撒旦出坑", "七枚七罪余烬在艾斯卡顿陨落后化作飞灰。", ui.pillar(1)["lit"]),
    ]
    fn("lucifer/consume_embers", consume_7)
    fn("lucifer/on_victory_extra", [
        "# 坑底半径 60 格，为站在 48..96 格内的参战者补上原质首杀记分（与 sephira/boss/lucifer 不重复）",
        "execute as @a[tag=rpg.lub.part,distance=48.01..96,gamemode=!spectator] run function rpg:sephira/boss/cr_lucifer",
        "execute as @a[tag=rpg.bg.luc_sacrifice,distance=..96,limit=1] run function %s" % X("lucifer/consume_embers"),
        "scoreboard players set #fk_any %s 0" % O,
        "execute as @a[distance=..96,gamemode=!spectator,scores={rpg_bk_lucifer=1}] run function %s" % X("lucifer/first_kill_glory"),
        "execute if score #fk_any %s matches 1 run function rpg:lucifer_boss/fk/broadcast" % O,
    ])
    fn("lucifer/first_kill_glory", [
        "execute if entity @s[tag=rpg.t.morningstar] run return 0",
        "tag @s add rpg.t.morningstar",
        "scoreboard players set #fk_any %s 1" % O,
        "loot give @s loot rpg:lufinal/begin_end",
        say_sys("@s", "终战首杀", "你在哈米吉多顿击败了艾斯卡顿！获得称号【晨星终结者】与传说武器「始与终」。", ui.pillar(1)["lit"]),
    ])


# ============================================================================ 步 7：原质领主首杀、见闻录首遇与失乐园补齐
def build_step7_polish():
    # 1. 七罪领主原质首杀（rpg:sephira/boss/cr_lord1..7：阅历 +40，不给技能点）
    for p in ui.PILLARS:
        n = p["n"]
        who = p["who"]
        fn_abs("sephira/boss/cr_lord%d" % n, [
            "scoreboard players add @s rpg_bk_lord%d 1" % n,
            "execute unless score @s rpg_bk_lord%d matches 1 run return 0" % n,
            "scoreboard players add @s rpg_ex_xp 40",
            say_sys("@s", "原质", "首次驱魔%s · 阅历 +40" % who, ui.HOLY_DARK),
        ])

    # 2. 失乐园基路伯 10 秒落点光柱预兆 + 三首领与达阿特首遇
    write_fn(
        "pl/cherub/spawn.mcfunction",
        "# 在这名玩家附近提前 10 秒落点预兆，再降下基路伯（add_bossgen.py）\n"
        "kill @e[type=minecraft:marker,tag=rpg.pl.cm]\n"
        'summon minecraft:marker ~ ~ ~ {Tags:["rpg.pl.cm"]}\n'
        "spreadplayers ~ ~ 4 24 under 330 false @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1]\n"
        "execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] run %s\n"
        % say_sys("@a[distance=..64]", "失乐园", "天穹降下火焰剑光柱——游荡的基路伯将在 10 秒后落地！", ui.HOLY_LIGHT)
        + "execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] run function %s\n" % X("pl/cherub_warn_fx")
        + "schedule function %s 200t\n" % X("pl/cherub_land"),
    )
    fn("pl/cherub_warn_fx", fx_lines("announce", "hunt", "event", n_val=9))
    fn("pl/cherub_land", [
        "execute unless entity @e[type=minecraft:marker,tag=rpg.pl.cm] run return 0",
        "execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] run function rpg:royal_guard/summon",
        "execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] as @e[tag=rpg.rg,distance=..6,limit=1,sort=nearest] run function rpg:pl/cherub/make",
        "execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]",
        "kill @e[type=minecraft:marker,tag=rpg.pl.cm]",
    ])

    fn("pl/met_scan", [
        "execute in rpg:paradise_lost at @e[tag=rpg.pl.b.cherub] as @a[distance=..48,gamemode=!spectator] run function %s" % X("met/pl_cherub"),
        "execute in rpg:paradise_lost at @e[tag=rpg.pl.b.warden] as @a[distance=..48,gamemode=!spectator] run function %s" % X("met/pl_warden"),
        "execute in rpg:paradise_lost at @e[tag=rpg.pl.b.castellan] as @a[distance=..48,gamemode=!spectator] run function %s" % X("met/pl_castellan"),
    ])

    # 达阿特首遇挂接
    patch_fn(
        "daath_fight/begin.mcfunction",
        X("met/daath"),
        "# 首领调度：达阿特见闻录首遇（add_bossgen.py）\nfunction %s\n" % X("met/daath"),
        where="start",
    )

    # 3. 全部 17 条见闻录首遇函数
    for key, zh, _sub, col in JOURNAL_ENTRIES:
        fn("met/%s" % key, [
            "execute if entity @s[tag=rpg.bg.met.%s] run return 0" % key,
            "tag @s add rpg.bg.met.%s" % key,
            "scoreboard players add @s rpg_bg_met 1",
            "scoreboard players add @s rpg_x_pt 15",
            "scoreboard players add @s rpg_ex_xp 15",
            "function rpg:explore/milestone",
            say_sys("@s", "见闻录", "首遇%s　阅历 +15　探索点 +15" % zh, col),
        ])

    # 4. 见闻录第 4 页「首领见闻」+ 手记页七柱结案 / 封印进度
    acts4 = [
        {"label": seg(n, ui.BROADCAST_BODY, False), "action": {"type": "minecraft:run_command", "command": "/trigger rpg_x_do set %d" % v}}
        for v, n in ((1, "群系与城镇"), (2, "怪物情报"), (3, "武器熟练"))
    ] + [
        {"label": seg("◆ 首领见闻", ui.BROADCAST_HOLY, True), "action": {"type": "minecraft:run_command", "command": "/trigger rpg_x_do set 4"}},
        {"label": seg("‹ 旅程", ui.BROADCAST_BODY), "action": {"type": "minecraft:run_command", "command": "/trigger rpg_panel set 22"}},
    ]
    j_lines = [
        "scoreboard players enable @s rpg_x_do",
        "scoreboard players add @s rpg_bg_met 0",
        "execute store result storage rpg:bossgen j.met int 1 run scoreboard players get @s rpg_bg_met",
        "function %s with storage rpg:bossgen j" % X("journal/page_m"),
    ]
    fn("journal/open", j_lines)

    pm = [
        "data modify storage rpg:panel ui set value " + J(ui.darken({
            "title": ["", seg("旅程 · ", ui.BROADCAST_HOLY, True), seg("首领见闻", ui.BROADCAST_NAME, True), seg(" " + ui.fraktur("Bestiary"), ui.BROADCAST_GLOSS)],
            "body": [""],
            "actions": acts4,
        })),
        "data modify storage rpg:panel ui.tab set value 5",
        "$data modify storage rpg:panel ui.body append value " + J(ui.darken(seg("已首遇 $(met) / %d 位首领（首次遭遇自动记入，每次探索点 +15）\n\n" % len(JOURNAL_ENTRIES), ui.BROADCAST_BODY))),
    ]
    for key, zh, sub, col in JOURNAL_ENTRIES:
        pm.append("execute if entity @s[tag=rpg.bg.met.%s] run data modify storage rpg:panel ui.body append value %s"
                  % (key, J(ui.darken({"text": "", "extra": [seg("✓ " + zh, col, True), seg("　" + sub, ui.BROADCAST_BODY)]}))))
        pm.append("execute unless entity @s[tag=rpg.bg.met.%s] run data modify storage rpg:panel ui.body append value %s"
                  % (key, J(ui.darken({"text": "", "extra": [seg("？ ？？？", ui.MUTED), seg("　" + sub, ui.MUTED)]}))))
        if key in BOSSES:
            pm.append("execute if entity @s[tag=rpg.bg.unfin.%s] run data modify storage rpg:panel ui.body append value %s"
                      % (key, J(ui.darken(seg("　[未竟]", ui.WARN, True)))))
        pm.append("data modify storage rpg:panel ui.body append value %s" % J(ui.darken(seg("\n"))))
    pm.append("function rpg:panel/ui/show")
    fn("journal/page_m", pm)

    # 在见闻录 do 和 1..3 页按钮里追加「首领见闻」入口
    patch_fn("explore/do.mcfunction", X("journal/open"),
             "execute if score #do rpg_xb matches 4 run function %s\n" % X("journal/open"), where="end")
    btn4 = J(ui.darken({"label": seg("首领见闻", ui.BROADCAST_BODY, False),
                        "action": {"type": "minecraft:run_command", "command": "/trigger rpg_x_do set 4"}}))
    for pno in (1, 2, 3):
        rel = "explore/page%d_m.mcfunction" % pno
        patch_fn(rel, "rpg_x_do set 4",
                 "data modify storage rpg:panel ui.actions append value %s\n" % btn4,
                 where="function rpg:panel/ui/show")

    # 在面板「真名与弱点调查」（手记）页补一行七柱结案与封印计数
    patch_fn(
        "panel/inquest.mcfunction",
        "v.bg_exc",
        "scoreboard players add @s rpg_bg_exc 0\n"
        "scoreboard players add @s rpg_bg_slc 0\n"
        "execute store result storage rpg:panel v.bg_exc int 1 run scoreboard players get @s rpg_bg_exc\n"
        "execute store result storage rpg:panel v.bg_slc int 1 run scoreboard players get @s rpg_bg_slc\n",
        where="function rpg:panel/pages/panel_inquest with storage rpg:panel v",
    )
    inquest_row = (
        "$data modify storage rpg:panel ui.body append value "
        + J(ui.darken({
            "text": "",
            "extra": [
                seg("\n◆ ", ui.BROADCAST_GLOSS),
                seg("七柱结案：", ui.BROADCAST_BODY),
                seg("$(bg_exc) / 7", ui.HOLY, True),
                seg("　封印领主：", ui.BROADCAST_BODY),
                seg("$(bg_slc) / 3\n", ui.RITUAL, True),
            ],
        }))
        + "\n"
    )
    patch_fn("panel/pages/panel_inquest.mcfunction", "$(bg_exc)", inquest_row,
             where="data modify storage rpg:panel ui.actions append value")


# ============================================================================ 管理 / 调试命令
def build_admin():
    for b in BOSSES:
        fn("admin/trigger_%s" % b, [
            "scoreboard players set #req_via %s %d" % (O, VIA_CODE["advent"]),
            "scoreboard players set #req_lair %s 0" % O,
            "scoreboard players set #req_item %s 0" % O,
            "function %s" % X("b/%s/request" % b),
        ])
    fn("admin/give_medal", ["function %s" % X("give/crusader_medal")])
    fn("admin/give_summons", ["function %s" % X("give/summons")])
    fn("admin/give_case7", ["function %s" % X("give/case7")])
    fn("admin/give_ring", ["function %s" % X("give/solomon_ring")])
    fn("admin/give_feather", ["function %s" % X("give/michael_feather")])
    fn("admin/give_all_embers", ["function %s" % X("give/ember_%d" % n) for n in range(1, 8)])
    fn("admin/give_all_remains", ["function %s" % X("give/remains_%d" % n) for n in range(1, 8)])

    fn("admin/start_hunt", [
        "function rpg:events/end",
        "execute store result score #now rpg_ev run time query gametime",
        "function %s" % X("hunt/ev_start"),
    ])
    fn("admin/start_fire_trial", [
        "function rpg:events/end",
        "execute store result score #now rpg_ev run time query gametime",
        "function %s" % X("jacques/ev_start"),
    ])
    fn("admin/heresy_add5", ["function %s" % X("heresy/add_5")])
    fn("admin/heresy_set20", ["scoreboard players set @s rpg_heresy 20", "function %s" % X("heresy/sync")])
    fn("admin/heresy_clear", ["function %s" % X("heresy/clear")])
    fn("admin/place_cathedral", [
        "execute at @s positioned over motion_blocking_no_leaves run function %s" % X("cathedral/place_here"),
        "execute if score #place_ok %s matches 0 run %s"
        % (O, say_sys("@s", "圣城大教堂", "周围 111×162 范围有未加载区块，请调高视距或靠近后重试。", ui.WARN)),
    ])
    fn("admin/place_outpost", [
        "execute at @s positioned over motion_blocking_no_leaves run function %s" % X("jacques/outpost_place_here"),
        "execute if score #place_ok %s matches 0 run %s"
        % (O, say_sys("@s", "圣殿前哨", "周围 75×75 范围有未加载区块，请调高视距后重试。", ui.WARN)),
    ])
    for n in range(1, 8):
        fn("admin/place_throne_%d" % n, [
            "execute at @s positioned over motion_blocking_no_leaves run function %s" % X("throne/place_here_%d" % n),
            "execute if score #place_ok %s matches 0 run %s"
            % (O, say_sys("@s", "罪之王座", "北方 117×117 范围有未加载区块，请调高视距（≥10 区块）或稍向北走几步后重试。", ui.WARN)),
        ])
    fn("admin/vacancy_on", ["function %s" % X("usurper/vacancy_start")])
    fn("admin/vacancy_off", ["function %s" % X("usurper/vacancy_expire")])

    reset = ["# 重置全部 BOSS 生成全服冷却与执行者个人冷却"]
    for b in BOSSES:
        reset.append("scoreboard players set #cd_%s %s 0" % (b, O))
        reset.append("scoreboard players set @s rpg_bg_cd_%s 0" % b)
    for n in range(1, 8):
        reset.append("scoreboard players set #th_cd%d %s 0" % (n, O))
        reset.append("scoreboard players set @s rpg_bg_cd_l%d 0" % n)
    reset.append("scoreboard players set #cd_tide_lord %s 0" % O)
    reset.append("scoreboard players set @s rpg_bg_cd_hunt 0")
    reset.append(say_sys("@s", "首领调度", "已重置全部全服与个人冷却。"))
    fn("admin/reset_cd", reset)

    clear = ["# 取消所有正在进行的预兆、清空队列并清扫 FX"]
    for b in BOSSES:
        clear += [
            "scoreboard players set #st_%s %s 0" % (b, O),
            "scoreboard players set #nat_%s %s 0" % (b, O),
            "scoreboard players set #h_%s %s 0" % (b, O),
            "scoreboard players set #q1_%s %s 0" % (b, O),
            "scoreboard players set #q2_%s %s 0" % (b, O),
            "scoreboard players set #q3_%s %s 0" % (b, O),
            "scoreboard players set #qw_%s %s 0" % (b, O),
        ]
    for n in range(1, 8):
        clear.append("scoreboard players set #th_lit%d %s 0" % (n, O))
    clear += [
        "kill @e[type=minecraft:marker,tag=rpg.bg.drop]",
        "kill @e[tag=rpg.bg.fx]",
        "function %s" % X("jacques/clear_escort"),
        say_sys("@s", "首领调度", "已清空全部预兆、队列与视觉实体。"),
    ]
    fn("admin/clear_all", clear)

    fn("admin/status", [
        say_sys("@s", "首领调度", "运行状态："),
        'tellraw @s ["",{"text":"  active_nat=","color":"gray"},{"score":{"name":"#active_nat","objective":"rpg_bg"},"color":"white"},'
        '{"text":" vacant=","color":"gray"},{"score":{"name":"#vacant","objective":"rpg_bg"},"color":"white"},'
        '{"text":" cath=","color":"gray"},{"score":{"name":"#cath_built","objective":"rpg_bg"},"color":"white"},'
        '{"text":" outpost=","color":"gray"},{"score":{"name":"#outpost_built","objective":"rpg_bg"},"color":"white"},'
        '{"text":" heresy=","color":"gray"},{"score":{"name":"@s","objective":"rpg_heresy"},"color":"white"},'
        '{"text":" exc=","color":"gray"},{"score":{"name":"@s","objective":"rpg_bg_exc"},"color":"white"},'
        '{"text":" slc=","color":"gray"},{"score":{"name":"@s","objective":"rpg_bg_slc"},"color":"white"}]',
    ])


def main():
    shutil.rmtree(os.path.join(FUNC, "bossgen"), ignore_errors=True)
    shutil.rmtree(os.path.join(LOOT, "bossgen"), ignore_errors=True)
    shutil.rmtree(os.path.join(ADV, "bossgen"), ignore_errors=True)
    shutil.rmtree(os.path.join(PRED, "bossgen"), ignore_errors=True)
    shutil.rmtree(os.path.join(IMOD, "bossgen"), ignore_errors=True)
    copy_user_structs()
    write_fx_tags()
    build_core()
    for b, cfg in BOSSES.items():
        build_boss_machine(b, cfg)
    build_saul()
    build_heresy_and_hunt()
    build_jacques()
    build_cathedral_pope_usurper()
    build_michael()
    build_thrones_and_lucifer()
    build_step7_polish()
    build_admin()
    print("bossgen: %d functions, %d bosses, %d fx hook tags" % (COUNT[0], len(BOSSES), len(FX_HOOKS)))


if __name__ == "__main__":
    main()
