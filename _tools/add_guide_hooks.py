# -*- coding: utf-8 -*-
"""游戏指引的逻辑触发与老存档补齐（「游戏指引与新手流程 · 优化策划书」，2026-12-04，Antigravity）。

    python add_guide_hooks.py ../rpg

按 Claude 留好的接入点（guide_spec.py / add_guide.py）接齐全部逻辑：
  1. 老存档初始化（rpg:guide/hooks/init_player）：
     - 首次上线静默屏蔽已越过的情境提示（避免老玩家刷屏）与开局速查弹窗；
     - 立即按现有计分点亮已做到的旅途节点与已完成章节。
  2. 周期同步（rpg:guide/hooks/sync，每 4 秒跑一次，挂进 rpg:guide/sec）：
     - 同步全部 14 个带 done 计分条件的节点 + 5 个可由计分/标签判定的节点（biomes/truename/boss_human/boss_heaven/bench）；
     - 检查原质阶位（tier2/5/7）、魔化档位（taint30/60）、手持锻造武器（weapon）、带符石武器（stone）、圣器/罪器（relic）。
  3. 全部 11 个 done=None 节点的实时触发钩子：
     - refine（洗炼/镀金/符文/符石）、bench（图纸锻造/材料转换/熔铸/拆解/升档）、trade（villager_trade 进度）、
       biomes（20 群系初见）、event（事件 1–5）、blueprint（21 张图纸背包进度）、arts（格斗出招 arts/post）、
       truename（7 柱真名揭示）、taint（魔化满后存活/逆圣化/降临散去）、boss_human / boss_heaven（首杀记账）；
     - 额外：pact 节点除签约外，翻看未签契约书或毁约亦计入（不强迫圣力玩家签约）。
  4. 全部 17 条情境提示（rpg:guide/tip/<键>）触发钩子：
     - 背包进度：blank、stone、blueprint、relic、rite、pactbook（开局前触发自动 revoke，不提前消耗）；
     - 实时事件：elite（精英血条出现）、night（罪潮之夜）、omen（#rpg:bossgen_fx/omen_start 与魔化降临）、
       town（首次进镇 1..20 与故乡抵达）、death（首次死亡复活后弹出）。
  5. 开局结束自动弹一次按键速查（rpg:guide/keys_once）：
     - 挂在 onboard/finish 后延迟 4 秒、等故乡落地完成（tag=!rpg.tw.wait）后弹出，不压欢迎标题。
"""
import glob
import io
import json
import os
import sys

import guide_spec as G

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
DATA = os.path.join(DP, "data", "rpg")
FUNC = os.path.join(DATA, "function")
LOOT = os.path.join(DATA, "loot_table")
ADV = os.path.join(DATA, "advancement", "guide_hooks")
TAGS = os.path.join(DATA, "tags", "function")
P = "rpg:guide"
H = "rpg:guide/hooks"
O = "rpg_gd"

COUNT_FN = [0]
COUNT_ADV = [0]
COUNT_PATCH = [0]


# ============================================================================ 工具函数
def fn(rel, lines):
    path = os.path.join(FUNC, "guide", "hooks", rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    COUNT_FN[0] += 1


def wj(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
    COUNT_ADV[0] += 1


def patch_fn(rel, marker, snippet, where="end", after=True):
    """安全、幂等地往已有 mcfunction 注入一行/多行命令。"""
    path = os.path.join(FUNC, rel)
    if not os.path.isfile(path):
        raise SystemExit("add_guide_hooks: 找不到目标函数 %s" % path)
    with io.open(path, encoding="utf-8") as fh:
        text = fh.read()
    if marker in text:
        return False
    block = snippet if snippet.endswith("\n") else (snippet + "\n")
    if where == "end":
        if text and not text.endswith("\n"):
            text += "\n"
        text += block
    elif where == "start":
        text = block + text
    else:
        idx = text.find(where)
        if idx < 0:
            raise SystemExit("add_guide_hooks: %s 里找不到锚点 %r" % (rel, where))
        if after:
            nl = text.find("\n", idx)
            pos = len(text) if nl < 0 else nl + 1
            text = text[:pos] + block + text[pos:]
        else:
            pos = idx + 1 if where.startswith("\n") else idx
            text = text[:pos] + block + text[pos:]
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    COUNT_PATCH[0] += 1
    return True


def hook_rpg_tag(tag_rel, fn_id):
    path = os.path.join(TAGS, tag_rel + ".json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    doc = json.load(io.open(path, encoding="utf-8")) if os.path.isfile(path) else {"values": []}
    if fn_id not in doc.setdefault("values", []):
        doc["values"].append(fn_id)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)


def list_blueprints():
    bp_dir = os.path.join(LOOT, "world", "bp")
    if not os.path.isdir(bp_dir):
        return []
    return sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(bp_dir, "*.json")))


