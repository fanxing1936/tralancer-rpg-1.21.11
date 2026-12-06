# -*- coding: utf-8 -*-
"""路西法终战的四段过场（docs/LUFINAL-SCRIPT.md 场 A–D）：旁观机位 + 显示实体演员 + 双语字幕与配音。

做法同序章（prologue_cut.py）：参战玩家切旁观、附身一个空的 item_display 机位；机位每刻传送一次、插值 3 刻，
关键点之间单调三次曲线（prologue_cut.campath）。所有坐标以「锚点」为原点 = 坑心坑底（rpg.lub.center；
过场 A 时 BOSS 还没生成，锚点取无底坑中心，手动召唤则取调用者脚下）。方位：北 -z、东 +x，坡道在西北。

入口 rpg:lufinal/cut/play {id:"A"|"B"|"C"|"D"}：#cut rpg_lufinal = 1..4，战斗逻辑整体暂停；
结束时 storage rpg:lufinal last_cut = id，调 #rpg:lufinal/cut_end（Antigravity 在那里生成下一阶段 / 发奖励），
玩家各自回到原位、原模式。第二次及以后看同一段，聊天栏有 [跳过过场]，全员都点才跳过（U14）。
"""
import json
import math

import boss_fx
import prologue_cut as PC
import rpg_ui_style as ui
import add_lufinal_fx_art as LART
import overworld_world as OW
import lufinal_text as TXT

ANCHOR = "@e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1]"
CAM = "@e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1]"
CUTS = {"A": 1, "B": 2, "C": 3, "D": 4}
RAMP = OW.AB_RAMP                     # 坑心指向坡道（西北）的单位向量 (x, z)
LORD = {p["n"]: p for p in ui.PILLARS}
GREEN, RED, VIOLET, GOO, GOLD = LORD[1]["lit"], "#B8322A", "#A98BFF", "#E070FF", ui.HOLY
CAM_LAG = 3
TINY = 0.0625                 # 过场演员的载体缩到最小（旁观模式看得见隐身生物的半透明身形，同序章）
LIFT = 2.0 * (1 - TINY)       # 卫道士乘客座位随体型变低多少：载体抬高这么多，模型位置不变


def polar(r, deg, h):
    """坑心为原点：方位角 deg（0 = 北，90 = 东），水平距离 r、高 h。"""
    a = math.radians(deg)
    return (r * math.sin(a), h, -r * math.cos(a))


NW = math.degrees(math.atan2(RAMP[0], -RAMP[1])) % 360       # 坡道方位


