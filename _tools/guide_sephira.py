# -*- coding: utf-8 -*-
"""图鉴「XVI 原质与力」一章：身份、原质十阶、主柱、圣力与魔力、技能表、王冠终式、传承书、身份能力。

数字全部读 add_sephira / add_force / force_ext / onboard_spec 里的表，改了数据包重跑 emit_guide.py 就跟着变。
"""
import add_force as F
import add_sephira as S
import force_ext as X
import onboard_spec as OB
from guide_tutorial import _part, _steps, _table

FORCE = {0: "无（美丽阶觉醒）", 1: "圣力", 2: "魔力", 3: "圣力与魔力"}
IDENT_POWER = {
    1: "阅历 +20%；恶魔附近新上身的负面效果时长 −30%",
    2: "6 格内的空缺者显形；魔力技能冷却 −10%",
    3: "圣力技能的生命力消耗 −30%",
    4: "本柱罪性的被动；本柱契约的魔化减半；锻自己那一柱罪器只要 4 片罪印；买本柱契约书半价",
    5: "对恶魔与亡灵 +25% 伤害",
    6: "保惠师光环：12 格内友方生命恢复；每 10 秒，圣力者的生命力 +1",
    7: "教皇的「收回契约」不来；每 20 分钟一次「第三日」",
}


def _ranks(v, unit=""):
    return "/".join("%g" % x for x in v) + unit if len(set(v)) > 1 else "%g%s" % (v[0], unit)


def _skills(tree):
    rows = []
    for n, tr, br, name, desc, cost, extra, cd, passive in F.SKILLS:
        if tr != tree:
            continue
        b = F.BRANCH[tree][br]
        if passive:
            rows.append((b[0] + "・" + b[1], "<span class=\"nm\">%s</span>" % name, desc, "被动", "—"))
        else:
            second = ("生命力 " if tree == 1 else "魔化 +") + _ranks(extra)
            rows.append((b[0] + "・" + b[1], "<span class=\"nm\">%s</span>" % name, desc,
                         "%s %s，%s" % (F.TREES[tree][0], _ranks(cost), second), _ranks(cd, " 秒")))
    return _table(["分支", "技能", "效果（1/2/3 级）", "代价", "冷却"], rows)


def _paths():
    import add_paths as AP
    names = {t[0]: t[2] for t in AP.TIERS}
    rows = []
    for n, hi, lo, letter, latin, card, trial, goal, up, down in AP.PATHS:
        note = AP.NOTES.get(n, "")
        rows.append((n, "%s %s · <span class=\"nm\">%s</span>" % (letter, latin, card), "%s—%s" % (names[hi], names[lo]), hi, trial, up, down))
    notes = "".join("<li>%d「%s」：%s</li>" % (n, AP.P[n][5], AP.NOTES[n]) for n in sorted(AP.NOTES, reverse=True))
    return ("<p>原质之间连着 22 条路径（金色黎明的编号 11–32，每条一个希伯来字母、一张大阿卡纳）。升到一条路径较高的那一端，它就<b>打开</b>；"
            "打开以后试炼开始计数（从打开那一刻算，之前做过的不算）。<b>走完</b>给阅历（开它的那一阶升下一阶所需的 25%）、一枚字母印记；"
            "路径碰到你主柱上的原质，另给技能点 1。</p>"
            "<p>走完时选<b>正位</b>或<b>逆位</b>，各一种赐福；以后在面板「路径」页花 1 颗洗炼钻翻面（愚者正位：免费翻一次）。所有走完的路径的赐福同时生效。"
            "<b>升阶的门</b>：连着当前阶的路径至少走完一条，才晋入下一阶；第 10 阶的三条不挡任何东西。更新前已到的阶照保留，它们的路径直接打开。</p>"
            + _table(["编号", "字母 · 牌", "连接", "开于", "试炼", "正位", "逆位"], rows)
            + "<p>和方案书原表不同的地方：</p><ul>%s</ul>" % notes)


