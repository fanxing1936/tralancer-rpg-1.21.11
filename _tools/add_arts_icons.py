# -*- coding: utf-8 -*-
"""武技技能格的物品栏图标：物品栏（gui）里显示技能图标，拿在手里、掉在地上照旧是武器本身。

    python add_arts_icons.py ../resourcepack ../rpg

用户 2026-12-02：「能不能物品栏显示的和手里的贴图不一样」——能。
  * 技能镜像（add_arts 的 mirror）带 custom_model_data.strings = ["arts_c<类>k<招>"]。
  * 这里把所有武器的物品模型定义包一层：display_context = gui 时按这串字选图标，其余情况走原来的模型。
    包装可重复执行：已经包过的先拆掉再包。
  * 图标：_tools/arts_ref/icons/c<类>k<招>.png（16×16，Codex 交付的正式图）有就用；
    没有就用占位图——武技特效贴图（add_arts_fx_art 的白灰帧）缩成 16 格 + 深色底框，按武器类别着色。
另外生成 HUD 图标字体 rpg:arts_hud（arts_core.HUD）：Codex 画的 arts_ref/art/hud/*.png（组 2、组 3），
技能槽框里用原版自带的 Unifont 烘上 1–5，分就绪 / 冷却 / 未解锁三种。
在 build.sh 里跑在 add_arts_fx_art / add_arts 之后（要用到特效帧；也要等别的生成器把武器模型都写完）。
"""
import io
import json
import os
import re
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "resourcepack")
DP = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "rpg")
FINAL = os.path.join(HERE, "arts_ref", "icons")
HUD_ART = os.path.join(HERE, "arts_ref", "art", "hud")
# 槽框里数字的颜色：就绪亮金、冷却灰、未解锁压到几乎看不见
DIGIT = {"ready": (0xFF, 0xF2, 0xA8), "cd": (0x9A, 0xA0, 0xAC), "lock": (0x3A, 0x3E, 0x48)}
KEY = "arts_icon"
PREFIX = "arts_c"

# 占位图的着色（每类武器一个色调；正式图自带颜色，不着色）
TINT = {1: 0xE8F4FF, 2: 0xC8F0B8, 3: 0xF0B080, 4: 0xF0CF7A, 5: 0xB8D8FF, 6: 0xD8F0A0, 7: 0xE0C0F0}
# 第 k 招的定位 → 占位图用的特效帧（定位：1 突进 2 连斩 3 控制 4 范围 5 远程）
ROLE_SRC = {1: ("font", "trail_0"), 2: ("font", "slash_3"), 3: ("item", "seal"), 4: ("item", "ring"), 5: ("font", "crescent_3")}

MATS = ["wooden", "stone", "copper", "iron", "golden", "diamond", "netherite"]
VANILLA = {}
for m in MATS:
    VANILLA["%s_sword" % m] = {"model": {"type": "minecraft:model", "model": "minecraft:item/%s_sword" % m}}
    VANILLA["%s_axe" % m] = {"model": {"type": "minecraft:model", "model": "minecraft:item/%s_axe" % m}}
    VANILLA["%s_spear" % m] = {"model": {"type": "minecraft:select", "property": "minecraft:display_context",
                                         "cases": [{"when": ["gui", "ground", "fixed", "on_shelf"],
                                                    "model": {"type": "minecraft:model", "model": "minecraft:item/%s_spear" % m}}],
                                         "fallback": {"type": "minecraft:model", "model": "minecraft:item/%s_spear_in_hand" % m}},
                               "swap_animation_scale": 1.95}
VANILLA["mace"] = {"model": {"type": "minecraft:model", "model": "minecraft:item/mace"}}
# 弓弩原版定义带拉弓 / 装填的状态，资源包里本来就有覆盖；没有时不包（技能格照样能用，只是物品栏显示武器）
WEAPON_WORDS = ("sword", "axe", "spear", "mace", "bow", "dagger", "knife", "blade", "glaive", "hammer", "lance", "scythe")


