# -*- coding: utf-8 -*-
"""路西法终战（四阶段）前端挂钩：先交「空壳」，Antigravity 立刻能按名字调用，前端做完后同名替换。

依据：Claude Docs《路西法终战 · Antigravity 逻辑交接》「Claude 提供的前端挂钩」一节；清单与参数写进
_tools/lufinal_ref/HOOKS.md（本脚本同时重写它）。

规则：
* 只写还不存在的函数文件：真正的前端实现（以后的 add_lufinal_*.py）排在前面或后面都行，不会被空壳盖掉。
* 空壳只做一件事：给带 rpg.luf.debug 标签的人打一行日志，方便逻辑联调时看到调用顺序。
* 两个函数标签 #rpg:lufinal/cut_end、#rpg:lufinal/michael_hit 由前端在对应时刻调用，Antigravity 往 values 里追加自己的函数
  （追加，别整个覆盖）。

用法：python add_lufinal_hooks.py ../rpg
"""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rpg_ui_style as ui  # noqa: E402

NS = "rpg"
O = "rpg_lufinal"

# (函数路径, 宏参数, 执行者, 说明)
HOOKS = [
    # 过场、配音、血条
    ("lufinal/cut/play", "id", "任意", "播过场 A/B/C/D；进场时 #cut rpg_lufinal = 1..4，结束时调 #rpg:lufinal/cut_end（storage rpg:lufinal last_cut）"),
    ("lufinal/vo/say", "id", "任意", "播一句战斗台词 L02–L09、L14–L17、L20–L22：每场只播一次音，重复只出字幕，撞车排队"),
    ("lufinal/vo/reset", "", "任意", "清空「已播过」记录（过场 A 开始时前端自己会调）"),
    ("lufinal/bar/stage", "n", "任意", "血条横幅换成第 n 阶段的图案（1–4）"),
    # 界面文字（as 要看到的玩家）
    ("lufinal/say/u05", "", "玩家", "献祭后：30 秒内跳坑免摔伤（动作栏）"),
    ("lufinal/say/u06", "", "玩家", "在无底坑以外献祭：余烬只在无底坑共鸣"),
    ("lufinal/say/u07", "lord,move", "玩家", "七罪借权播报：lord = 柱号 2–7，move = 招式中文名"),
    ("lufinal/say/u08", "lord", "玩家", "罪果成熟播报"),
    ("lufinal/say/u09", "", "玩家", "金苹果落下播报"),
    ("lufinal/say/u10", "", "玩家", "真实与虚妄提示：只有真身有影子"),
    ("lufinal/say/u11", "", "玩家", "撒旦消化破绽：4 秒伤害翻倍"),
    ("lufinal/say/u12", "n", "玩家", "虚空池扩大到 n 格"),
    ("lufinal/say/u13", "", "玩家", "逆圣化：魔化翻成圣光（同时调 fx/sanctify）"),
    ("lufinal/say/u15", "players", "任意", "首杀全服播报，players = 参战玩家名字串"),
    # 七柱环、罪果、金苹果
    ("lufinal/pillars/warn", "lord", "任意", "借权前 0.8 秒：点亮第 lord 柱、罪印、光链连到路西法（之后 16 刻再放招）"),
    ("lufinal/pillars/duet", "a,b", "任意", "三阶段七罪合奏：两柱光链 + 合奏印"),
    ("lufinal/pillars/relight", "lord", "任意", "四阶段七罪归一：第 lord 柱复燃（1 = 傲慢，最后一步）"),
    ("lufinal/pillars/clear", "", "任意", "失败或重置：清掉七柱环全部显示"),
    ("lufinal/fruit/grow", "", "任意", "二阶段：树冠结出 6 颗青涩罪果（tag rpg.luf.fruit，rpg_luf_lord = 柱号）"),
    ("lufinal/fruit/ripen", "lord", "任意", "第 lord 颗罪果成熟：变成领主色 + 光晕"),
    ("lufinal/fruit/burst", "lord", "任意", "第 lord 颗罪果被打掉"),
    ("lufinal/fruit/drop", "lord,x,z", "任意", "第 lord 颗罪果落到 (x,z)：落点提前出预警圈由逻辑另调 fx/warn_circle"),
    ("lufinal/fruit/clear", "", "任意", "清掉全部罪果"),
    ("lufinal/apple/land", "x,z", "任意", "三阶段金苹果落在 (x,z)：一圈紫色光晕"),
    ("lufinal/apple/pickup", "", "玩家", "捡起金苹果：屏幕边缘一闪紫"),
    ("lufinal/apple/rot", "x,z", "任意", "20 秒没人捡：化成一滩虚空斑"),
    # 通用
    ("lufinal/fx/warn_circle", "x,z,r,t", "任意", "地面预警圈：半径 r、持续 t 刻，颜色按当前阶段"),
    # 一、二阶段新招的画面
    ("lufinal/fx/throne/rise", "", "BOSS", "傲慢者的僭越：王座剪影升起"),
    ("lufinal/fx/throne/break", "", "BOSS", "王座碎成金色碎片"),
    ("lufinal/fx/quill/fire", "x,y,z", "毒刺藤", "毒刺藤朝 (x,y,z) 射一根毒刺"),
    ("lufinal/fx/quill/hit", "x,y,z", "任意", "毒刺命中：绿色毒雾"),
    ("lufinal/fx/seed/throw", "x,z", "BOSS", "腐化种子撒向 (x,z)"),
    ("lufinal/fx/seed/burst", "x,z", "任意", "种子炸开：毒雾贴花 + 序列帧"),
    ("lufinal/fx/whisperer/blink", "", "低语者", "低语者瞬移：一圈叶片"),
    ("lufinal/fx/leaper/slam", "x,z", "任意", "跃叶砸地：泥土冲击环 + 叶片飞溅"),
    # 三阶段
    ("lufinal/fx/crawl_trail", "", "BOSS", "爬行留下侵染痕（每 10 刻调一次）"),
    ("lufinal/fx/pounce/warn", "x,z", "任意", "扑击预警"),
    ("lufinal/fx/pounce/hit", "x,z", "任意", "扑击命中：紫色抓痕"),
    ("lufinal/fx/rift/open", "id,x,z", "任意", "在 (x,z) 打开第 id 道虚空裂隙"),
    ("lufinal/fx/rift/close", "id", "任意", "第 id 道裂隙向内塌缩"),
    ("lufinal/fx/blink/out", "", "BOSS", "闪现钻入：紫色碎片"),
    ("lufinal/fx/blink/in", "x,z", "任意", "闪现爬出：紫色碎片"),
    ("lufinal/fx/corrupt/start", "r", "BOSS", "侵染蔓延：6 秒外扩到半径 r"),
    ("lufinal/fx/corrupt/end", "", "任意", "侵染退去"),
    ("lufinal/fx/digest/on", "", "BOSS", "消化破绽：红色裂缝打开"),
    ("lufinal/fx/digest/off", "", "BOSS", "破绽结束"),
    ("lufinal/fx/truth/pop", "x,z", "任意", "虚妄分身被打中炸开"),
    ("lufinal/fx/shadow_on", "", "BOSS", "真身脚下的影子贴花"),
    ("lufinal/fx/shadow_off", "", "BOSS", "去掉影子"),
    # 四阶段
    ("lufinal/fx/charge/warn", "yaw", "BOSS", "冲锋预警带（朝 yaw 方向）"),
    ("lufinal/fx/charge/dash", "", "BOSS", "冲锋中：节段残影（每刻调）"),
    ("lufinal/fx/charge/end", "", "BOSS", "冲锋结束"),
    ("lufinal/fx/spew/orb", "x,z", "BOSS", "抛出一颗虚空弹落向 (x,z)"),
    ("lufinal/fx/spew/boom", "x,z", "任意", "虚空弹爆炸"),
    ("lufinal/fx/spew/slug", "x,z", "BOSS", "甩出虚空蛞蝓落向 (x,z)"),
    ("lufinal/fx/puddle/spawn", "id,x,z", "任意", "虚空斑出现"),
    ("lufinal/fx/puddle/clear", "id", "任意", "虚空斑消失"),
    ("lufinal/fx/mites/scatter", "", "BOSS", "末影螨散落：紫色碎屑"),
    ("lufinal/fx/mites/link", "", "末影螨", "末影螨盛宴：一条紫链把这只螨拖回"),
    ("lufinal/fx/pool/sink", "", "BOSS", "沉入虚空池：涟漪"),
    ("lufinal/fx/pool/rise", "", "BOSS", "从池中跃出"),
    ("lufinal/fx/pool/radius", "r", "任意", "虚空池半径设为 r（4–12），边缘裂纹外扩"),
    ("lufinal/fx/pull/start", "", "任意", "虚空拉扯开始：全场向内流线"),
    ("lufinal/fx/pull/boom", "x,z", "任意", "外圈爆炸"),
    ("lufinal/fx/pull/end", "", "任意", "拉扯结束"),
    ("lufinal/fx/pinwheel/crystal", "id,x,z", "任意", "升起一块虚空水晶"),
    ("lufinal/fx/pinwheel/crystal_clear", "", "任意", "收掉全部水晶"),
    ("lufinal/fx/pinwheel/volley", "n", "BOSS", "一圈 n 发能量弹的出手闪光（弹体运动归逻辑）"),
    ("lufinal/fx/pinwheel/refract", "x,y,z", "任意", "能量弹打中水晶折射的一闪"),
    ("lufinal/fx/sins_one/step", "lord", "BOSS", "七罪归一：第 lord 柱光链汇向冠冕"),
    ("lufinal/fx/sins_one/burst", "", "BOSS", "七罪归一收尾：冠冕金紫光爆"),
    ("lufinal/fx/enrage/on", "", "BOSS", "狂暴：眼睛转红、裂缝透红光"),
    ("lufinal/fx/sanctify", "", "玩家", "逆圣化：魔化光翻成金白 + 脚下圣印"),
    # 米迦勒虚影
    ("lufinal/michael/appear", "n", "任意", "米迦勒虚影第 n 次出场（1–4）的画面、台词与播报；生效那一刻调 #rpg:lufinal/michael_hit"),
]