def dust(c, s=1.6):
    r, g, b = (int(c.lstrip("#")[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return "minecraft:dust{color:[%.2f,%.2f,%.2f],scale:%g}" % (r, g, b, s)


SLOW = 1.35       # 用户 2026-12-06「过场做的长一点」：分镜里写的时刻整体放慢到 1.35 倍（镜头、演员、特效一起）


class Cut:
    def __init__(self, cid, length):
        self.cid, self.length = cid, length * SLOW
        self.beats = {}
        self.track = {}

    def at(self, sec, *cmds):
        self.beats.setdefault(int(round(sec * SLOW * 20)), []).extend(cmds)

    def at_tick(self, tick, *cmds):
        """已经放慢过的刻数（镜头轨道内部用）。"""
        self.beats.setdefault(int(tick), []).extend(cmds)

    def fit_voice(self, lines):
        """Keep cues, camera and effects together when a chosen take needs more time."""
        prefix = "function rpg:lufinal/sub/l"
        beats, track = {}, {}
        delay = voice_end = 0
        for tick in sorted(self.beats.keys() | self.track.keys()):
            commands = self.beats.get(tick, ())
            for command in commands:
                if command.startswith(prefix):
                    line = lines[command.rsplit("/", 1)[1].upper()]
                    delay = max(delay, voice_end - tick)
                    voice_end = tick + delay + math.ceil(TXT.seconds(line) * 20) + 2
            if commands:
                beats[tick + delay] = commands
            if tick in self.track:
                track[tick + delay] = self.track[tick]
        self.beats, self.track = beats, track
        return max(round(self.length * 20) + delay, voice_end)

    def path(self, keys):
        """keys = [(秒, (x,y,z), (看向 x,y,z)), ...]：一个镜头（起点硬切，之后连续）。"""
        rows = []
        keys = [(t * SLOW, p, look) for t, p, look in keys]
        for t, p, look in keys:
            dx, dy, dz = look[0] - p[0], look[1] - p[1], look[2] - p[2]
            yaw = math.degrees(math.atan2(-dx, dz))
            pitch = -math.degrees(math.atan2(dy, math.hypot(dx, dz)))
            rows.append((t, p[0], p[1], p[2], yaw, pitch))
        if len(rows) == 1:
            rows.append((rows[0][0] + 0.05,) + rows[0][1:])
        t0, t1 = int(round(rows[0][0] * 20)), int(round(rows[-1][0] * 20))
        ts = [r[0] * 20 for r in rows]
        ch = [[r[i] for r in rows] for i in range(1, 6)]
        for i in range(1, len(rows)):
            ch[3][i] += 360 * round((ch[3][i - 1] - ch[3][i]) / 360.0)
        ms = [PC._mono_tangents(ts, v) for v in ch]

        def at(tick):
            tick = min(max(tick, t0), t1)
            f = (tick - t0) / float(max(1, t1 - t0))
            T = t0 + (f * f * (3 - 2 * f) * 0.35 + f * 0.65) * (t1 - t0)
            i = 0
            while i < len(ts) - 2 and T > ts[i + 1]:
                i += 1
            h = ts[i + 1] - ts[i]
            u = min(max((T - ts[i]) / h, 0.0), 1.0)
            h00, h10, h01, h11 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u, -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
            return [h00 * v[i] + h10 * h * m[i] + h01 * v[i + 1] + h11 * h * m[i + 1] for v, m in zip(ch, ms)]

        def fmt(p):
            return "~%.3f ~%.3f ~%.3f %.2f %.2f" % (p[0], p[1], p[2], ((p[3] + 180) % 360) - 180, p[4])
        self.at_tick(t0, "data modify entity %s teleport_duration set value 0" % CAM,
                "execute at %s run tp %s %s" % (ANCHOR, CAM, fmt(at(t0))))
        self.at_tick(t0 + 1, "data modify entity %s teleport_duration set value %d" % (CAM, CAM_LAG))
        end, prev = at(t1), at(t1 - 1)
        for tk in range(t0 + 1, t1 + 1):
            p = at(tk + CAM_LAG - 1) if tk + CAM_LAG - 1 <= t1 else [e + (e - q) * (tk + CAM_LAG - 1 - t1) for e, q in zip(end, prev)]
            self.track[tk] = "at %s run tp %s %s" % (ANCHOR, CAM, fmt(p))

    def shake(self, sec, ticks=3):
        for i in range(ticks):
            self.at(sec + i / 20.0, "execute as %s at @s run tp @s ~%.2f ~%.2f ~ ~ ~" % (CAM, (-1) ** i * 0.35, (-1) ** (i + 1) * 0.25))


# 过场配乐（用户 2026-12-06「过场动画都应该有背景音乐」）：都是包里已有、已署名的曲子（bgm_ref/SOURCES.md）
CUT_TRACKS = ["rpg:bgm.lucifer1", "rpg:bgm.lucifer2", "rpg:bgm.lucifer3", "rpg:bgm.lucifer4",
              "rpg:bgm.prologue_waves", "rpg:bgm.prologue_intro", "rpg:bgm.prologue_michael"]


def bgm(track=None):
    """换过场配乐：先停掉终战与过场用到的曲子，再给看过场的人放 track（None = 只停）。"""
    out = ["stopsound @a[tag=rpg.luf.cut] record %s" % t for t in CUT_TRACKS] + ["scoreboard players set #bgm_n rpg_lufinal 0"]
    if track:
        out.append("execute as @a[tag=rpg.luf.cut] at @s run playsound %s record @s ~ ~ ~ 1 1" % track)
    return out


def sub(lid):
    return "function rpg:lufinal/sub/%s" % lid.lower()


def title(zh, gloss, colour):
    return ["title @a[tag=rpg.luf.cut] times 10 50 20",
            "title @a[tag=rpg.luf.cut] subtitle %s" % json.dumps({"text": ui.fraktur(gloss), "color": ui.BROADCAST_GLOSS}, ensure_ascii=False),
            "title @a[tag=rpg.luf.cut] title %s" % json.dumps({"text": zh, "color": colour, "bold": True}, ensure_ascii=False)]


def snd(event, vol=1.0, pitch=1.0):
    return "execute as @a[tag=rpg.luf.cut] at @s run playsound %s master @s ~ ~ ~ %g %g" % (event, vol, pitch)


def at_a(cmd, off=(0, 0, 0)):
    """在锚点（+偏移）执行。"""
    return "execute at %s positioned ~%.3f ~%.3f ~%.3f run %s" % (ANCHOR, off[0], off[1], off[2], cmd)


def actor_tp(tag, p, yaw=None):
    rot = " %g 0" % yaw if yaw is not None else ""
    return "execute at %s run tp @e[tag=%s] ~%.2f ~%.2f ~%.2f%s" % (ANCHOR, tag, p[0], p[1], p[2], rot)


def glide(cut, tag, sec, frm, to, ticks, yaw=None):
    for i in range(ticks + 1):
        f = i / float(ticks)
        f = f * f * (3 - 2 * f)
        cut.at(sec + i / 20.0, actor_tp(tag, [frm[k] + (to[k] - frm[k]) * f for k in range(3)], yaw))


def face_center(p):
    return math.degrees(math.atan2(p[0], -p[2])) if (p[0] or p[2]) else 0.0


# ============================================================================ 四段
def scene_a(FX):
    c = Cut("A", 13.0)
    nw = NW
    c.path([(0, polar(125, nw, 120), (0, 0, 0)), (3, polar(40, nw - 15, 20), (0, 0, 0))])
    c.path([(3, polar(30, 270, 8), (0, 2, 0)), (5.2, polar(30, 180, 8), (0, 2, 0)), (7.5, polar(30, 90, 8), (0, 2, 0))])
    c.path([(7.5, polar(14, 180, 2), (0, 11, -18)), (10.5, polar(9, 180, 3), (0, 1.5, 0))])
    c.path([(10.5, polar(6, 180, 2.5), (0, 2.4, 0)), (12.5, polar(4, 180, 2.5), (0, 2.6, 0))])
    c.at(0, snd("minecraft:ambient.basalt_deltas.mood", 1.5, 0.6), snd("minecraft:item.elytra.flying", 0.4, 0.5),
         at_a("particle minecraft:white_ash ~ ~60 ~ 40 30 40 0 400 force @a[tag=rpg.luf.cut]"),
         "function rpg:lufinal/vo/reset", "function rpg:lufinal/clear_all", "kill @e[tag=rpg.luf.spine]", "scoreboard players set #bgm_keep rpg_lufinal 0")
    c.at(3, at_a("function rpg:lufinal/pillars/raise"))
    order = [2, 3, 4, 5, 6, 7, 1]
    for i, n in enumerate(order):
        c.at(3.4 + i * 0.6, at_a("function rpg:lufinal/pillars/on/%d" % n))
    # 路西法（一阶段蛇形，lucifer_lord 网格）从傲慢柱顶落下
    top = (0, 9.5 + LIFT, -18)
    c.at(7.4, at_a("function rpg:lucifer_lord/debug/summon", top),
         "tag @e[tag=rpg.lu.candidate,tag=!rpg.luf.actor] add rpg.luf.cuttmp",
         "tag @e[tag=rpg.lu.candidate,tag=!rpg.luf.actor] add rpg.luf.luc1",
         "tag @e[tag=rpg.luf.luc1] add rpg.luf.actor",
         "execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run data merge entity @s {NoGravity:1b}",
         "execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run attribute @s minecraft:scale base set %g" % TINY,
         "execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run function rpg:lucifer_lord/anim/enter/descend",
         at_a("particle %s ~ ~10 ~-18 0.5 2 0.5 0 60 force @a[tag=rpg.luf.cut]" % dust(GREEN, 1.6)))
    glide(c, "rpg.luf.luc1", 7.5, top, (0, LIFT, 0), 50, 0)
    c.at(7.6, sub("L01"))
    c.at(10.0, "execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run function rpg:lucifer_lord/anim/enter/spear_plant")
    c.at(10.5, at_a("function rpg:lufinal/cut/fx/root_ring"), snd("minecraft:entity.generic.explode", 0.8, 0.6))
    c.at(11.0, "execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run function rpg:lucifer_lord/anim/enter/look_up",
         *title("路西法", "The Morning Star", ui.pillar(1)["lit"]))
    # 一阶段 BGM 从这一拍起（脚本书场 A 10.5–12.5）；BOSS 生成时逻辑的 music/1 见 #bgm_keep 就接着放
    c.at(0.3, *bgm("rpg:bgm.lucifer1"), "scoreboard players set #bgm_keep rpg_lufinal 1")
    c.at(12.5, "effect give @a[tag=rpg.luf.cut] minecraft:blindness 1 0 true")
    return c




def scene_b(FX):
    c = Cut("B", 27.5)
    c.path([(0, polar(26, 180, 2), (0, 4, 0)), (2, polar(26, 180, 2), (0, 30, 0))])
    c.path([(2, polar(26, 180, 6), (0, 20, 0)), (7, polar(14, 175, 10), (0, 26, 0))])
    c.path([(7, polar(13, 180, 9.5), (0, 9, 0)), (8, polar(12, 180, 9.5), (0, 9, 0))])
    c.path([(8, polar(90, 135, 100), (0, 30, 0)), (13, polar(90, 140, 80), (0, 30, 0))])
    c.path([(13, polar(7, 200, 16), (0, 18, 0)), (16, polar(7, 160, 16), (0, 18, 0))])
    c.path([(16, polar(45, 90, 30), (0, 20, 0)), (19.5, polar(44, 92, 30), (0, 16, 0))])
    c.path([(19.5, polar(22, 0, 3), (0, 6, 0)), (21, polar(22, 90, 3), (0, 6, 0)), (22.5, polar(22, 180, 3), (0, 6, 0))])
    knee = polar(KNEEL_R, NW, 0)
    shoulder = polar(KNEEL_R + 4, NW, 3)
    c.path([(22.5, shoulder, (0, 2, 0)), (27, polar(KNEEL_R + 2, NW, 3), (0, 2.5, 0))])
    c.at(0, *bgm("rpg:bgm.prologue_waves"))
    c.at(0, snd("minecraft:block.beacon.activate", 2, 0.5),
         at_a("function rpg:lufinal/cut/fx/beam_up {c:%d}" % int(GREEN.lstrip("#"), 16)),
         at_a("function rpg:lufinal/cut/fx/root_ring"),
         at_a("particle %s ~ ~2 ~ 8 1 8 0 80 force @a[tag=rpg.luf.cut]" % dust(GREEN, 1.8)))
    c.at(2, *[at_a(ln) for ln in FX.glyph("dragon_shadow", 22, GREEN, pos="~ ~26 ~", life=230, tags=("rpg.luf.dragon",), view=8)])
    c.at(2.2, sub("L10"))
    for i in range(5):
        c.at(2 + i, snd("minecraft:entity.warden.heartbeat", 1.5, 0.5 + 0.1 * i))
    c.at(5, snd("minecraft:entity.ender_dragon.growl", 1, 0.6))
    c.at(7, *[at_a(ln) for ln in FX.glyph("golden_apple", 3.2, "#FFFFFF", pos="~ ~9 ~", life=24, tags=("rpg.luf.capple",), view=8)])
    c.at(7.6, at_a("execute as @e[tag=rpg.luf.capple] run data modify entity @s text.text set value \"%s\"" % LART.glyph_text("fruit_burst")),
         at_a("execute as @e[tag=rpg.luf.dragon] run data modify entity @s text.color set value \"%s\"" % RED),
         snd("minecraft:entity.warden.heartbeat", 2, 0.4))
    c.at(8.2, sub("L11"), snd("minecraft:entity.lightning_bolt.thunder", 1, 0.5))
    c.at(8.4, at_a("function rpg:lufinal/cut/fx/beam_flow {c:%d}" % int(RED.lstrip("#"), 16)))
    for i, n in enumerate(range(1, 8)):
        c.at(10.5 + i * 0.25, at_a("function rpg:lufinal/cut/fx/bolt_pillar/%d" % n), at_a("function rpg:lufinal/pillars/on/%d" % n))
    c.at(11, snd("minecraft:ambient.cave", 1, 0.5), "effect give @a[tag=rpg.luf.cut] minecraft:darkness 3 0 true")
    c.at(13, at_a("function rpg:lufinal/cut/fx/beam_tint_all {c:%d}" % int(VIOLET.lstrip("#"), 16)), sub("L12"),
         at_a("execute as @e[tag=rpg.luf.dragon] run data merge entity @s {start_interpolation:0,interpolation_duration:40,transformation:{scale:[0.01f,0.01f,0.01f]}}"))
    for i in range(6):
        y = 6 + i * 5
        c.at(13.2 + i * 0.3, *[at_a(ln) for ln in FX.glyph("crack_purple", 5, GOO, pos="~%.3f ~%.3f ~%.3f" % (math.sin(i) * 2.5, y, math.cos(i) * 2.5),
                                                          life=120 - i * 6, tags=("rpg.luf.ccrack",), view=8)],
             *[at_a(ln) for ln in FX.glyph("eye_open", 2.2, "#FFFFFF", pos="~%.3f ~%.3f ~%.3f" % (math.sin(i) * 3, y + 1, math.cos(i) * 3),
                                           life=120 - i * 6, tags=("rpg.luf.ceye",), view=8)],
             snd("minecraft:block.glass.break", 1, 0.5 + i * 0.1))
    for f in range(1, 4):
        c.at(13.4 + f * 0.25, at_a("execute as @e[tag=rpg.luf.ceye] run data modify entity @s text.text set value \"%s\"" % LART.glyph_text("eye_open", f)),
             at_a("execute as @e[tag=rpg.luf.ccrack] run data modify entity @s text.text set value \"%s\"" % LART.glyph_text("crack_purple", f)))
    # 倒五芒星从天顶砸进柱心
    c.at(16, *[at_a(ln) for ln in FX.glyph("pentagram_inv", 16, VIOLET, pos="~ ~2 ~", kind="drop", life=12, trans=(0, 60, 0), view=8)])
    c.at(16.6, at_a("function rpg:lufinal/cut/fx/big_ring {c:%d}" % int(VIOLET.lstrip("#"), 16)), sub("L13"),
         snd("minecraft:entity.generic.explode", 2, 0.5), snd("minecraft:entity.wither.spawn", 1, 0.5))
    for i, n in enumerate(range(1, 8)):
        c.at(19.6 + i * 0.4, at_a("function rpg:lufinal/cut/fx/drain/%d" % n))
    c.at(20, snd("minecraft:entity.ravager.roar", 1.5, 0.5))
    # 光柱爆开；路西法灰白虚影跪在西北；撒旦从坑心爬出
    c.at(22.5, at_a("function rpg:lufinal/cut/fx/beam_burst"),
         at_a("summon minecraft:vindicator ~%.2f ~ ~%.2f {Tags:[\"rpg.pr.w.lucifer\",\"rpg.luf.actor\",\"rpg.luf.phantom\"],NoAI:1b,"
              "Silent:1b,Invulnerable:1b,PersistenceRequired:1b,attributes:[{id:\"minecraft:scale\",base:%g}],"
              "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0b,show_particles:0b}]}" % (knee[0], knee[2], 0.0625)),
         actor_tp("rpg.luf.phantom", knee, face_center(knee)),
         at_a("function rpg:satan_heart/summon"),
         "tag @e[type=minecraft:vindicator,tag=rpg.lsh,tag=!rpg.luf.actor] add rpg.luf.cuttmp",
         "tag @e[type=minecraft:vindicator,tag=rpg.lsh] add rpg.luf.actor",
         "execute as @e[type=minecraft:vindicator,tag=rpg.lsh,tag=rpg.luf.cuttmp] run function rpg:satan_heart/anim/emerge",
         *bgm(), "function rpg:lufinal/music/play {n:3}",
         *title("撒旦", "The Adversary", "#DC4A3E"))
    c.at(22.6, "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/look/phantom",
         "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/anim/enter/kneel_down")
    c.at(23.7, "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/anim/enter/kneel_idle")
    c.at(27, "effect give @a[tag=rpg.luf.cut] minecraft:blindness 1 0 true")
    return c


# 天上的生命之树：原封不动沿用达阿特试炼那棵（daath_world.TREE / PATHS 的布局、原质法阵贴图 rpg:daath/seal_<键>、
# 底下同色光晕、扫罗突进那条预警线贴图连路径），放大 2 倍、王冠朝北，上下两面都放（坑底仰看、坑沿俯看都看得见）
import daath_world as DW
from add_sephira_tiers import TIERS as _SEPH
TREE_K = 2.0
TREE_POS = {k: (x * TREE_K, -z * TREE_K) for k, (x, z, _g) in DW.TREE.items()}
DAATH_POS = (0.0, -3.5 * TREE_K)
TREE_ORDER = ["malkuth", "yesod", "hod", "netzach", "tiphareth", "geburah", "chesed", "binah", "chokmah", "kether"]
TREE_COL = {k: int(c[1:], 16) for _n, k, _zh, _la, _he, c, _pl in _SEPH}
TREE_H = 70
FLIP = "[1f,0f,0f,0f]"           # 绕 x 转 180°：朝下的那一面


def tree_plane(FX, model, x, z, dy, sx, sz, color, tags, yaw=0.0):
    lines = []
    for lrot in (None, FLIP):
        lines += [FX.disp(model, pos="~%.2f ~%.2f ~%.2f" % (x, TREE_H + (dy if lrot is None else -dy), z), scale=(sx, 1, sz),
                          color=color, tags=tags, yaw=yaw, lrot=lrot, view=12)] + FX.born(10 ** 8)
    return lines


def tree_node(FX, key):
    x, z = TREE_POS[key]
    return (tree_plane(FX, "rpg:usurper_fx/glow", x, z, 0.02, 6.4 * TREE_K, 6.4 * TREE_K, TREE_COL[key], ("rpg.luf.tol",))
            + tree_plane(FX, "rpg:daath/seal_%s" % key, x, z, 0.06, 5.6 * TREE_K, 5.6 * TREE_K, 0xFFFFFF, ("rpg.luf.tol",)))


def tree_paths(FX):
    lines = []
    for a, b in DW.PATHS:
        (x0, z0), (x1, z1) = TREE_POS[a], TREE_POS[b]
        L = math.hypot(x1 - x0, z1 - z0)
        yaw = math.degrees(math.atan2(-(x1 - x0) / L, (z1 - z0) / L))
        lines += tree_plane(FX, "rpg:usurper_fx/beam", (x0 + x1) / 2, (z0 + z1) / 2, 0.0, 0.6 * TREE_K,
                            L - 2 * 2.7 * TREE_K, 0x8C96A2, ("rpg.luf.tol",), yaw=yaw)
    return lines
SPINE_Y = 34
KNEEL_R = 44          # 路西法虚影跪在西北 r 44（坑底平地到 r 60；机位在它身后 r 48 才不进坑壁）          # 场 D：米迦勒虚影举着巨型脊骨的高度（脊骨中心）


def scene_c(FX):
    c = Cut("C", 16.2)
    c.path([(0, polar(30, 270, 6), (0, 1, 0)), (2.5, polar(28, 270, 6), (0, 0, 0))])
    c.path([(2.5, (0, 40, 0.05), (0, 0, 0)), (4, (0, 39, 0.05), (0, 0, 0))])
    c.path([(4, (0, 6, 0.5), (0, 0, 0)), (6.5, (0, 6, 0.5), (0, 20, -8)), (9.5, (0, 6, 0.5), (0, 60, -1))])
    # 远景留在坑里（坑底平地到 r 60）：r 100 / 高 60 会埋进地下，看到的全是透视的方块
    c.path([(9.5, polar(48, 200, 26), (0, 40, 0)), (12, polar(45, 205, 30), (0, 46, 0))])
    c.path([(12, polar(18, 180, 1), (0, 3, 0)), (15.7, polar(17, 180, 1.5), (0, 6, 0))])
    w0 = polar(10, 270, 0)
    c.at(0, *bgm())
    c.at(4.0, *bgm("rpg:bgm.prologue_intro"))
    c.at(0, at_a("function rpg:satan_heart/summon", w0), "tag @e[type=minecraft:vindicator,tag=rpg.lsh,tag=!rpg.luf.actor] add rpg.luf.cuttmp",
         "tag @e[type=minecraft:vindicator,tag=rpg.lsh] add rpg.luf.actor", "tag @e[type=minecraft:vindicator,tag=rpg.lsh,tag=rpg.luf.cuttmp] add rpg.luf.sat",
         "execute as @e[tag=rpg.luf.sat,type=minecraft:vindicator] run function rpg:satan_heart/anim/walk",
         at_a("function rpg:lufinal/fx/pool/radius {r:4}"))
    glide(c, "rpg.luf.sat", 0.05, w0, (0, 0, 0), 30, -90)
    c.at(1.6, "execute as @e[tag=rpg.luf.sat,type=minecraft:vindicator] run function rpg:satan_heart/anim/burrow",
         at_a("function rpg:lufinal/fx/pool/sink"))
    c.at(3.2, "execute as @e[tag=rpg.luf.sat] run function rpg:lufinal/cut/kill_actor")
    for i, key in enumerate(TREE_ORDER):
        c.at(4.3 + i * 0.4, *[at_a(ln) for ln in tree_node(FX, key)],
             snd("minecraft:block.amethyst_block.chime", 1.5, 0.6 + 0.08 * i))
    c.at(4.4, sub("L18"))
    c.at(8.6, *[at_a(ln) for ln in tree_paths(FX)
                + tree_plane(FX, "rpg:usurper_fx/glow", DAATH_POS[0], DAATH_POS[1], 0.03, 6.4 * TREE_K, 6.4 * TREE_K, 0xFFF2A8, ("rpg.luf.tol", "rpg.luf.daath"))
                + tree_plane(FX, "rpg:daath/seal_daath_lit", DAATH_POS[0], DAATH_POS[1], 0.08, 5.4 * TREE_K, 5.4 * TREE_K, 0xFFFFFF, ("rpg.luf.tol", "rpg.luf.daath"))],
         snd("minecraft:block.beacon.power_select", 2, 0.5), snd("minecraft:block.respawn_anchor.charge", 1.5, 0.5))
    c.at(9.6, at_a("function rpg:lufinal/cut/fx/beam_down"), at_a("function rpg:lufinal/cut/fx/beam_up {c:%d}" % int(GOO.lstrip("#"), 16)),
         snd("minecraft:block.beacon.activate", 2, 1.2), snd("minecraft:block.beacon.activate", 2, 0.5))
    c.at(10.5, at_a("function rpg:lufinal/pillars/crystallize"))
    c.at(12, at_a("function rpg:lufinal/cut/fx/beam_clear"), at_a("function rpg:eschaton/summon"),
         "tag @e[type=minecraft:vindicator,tag=rpg.lec,tag=!rpg.luf.actor] add rpg.luf.cuttmp",
         "tag @e[type=minecraft:vindicator,tag=rpg.lec] add rpg.luf.actor",
         "execute as @e[type=minecraft:vindicator,tag=rpg.lec,tag=rpg.luf.cuttmp] run function rpg:eschaton/anim/spawn",
         at_a("function rpg:lufinal/fx/pool/rise"))
    c.at(12.6, sub("L19"))
    c.at(14, *bgm(), "function rpg:lufinal/music/play {n:4}", *title("艾斯卡顿", "The Eschaton", VIOLET))
    c.at(15.7, "effect give @a[tag=rpg.luf.cut] minecraft:blindness 1 0 true")
    return c


def scene_d(FX):
    c = Cut("D", 27.5)
    c.path([(0, polar(40, 180, 4), (0, 30, 0)), (2.5, polar(39, 180, 4), (0, 34, 0))])
    c.path([(2.5, polar(10, 180, 2), (0, SPINE_Y - 4, -2)), (8.5, polar(8, 180, 8), (0, SPINE_Y - 2, -1))])
    sh = polar(KNEEL_R + 3, NW, 2)
    c.path([(8.5, sh, polar(KNEEL_R - 2, NW, 2)), (10, sh, (0, 12, 0)), (12, polar(55, NW, 3), (0, SPINE_Y, 0))])
    c.path([(12, polar(12, 200, 60), (0, 0, 0)), (13.5, polar(12, 210, 58), (0, 0, 0))])
    c.path([(13.5, polar(45, 135, 12), (0, 3, 0)), (14.5, polar(45, 136, 12), (0, 3, 0))])
    c.path([(14.5, polar(25, 136, 8), (0, 3, 0)), (16.2, polar(25, 200, 8), (0, 3, 0)), (18, polar(25, 260, 8), (0, 3, 0))])
    # 收尾拉远要先升到地面以上（坑沿外 r 100 / 高 80 还在地下，看到的是透视地形），从天上俯看深坑
    c.path([(18, polar(70, 160, 120), (0, 0, 0)), (27, polar(95, 160, 155), (0, 0, 0))])
    c.at(0, at_a("function rpg:eschaton/summon"), "tag @e[type=minecraft:vindicator,tag=rpg.lec,tag=!rpg.luf.actor] add rpg.luf.cuttmp",
         "tag @e[type=minecraft:vindicator,tag=rpg.lec] add rpg.luf.actor", "tag @e[type=minecraft:vindicator,tag=rpg.lec,tag=rpg.luf.cuttmp] add rpg.luf.esc",
         "execute as @e[tag=rpg.luf.phantom] run function rpg:lufinal/cut/kill_actor",
         at_a("summon minecraft:vindicator ~%.2f ~ ~%.2f {Tags:[\"rpg.pr.w.lucifer\",\"rpg.luf.actor\",\"rpg.luf.phantom\",\"rpg.luf.cuttmp\"],NoAI:1b,"
              "Silent:1b,Invulnerable:1b,PersistenceRequired:1b,attributes:[{id:\"minecraft:scale\",base:0.0625}],"
              "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0b,show_particles:0b}]}" % (polar(KNEEL_R, NW, 0)[0], polar(KNEEL_R, NW, 0)[2])),
         actor_tp("rpg.luf.phantom", polar(KNEEL_R, NW, 0), face_center(polar(KNEEL_R, NW, 0))),
         "execute as @e[tag=rpg.luf.tol,tag=!rpg.luf.daath] run data merge entity @s {start_interpolation:0,interpolation_duration:40,transformation:{scale:[0.01f,0.01f,0.01f]}}",
         snd("minecraft:block.end_portal.spawn", 1, 0.5))
    c.at(0.1, "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/look/phantom",
         "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/anim/enter/kneel_idle")
    c.at(1.2, *[at_a(ln) for ln in FX.glyph("sky_rift", 40, GOLD, pos="~ ~%g ~" % (TREE_H - 4), life=420, tags=("rpg.luf.rift_sky",), view=12)],
         at_a("function rpg:lufinal/cut/fx/holy_light"))
    # 米迦勒虚影在天缝里，举起巨型脊骨
    mpos = (0, SPINE_Y - 6 + LIFT, -1)
    c.at(2.5, at_a("summon minecraft:vindicator ~ ~%g ~%g {Tags:[\"rpg.michael_spirit.carrier\",\"rpg.luf.actor\",\"rpg.luf.mic\",\"rpg.luf.cuttmp\"],"
                   "NoAI:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,attributes:[{id:\"minecraft:scale\",base:0.0625}],"
                   "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0b,show_particles:0b}]}" % (mpos[1], mpos[2])),
         actor_tp("rpg.luf.mic", mpos, 0))
    c.at(2.7, "execute as @e[tag=rpg.luf.mic,type=minecraft:vindicator] run function rpg:michael_spirit/anim/enter/raise_spine",
         at_a("function rpg:lufinal/cut/fx/feathers"))
    c.at(3.2, at_a("function rpg:lufinal/cut/fx/spine_form"), snd("minecraft:block.beacon.activate", 2, 1.4))
    c.at(3.0, sub("L23"))
    c.at(8.6, "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/anim/enter/kneel_up")
    c.at(9.8, "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/anim/enter/offer_power",
         sub("L24"))
    k0, k1 = polar(54, NW, 1.6), (0, SPINE_Y, -1)
    for i in range(30):
        f = i / 29.0
        p = [k0[j] + (k1[j] - k0[j]) * f for j in range(3)]
        a = i * 0.7
        p[0] += math.cos(a) * 1.6 * (1 - f)
        p[2] += math.sin(a) * 1.6 * (1 - f)
        c.at(10 + i * 0.07, at_a("particle minecraft:dust{color:[0.75,0.95,0.45],scale:2.4} ~%.2f ~%.2f ~%.2f 0.4 0.4 0.4 0 10 force @a[tag=rpg.luf.cut]" % tuple(p)),
             at_a("particle minecraft:dust{color:[1.0,0.85,0.35],scale:2.0} ~%.2f ~%.2f ~%.2f 0.4 0.4 0.4 0 6 force @a[tag=rpg.luf.cut]" % (p[0] * 0.9, p[1] + 1, p[2] * 0.9)))
    c.at(12, "execute as @e[tag=rpg.luf.mic,type=minecraft:vindicator] run function rpg:michael_spirit/anim/enter/throw_down",
         at_a("function rpg:lufinal/cut/fx/spine_fall"), at_a("function rpg:lufinal/cut/fx/omen"),
         snd("minecraft:item.trident.riptide_3", 2, 0.5))
    c.at(13.5, at_a("function rpg:lufinal/cut/fx/spine_hit"), snd("minecraft:entity.generic.explode", 2, 0.4),
         snd("minecraft:item.trident.thunder", 2, 0.6))
    c.shake(13.5, 3)
    c.at(2.5, *bgm("rpg:bgm.prologue_michael"))
    c.at(14.5, *bgm(),
         "execute as @e[tag=rpg.luf.esc,type=minecraft:vindicator] run function rpg:eschaton/anim/death",
         snd("minecraft:entity.wither.death", 1, 0.5))
    for i in range(16):
        c.at(14.6 + i * 0.2, at_a("particle %s ~ ~4 ~ 3 3 3 0.05 30 force @a[tag=rpg.luf.cut]" % dust(VIOLET, 2.4)),
             at_a("particle minecraft:reverse_portal ~ ~4 ~ 2 3 2 0.3 30 force @a[tag=rpg.luf.cut]"))
    c.at(17, "execute as @e[tag=rpg.luf.pool] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[0.05f,1f,0.05f]}}",
         "kill @e[tag=rpg.luf.tol]", "execute as @e[tag=rpg.luf.esc] run function rpg:lufinal/cut/kill_actor")
    c.at(18.2, "execute as @e[tag=rpg.luf.mic] run function rpg:lufinal/cut/kill_actor",
         at_a("particle minecraft:end_rod ~ ~%d ~ 3 5 3 0.05 80 force @a[tag=rpg.luf.cut]" % (SPINE_Y - 4)),
         "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/look/mortal",
         at_a("function rpg:lufinal/cut/fx/trinity"), sub("L25"), "function rpg:lufinal/music/end")
    c.at(19.4, "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/anim/enter/turn_away")
    walk_from, walk_to = polar(KNEEL_R, NW, 0), polar(KNEEL_R + 14, NW, 0)
    c.at(20.4, "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/anim/enter/walk")
    glide(c, "rpg.luf.phantom", 20.45, walk_from, walk_to, 120, face_center(walk_from) + 180)
    c.at(21, at_a("function rpg:lufinal/pillars/shatter"))
    c.at(23, "execute as @e[tag=rpg.luf.rift_sky] run data merge entity @s {start_interpolation:0,interpolation_duration:30,transformation:{scale:[0.01f,30f,0.01f]}}")
    c.at(24.5, "title @a[tag=rpg.luf.cut] times 15 45 20",
         "title @a[tag=rpg.luf.cut] subtitle %s" % json.dumps({"text": "《启示录》20:10 · " + ui.fraktur("Revelation"), "color": ui.BROADCAST_GLOSS}, ensure_ascii=False),
         "title @a[tag=rpg.luf.cut] title %s" % json.dumps({"text": "终战 · 完", "color": GOLD, "bold": True}, ensure_ascii=False))
    c.at(27, "effect give @a[tag=rpg.luf.cut] minecraft:blindness 1 0 true")
    return c


# ============================================================================ 过场里用的特效
def fx_functions(w, FX, P):
    def lit(lines):
        return ["scoreboard players set #on rpg_luf_life 1"] + list(lines)
    w("cut/fx/root_ring", lit(FX.disp("rpg:usurper_fx/hexagram", pos="~ ~0.08 ~", scale=(9, 1, 9), color=int(GREEN.lstrip("#"), 16), view=8).split("\n")
                              + FX.born(80, "spinslow") + ["particle %s ~ ~0.5 ~ 4 0.2 4 0 60 force @a[distance=..200]" % dust(GREEN, 1.6)]))
    # 光柱（用户 2026-12-06「光柱太假，像贴图粘连在一起」）：不再 8 段叠放。一整根三层——白色细芯、主光柱（流动光带）、
    # 外圈半透明光晕——从底部插值长上去，整根慢转；变色是一层外罩从柱顶往下长满（像血往下流），粒子沿柱身往上飘。
    # 三层都是柔光十字面片（add_lufinal_fx_art.SOFT_BEAMS）：边缘渐隐到透明，不会再看出一块块方板
    LAYERS = (("core", "rpg:lufinal_fx/beam_soft", 2.5, "16777215"), ("main", "rpg:lufinal_fx/beam_soft", 8.0, "$(c)"),
              ("halo", "rpg:lufinal_fx/beam_haze", 16.0, "$(c)"))

    def column(tag, layers, grow):
        out = []
        for name, model, wd, col in layers:
            ln = FX.disp(model, pos="~ ~$(y0) ~", scale=(wd, 0.01, wd), color=0, tags=("rpg.luf.cb", "rpg.luf.%s" % tag, "rpg.luf.cb_%s" % name),
                         view=16).replace("colors:[0]", "colors:[%s]" % col)
            out.append("$" + ln)
        out += FX.born(10 ** 8, "beamfx")
        out.append("schedule function %s/cut/fx/%s 1t append" % (P, grow))
        return out

    w("cut/fx/beam", lit(["# 坑心的光柱（宏 c = 颜色整数，y0 = 底部高度，h = 高度）"] + column("cbu", LAYERS, "beam_grow_u")
                         + ["$data modify storage %s beam set value {h:$(h),hh:$(hh)}" % P,
                            "$particle minecraft:end_rod ~ ~$(y0) ~ 1.5 1 1.5 0.3 120 force @a[distance=..240]",
                            "$particle minecraft:flash{color:-1} ~ ~$(y0) ~ 0 0 0 0 1 force @a[distance=..240]"]))
    w("cut/fx/beam_grow_u", ["function %s/cut/fx/beam_grow with storage %s beam" % (P, P)])
    w("cut/fx/beam_grow", [
    ] + ["$execute as @e[tag=rpg.luf.cb_%s,tag=!rpg.luf.grown] run data merge entity @s {start_interpolation:0,interpolation_duration:%d,"
         "transformation:{translation:[0f,$(hh)f,0f],scale:[%gf,$(h)f,%gf]}}" % (name, 24 if name == "halo" else 20, wd, wd)
         for name, _m, wd, _c in LAYERS] + [

        "tag @e[tag=rpg.luf.cb] add rpg.luf.grown"])
    w("cut/fx/beam_up", ["# 坑心光柱：64 格（宏 c）", "$function %s/cut/fx/beam {c:$(c),y0:0,h:64,hh:32}" % P])
    w("cut/fx/beam_down", ["# 天外落下的金白光柱：从达阿特往上（at 坑心）",
                           "execute positioned ~%g ~ ~%g run function %s/cut/fx/beam {c:%d,y0:%d,h:60,hh:30}" % (DAATH_POS[0], DAATH_POS[1], P, int(GOLD.lstrip("#"), 16), TREE_H)])
    # 变色：一层外罩从柱顶往下长满（宏 c），3 秒
    w("cut/fx/beam_flow", lit(["# 光柱自顶向下染色（宏 c）：外罩从 64 格处往下长到地面",
                               "$" + FX.disp("rpg:lufinal_fx/beam_soft", pos="~ ~ ~", scale=(8.6, 0.01, 8.6), color=0, trans=(0, 64, 0),
                                             tags=("rpg.luf.cb", "rpg.luf.cb_flow"), view=16).replace("colors:[0]", "colors:[$(c)]")]
                              + FX.born(10 ** 8, "beamfx")
                              + ["schedule function %s/cut/fx/beam_flow_go 1t append" % P]))
    w("cut/fx/beam_flow_go", ["execute as @e[tag=rpg.luf.cb_flow,tag=!rpg.luf.grown] run data merge entity @s {start_interpolation:0,interpolation_duration:60,"
                              "transformation:{translation:[0f,32f,0f],scale:[8.6f,64f,8.6f]}}",
                              "tag @e[tag=rpg.luf.cb_flow] add rpg.luf.grown"])
    w("cut/fx/beam_tint_all", ["$execute as @e[tag=rpg.luf.cb,tag=!rpg.luf.cb_core] run data modify entity @s item.components.\"minecraft:custom_model_data\".colors set value [I;$(c)]"])
    w("cut/fx/beam_clear", ["kill @e[tag=rpg.luf.cb]"])
    w("cut/fx/beam_burst", lit(["kill @e[tag=rpg.luf.cb]", "kill @e[tag=rpg.luf.ccrack]", "kill @e[tag=rpg.luf.ceye]", "kill @e[tag=rpg.luf.dragon]"]
                               + FX.glyph("burst", 24, GOO, pos="~ ~24 ~", kind="burst", view=12)
                               + ["particle minecraft:dragon_breath ~ ~20 ~ 6 20 6 0.2 300 force @a[distance=..240]",
                                  "particle %s ~ ~20 ~ 8 20 8 0.3 200 force @a[distance=..240]" % dust(VIOLET, 2.5),
                                  "playsound minecraft:entity.generic.explode master @a[distance=..240] ~ ~20 ~ 3 0.5"]))
    w("cut/fx/big_ring", lit(["$" + FX.disp("rpg:usurper_fx/ring", pos="~ ~0.1 ~", scale=(4, 1, 4), color=0, view=16).replace("colors:[0]", "colors:[$(c)]")]
                             + FX.born(30, "bigring")))
    for n in range(1, 8):
        x, z = _ppos(n)
        w("cut/fx/bolt_pillar/%d" % n, lit(FX.glyph("bolt", 2.4, RED, pos="~%g ~8 ~%g" % (x, z), kind="bolt", billboard="vertical",
                                                    start=(boss_fx.BOLT_K, boss_fx.BOLT_H, boss_fx.BOLT_K), trans=(0, 4.8, 0), view=12)
                                           + ["playsound minecraft:entity.lightning_bolt.thunder master @a[distance=..240] ~%g ~8 ~%g 1.5 0.8" % (x, z)]))
        w("cut/fx/drain/%d" % n, ["execute positioned ~%g ~8.6 ~%g run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.luf.walker\"]}" % (x, z),
                                  "summon minecraft:marker ~ ~14 ~ {Tags:[\"rpg.luf.ctgt\",\"rpg.luf.ctmp\"]}",
                                  "scoreboard players set #steps rpg_lufinal 0",
                                  "execute as @e[type=minecraft:marker,tag=rpg.luf.walker] at @s facing entity @e[tag=rpg.luf.ctmp,limit=1] feet "
                                  "run function %s/chain/step {c:\"%s\"}" % (P, LORD[n]["lit"]),
                                  "kill @e[type=minecraft:marker,tag=rpg.luf.walker]", "kill @e[tag=rpg.luf.ctmp]",
                                  "execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil%d] run data modify entity @s text.color set value \"#3A3640\"" % n])
    w("cut/fx/holy_light", lit(FX.glyph("ray", 1.6, ui.HOLY_LIGHT, pos="~ ~%g ~" % (TREE_H - 20), kind="raylong", billboard="vertical",
                                        start=(boss_fx.RAY_W * 6, 0.01, boss_fx.RAY_W * 6), view=16)
                               + ["particle minecraft:end_rod ~ ~30 ~ 4 30 4 0.02 200 force @a[distance=..240]"]))
    w("cut/fx/feathers", ["particle minecraft:end_rod ~ ~50 ~ 8 4 8 0.02 80 force @a[distance=..240]",
                          "particle minecraft:white_ash ~ ~40 ~ 12 10 12 0 200 force @a[distance=..240]"])
    spine = ('summon minecraft:item_display ~ ~%g ~-1 {Tags:["rpg.luf.fx","rpg.luf.spine"],item:{id:"minecraft:paper",count:1,'
             'components:{"minecraft:item_model":"rpg:michael_boss/spine"}},item_display:"none",teleport_duration:1,'
             'interpolation_duration:10,view_range:16f,brightness:{sky:15,block:15},transformation:{translation:[0f,0f,0f],'
             'left_rotation:[0f,0f,-0.9239f,0.3827f],scale:[0.01f,0.01f,0.01f],right_rotation:[0f,0f,0f,1f]}}')
    w("cut/fx/spine_form", lit(["kill @e[tag=rpg.luf.spine]", spine % SPINE_Y, "scoreboard players set @e[tag=rpg.luf.spine] rpg_luf_life 1600",
                                "scoreboard players set @e[tag=rpg.luf.spine] rpg_luf_kd 0",
                                "execute as @e[tag=rpg.luf.spine] run data merge entity @s {start_interpolation:0,interpolation_duration:40,"
                                "transformation:{scale:[24f,24f,24f]}}",
                                "particle minecraft:end_rod ~ ~%d ~ 2 8 2 0.05 120 force @a[distance=..240]" % SPINE_Y]))
    w("cut/fx/spine_fall", ["execute as @e[tag=rpg.luf.spine] run data merge entity @s {teleport_duration:%d}" % round(30 * SLOW) + "",
                            "schedule function %s/cut/fx/spine_drop 1t" % P])
    w("cut/fx/spine_drop", ["execute at %s run tp @e[tag=rpg.luf.spine] ~ ~18 ~-1" % ANCHOR])
    w("cut/fx/omen", lit(FX.disp("rpg:lufinal_fx/omen_ring", pos="~ ~0.08 ~", scale=(16, 1, 16), color=int(GOLD.lstrip("#"), 16), view=16).split("\n")
                         + FX.born(140, "spinslow")))
    w("cut/fx/spine_hit", lit(FX.disp("rpg:usurper_fx/ring", pos="~ ~0.1 ~", scale=(4, 1, 4), color=int("C8E07A", 16), view=16).split("\n")
                              + FX.born(30, "bigring") + FX.glyph("burst", 20, GOLD, pos="~ ~6 ~", kind="burst", view=16)
                              + ["particle minecraft:block{block_state:\"minecraft:gravel\"} ~ ~1 ~ 20 1 20 0.2 400 force @a[distance=..240]",
                                 "particle minecraft:explosion_emitter ~ ~2 ~ 1 1 1 0 2 force @a[distance=..240]",
                                 "particle minecraft:falling_dust{block_state:\"minecraft:gravel\"} ~ ~30 ~ 50 20 50 0 300 force @a[distance=..240]"]))
    w("cut/fx/trinity", ["particle minecraft:end_rod ~ ~40 ~ 1 40 1 0.01 200 force @a[distance=..240]",
                         "effect give @a[tag=rpg.luf.cut] minecraft:glowing 6 0 true"])
    w("cut/kill_actor", ["execute on passengers run kill @s", "tp @s ~ -256 ~", "kill @s"])


def _ppos(n):
    a = math.radians((n - 1) * 360.0 / 7)
    return round(18 * math.sin(a), 2), round(-18 * math.cos(a), 2)


# ============================================================================ 调度
def build(w, wj, P, O, FX, lines):
    FX.kinds["bigring"] = dict(life=30, steps=[(29, 28, "scale:[220f,1f,220f]")])
    # 光柱每刻：整根慢转；芯上沿柱身往上飘光点
    FX.kinds["beamfx"] = dict(extra=["tp @s ~ ~ ~ ~1.2 ~",
                                     "execute if entity @s[tag=rpg.luf.cb_core] if predicate rpg:lufinal/every4 run particle minecraft:end_rod ~ ~30 ~ 1.2 28 1.2 0.04 10 force @a[distance=..240]",
                                     "execute if entity @s[tag=rpg.luf.cb_core] if predicate rpg:lufinal/every4 run particle minecraft:glow ~ ~30 ~ 2 28 2 0.02 6 force @a[distance=..240]"])
    FX.ids = dict((n, i + 1) for i, n in enumerate(FX.kinds))
    FX.build()          # 新加的 kind 要重写 fx/kind
    scenes = {"A": scene_a(FX), "B": scene_b(FX), "C": scene_c(FX), "D": scene_d(FX)}
    dialogue = {line["id"]: line for line in lines["lines"]}
    fx_functions(w, FX, P)
    beats = 0
    for cid, c in scenes.items():
        n = CUTS[cid]
        end = c.fit_voice(dialogue)
        disp = []
        for t in sorted(c.beats):
            w("cut/%s/b%d" % (cid.lower(), t), c.beats[t])
            disp.append("execute if score #ct %s matches %d run function %s/cut/%s/b%d" % (O, t, P, cid.lower(), t))
            beats += 1
        groups = {}
        for t in sorted(c.track):
            groups.setdefault(t // 20, []).append("execute if score #ct %s matches %d %s" % (O, t, c.track[t]))
        for g in sorted(groups):
            w("cut/%s/cam/c%d" % (cid.lower(), g), groups[g])
            disp.append("execute if score #ct %s matches %d..%d run function %s/cut/%s/cam/c%d" % (O, g * 20, g * 20 + 19, P, cid.lower(), g))
        disp.append("execute if score #ct %s matches %d.. run return run function %s/cut/finish" % (O, end, P))
        w("cut/%s/tick" % cid.lower(), disp)
        w("cut/start/%s" % cid.lower(), [
            "# 过场 %s 开始" % cid,
            "scoreboard players set #cut %s %d" % (O, n),
            "data modify storage %s cutid set value \"%s\"" % (P, cid),
            "function %s/cut/begin" % P,
            "execute if score #seen%s %s matches 1 run function %s/cut/skip_offer" % (cid, O, P),
            "scoreboard players set #seen%s %s 1" % (cid, O),
        ])
    w("cut/play", [
        "# 播过场（宏 id：\"A\" \"B\" \"C\" \"D\"）。由 lufinal_cut.py 生成。",
        "$data modify storage %s cutreq set value \"$(id)\"" % P,
        "function %s/cut/anchor" % P,
    ] + ["execute if data storage %s {cutreq:\"%s\"} run return run function %s/cut/start/%s" % (P, cid, P, cid.lower()) for cid in CUTS])
    w("cut/anchor", [
        "# 锚点：有战场中心就用它；过场 A（BOSS 还没生成）用无底坑中心或调用者脚下",
        "kill @e[type=minecraft:marker,tag=rpg.luf.anchor]",
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] "
        "run return run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.luf.anchor\"]}",
        "execute if score #abyss_spawn rpg_lub matches 1 run return run function %s/cut/anchor_abyss with storage rpg:abyss center" % P,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.luf.anchor\"]}",
    ])
    w("cut/anchor_abyss", ["$execute in minecraft:overworld run summon minecraft:marker $(x) $(y) $(z) {Tags:[\"rpg.luf.anchor\"]}",
                           ])
    w("cut/begin", [
        "# 进过场：锚点 200 格内的玩家记下位置与模式，切旁观、附身机位",
        "function %s/sub/clear" % P,
        "scoreboard players set #ct %s 0" % O,
        "kill @e[type=minecraft:item_display,tag=rpg.luf.cam]",
        "execute at %s run summon minecraft:item_display ~ ~30 ~ {Tags:[\"rpg.luf.cam\"],teleport_duration:0}" % ANCHOR,
        "execute at %s run tag @a[distance=..200,gamemode=!spectator] add rpg.luf.cutnew" % ANCHOR,
        "tag @a[tag=rpg.luf.cut] remove rpg.luf.cutnew",
        "execute as @a[tag=rpg.luf.cutnew] at @s run function %s/cut/enter_one" % P,
        "execute as @a[tag=rpg.luf.cut] run spectate %s @s" % CAM,
        "scoreboard objectives add rpg_luf_skip trigger",
        "scoreboard players set #skipv %s 0" % O,
    ])
    w("cut/enter_one", [
        "tag @s remove rpg.luf.cutnew", "tag @s add rpg.luf.cut",
        "scoreboard players add #pid %s 1" % O, "scoreboard players operation @s rpg_luf_pid = #pid %s" % O,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.luf.back\",\"rpg.luf.backnew\"]}",
        "scoreboard players operation @e[type=minecraft:marker,tag=rpg.luf.backnew] rpg_luf_pid = @s rpg_luf_pid",
        "execute store result entity @e[type=minecraft:marker,tag=rpg.luf.backnew,limit=1] Rotation[0] float 1 run data get entity @s Rotation[0]",
        "tag @e[type=minecraft:marker,tag=rpg.luf.backnew] remove rpg.luf.backnew",
        "tag @s remove rpg.luf.gm_a", "tag @s remove rpg.luf.gm_c",
        "execute if entity @s[gamemode=adventure] run tag @s add rpg.luf.gm_a",
        "execute if entity @s[gamemode=creative] run tag @s add rpg.luf.gm_c",
        "gamemode spectator @s",
    ])
    w("cut/tick", [
        "# 过场中每刻：按段分派；每 10 刻重新附身（旁观者按潜行会脱离）",
    ] + ["execute if score #cut %s matches %d run function %s/cut/%s/tick" % (O, n, P, cid.lower()) for cid, n in CUTS.items()] + [
        "scoreboard players add #ct %s 1" % O,
        "execute if predicate %s/every10 as @a[tag=rpg.luf.cut,gamemode=spectator] run spectate %s @s" % (P, CAM),
        "execute as @a[tag=rpg.luf.cut,scores={rpg_luf_skip=1..}] run function %s/cut/skip_vote" % P,
    ])
    w("cut/finish", [
        "# 过场结束：玩家回原位、原模式；清掉过场临时演员；通知逻辑（#rpg:lufinal/cut_end）",
        "function %s/sub/clear" % P,
        "execute as @a[tag=rpg.luf.cut] run function %s/cut/exit_one" % P,
        "kill @e[type=minecraft:item_display,tag=rpg.luf.cam]",
        "execute as @e[tag=rpg.luf.cuttmp] run function %s/cut/kill_actor" % P,
        "kill @e[tag=rpg.luf.dragon]", "kill @e[tag=rpg.luf.capple]", "kill @e[tag=rpg.luf.cb]",
        "kill @e[type=minecraft:marker,tag=rpg.luf.back]",
        "scoreboard players reset * rpg_luf_skip",
        "scoreboard players set #cut %s 0" % O,
        "data modify storage rpg:lufinal last_cut set from storage %s cutid" % P,
        "execute if data storage %s {cutid:\"D\"} run function %s/cut/after_d" % (P, P),
        "function #rpg:lufinal/cut_end",
        "kill @e[type=minecraft:marker,tag=rpg.luf.anchor]",
    ])
    w("cut/exit_one", [
        "spectate",
        "execute if entity @s[tag=!rpg.luf.gm_a,tag=!rpg.luf.gm_c] run gamemode survival @s",
        "execute if entity @s[tag=rpg.luf.gm_a] run gamemode adventure @s",
        "execute if entity @s[tag=rpg.luf.gm_c] run gamemode creative @s",
        "scoreboard players operation #me %s = @s rpg_luf_pid" % O,
        "execute as @e[type=minecraft:marker,tag=rpg.luf.back] if score @s rpg_luf_pid = #me %s run tag @s add rpg.luf.mine" % O,
        "tp @s @e[type=minecraft:marker,tag=rpg.luf.mine,limit=1]",
        "tag @e[tag=rpg.luf.mine] remove rpg.luf.mine",
        "tag @s remove rpg.luf.cut", "tag @s remove rpg.luf.gm_a", "tag @s remove rpg.luf.gm_c",
        "title @s clear",
    ])
    w("cut/after_d", [
        "# 场 D 之后：三位一体的光在每个参战者身上亮 6 秒；路西法虚影离场",
        "execute as @a[tag=rpg.luf.cut] at @s run particle minecraft:end_rod ~ ~1 ~ 0.4 1 0.4 0.02 40 force",
        "effect give @a[tag=rpg.luf.cut] minecraft:glowing 6 0 true",
        "execute as @e[tag=rpg.luf.phantom] run function %s/cut/kill_actor" % P,
        "kill @e[tag=rpg.luf.tol]",
    ])
    w("cut/skip_offer", [
        "scoreboard players enable @a[tag=rpg.luf.cut] rpg_luf_skip",
        "tellraw @a[tag=rpg.luf.cut] %s" % json.dumps(["", {"text": "[跳过过场]", "color": ui.BROADCAST_NAME, "bold": True,
                                                           "click_event": {"action": "run_command", "command": "/trigger rpg_luf_skip"}},
                                                          {"text": "（全员都点才跳过）", "color": ui.MUTED}], ensure_ascii=False),
    ])
    w("cut/skip_vote", [
        "scoreboard players set @s rpg_luf_skip 0", "tag @s add rpg.luf.voted",
        "execute store result score #n %s if entity @a[tag=rpg.luf.cut,tag=rpg.luf.voted]" % O,
        "execute store result score #all %s if entity @a[tag=rpg.luf.cut]" % O,
        "tellraw @a[tag=rpg.luf.cut] [\"\",{\"text\":\"跳过 \",\"color\":\"%s\"},{\"score\":{\"name\":\"#n\",\"objective\":\"%s\"}},"
        "{\"text\":\" / \"},{\"score\":{\"name\":\"#all\",\"objective\":\"%s\"}}]" % (ui.MUTED, O, O),
        "execute if score #n %s >= #all %s run function %s/cut/skip_now" % (O, O, P),
    ])
    w("cut/skip_now", ["tag @a remove rpg.luf.voted",
                       "execute if score #cut %s matches 2 at %s run function %s/cut/skip_b" % (O, ANCHOR, P),
                       "execute if score #cut %s matches 3 at %s run function %s/cut/skip_c" % (O, ANCHOR, P),
                       "execute if score #cut %s matches 4 at %s run function %s/pillars/shatter" % (O, ANCHOR, P),
                       "execute if score #cut %s matches 4 run function %s/music/end" % (O, P),
                       "function %s/cut/finish" % P])
    w("cut/skip_b", ["# 跳过 B 也要留下：路西法灰白虚影跪在西北",
                     "execute unless entity @e[tag=rpg.luf.phantom,limit=1] positioned ~%.2f ~ ~%.2f run summon minecraft:vindicator ~ ~ ~ "
                     "{Tags:[\"rpg.pr.w.lucifer\",\"rpg.luf.actor\",\"rpg.luf.phantom\"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,"
                     "Rotation:[%gf,0f],attributes:[{id:\"minecraft:scale\",base:0.0625}],active_effects:[{id:\"minecraft:invisibility\",duration:-1,"
                     "amplifier:0b,show_particles:0b}]}" % (polar(KNEEL_R, NW, 0)[0], polar(KNEEL_R, NW, 0)[2], face_center(polar(KNEEL_R, NW, 0))),
                     "schedule function %s/cut/phantom_kneel 2t" % P, "function %s/music/play {n:3}" % P])
    w("cut/phantom_kneel", ["execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/look/phantom",
                            "execute as @e[tag=rpg.luf.phantom,type=minecraft:vindicator] run function rpg:prologue_lucifer/anim/enter/kneel_idle"])
    w("cut/skip_c", ["function %s/fx/pool/radius {r:4}" % P, "function %s/pillars/crystallize" % P, "function %s/music/play {n:4}" % P])
    wj("rpg/predicate/lufinal/every10.json", {"condition": "minecraft:random_chance", "chance": 0.1})
    return beats
