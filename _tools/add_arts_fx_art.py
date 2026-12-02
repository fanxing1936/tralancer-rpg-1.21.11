# -*- coding: utf-8 -*-
"""武技（格斗模式）专用特效贴图：一套统一风格的白色灰阶序列帧，运行时按武器类别着色。

    python add_arts_fx_art.py ../resourcepack

用户 2026-12-02：「这个系统需要用到的贴图重绘，特效风格统一一下，不重绘已经使用的地下城贴图」——
来源全部是 _tools/michael_fx_ref/dungeons/ 里《Minecraft Dungeons》的战斗特效原图（只读导出，见那里的 SOURCES.md），
不改原图的像素造型，只做统一加工：取亮度当不透明度 → 压成四级白灰（同一条色阶）→ 缩进 32×32（星芒 16×16）。
颜色不烘焙：字形用文字颜色着色，贴花用 custom_model_data 着色（和篡夺者那套白图一样），所以每类武器能有自己的色调。

字体 rpg:arts_fx（text_display 字形）；物品 rpg:arts_fx/*（地面贴花，item_display）。
"""
import os
import sys

import numpy as np
from PIL import Image

import display_mob as dm

HERE = os.path.dirname(os.path.abspath(__file__))
DUN = os.path.join(HERE, "michael_fx_ref", "dungeons")
KEY = "arts_fx"
FONT = "rpg:" + KEY
NS = "rpg:" + KEY
GLYPH_BASE = 0xE000
STRIDE = 16
# 统一色阶：四级白灰（亮度 → 灰阶），不透明度跟着亮度走
LEVELS = (0x9A, 0xC4, 0xE6, 0xFF)


def src(name):
    return Image.open(os.path.join(DUN, name)).convert("RGBA")


def lum_alpha(im):
    """灰度图 → 亮度当不透明度（原图本身的透明一并乘上）"""
    a = np.asarray(im).astype(np.float32)
    lum = a[:, :, :3].max(axis=2) / 255.0
    alpha = lum * (a[:, :, 3] / 255.0)
    return alpha