# 模型：summon（空壳生成占位生物）与动作名（空壳不做事）
MODELS = {
    "satan_heart": ("endermite", 5.0, ["idle", "walk", "pounce", "burrow", "emerge", "stagger"]),
    "eschaton": ("endermite", 8.0, ["spawn", "idle", "walk", "charge", "laser_pinwheel", "endermite_feast", "endermite_scatter",
                                    "void_pool", "void_pull", "void_spew", "death"]),
    "whisperer": ("zombie", 1.0, ["idle", "walk", "attack", "teleport"]),
    "leaper": ("zombie", 1.4, ["idle", "walk", "attack", "leap", "slam"]),
}

STUB = "# 前端空壳（add_lufinal_hooks.py）：%s\n# 执行者：%s%s\n" \
       "tellraw @a[tag=rpg.luf.debug] [{\"text\":\"[lufinal] \",\"color\":\"" + ui.MUTED + "\"},{\"text\":\"%s\",\"color\":\"" + ui.BROADCAST_BODY + "\"}]\n"


def write(path, text, made):
    if os.path.exists(path):
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    made.append(path)


def tag(rpg, name):
    p = os.path.join(rpg, "data", NS, "tags", "function", "lufinal", name + ".json")
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with io.open(p, "w", encoding="utf-8") as fh:
            json.dump({"replace": False, "values": []}, fh, ensure_ascii=False, indent=2)
            fh.write("\n")