def wj(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)


def placeholder(k):
    kind, name = ROLE_SRC[k]
    sub = "font" if kind == "font" else "item"
    src = os.path.join(RP, "assets", "rpg", "textures", sub, "arts_fx", name + ".png")
    im = Image.open(src).convert("RGBA")
    box = im.getbbox() or (0, 0, im.width, im.height)
    im = im.crop(box)
    s = 12 / max(im.width, im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BOX)
    a = np.asarray(im).astype(np.float32)
    on = a[:, :, 3] > 70
    g = np.where(a[:, :, 0] > 210, 255, 205).astype(np.uint8)
    out = np.zeros((16, 16, 4), np.uint8)
    y0, x0 = (16 - im.height) // 2, (16 - im.width) // 2
    sub_ = out[y0:y0 + im.height, x0:x0 + im.width]
    sub_[on, 0] = sub_[on, 1] = sub_[on, 2] = g[on]
    sub_[on, 3] = 255
    return Image.fromarray(out, "RGBA")


def frame():
    """底框（不着色）：深色圆角底 + 一圈暗金边，和面板的深色调一致"""
    out = np.zeros((16, 16, 4), np.uint8)
    out[1:15, 1:15] = (22, 20, 26, 200)
    edge = (110, 92, 50, 255)
    out[0, 2:14] = out[15, 2:14] = edge
    out[2:14, 0] = out[2:14, 15] = edge
    for y, x in ((1, 1), (1, 14), (14, 1), (14, 14)):
        out[y, x] = edge
    return Image.fromarray(out, "RGBA")


def icons():
    """→ {"arts_c<c>k<k>": 模型节点}"""
    tex = os.path.join(RP, "assets", "rpg", "textures", "item", KEY)
    mdl = os.path.join(RP, "assets", "rpg", "models", "item", KEY)
    os.makedirs(tex, exist_ok=True)
    frame().save(os.path.join(tex, "frame.png"))
    for k in range(1, 6):
        placeholder(k).save(os.path.join(tex, "k%d.png" % k))
        # layer0 是图标（着色），layer1 是框（generated 模型里 layer1 的 tintindex 是 1，没给就不着色）
        wj(os.path.join(mdl, "k%d.json" % k), {"parent": "minecraft:item/generated",
                                              "textures": {"layer0": "rpg:item/%s/frame" % KEY, "layer1": "rpg:item/%s/k%d" % (KEY, k)}})
    out, finals = {}, 0
    for c in range(1, 8):
        for k in range(1, 6):
            fp = os.path.join(FINAL, "c%dk%d.png" % (c, k))
            if os.path.exists(fp):
                Image.open(fp).convert("RGBA").save(os.path.join(tex, "c%dk%d.png" % (c, k)))
                wj(os.path.join(mdl, "c%dk%d.json" % (c, k)), {"parent": "minecraft:item/generated",
                                                              "textures": {"layer0": "rpg:item/%s/c%dk%d" % (KEY, c, k)}})
                out["%s%dk%d" % (PREFIX, c, k)] = {"type": "minecraft:model", "model": "rpg:item/%s/c%dk%d" % (KEY, c, k)}
                finals += 1
            else:
                out["%s%dk%d" % (PREFIX, c, k)] = {"type": "minecraft:model", "model": "rpg:item/%s/k%d" % (KEY, k),
                                                  "tints": [{"type": "minecraft:constant", "value": -1},
                                                            {"type": "minecraft:constant", "value": TINT[c]}]}
    return out, finals


