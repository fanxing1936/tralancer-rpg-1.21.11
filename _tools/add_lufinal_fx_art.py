# -*- coding: utf-8 -*-
"""路西法终战的特效贴图（GPT 2026-12-05，_tools/lufinal_ref/art/，ART-REPORT.md）装进资源包。

    python add_lufinal_fx_art.py ../resourcepack

两种装法（display-render-facts）：
  发光的立牌（罪印、龙影、王座、果子……）  font rpg:lufinal_fx 的字形，text_display 显示，不受光照，
                                         白灰图按文字颜色染色（领主色、阶段色），固有色图用白色显示原色
  贴地 / 立体 / 带帧动画的                item 模型 rpg:lufinal_fx/<名字>，item_display 显示，
                                         custom_model_data 颜色 0 染色；.mcmeta 动画照常播

boss_fx.Fx(arts=[(add_lufinal_fx_art, FONT)]) 直接用 glyph_table / glyph_text。
"""
import io
import json
import os
import shutil
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "lufinal_ref", "art")
KEY = "lufinal_fx"
FONT = "rpg:lufinal_fx"
BASE = 0xE600

# 字形：名字 -> (文件, 帧数)。帧数 > 1 的是竖排条，切成几个字形（字体不会动，按刻换字）
GLYPHS = [
    ("sigil_pride", 1), ("sigil_envy", 1), ("sigil_sloth", 1), ("sigil_gluttony", 1), ("sigil_wrath", 1),
    ("sigil_lust", 1), ("sigil_greed", 1),
    ("sigil_duet_envy_wrath", 1), ("sigil_duet_sloth_gluttony", 1), ("sigil_duet_lust_greed", 1),
    ("dragon_shadow", 1), ("pentagram_inv", 1), ("sky_rift", 1), ("pillar_cap", 1), ("chain_seg", 1),
    ("wing_pair", 1), ("throne", 1), ("eden_gate", 1), ("flame_sword", 1),
    ("fruit_green", 1), ("fruit_ripe", 1), ("fruit_burst", 1), ("golden_apple", 1),
    ("void_orb", 1), ("energy_shard", 1), ("omen_ring", 1),
    ("eye_open", 4), ("crack_purple", 4),
]
# 物品模型：名字 -> 形状。plane 朝上的贴地面；wall 竖立的双面；box 六面同图（光柱、水晶）
ITEMS = {
    "omen_ring": "plane", "corrupt_ground": "plane", "shadow_disc": "plane", "charge_band": "plane",
    "void_pool": "plane", "void_puddle": "plane", "pentagram_inv": "plane", "crack_purple": "plane",
    "rift": "wall", "pillar_seg": "box", "pillar_crystal": "box", "void_crystal": "box",
}


def glyph_table():
    """name -> (first code point, size px, frame count)，顺序固定。"""
    table, code = {}, BASE
    for name, frames in GLYPHS:
        with Image.open(os.path.join(ART, name + ".png")) as im:
            size = im.size[0]
        table[name] = (code, size, frames)
        code += frames
    return table


def glyph_text(name, frame=0):
    return chr(glyph_table()[name][0] + frame)


def model(shape, texture):
    face = {"uv": [0, 0, 16, 16], "texture": "#0", "tintindex": 0}
    if shape == "plane":
        els = [{"from": [0, 8, 0], "to": [16, 8, 16], "faces": {"up": face}, "shade": False, "light_emission": 15}]
    elif shape == "wall":
        els = [{"from": [0, 0, 8], "to": [16, 16, 8], "faces": {"north": face, "south": dict(face)},
                "shade": False, "light_emission": 15}]
    else:
        els = [{"from": [0, 0, 0], "to": [16, 16, 16], "shade": False, "light_emission": 15,
                "faces": dict((k, dict(face)) for k in ("north", "south", "east", "west", "up", "down"))}]
    return {"textures": {"0": texture, "particle": texture}, "elements": els}