def hook_load(rpg, entry):
    p = os.path.join(rpg, "data", "minecraft", "tags", "function", "load.json")
    doc = json.load(io.open(p, encoding="utf-8")) if os.path.exists(p) else {"replace": False, "values": []}
    if entry not in doc["values"]:
        doc["values"].append(entry)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with io.open(p, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")


def hooks_md():
    out = ["# 路西法终战 · 前端挂钩清单", "",
           "由 `_tools/add_lufinal_hooks.py` 生成，别手改。交接说明见 Claude Docs《路西法终战 · Antigravity 逻辑交接》。", "",
           "- 带参数的用宏调用：`function rpg:lufinal/fx/rift/open {id:1,x:2450,z:1700}`。坐标都是方块整数，y 一律取坑底（storage rpg:abyss center.y）。",
           "- 「执行者」写 BOSS / 玩家 / 某种生物的，要 `execute as <它> at @s run function …`；写「任意」的不挑执行者。",
           "- 过场中 `#cut rpg_lufinal` = 1..4（A..D），否则 0；战斗逻辑在非 0 时整体暂停。",
           "- 函数标签 `#rpg:lufinal/cut_end`（storage `rpg:lufinal last_cut`）与 `#rpg:lufinal/michael_hit`（storage `rpg:lufinal michael`）由前端调用，逻辑往 values 追加自己的函数。",
           "- 联调：`tag @s add rpg.luf.debug` 后每个挂钩被调用时会在聊天栏打一行。", "",
           "| 函数 | 宏参数 | 执行者 | 说明 |", "| --- | --- | --- | --- |"]
    for path, args, who, desc in HOOKS:
        out.append("| `rpg:%s` | %s | %s | %s |" % (path, args or "—", who, desc))
    out += ["", "## 模型", "", "| 生成 | 动作（`rpg:<key>/anim/<动作>`，as 载体） | 空壳占位 |", "| --- | --- | --- |"]
    for key, (ent, sc, anims) in MODELS.items():
        out.append("| `rpg:%s/summon`%s | %s | 原版 %s，放大 %.1f 倍，NoAI，tag rpg.luf.placeholder |" % (
            key, "、`rpg:%s/summon_clone`" % key if key == "satan_heart" else "", "、".join(anims), ent, sc))
    return "\n".join(out) + "\n"


def main(rpg):
    made = []
    fdir = os.path.join(rpg, "data", NS, "function")
    for path, args, who, desc in HOOKS:
        extra = "\n# 宏参数：%s" % args if args else ""
        write(os.path.join(fdir, path + ".mcfunction"), STUB % (desc, who, extra, path), made)
    for key, (ent, sc, anims) in MODELS.items():
        body = ("# 前端空壳：%s 的模型还没到，先生成占位生物（逻辑照常驱动它）\n"
                "summon minecraft:%s ~ ~ ~ {NoAI:1b,PersistenceRequired:1b,Silent:1b,Tags:[\"rpg.luf.placeholder\",\"rpg.luf.%s\"],"
                "attributes:[{id:\"minecraft:scale\",base:%.1f}]}\n" % (key, ent, key, sc))
        write(os.path.join(fdir, key, "summon.mcfunction"), body, made)
        if key == "satan_heart":
            write(os.path.join(fdir, key, "summon_clone.mcfunction"), body.replace("rpg.luf.%s" % key, "rpg.luf.%s\",\"rpg.luf.clone" % key), made)
        for a in anims:
            write(os.path.join(fdir, key, "anim", a + ".mcfunction"), STUB % ("%s 播放动作 %s" % (key, a), "载体", "", "%s/anim/%s" % (key, a)), made)
    write(os.path.join(fdir, "lufinal", "init.mcfunction"),
          "# 路西法终战前端：计分与存储初始化\nscoreboard objectives add %s dummy\n"
          "scoreboard objectives add rpg_luf_lord dummy\n"
          "execute unless score #cut %s matches -2147483648.. run scoreboard players set #cut %s 0\n" % (O, O, O), made)
    tag(rpg, "cut_end")
    tag(rpg, "michael_hit")
    hook_load(rpg, "%s:lufinal/init" % NS)
    md = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lufinal_ref", "HOOKS.md")
    os.makedirs(os.path.dirname(md), exist_ok=True)
    with io.open(md, "w", encoding="utf-8") as fh:
        fh.write(hooks_md())
    print("lufinal hooks: %d stub functions written (%d hooks, %d models); HOOKS.md updated" % (len(made), len(HOOKS), len(MODELS)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../rpg")