# ============================================================================ 1. 老存档初始化与周期同步
def build_sync_and_init():
    # 老存档检测：首次跑触发器时，把老玩家已经跨过的提示静默标为看过，并把已达成的进度一次性点亮
    fn("init_player", [
        "# 首次进入指引触发系统（as 玩家）：老存档静默屏蔽已越过的提示，再同步已达成节点",
        "execute if entity @s[tag=rpg.gd.h_init] run return 0",
        "tag @s add rpg.gd.h_init",
        "scoreboard players set #vet %s 0" % O,
        "execute if score @s rpg_ob matches 100 if score @s rpg_sef matches 2.. run scoreboard players set #vet %s 1" % O,
        "execute if score @s rpg_ob matches 100 if score @s rpg_tl_gift matches 1.. run scoreboard players set #vet %s 1" % O,
        "execute if score @s rpg_ob matches 100 if score @s rpg_el_kill matches 1.. run scoreboard players set #vet %s 1" % O,
        "execute if score @s rpg_ob matches 100 if score @s rpg_ex_rites matches 1.. run scoreboard players set #vet %s 1" % O,
        "execute if score @s rpg_ob matches 100 if score @s rpg_bt_total matches 1.. run scoreboard players set #vet %s 1" % O,
        "execute if score @s rpg_ob matches 100 if score @s rpg_xb_n matches 5.. run scoreboard players set #vet %s 1" % O,
        "execute if score #vet %s matches 1 run function %s/suppress_veteran" % (O, H),
        "function %s/sync_one" % H,
    ])

    fn("suppress_veteran", [
        "# 老存档：已满足或已越过的情境提示直接算看过，避免上线刷屏",
        "tag @s add rpg.gd.keys_seen",
        "execute if score @s rpg_gear matches 1.. run tag @s add rpg.gd.t.blank",
        "execute if score @s rpg_gear matches 1.. run tag @s add rpg.gd.t.weapon",
        "execute if score @s rpg_el_kill matches 1.. run tag @s add rpg.gd.t.elite",
        "execute if score @s rpg_taint matches 30.. run tag @s add rpg.gd.t.taint30",
        "execute if score @s rpg_ex_rites matches 1.. run tag @s add rpg.gd.t.taint30",
        "execute if score @s rpg_taint matches 60.. run tag @s add rpg.gd.t.taint60",
        "execute if score @s rpg_ex_rites matches 1.. run tag @s add rpg.gd.t.taint60",
        "execute if score @s rpg_sef matches 3.. run tag @s add rpg.gd.t.tier2",
        "execute if score @s rpg_pillar matches 1.. run tag @s add rpg.gd.t.tier2",
        "execute if score @s rpg_sef matches 6.. run tag @s add rpg.gd.t.tier5",
        "execute if score @s rpg_force matches 1.. run tag @s add rpg.gd.t.tier5",
        "execute if score @s rpg_sef matches 8.. run tag @s add rpg.gd.t.tier7",
        "execute if score @s rpg_daath matches 1.. run tag @s add rpg.gd.t.tier7",
        "execute if score @s rpg_tl_gift matches 1.. run tag @s add rpg.gd.t.town",
        "execute if score @s rpg_tw_at matches 1.. run tag @s add rpg.gd.t.town",
        "execute if score @s rpg_ex_rites matches 1.. run tag @s add rpg.gd.t.rite",
        "execute if score @s rpg_pact matches 1.. run tag @s add rpg.gd.t.pactbook",
        "execute if score @s rpg_pa_fg matches 1.. run tag @s add rpg.gd.t.blueprint",
    ] + [
        "execute if entity @s[tag=rpg.name.%d] run tag @s add rpg.gd.t.rite" % i for i in range(1, 8)
    ])

    # 单玩家周期同步（每 4 秒运行，也供 init_player 首次登录立即调用）
    sync = ["# 同步已有计分可判定的旅途节点 + 状态类情境提示（as 玩家）"]
    # 1) 14 个带 done 字段的节点（严格读自 guide_spec.NODES）
    for n in G.NODES:
        if n["done"]:
            sync.append(
                "execute if entity @s[advancements={%s/%s=false},%s] run function %s/done/%s"
                % (P, n["key"], n["done"], P, n["key"])
            )
    # 2) 5 个 done=None 但有计分/标签可辅助判定（含老存档补齐）的节点
    sync.append(
        "execute if entity @s[advancements={%s/biomes=false},scores={rpg_xb_n=5..}] run function %s/done/biomes"
        % (P, P)
    )
    sync.append(
        "execute if entity @s[advancements={%s/bench=false},scores={rpg_pa_fg=1..}] run function %s/done/bench"
        % (P, P)
    )
    sync.append(
        "execute if entity @s[advancements={%s/bench=false},scores={rpg_alc_made=1..}] run function %s/done/bench"
        % (P, P)
    )
    for i in range(1, 8):
        sync.append(
            "execute if entity @s[advancements={%s/truename=false},tag=rpg.name.%d] run function %s/done/truename"
            % (P, i, P)
        )
    for sc in G.BOSS_HUMAN:
        sync.append(
            "execute if entity @s[advancements={%s/boss_human=false}] if score @s %s matches 1.. run function %s/done/boss_human"
            % (P, sc, P)
        )
    for sc in G.BOSS_HEAVEN:
        sync.append(
            "execute if entity @s[advancements={%s/boss_heaven=false}] if score @s %s matches 1.. run function %s/done/boss_heaven"
            % (P, sc, P)
        )
    # 3) 状态/阶位/魔化/手持类情境提示（仅在开局完成后触发，避免打断教学）
    sync += [
        "execute unless score @s rpg_ob matches 100 run return 0",
        "execute if entity @s[tag=!rpg.gd.t.tier2,scores={rpg_sef=2..}] run function %s/tip/tier2" % P,
        "execute if entity @s[tag=!rpg.gd.t.tier5,scores={rpg_sef=5..}] run function %s/tip/tier5" % P,
        "execute if entity @s[tag=!rpg.gd.t.tier7,scores={rpg_sef=7..}] run function %s/tip/tier7" % P,
        "execute if entity @s[tag=!rpg.gd.t.taint30,scores={rpg_taint=30..}] run function %s/tip/taint30" % P,
        "execute if entity @s[tag=!rpg.gd.t.taint60,scores={rpg_taint=60..}] run function %s/tip/taint60" % P,
        # 第一次手持锻造过的武器（主手为 rpg_eq 武器类）
        "execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand #minecraft:swords[minecraft:custom_data~{rpg_eq:{}}] run function %s/tip/weapon" % P,
        "execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand #minecraft:axes[minecraft:custom_data~{rpg_eq:{}}] run function %s/tip/weapon" % P,
        "execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand #minecraft:spears[minecraft:custom_data~{rpg_eq:{}}] run function %s/tip/weapon" % P,
        "execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand minecraft:mace[minecraft:custom_data~{rpg_eq:{}}] run function %s/tip/weapon" % P,
        "execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand minecraft:bow[minecraft:custom_data~{rpg_eq:{}}] run function %s/tip/weapon" % P,
        "execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand minecraft:crossbow[minecraft:custom_data~{rpg_eq:{}}] run function %s/tip/weapon" % P,
        # 兜底：已镶嵌符石的武器在手也触发一次 stone 提示
        "execute if entity @s[tag=!rpg.gd.t.stone,tag=rpg.fg.sm] run function %s/tip/stone" % P,
        # 兜底：手持圣器（rpg.holy 已排除了驱魔粉笔/铃等工具）或罪器时触发 relic 提示
        "execute if entity @s[tag=!rpg.gd.t.relic,tag=rpg.holy] run function %s/tip/relic" % P,
        "execute if entity @s[tag=!rpg.gd.t.relic,tag=rpg.h.devil_tag1] run function %s/tip/relic" % P,
        "execute if entity @s[tag=!rpg.gd.t.relic,tag=rpg.h.devil_weapon_tag1] run function %s/tip/relic" % P,
    ]
    fn("sync_one", sync)

    # 复活检测（首次死亡后等玩家点复活、血量恢复 > 0 再弹出死亡提示，不被死亡界面盖住）
    fn("check_respawn", [
        "execute store result score #hp %s run data get entity @s Health" % O,
        "execute unless score #hp %s matches 1.. run return 0" % O,
        "tag @s remove rpg.gd.just_died",
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "execute if score @s rpg_ob matches 100 run function %s/tip/death" % P,
    ])

    # 开局结束延迟弹一次按键速查（等故乡落地且欢迎标题淡出）
    fn("keys_tick", [
        "scoreboard players remove @s rpg_gd_kt 1",
        "execute if score @s rpg_gd_kt matches 1.. run return 0",
        "tag @s remove rpg.gd.keys_pend",
        "function %s/keys_once" % P,
    ])

    # 每秒入口（挂进 rpg:guide/sec）：初始化新/老玩家、死亡复活提示、开局速查倒计时、每 4 秒同步计分
    fn("sec", [
        "execute as @a[tag=!rpg.gd.h_init] run function %s/init_player" % H,
        "execute as @a[tag=rpg.gd.just_died,gamemode=!spectator] run function %s/check_respawn" % H,
        "execute as @a[tag=rpg.gd.keys_pend,tag=!rpg.tw.wait,tag=!rpg.ob,scores={rpg_ob=100},gamemode=!spectator] run function %s/keys_tick" % H,
        "scoreboard players add #hs %s 1" % O,
        "execute if score #hs %s matches 4.. run function %s/sync_all" % (O, H),
    ])
    fn("sync_all", [
        "scoreboard players set #hs %s 0" % O,
        "execute as @a[gamemode=!spectator] run function %s/sync_one" % H,
    ])

    patch_fn("guide/load.mcfunction", "rpg_gd_kt",
             "scoreboard objectives add rpg_gd_kt dummy\n", where="end")
    patch_fn("guide/sec.mcfunction", H + "/sec",
             "function %s/sec\n" % H, where="end")