def wj(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def main():
    rp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "resourcepack")
    assets = os.path.join(rp, "assets", "rpg")
    font_dir = os.path.join(assets, "textures", "font", KEY)
    tex_dir = os.path.join(assets, "textures", "item", KEY)
    for d in (font_dir, tex_dir):
        if os.path.isdir(d):
            shutil.rmtree(d)
        os.makedirs(d)
    providers = []
    for name, (code, size, frames) in glyph_table().items():
        im = Image.open(os.path.join(ART, name + ".png")).convert("RGBA")
        if im.size != (size, size * frames):
            raise SystemExit("%s: expected %dx%d" % (name, size, size * frames))
        for i in range(frames):
            stem = name if frames == 1 else "%s_%d" % (name, i)
            im.crop((0, i * size, size, (i + 1) * size)).save(os.path.join(font_dir, stem + ".png"))
            providers.append({"type": "bitmap", "file": "rpg:font/%s/%s.png" % (KEY, stem),
                              "height": size, "ascent": size // 2 - 3, "chars": [chr(code + i)]})
    wj(os.path.join(assets, "font", KEY + ".json"), {"providers": providers})
    for name, shape in ITEMS.items():
        src = os.path.join(ART, name + ".png")
        shutil.copyfile(src, os.path.join(tex_dir, name + ".png"))
        if os.path.isfile(src + ".mcmeta"):
            shutil.copyfile(src + ".mcmeta", os.path.join(tex_dir, name + ".png.mcmeta"))
        wj(os.path.join(assets, "models", KEY, name + ".json"), model(shape, "rpg:item/%s/%s" % (KEY, name)))
        wj(os.path.join(assets, "items", KEY, name + ".json"), {
            "model": {"type": "minecraft:model", "model": "rpg:%s/%s" % (KEY, name),
                      "tints": [{"type": "minecraft:custom_model_data", "index": 0, "default": 16777215}]}})
    # 演员图集（路西法虚影 / 凡人）：给过场里的序章路西法换图集用
    for name in ("lucifer_phantom", "lucifer_mortal"):
        shutil.copyfile(os.path.join(ART, name + ".png"), os.path.join(tex_dir, name + ".png"))
    weapon = begin_end(rp)
    print("lufinal fx art: %d glyphs, %d item models, 2 actor atlases%s" % (len(providers), len(ITEMS), weapon))


BEGIN_END_CMD = 1110050      # lucifer_final_weapon.py：传说武器「始与终」（下界合金剑）


def begin_end(rp):
    """「始与终」的物品贴图（GPT，lufinal_ref/WEAPON-BRIEF.md）：图到了才接，没到时显示原版下界合金剑。
    要排在 add_items.py 之后、add_arts_icons.py 之前（它会把剑的物品定义再包一层）。"""
    src = os.path.join(ART, "begin_end.png")
    if not os.path.isfile(src):
        return "; 始与终 texture not delivered yet"
    assets = os.path.join(rp, "assets")
    shutil.copyfile(src, os.path.join(assets, "rpg", "textures", "item", KEY, "begin_end.png"))
    wj(os.path.join(assets, "rpg", "models", "item", "begin_end.json"),
       {"parent": "minecraft:item/handheld", "textures": {"layer0": "rpg:item/%s/begin_end" % KEY}})
    path = os.path.join(assets, "minecraft", "items", "netherite_sword.json")
    with io.open(path, encoding="utf-8") as fh:
        doc = json.load(fh)
    node = doc["model"]
    if node.get("type") == "minecraft:select":       # 已被 add_arts_icons 包过一层（单独重跑本脚本时）
        node = node["fallback"]
    entries = node["entries"]
    entries[:] = [e for e in entries if e["threshold"] != BEGIN_END_CMD]
    entries.append({"threshold": BEGIN_END_CMD, "model": {"type": "minecraft:model", "model": "rpg:item/begin_end"}})
    entries.sort(key=lambda e: e["threshold"])
    wj(path, doc)
    return "; 始与终 texture wired"


if __name__ == "__main__":
    main()