def _arts():
    import arts_core as A
    rows = []
    for c, key, name, sk, hi, sw, desc, hdesc, sdesc in A.CLASSES:
        skills = "<br>".join("%d <span class=\"nm\">%s</span>：%s" % (k + 1, sk[k], desc[k]) for k in range(5))
        high = "正序 <span class=\"nm\">%s</span>：%s<br>逆序 <span class=\"nm\">%s</span>：%s" % (hi[0], hdesc[0], hi[1], hdesc[1])
        swap = "<br>".join("%s → <span class=\"nm\">%s</span>" % (A.ROLES[r], sw[r]) for r in range(5))
        rows.append(("<span class=\"nm\">%s</span>" % name, skills, high, swap))
    return ("<p>主手拿着武器<b>双击 F</b> 进入格斗模式：除了护甲、主手和副手的武器，背包里的东西全部收起来，快捷栏 1–5 格变成主手武器的五个技能，6–9 格空着；"
            "<b>Shift+F</b> 退出，东西原样放回。模式里捡不起地上的掉落物。</p>"
            "<p><b>1–5（或滚轮）</b>放技能，各 %d 秒冷却，冷却中的格子不发光。<b>%.1f 秒内</b>接下一招就算连招，每多连一招伤害 +%d%%（最多 +%d%%）。"
            "按 <b>12345</b> 或 <b>54321</b> 打满五招是<b>高阶连招</b>，之后 %d 秒内不能再出高阶。同一招想再放，按一下空着的 6–9 格再按回来。"
            "<b>F</b> 换成副手武器，并按你上一招的类型放一个<b>切手技</b>（%d 秒冷却）。跳起来时放技能是空中版本（朝下方出招）。"
            "近战武器每招出手前都会往前踏一步。</p>"
            "<p>每类武器第 1 招自带，第 2–5 招在原质页「武技」里按顺序各花 1 点技能点解锁。符文武器（地震、潮汐、暗影）的 4 号招附带符文效果；"
            "米迦勒肋骨、米迦勒脊骨、路西法的罪器、[教条]、[血痂]、[什一税]、竖琴弩放对应的招时有专属变化。"
            "倍率是武器面板伤害的倍数；弓弩按一支满弓箭折算。</p>"
            % (A.COOLDOWN // 20, A.WINDOW / 20, A.COMBO_STEP, A.COMBO_CAP, A.HI_CD // 20, A.SWAP_CD // 20)
            + _table(["武器", "五个技能", "高阶连招", "切手技（上一招 → 切入这类武器）"], rows))


def section():
    p = []
    a = p.append
    a('''<section class="plate" id="s18">
<div class="plate-h"><span class="num">XVI</span><h2>原质与力</h2><span class="sub">身份 · 十阶 · 主柱 · 圣力与魔力 · 技能</span></div>
<p class="tut-lead">角色的成长是生命之树：从<strong>王国</strong>一阶一阶走到<strong>王冠</strong>。不绑定任何 Boss，怎么练都行。
经验等级不再加生命，旧的驱魔等级也退出了成长。</p>''')
    a(_part("p-ident", "身份", "开局抽一次", _table(["身份", "是谁", "生来的力", "身份能力（美丽阶起翻倍）"], [
        ("<span class=\"nm\">%s</span>" % name, desc, FORCE[S.IDENT_FORCE[n]], IDENT_POWER[n]) for n, _k, name, _c, desc in OB.IDENTITIES])))
    gates = []
    for n, _k, name, latin, _heb, _c, _pl in S.TIERS:
        mats = "、".join("%s ×%d" % (S.MAT_NAME[m], c) for m, c in S.MATS.get(n, [])) or "—"
        note = {2: "选主柱", 5: "无知者在这里觉醒，选圣力或魔力", 7: "之后过达阿特", 10: "王冠终式"}.get(n, "")
        gates.append((n, "<span class=\"nm\">%s</span>" % name, latin, S.THR[n], "+%d" % (4 * (n - 1)), S.SP[n], mats, note))
    a(_part("p-tier", "原质十阶", "只看综合能力", "<p><b>综合能力</b> = 阅历 + 装备分（四件护甲与主手，每件按等级 2、4、8 翻倍，Lv.10 一件 1024）。<b>每一阶要的都是上一阶的两倍</b>。到了门槛、并且<b>走完一条连着这一阶的路径</b>（见下一节；第 1 阶升第 2 阶不用），自动晋阶，已经到的阶不会掉。"
            "阅历来自击杀（每 20 分钟里前 %d 只普通怪各 1，前 %d 只精英各 5、之后各 1，首领再加 15）、裁决 10、驱逐 3、悬赏 10，六个 Boss 首杀 80、之后每天每个前 3 次 15（「每天」= 20 分钟游戏时间，睡觉跳不过去）。</p>" % (S.DAILY_KILLS, S.DAILY_ELITES)
            + _table(["阶", "原质", "拉丁", "综合能力", "生命", "技能点", "晋阶给的材料", "这一阶"], gates)))
    a(_part("p-paths", "二十二条路径", "一条连两个原质", _paths()))
    a(_part("p-daath", "达阿特 · 影子对决", "第 7 阶与第 8 阶之间", "<p>走到<b>慈悲</b>，原质页上会出现<b>踏入深渊</b>。里面只有一个人：你自己的影子。<b>单人</b>，失败不掉东西、不会真死，两分钟后可以再来；赢了才能上第 8 阶，另给阅历 400、技能点 1、<b>达阿特的碎镜</b>和一个称号。</p>"
            + _table(["", "规则"], [
                ("它是谁", "穿你的盔甲（染色、纹饰、附魔光都在），拿你<b>背包里所有的武器</b>，动作是原作玩家英雄的整套连招（六十多段），每一下都重新抽武器和招式。二段露出你的脸"),
                ("它的血和伤害", "每段生命 = 你的近战面板 ×60（900 到 3000），一下最多打掉 1.2%，所以<b>点灯</b>比蛮力有用。打你按你<b>最大生命的百分比</b>，无视护甲和附魔，抗性效果有用"),
                ("记住你", "头顶的眼睛显示它记住了什么：总用同一招会减半，拉太远它从你影子里钻出来，站着不动会被抓，你放技能它还一记影版，你喝药它也喝（打三下打断），连着近战它会格反（绕背）"),
                ("十盏灯", "打一下灯柱，灯前六格亮八秒。影子在暗处受到的伤害 −40%（二段 −25%），在光里 <b>+50%</b>"),
                ("夺械", "地上一条线亮一秒，被扫到就夺走<b>主手武器</b>（它伤害 +20%）或<b>一件盔甲</b>（它受到的伤害 −20%）。灯下打中它四下、让它眩晕、或等四十秒就还；赢、输、掉线、死亡都一定归还"),
                ("大招", "一段：<b>倒影</b>（脚下圆圈亮了就走，灯下没有倒影）、<b>十影</b>（打眼睛亮的那个）。二段：<b>问</b>（站到真话那盏灯下，题目是你自己的数据）、<b>同一把剑</b>（铃响那一瞬出手，相撞免伤）、<b>碎镜</b>（先裂的先翻）"),
                ("绝境与结局", "血剩一成，它只朝你走。<b>走到它面前潜行两秒</b>。它跪下后，攻击是<b>斩断</b>，右键是<b>接纳</b>，奖励一样"),
            ]) + "<p>过了以后按钮变成「再照一次」，可以重打。走出水面边缘会从对面走回来。</p>"))
    a(_part("p-pillar", "三根主柱", "第 2 阶选，不能改", _table(["主柱", "方向", "加成"], [
        ("严厉柱", "进攻", "第 3、6 阶伤害各 +5%，第 6 阶起对 Boss 再 +5%，第 8 阶攻速 +10%"),
        ("慈悲柱", "守护与续命", "第 4、7 阶护甲各 +2；第 7 阶受致命伤时 3 秒抗性 II（冷却 3 分钟）；第 9 阶 6 格内友方抗性 I"),
        ("中柱", "控制与机动", "圣力恢复 +15%；第 10 阶力条上限再 +40"),
    ]) + "<p>主柱那一支的技能升到 3 级少花 1 点。力条上限 %d，第 4、7、9 阶各 +20。</p>" % S.MANA_BASE))
    a(_part("p-force", "圣力与魔力", "状态行里各一根条", _table(["", "圣力", "魔力"], [
        ("怎么回", "每秒 +1，站着不动（祷告）+3，燃着的驱魔图腾 8 格内翻倍", "不会自己回：每造成 2 点伤害 +1，击杀 +4，魔化每涨 1 点 +3"),
        ("代价", "技能还要花<b>生命力</b>", "技能会涨<b>魔化</b>"),
        ("施法物", "圣徽", "罪印"),
    ]) + '<div class="note"><b>生命力：</b>圣力者的魔化那一行换成生命力。沾上的每一点魔化变成 1 点生命力损失和 1 点<b>同化</b>。'
         '每分钟 +1，睡一觉 +40，在灵魂营火 2 格内每秒 +1。归零是<b>燃尽</b>：圣力不回应、圣器不保护你，回到 30 才解除。</div>'
         '<div class="note"><b>同化：</b>圣力者也能签七柱契约，代价是同化。满 100 堕入魔力；解约且魔化回到 0 就回到圣力，得了新约的人可以直接回头。</div>'))
    a(_part("p-use", "怎么学、怎么放", "", _steps([
        ("拿到施法物", "<p>有了力，就会得到<b>圣徽</b>或<b>罪印</b>。丢了可以在技能页里重新领。</p>", ""),
        ("打开技能页", "<p>主手拿着施法物按 <kbd>Shift</kbd>+<kbd>F</kbd>。学技能、升级、放进三个格子、洗点都在这里。同一分支按顺序解锁。</p>", ""),
        ("施放", "<p><kbd>右键</kbd> 放第 1 格，<kbd>潜行</kbd>+<kbd>右键</kbd> 放第 2 格，<kbd>F</kbd> 放第 3 格。力不够、在冷却时，状态行会告诉你。</p>", ""),
    ])))
    a(_part("p-holy", "圣力技能", "12 个 · 三支", _skills(1)))
    a(_part("p-mana", "魔力技能", "12 个 · 三支", _skills(2)))
    ex = {e[0]: e for e in F.EXTRA}
    lords = {1: "路西法", 2: "利维坦", 3: "亚巴顿", 4: "别西卜", 5: "萨麦尔", 6: "贝利尔", 7: "玛门"}
    a(_part("p-crown", "王冠终式", "第 10 阶自动习得", _table(["谁", "终式", "效果"], [
        ("圣力", "<span class=\"nm\">%s</span>" % ex[25][2], ex[25][3]),
        ("圣子", "<span class=\"nm\">审判</span>", "替换「哈利路亚」"),
        ("圣灵", "<span class=\"nm\">复活</span>", "替换「哈利路亚」：60 秒内倒下的队友站起来，每 10 分钟一次"),
        ("魔力", "<span class=\"nm\">%s</span>" % ex[26][2], ex[26][3]),
    ] + [("七罪之仆・" + lords[n], "<span class=\"nm\">%s</span>" % v[0], v[1]) for n, v in X.LORD_FIN.items()])))
    a(_part("p-legacy", "传承书", "六个 Boss 各一本", "<p>首次击败必得，之后每次 20%。读了就会，不占技能点，两棵树的格子都能放。</p>"
            + _table(["出自", "技能", "效果", "冷却"], [
                (X.BOSS_NAME[e[7]][0], "<span class=\"nm\">%s</span>" % e[2], e[3], "%d 秒" % e[6]) for e in F.EXTRA if e[7]])))
    a(_part("p-arts", "武技 · 格斗模式", "七类武器 · 每类五招", _arts()))
    a("</section>")
    return "\n".join(p)