# ============================================================================ 2. 隐藏进度触发器（背包物品 + 商人交易）
def _inv_adv(name, criteria_map, reward_fn):
    crit = {}
    for ck, cd_snbt in criteria_map.items():
        crit[ck] = {
            "trigger": "minecraft:inventory_changed",
            "conditions": {
                "items": [{"predicates": {"minecraft:custom_data": cd_snbt}}]
            },
        }
    wj(os.path.join(ADV, name + ".json"), {
        "criteria": crit,
        "requirements": [list(crit.keys())],
        "rewards": {"function": reward_fn},
    })


def build_advancements():
    # 节点 trade：向任意商人买一次东西
    wj(os.path.join(ADV, "trade.json"), {
        "criteria": {"deal": {"trigger": "minecraft:villager_trade"}},
        "requirements": [["deal"]],
        "rewards": {"function": "%s/on_trade" % H},
    })
    fn("on_trade", [
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "function %s/done/trade" % P,
    ])

    # 提示 blank：第一次拿到器胚 / 魂火冶炼材料
    _inv_adv("got_blank", {
        "blank": '{rpg_mat:"blank"}',
        "soul": '{rpg_mat:"soul"}',
        "wash": '{rpg_mat:"wash_gem"}',
        "gild": '{rpg_mat:"gild_leaf"}',
    }, "%s/on_blank" % H)
    fn("on_blank", [
        "execute unless score @s rpg_ob matches 100 run return run advancement revoke @s only rpg:guide_hooks/got_blank",
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "function %s/tip/blank" % P,
    ])

    # 提示 stone：第一次持有锻造符石 / 铸造之石
    _inv_adv("got_stone", {
        "stone": '{rpg_mat:"stone"}',
        "fstone": '{rpg_mat:"forge_stone"}',
    }, "%s/on_stone" % H)
    fn("on_stone", [
        "execute unless score @s rpg_ob matches 100 run return run advancement revoke @s only rpg:guide_hooks/got_stone",
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "function %s/tip/stone" % P,
    ])

    # 节点 blueprint + 提示 blueprint：第一次拿到 21 张图纸中的任意一张
    bps = list_blueprints()
    assert bps, "add_guide_hooks: loot_table/world/bp/ 下没有找到图纸"
    _inv_adv("got_blueprint", {
        "bp_%s" % bp: '{rpg_bp:"%s"}' % bp for bp in bps
    }, "%s/on_blueprint" % H)
    fn("on_blueprint", [
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "function %s/done/blueprint" % P,
        "execute unless score @s rpg_ob matches 100 run return run advancement revoke @s only rpg:guide_hooks/got_blueprint",
        "function %s/tip/blueprint" % P,
    ])

    # 提示 relic：第一次拿到罪器（圣器由 sync_one 经 rpg.holy 兜底，避免把带 holy_weapon_tag 的驱魔粉笔误判为圣器）
    _inv_adv("got_relic", {
        "devil": "{devil_tag:1b}",
        "devil_w": "{devil_weapon_tag:1b}",
    }, "%s/on_relic" % H)
    fn("on_relic", [
        "execute unless score @s rpg_ob matches 100 run return run advancement revoke @s only rpg:guide_hooks/got_relic",
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "function %s/tip/relic" % P,
    ])

    # 提示 rite：第一次拿到驱魔工具（粉笔 / 铃 / 香 / 魂灯 / 钉 / 驱魔图腾）
    _inv_adv("got_rite", {
        "tool": "{rpg_rite_tool:1b}",
        "totem": "{totem_tag:1b}",
    }, "%s/on_rite" % H)
    fn("on_rite", [
        "execute unless score @s rpg_ob matches 100 run return run advancement revoke @s only rpg:guide_hooks/got_rite",
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "function %s/tip/rite" % P,
    ])

    # 提示 pactbook：第一次拿到未签名契约书
    _inv_adv("got_pactbook", {
        "pact": "{pact_tag:1b}",
    }, "%s/on_pactbook" % H)
    fn("on_pactbook", [
        "execute unless score @s rpg_ob matches 100 run return run advancement revoke @s only rpg:guide_hooks/got_pactbook",
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "execute if score @s rpg_pact matches 1.. run return 0",
        "function %s/tip/pactbook" % P,
    ])