def tone(alpha, cut=0.12):
    """不透明度 → 四级白灰 + 硬边透明（像素风）"""
    h, w = alpha.shape
    out = np.zeros((h, w, 4), np.uint8)
    on = alpha > cut
    idx = np.clip(((alpha - cut) / (1 - cut) * len(LEVELS)).astype(int), 0, len(LEVELS) - 1)
    g = np.array(LEVELS, np.uint8)[idx]
    out[:, :, 0] = out[:, :, 1] = out[:, :, 2] = g
    out[:, :, 3] = np.where(on, np.clip(140 + alpha * 115, 0, 255), 0).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def fit(alpha, size, pad=1):
    """裁掉空白，等比缩进 size×size（最近邻，保持像素感）"""
    im = Image.fromarray((alpha * 255).astype(np.uint8), "L")
    box = im.getbbox() or (0, 0, im.width, im.height)
    im = im.crop(box)
    s = (size - 2 * pad) / max(im.width, im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BOX)
    out = Image.new("L", (size, size), 0)
    out.paste(im, ((size - im.width) // 2, (size - im.height) // 2))
    return np.asarray(out).astype(np.float32) / 255.0


def reveal(alpha, n=6, axis=1):
    """一张刀光 → n 帧：沿 axis 方向逐步显出，最后两帧整体变淡"""
    out = []
    w = alpha.shape[axis]
    steps = [0.35, 0.6, 0.85, 1.0, 1.0, 1.0][:n]
    fades = [1, 1, 1, 1, 0.7, 0.4][:n]
    for f, k in zip(steps, fades):
        m = np.zeros_like(alpha)
        cut = int(round(w * f))
        if axis == 1:
            m[:, :cut] = 1
        else:
            m[:cut, :] = 1
        out.append(tone(alpha * m * k))
    return out


def slash():
    return reveal(fit(lum_alpha(src("T_Combat_LongSlash_GrayScale.png")), 32))


def crescent():
    return reveal(fit(lum_alpha(src("T_Combat_Stab_Grayscale.png")), 32), axis=0)


def cleave():
    return reveal(fit(lum_alpha(src("T_Slash_Grayscale.png")), 32))


def whirl():
    a = lum_alpha(src("T_WhirlWind.png"))
    base = Image.fromarray((fit(a, 32) * 255).astype(np.uint8), "L")
    return [tone(np.asarray(base.rotate(-60 * i, resample=Image.NEAREST)).astype(np.float32) / 255.0) for i in range(6)]


def ring_frames(n=8, size=32):
    """扩散冲击环：Dungeons 的空心圆环（T_PixelHollowRadial_32）逐帧放大、最后三帧变淡"""
    base = Image.fromarray((lum_alpha(src("T_PixelHollowRadial_32.png")) * 255).astype(np.uint8), "L")
    out = []
    for i in range(n):
        s = 0.3 + 0.7 * i / (n - 1)
        d = max(4, round(size * s))
        im = base.resize((d, d), Image.NEAREST)
        canvas = Image.new("L", (size, size), 0)
        canvas.paste(im, ((size - d) // 2, (size - d) // 2))
        k = 1.0 if i < n - 3 else (0.75, 0.5, 0.3)[i - (n - 3)]
        out.append(tone(np.asarray(canvas).astype(np.float32) / 255.0 * k))
    return out


def burst():
    return ring_frames(8, 32)


def stars():
    sheet = src("T_Stars_16.png")
    return [tone(fit(lum_alpha(sheet.crop((x, y, x + 16, y + 16))), 16, pad=0)) for y in (0, 16) for x in (0, 16)]


def trail():
    a = fit(lum_alpha(src("T_GenericTrail_25_Intense.png")), 32, pad=0)
    return [tone(a * k) for k in (1.0, 0.8, 0.55, 0.3)]


GLYPHS = [
    # 名字, 尺寸, 帧组
    ("slash", 32, slash),          # 长斩弧（T_Combat_LongSlash）
    ("crescent", 32, crescent),    # 月牙斩（T_Combat_Stab）
    ("cleave", 32, cleave),        # 斜劈（T_Slash）
    ("whirl", 32, whirl),          # 旋风斩（T_WhirlWind）
    ("burst", 32, burst),          # 冲击环（T_fullcircle_explosion）
    ("star", 16, stars),           # 星芒（T_Stars_16）
    ("trail", 32, trail),          # 拖尾（T_GenericTrail）
]
COUNTS = {"slash": 6, "crescent": 6, "cleave": 6, "whirl": 6, "burst": 8, "star": 4, "trail": 4}


def decals():
    out = {}
    for i, im in enumerate(ring_frames(8, 32)):
        out["shock_%d" % i] = im
    out["ring"] = tone(fit(lum_alpha(src("T_PixelHollowRadial_32.png")), 32, pad=0))
    out["circle"] = tone(fit(lum_alpha(src("T_MagicSymbolHiRes.png")), 32, pad=0))
    # 高阶连招的印：空心圆环 + 准星
    ring = fit(lum_alpha(src("T_PixelHollowRadial_32.png")), 32, pad=0)
    tgt = fit(lum_alpha(src("T_Target.png")), 32, pad=6)
    out["seal"] = tone(np.maximum(ring, tgt))
    return out


_TABLE = None


def glyph_table():
    global _TABLE
    if _TABLE is None:
        _TABLE, code = {}, GLYPH_BASE
        for name, size, _fn in GLYPHS:
            _TABLE[name] = (code, size, COUNTS[name])
            code += STRIDE
    return _TABLE


def glyph_text(name, frame=0):
    return chr(glyph_table()[name][0] + frame)


def plane_model(texture):
    face = {"uv": [0, 0, 16, 16], "texture": "#0", "tintindex": 0}
    return {"textures": {"0": texture, "particle": texture},
            "elements": [{"from": [0, 8, 0], "to": [16, 8, 16], "faces": {"up": face, "down": dict(face, uv=[0, 16, 16, 0])},
                          "shade": False, "light_emission": 15}]}


def write_item(rp, name):
    dm.wj(os.path.join(rp, "assets", "rpg", "models", KEY, name + ".json"), plane_model("rpg:item/%s/%s" % (KEY, name)))
    dm.wj(os.path.join(rp, "assets", "rpg", "items", KEY, name + ".json"), {
        "model": {"type": "minecraft:model", "model": "rpg:%s/%s" % (KEY, name),
                  "tints": [{"type": "minecraft:custom_model_data", "index": 0, "default": 16777215}]}})


def contact_sheet(path, glyphs, dec):
    rows = list(glyphs.items()) + [("decals", list(dec.values()))]
    cell = 64
    W = max(len(fr) for _n, fr in rows)
    sheet = Image.new("RGBA", (cell * W, cell * len(rows)), (34, 34, 40, 255))
    for r, (_n, fr) in enumerate(rows):
        for c, im in enumerate(fr):
            big = im.resize((cell - 8, cell - 8), Image.NEAREST)
            sheet.alpha_composite(big, (c * cell + 4, r * cell + 4))
    sheet.save(path)


def main():
    rp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "resourcepack")
    if not os.path.isdir(DUN):
        print("arts fx art: 没有 %s，跳过（资源包里已有的图不动）" % DUN)
        return
    tex_dir = os.path.join(rp, "assets", "rpg", "textures", "item", KEY)
    font_dir = os.path.join(rp, "assets", "rpg", "textures", "font", KEY)
    os.makedirs(tex_dir, exist_ok=True)
    os.makedirs(font_dir, exist_ok=True)
    table = glyph_table()
    providers, glyphs = [], {}
    for name, size, fn_ in GLYPHS:
        fr = fn_()
        code, sz, count = table[name]
        assert len(fr) == count, (name, len(fr), count)
        glyphs[name] = fr
        for i, im in enumerate(fr):
            assert im.size == (size, size), (name, im.size)
            im.save(os.path.join(font_dir, "%s_%d.png" % (name, i)))
            providers.append({"type": "bitmap", "file": "rpg:font/%s/%s_%d.png" % (KEY, name, i),
                              "chars": [chr(code + i)], "height": size, "ascent": size // 2 - 3})
    dm.wj(os.path.join(rp, "assets", "rpg", "font", KEY + ".json"), {"providers": providers})
    dec = decals()
    for name, im in dec.items():
        assert im.size == (32, 32), (name, im.size)
        im.save(os.path.join(tex_dir, name + ".png"))
        write_item(rp, name)
    contact_sheet(os.path.join(HERE, "arts_ref", "fx_contact_sheet.png"), glyphs, dec)
    print("arts fx art: %d glyph frames in %d sets, %d decals" % (len(providers), len(glyphs), len(dec)))


if __name__ == "__main__":
    main()