def hud_font():
    import arts_core as A
    import build_combat_prompt_font as B
    glyphs = B.unifont_hex()
    tex = os.path.join(RP, "assets", "rpg", "textures", "font", "arts_hud")
    os.makedirs(tex, exist_ok=True)
    providers = []
    for name in A.HUD_NAMES:
        if name.startswith("slot_"):
            _s, n, state = name.split("_")
            im = Image.open(os.path.join(HUD_ART, "slot_%s.png" % ("ready" if state == "ready" else "cd"))).convert("RGBA")
            rows, width, left, right = B.glyph_rows(glyphs, n)
            ink = [i for i, r in enumerate(rows) if r]
            x0 = 3 + (10 - (right - left + 1)) // 2
            y0 = 3 + (10 - (ink[-1] - ink[0] + 1)) // 2
            for yy in range(ink[0], ink[-1] + 1):
                for xx in range(left, right + 1):
                    if rows[yy] >> (width - 1 - xx) & 1:
                        im.putpixel((x0 + xx - left, y0 + yy - ink[0]), DIGIT[state] + (255,))
        else:
            im = Image.open(os.path.join(HUD_ART, name + ".png")).convert("RGBA")
        assert im.size == (16, 16), (name, im.size)
        im.save(os.path.join(tex, name + ".png"))
        providers.append({"type": "bitmap", "file": "rpg:font/arts_hud/%s.png" % name, "height": 8, "ascent": 7,
                          "chars": [A.HUD[name]]})
    wj(os.path.join(RP, "assets", "rpg", "font", "arts_hud.json"), {"providers": providers})
    return len(providers)


def is_wrapped(m):
    try:
        return (m["type"] == "minecraft:select" and m["property"] == "minecraft:display_context"
                and m["cases"][0]["when"] == "gui" and m["cases"][0]["model"]["cases"][0]["when"].startswith(PREFIX))
    except (KeyError, IndexError, TypeError, AttributeError):
        return False


def wrap(doc, table):
    orig = doc["model"]
    if is_wrapped(orig):
        orig = orig["fallback"]
    sel = {"type": "minecraft:select", "property": "minecraft:custom_model_data", "index": 0,
           "cases": [{"when": w, "model": m} for w, m in table.items()], "fallback": orig}
    doc = dict(doc)
    doc["model"] = {"type": "minecraft:select", "property": "minecraft:display_context",
                    "cases": [{"when": "gui", "model": sel}], "fallback": orig}
    return doc


def rpg_weapon_models():
    """数据包里给武器（剑 / 斧 / 枪 / 锤 / 弓弩底材）指定的 rpg:* item_model"""
    pat = re.compile(r'(?:minecraft:)?(?:(?:wooden|stone|copper|iron|golden|diamond|netherite)_(?:sword|axe|spear)|mace|bow|crossbow)\b'
                     r'[^\n]{0,1500}?item_model["\'=: \\]+"?(rpg:[a-z0-9_/]+)')
    out = set()
    for root, _ds, fs in os.walk(os.path.join(DP, "data", "rpg")):
        for f in fs:
            if f.endswith((".mcfunction", ".json")):
                s = io.open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
                for m in pat.finditer(s):
                    rid = m.group(1)
                    if rid.startswith("rpg:forge/") or set(re.split(r"[:/_]", rid)) & set(WEAPON_WORDS):
                        out.add(rid)
    return sorted(out)


def main():
    print("arts hud: %d 个 HUD 字形" % hud_font())
    table, finals = icons()
    items = os.path.join(RP, "assets", "minecraft", "items")
    targets = []
    for name, doc in VANILLA.items():
        path = os.path.join(items, name + ".json")
        targets.append((path, json.load(io.open(path, encoding="utf-8")) if os.path.exists(path) else doc))
    for name in ("bow", "crossbow"):
        path = os.path.join(items, name + ".json")
        if os.path.exists(path):
            targets.append((path, json.load(io.open(path, encoding="utf-8"))))
    for rid in rpg_weapon_models():
        path = os.path.join(RP, "assets", "rpg", "items", rid[4:] + ".json")
        if os.path.exists(path):
            targets.append((path, json.load(io.open(path, encoding="utf-8"))))
    for path, doc in targets:
        wj(path, wrap(doc, table))
    print("arts icons: %d 个武器模型包上物品栏图标，%d/35 张正式图（其余占位）" % (len(targets), finals))


if __name__ == "__main__":
    main()