# ============================================================================ 3. 各系统实时事件钩子
def build_event_hooks():
    # ---- 节点 refine：洗炼、镀金、镶嵌符文、镶嵌符石 ----
    patch_fn("forge/op/wash/do.mcfunction", P + "/done/refine",
             "function %s/done/refine\n" % P, where="function rpg:forge/ui/done", after=False)
    patch_fn("forge/op/gild/do.mcfunction", P + "/done/refine",
             "function %s/done/refine\n" % P, where="end")
    patch_fn("forge/op/rune/put.mcfunction", P + "/done/refine",
             "function %s/done/refine\n" % P, where="end")
    for p in sorted(glob.glob(os.path.join(FUNC, "forge", "op", "stone", "do_*.mcfunction"))):
        rel = os.path.relpath(p, FUNC).replace("\\", "/")
        patch_fn(rel, P + "/done/refine",
                 "function %s/done/refine\n" % P, where="function rpg:forge/ui/done", after=False)

    # ---- 节点 bench：图纸锻造、材料转换、熔铸/拆解/升档、炼药/制器 ----
    for p in sorted(glob.glob(os.path.join(FUNC, "forge", "bp", "make_*.mcfunction"))):
        rel = os.path.relpath(p, FUNC).replace("\\", "/")
        patch_fn(rel, P + "/done/bench", "function %s/done/bench\n" % P, where="end")
    for p in sorted(glob.glob(os.path.join(FUNC, "forge", "conv", "c*.mcfunction"))):
        rel = os.path.relpath(p, FUNC).replace("\\", "/")
        patch_fn(rel, P + "/done/bench", "function %s/done/bench\n" % P, where="end")
    for rel in ("forge/fuse/do_fuse.mcfunction", "forge/fuse/do_salvage.mcfunction", "forge/fuse/do_up.mcfunction"):
        patch_fn(rel, P + "/done/bench", "function %s/done/bench\n" % P, where="end")
    for p in sorted(glob.glob(os.path.join(FUNC, "alc", "make_*.mcfunction"))):
        rel = os.path.relpath(p, FUNC).replace("\\", "/")
        patch_fn(rel, P + "/done/bench", "function %s/done/bench\n" % P, where="end")

    # ---- 节点 biomes：发现第 5 个群系立即点亮 ----
    for p in sorted(glob.glob(os.path.join(FUNC, "explore", "first", "*.mcfunction"))):
        rel = os.path.relpath(p, FUNC).replace("\\", "/")
        patch_fn(rel, P + "/done/biomes",
                 "execute if score @s rpg_xb_n matches 5.. run function %s/done/biomes\n" % P, where="end")

    # ---- 节点 event + 提示 night（世界事件 1..5）----
    fn("on_tide_start", [
        "execute unless entity @s[tag=rpg.gd.h_init] run function %s/init_player" % H,
        "function %s/done/event" % P,
        "function %s/tip/night" % P,
    ])
    patch_fn("events/e1/start.mcfunction", H + "/on_tide_start",
             "execute as @a[scores={rpg_ob=100},gamemode=!spectator] run function %s/on_tide_start\n" % H,
             where="end")
    patch_fn("events/e1/kill.mcfunction", P + "/done/event",
             "function %s/done/event\n" % P, where="end")
    patch_fn("events/e2/start.mcfunction", P + "/done/event",
             "execute at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] as @a[distance=..96,scores={rpg_ob=100},gamemode=!spectator] run function %s/done/event\n" % P,
             where="end")
    patch_fn("events/e2/reward.mcfunction", P + "/done/event",
             "function %s/done/event\n" % P, where="end")
    patch_fn("events/e3/start.mcfunction", P + "/done/event",
             "execute at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] as @a[distance=..96,scores={rpg_ob=100},gamemode=!spectator] run function %s/done/event\n" % P,
             where="end")
    patch_fn("events/e3/reward.mcfunction", P + "/done/event",
             "function %s/done/event\n" % P, where="end")
    patch_fn("events/e4/start.mcfunction", P + "/done/event",
             "execute at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] as @a[distance=..64,scores={rpg_ob=100},gamemode=!spectator] run function %s/done/event\n" % P,
             where="end")
    patch_fn("events/e4/kill.mcfunction", P + "/done/event",
             "function %s/done/event\n" % P, where="end")
    patch_fn("events/e5/start.mcfunction", P + "/done/event",
             "execute at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] as @a[distance=..64,scores={rpg_ob=100},gamemode=!spectator] run function %s/done/event\n" % P,
             where="end")

    # ---- 节点 arts：格斗模式放一次技能 ----
    patch_fn("arts/post.mcfunction", P + "/done/arts",
             "function %s/done/arts\n" % P, where="end")

    # ---- 节点 truename：完成任意一柱真名调查 ----
    for i in range(1, 8):
        patch_fn("inquest/reveal/%d.mcfunction" % i, P + "/done/truename",
                 "function %s/done/truename\n" % P, where="end")

    # ---- 节点 pact 补充：看条款选择拒绝或毁约也计入（不只签约）----
    patch_fn("pact/sign.mcfunction", P + "/done/pact",
             "function %s/done/pact\n" % P, where="end")
    patch_fn("pact/renounce.mcfunction", P + "/done/pact",
             "function %s/done/pact\n" % P, where="end")

    # ---- 节点 taint：魔化满过一次，又活了下来 + 提示 taint30 / taint60 / omen ----
    fn("taint_survived", [
        "tag @s remove rpg.gd.was_full",
        "function %s/done/taint" % P,
    ])
    patch_fn("taint/full.mcfunction", "rpg.gd.was_full",
             "tag @s add rpg.gd.was_full\n", where="end")
    patch_fn("taint/step.mcfunction", H + "/taint_survived",
             "# 游戏指引：魔化档位提示与满魔化存活判定（add_guide_hooks.py）\n"
             "execute if score @s rpg_ob matches 100 if score @s rpg_taint matches 30.. if entity @s[tag=!rpg.gd.t.taint30] run function %s/tip/taint30\n"
             "execute if score @s rpg_ob matches 100 if score @s rpg_taint matches 60.. if entity @s[tag=!rpg.gd.t.taint60] run function %s/tip/taint60\n"
             "execute if entity @s[tag=rpg.gd.was_full,tag=!rpg.taint.full,scores={rpg_taint=..99}] unless entity @e[type=minecraft:vindicator,tag=rpg.advent,distance=..48] run function %s/taint_survived\n"
             % (P, P, H),
             where="end")
    patch_fn("rite/inv_grant.mcfunction", H + "/taint_survived",
             "execute if entity @s[tag=rpg.gd.was_full] run function %s/taint_survived\n" % H,
             where="end")
    patch_fn("taint/advent_gone.mcfunction", H + "/taint_survived",
             "execute as @a[tag=rpg.gd.was_full,distance=..64,gamemode=!spectator] run function %s/taint_survived\n" % H,
             where="\nkill @s", after=False)

    # ---- 提示 omen：BOSS 预兆（#rpg:bossgen_fx/omen_start）+ 魔化降临（taint/advent）----
    fn("on_bossgen_omen", [
        "execute as @a[distance=..80,scores={rpg_ob=100},tag=!rpg.gd.t.omen,gamemode=!spectator] run function %s/tip/omen" % P,
    ])
    hook_rpg_tag("bossgen_fx/omen_start", "%s/on_bossgen_omen" % H)
    patch_fn("taint/advent.mcfunction", P + "/tip/omen",
             "execute if score @s rpg_ob matches 100 run function %s/tip/omen\n" % P,
             where="end")

    # ---- 节点 boss_human / boss_heaven：首杀记账即时点亮 ----
    for slug in ("saul", "jacques", "pope", "usurper"):
        patch_fn("sephira/boss/cr_%s.mcfunction" % slug, P + "/done/boss_human",
                 "function %s/done/boss_human\n" % P, where="start")
    for slug in ("michael", "lucifer"):
        patch_fn("sephira/boss/cr_%s.mcfunction" % slug, P + "/done/boss_heaven",
                 "function %s/done/boss_heaven\n" % P, where="start")

    # ---- 提示 elite：第一次靠近任意精英（普通与首领均走 elite/each，1 Hz 仅在有精英时跑）----
    patch_fn("elite/each.mcfunction", P + "/tip/elite",
             "execute as @a[distance=..20,scores={rpg_ob=100},tag=!rpg.gd.t.elite,gamemode=!spectator] run function %s/tip/elite\n" % P,
             where="end")

    # ---- 提示 town：第一次进入城镇（1..20，不含野外地标 21..24）----
    patch_fn("town/where.mcfunction", P + "/tip/town",
             "execute if score #w rpg_tw matches 1..20 if score @s rpg_ob matches 100 run function %s/tip/town\n" % P,
             where="function rpg:explore/town_visit", after=True)
    patch_fn("town/life/arrive.mcfunction", P + "/tip/town",
             "execute if score @s rpg_ob matches 100 run function %s/tip/town\n" % P,
             where="end")

    # ---- 提示 death + 魔化满时死亡清除 was_full ----
    patch_fn("town/life/died.mcfunction", "rpg.gd.just_died",
             "execute if score @s rpg_ob matches 100 if entity @s[tag=!rpg.gd.t.death] run tag @s add rpg.gd.just_died\n"
             "execute if entity @s[tag=rpg.gd.was_full,tag=rpg.taint.full] run tag @s remove rpg.gd.was_full\n"
             "execute if entity @s[tag=rpg.gd.was_full] if entity @e[type=minecraft:vindicator,tag=rpg.advent,distance=..48] run tag @s remove rpg.gd.was_full\n",
             where="scoreboard players set @s rpg_tl_dc 0", after=True)

    # ---- 开局结束自动弹一次操作速查（延迟 4 秒，等故乡落地完成）----
    patch_fn("onboard/finish.mcfunction", "rpg.gd.keys_pend",
             "tag @s add rpg.gd.keys_pend\n"
             "scoreboard players set @s rpg_gd_kt 4\n"
             "function %s/done/onboard\n" % P,
             where="end")


def main():
    build_sync_and_init()
    build_advancements()
    build_event_hooks()
    print("guide_hooks: %d functions, %d hidden advancements, %d patched entrypoints"
          % (COUNT_FN[0], COUNT_ADV[0], COUNT_PATCH[0]))


if __name__ == "__main__":
    main()
