"""格斗模式 HUD。每个字符占一个原生像素，点号表示透明。

运行 python draw.py 可重建 11 枚 HUD、35 枚技能格、两种预览和校验记录。
武器母形直接在 16 格画布上定点绘制，此处保留逐格可编辑的定稿。
"""

import hashlib
import json
from pathlib import Path

from PIL import Image, ImageColor


# X 为外描边，1–7 为暗金，a–g 为皮木。两个材质均从深色排到高光。
WEAPON_PALETTE = dict(zip("X1234567abcdefg", (
    "#2A2230", "#4E3D23", "#6C5528", "#8F7430", "#A68A37",
    "#C9A646", "#E7CD77", "#FFF2A8", "#3B2830", "#503034",
    "#6D4338", "#895B42", "#AC8054", "#C49D6A", "#E0BF8A",
)))

WEAPON_PIXELS = {
    "class_sword": (
        "................",
        ".............X..",
        "...........XX7X.",
        "..........X761X.",
        ".........X742X..",
        "........X7641X..",
        ".......X7441X...",
        "...X..X7441X....",
        "..X7XX7441X.....",
        "...X5Xgd1X......",
        "....X4cXX.......",
        "...Xfe3X........",
        "..X7bXX2X.......",
        ".X7aX..X1X......",
        "..XX....X.......",
        "................",
    ),
    "class_dagger": (
        "................",
        "................",
        ".............X..",
        "............X7X.",
        "..........XX65X.",
        "........XX7655X.",
        ".......X765445X.",
        "......XX654436X.",
        "....XX7654326X..",
        "...X7d54325XX...",
        "...X6fc315X.....",
        "..Xgdbe6XX......",
        ".Xfec1XX........",
        ".X5aXX..........",
        "..XX............",
        "................",
    ),
    "class_axe": (
        "................",
        "............X...",
        "...........X7X..",
        "........XXX72X..",
        ".......X76642X..",
        ".......X543446X.",
        ".......X543452X.",
        ".......XgbX542X.",
        "......XfbXX541X.",
        ".....XebXX721X..",
        "....XdbX.X11X...",
        "...XgcX...XX....",
        "..X7bX..........",
        ".X7aX...........",
        "..XX............",
        "................",
    ),
    "class_mace": (
        "................",
        ".......XXXXXXX..",
        "......X7666666X.",
        ".....X76656666X.",
        ".....X55444222X.",
        ".....X55444222X.",
        ".....X55444322X.",
        "......X5433331X.",
        "......XfgXXXXX..",
        ".....XebX.......",
        "....XdbX........",
        "...XcbX.........",
        "..X7bX..........",
        ".X7aX...........",
        "..XX............",
        "................",
    ),
    "class_spear": (
        "................",
        ".............X..",
        "...........XX7X.",
        "..........X765X.",
        "........XX7652X.",
        ".......X766541X.",
        ".......X54432X..",
        ".......X3212X...",
        "......Xf71XX....",
        ".....XedXX......",
        "....XfcX........",
        "...XdcX.........",
        "..XgbX..........",
        ".X5aX...........",
        "..XX............",
        "................",
    ),
    "class_bow": (
        "................",
        "........XXXXXX..",
        ".......Xg6gff7X.",
        ".....XXg1XXXX5X.",
        "....XffaX..X7X..",
        "...XgdbX..X7X...",
        "...XedbX.X7X....",
        "..XgdcX.X6X.....",
        "..XdeaXX5X......",
        "..XfbXX4X.......",
        ".XgbbX3X........",
        ".Xc442X.........",
        ".X541X..........",
        ".Xa3aX..........",
        "..XXX...........",
        "................",
    ),
    "class_crossbow": (
        "................",
        ".......XX.......",
        "......X76X......",
        "....XXX62XX.....",
        "..XXgff54ffXXX..",
        ".X7633d44d3666X.",
        ".X52XXf44bXe42X.",
        ".X5bXXg44cXX51X.",
        "..X56Xf44d66XX..",
        "...XX74442XX....",
        ".....X4321X.....",
        ".....XeddcX.....",
        ".....XdcbaX.....",
        ".....Xe33aX.....",
        "......XXXX......",
        "................",
    ),
}

# 两张空槽共用一张像素矩阵。金角和冷却时的邻边分别映射为对应的颜色。
SLOT_KEYS = "0123456789abcdefgh"
READY_PALETTE = dict(zip(SLOT_KEYS, (
    "#6A5220", "#8F7430", "#A68A3D", "#FFFFE6", "#FFF7CA",
    "#FFF2A8", "#FFE797", "#F0D677", "#E3C25D", "#FFFFE6",
    "#100010", "#D4AF37", "#C9A646", "#534016", "#BA9741",
    "#9D7D32", "#FFFFE6", "#FFFFE6",
)))
COOLDOWN_PALETTE = dict(zip(SLOT_KEYS, (
    "#252932", "#2A2E38", "#303540", "#6A737F", "#6A737F",
    "#626A76", "#59616D", "#515864", "#4A505C", "#515864",
    "#100010", "#3F4651", "#373D48", "#20232B", "#424854",
    "#333944", "#373D48", "#333944",
)))
SLOT_PIXELS = (
    "................",
    "..011221111100..",
    ".13445556677890.",
    ".15aaaaaaaaaa70.",
    ".15aaaaaaaaaa80.",
    ".16aaaaaaaaaab0.",
    ".16aaaaaaaaaab0.",
    ".17aaaaaaaaaac0.",
    ".17aaaaaaaaaacd.",
    ".18aaaaaaaaaaed.",
    ".08aaaaaaaaaaed.",
    ".0baaaaaaaaaafd.",
    ".0caaaaaaaaaafd.",
    ".0g78bbcceef2hd.",
    "..00ddddddddd0..",
    "................",
)

COMBO_PALETTE = dict(zip("0123456789abcde", (
    "#3A100E", "#4B130D", "#62190A", "#761C07", "#8A1C00",
    "#A22508", "#C02B05", "#DE3002", "#FF3300", "#FF6A2E",
    "#A96925", "#CD9440", "#E6B75E", "#FFD881", "#FFF2A8",
)))
COMBO_PIXELS = (
    "................",
    "........e.......",
    "........e8......",
    "........e8....c.",
    ".......3e8...88.",
    "..7....9e8..2d8.",
    "..17...3e8..64..",
    "...c1..3e9.8d8..",
    "...4c1.3e88d8...",
    "....1673e858....",
    "....115e8882....",
    ".....18e882.....",
    ".....038817.....",
    "....2ba3...1....",
    "...2d.3.........",
    "................",
)

SWAP_PALETTE = dict(zip("0123456789abcde", (
    "#203C49", "#2C6775", "#3B97A5", "#62D9E8", "#E8F4FF",
    "#4B3B1B", "#6C5525", "#8F7430", "#C9A646", "#FFF2A8",
    "#2A2230", "#483135", "#674837", "#896345", "#B89062",
)))
SWAP_PIXELS = (
    "................",
    ".....344330.....",
    "...034000a040...",
    "...03...a603400.",
    "..01....6803340.",
    "..01..7a6503030.",
    ".01..797a60..40.",
    ".01..a797a...40.",
    ".01..6a797a..20.",
    ".01.568a7956020.",
    "..1aae6.a7daa0..",
    "..01b65..6ac20..",
    "....1a0000a20...",
    ".....012222.....",
    "................",
    "................",
)

def paint(rows, palette):
    """逐格展开固定色板。透明区的 RGB 和 Alpha 均为零。"""
    if len(rows) != 16 or any(len(row) != 16 for row in rows):
        raise ValueError("像素矩阵必须为 16×16")
    ink = {key: ImageColor.getrgb(color) + (255,) for key, color in palette.items()}
    ink["."] = (0, 0, 0, 0)
    image = Image.new("RGBA", (16, 16))
    image.putdata([ink[key] for row in rows for key in row])
    return image


def draw_classes():
    return {name: paint(rows, WEAPON_PALETTE) for name, rows in WEAPON_PIXELS.items()}


def draw_slots():
    return {
        "slot_ready": paint(SLOT_PIXELS, READY_PALETTE),
        "slot_cd": paint(SLOT_PIXELS, COOLDOWN_PALETTE),
        "combo_high": paint(COMBO_PIXELS, COMBO_PALETTE),
        "swap": paint(SWAP_PIXELS, SWAP_PALETTE),
    }


CLASS_ORDER = ("class_sword", "class_dagger", "class_axe", "class_mace",
               "class_spear", "class_bow", "class_crossbow")
STATUS_ORDER = ("slot_ready", "slot_cd", "combo_high", "swap")
ART_DIR = Path(__file__).resolve().parent
HUD_DIR = ART_DIR / "hud"
GOLD_ANCHORS = {"#8F7430", "#C9A646", "#FFF2A8", "#2A2230"}
REQUIRED_COLORS = {
    "slot_ready": {"#8F7430", "#FFF2A8", "#100010"},
    "slot_cd": {"#4A505C", "#2A2E38", "#100010"},
    "combo_high": {"#FFF2A8", "#FF3300", "#8A1C00"},
    "swap": {"#8F7430", "#C9A646", "#FFF2A8", "#62D9E8", "#E8F4FF"},
}



# 技能物品栏共用一格切角边框，中央 12×12 由每招自己的刻纹填入。
SKILL_FRAME = "#6E5C32"
SKILL_FIELD = "#16141A"
SKILL_ROLES = ("突进", "连斩", "控制", "范围", "远程")
SKILL_ACCENTS = (
    ("#323947", "#495769", "#677C90", "#819AAD", "#9AB3C5", "#BCD0DE", "#E8F4FF"),
    ("#283B34", "#394F3C", "#4D694B", "#68885B", "#88A775", "#ABC297", "#D5E8BD"),
    ("#482C2C", "#674039", "#88513C", "#A76846", "#C68A5F", "#E0AB7D", "#F2CCA5"),
    ("#46302B", "#664234", "#865737", "#A26C40", "#BD8851", "#DCA966", "#F8D99A"),
    ("#27364C", "#374B69", "#4A6385", "#6085AE", "#80A4C8", "#A1C3E1", "#C5DEF4"),
    ("#35382A", "#4C5133", "#646C3B", "#7C8848", "#9FA958", "#B9C67F", "#DCE5A8"),
    ("#383040", "#50435D", "#6C567D", "#876B9B", "#A589B6", "#C2A5D1", "#DECAE8"),
)
SKILL_NAMES = (
    ("踏影", "三连斩", "挑空", "回身斩", "剑气"),
    ("影步", "乱刃", "割腱", "刃舞", "飞刀"),
    ("冲撞劈", "连劈", "钩拽", "回旋", "飞斧"),
    ("跃击", "连砸", "震地", "冲击波", "回音锤"),
    ("突刺", "连刺", "钉地", "横扫", "掷枪"),
    ("后跃射", "连珠", "绊索箭", "箭雨", "穿云箭"),
    ("抓钩矢", "连弩", "钉矢", "爆裂矢", "狙矢"),
)
# 行内并排放置五招，按突进、连斩、控制、范围、远程读取。
SKILL_PIXELS = (
    # 长剑　踏影 / 三连斩 / 挑空 / 回身斩 / 剑气
    (
        "..........67  ...67..67..g  .........ef.  ....defg....  ......76....",
        ".........567  ..567.567.fg  ....7...dggc  ..cd....fg..  .......765..",
        "..fg....4562  .4562.452.ef  ...67...bfea  .bc......g..  ........654.",
        "ab.de..3452.  3452.341.de.  ...65....cb.  ab......67.g  ..bcde..7654",
        ".....c2341..  231..21.cd..  ...654......  a......567.f  abc......653",
        "..g.7.231...  12...1.bc...  ...543...g..  a.....4562.e  ........7652",
        "def..612....  .....ab.....  ...432..ef..  b....3452..d  cdefg...6542",
        ".....551....  ....cba.....  .65432..ed..  c...231....c  .......7652.",
        "....4534....  ...dcba.....  ...213.dc...  de..12....bc  .ab...7652..",
        "...3b4..3...  ..edc.......  ....1.cdb...  .ef531...ab.  .....6541...",
        "..2cba......  .fe.........  ..ab.cba....  ..g653..ba..  ....652.....",
        ".5ea........  g...........  .bcdcba.....  ....4dcba...  ...51.......",
    ),
    # 短刀　影步 / 乱刃 / 割腱 / 刃舞 / 飞刀
    (
        "..........67  ...6...5...g  ......67....  ....fgfed...  .........67.",
        ".........567  ..76..65..gf  .....567....  ..ef....dc..  .......4567.",
        "...fg...4562  .765.654.gfe  ....4562....  .e...77654c.  .....12345..",
        "ab..ef..452.  654.543.fed.  ...3452.....  de..2654..cb  fg..123.....",
        ".bc...d341..  32..21..dc..  ..231.......  d..12......b  efg.....567.",
        "..cd...21...  1...1...a...  ..12..bcdef.  c.......4..b  bc...1234567",
        "...de..1....  ...g....7...  ......a...g.  c..6....56.a  abc....234..",
        "a...ef......  ..gf...76..5  ab.cd.1...6.  bc.75..357ba  cd..12......",
        "bc...fg.....  .fed..654.54  bc.de.23456.  .b.654.24.b.  de...234....",
        "cda...g.....  edc..543.432  cd.efg...7..  ..b.431..ab.  efg...456...",
        ".edc........  cb...32..21.  .de.fg...1..  ...bc...ab..  fg.....567..",
        "..fea.......  a....1...1..  ..efg..234..  .....cba....  .........7..",
    ),
    # 战斧　冲撞劈 / 连劈 / 钩拽 / 回旋 / 飞斧
    (
        "ab.......67.  ..67....67..  .....67.....  ...bcdef....  ...cdefg....",
        "bcd.....5667  .5667..5667.  ....5667....  .ab....fg...  .bcd........",
        "fg......4556  45562.45562.  ....4556....  a.......67g.  a.......76..",
        "efg..234..45  34321.34321.  .234..45..gf  a......5667g  ........654.",
        "....34562345  231...231...  12345623.fg.  b...234.456f  .......5432.",
        "...345..2321  12....12...g  34..34521ef.  c..34562345e  ...7654565..",
        "..345....231  ....ab....fg  4....231.de.  d.345..2321d  .665432345..",
        ".345......21  ...cba...ef.  ......21.cd.  e.34....231c  .312...3456.",
        "345.........  ..dcba..de..  ..abc...1234  f.3.....21bc  ...a....4567",
        "34....abc...  .edcba.cd...  .bcde...5..5  gcba....ab..  ...bc..3456.",
        "....cdef....  fe....bc....  ..cdef..6776  .edc...ba...  ....de1234..",
        "..abcdefg...  g.....a.....  ...defg.123.  ...fedcba...  ......12....",
    ),
    # 重锤　跃击 / 连砸 / 震地 / 冲击波 / 回音锤
    (
        "......12345.  1234........  ....12345...  ............  .........a..",
        ".....125674.  1567.a......  ....15764...  ...abcdef...  .......b..b.",
        ".....13g654.  2456.b......  ....26g53...  ..ba....fg..  ........c..c",
        "......2345..  ..3..c......  ....13421...  .a...123..g.  .....d..d..d",
        ".....b65a...  ..a..1234...  ......76....  .b..15674.f.  1234..e..e.e",
        ".abc.54b....  ..b..1567.d.  ..ab..65.ba.  .c..26g53.e.  1567..f..f.f",
        "....43c.....  ..c..2456.e.  ..bc..54.cb.  .d..13421.d.  2456.d..g..g",
        "..bcd.......  ....a..3.f..  ..cd..43.dc.  .e....65..c.  ..65....e..f",
        "............  .defg.b.1234  ...de.32ed..  .f...54...b.  ..54...d...e",
        ".cdefg......  .b.c..c.1567  .abcdefgfed.  ..gf43..ba..  ..43......d.",
        "............  .a..defg2456  .a...234..a.  ...fedcba...  .........c..",
        "............  ..b....c..3.  ..bc.123.bc.  ............  ............",
    ),
    # 长枪　突刺 / 连刺 / 钉地 / 横扫 / 掷枪
    (
        "..........g.  .....1234ef.  .....12.....  ....abc.....  ............",
        ".........fg.  .abc34567fgg  .....74.....  ...ba.cde...  ............",
        "........efg.  .....2345de.  .....65.....  ..a....efg..  ...abc......",
        ".......3def.  ............  ..abc54cba..  ..b.....gf..  ..........fg",
        "......345d..  ....12345ef.  .ab..43..ba.  ..c.....efg.  ........efgg",
        "..ab.456c...  abc345677fgg  .bc..32..cb.  .1234567fg..  .....456fegf",
        ".bc.567b....  ....23456de.  ..cd.21.dc..  .234567654g.  ..345673de..",
        "a..456a.....  ............  ...de76ed...  ..d.....efa.  .652...b....",
        "..345.......  ...123456ef.  ....efge....  ..e.....dcb.  21...abce...",
        ".234........  bc3456777fgg  .....fg.....  ..fed...cba.  ............",
        "123.........  ...234567de.  ......g.....  ...gfedcba..  ..bcd.......",
        "............  ............  abccbaabccba  ....fedcb...  ............",
    ),
    # 长弓　后跃射 / 连珠 / 绊索箭 / 箭雨 / 穿云箭
    (
        "......16....  ..gf.....6..  .......6....  ..e...f.....  ...........7",
        ".....1757...  abcdef234577  ..ed345776..  ..d...ed..e.  ..........77",
        ".....65.6..7  ..bc.....43.  .abcdef54...  ..6...6...d.  ........6776",
        "..abc54..677  ............  ............  ..5...6...6.  ........7543",
        ".bcd.43.7654  ...fe....7..  .167.....76.  .763.765..5.  .......654..",
        "...ef327654.  .bcdef345676  .75.d...f54.  ..5...4..653  ......543...",
        "..de.21643..  ...cd....32.  .64..e.g.43.  ..3...3...4.  .....e32....",
        ".....325.6..  ............  .53abcfed32.  ..def...bc..  ..gfed1.....",
        ".gf..43.5...  ..ed.....6..  .42..gf..21.  fg........bc  ..cdef......",
        "gfed.154....  abdefg123567  .31.f..e.32.  ed...765..ca  ............",
        ".cba..12....  ..bc.....42.  .12......21.  .de..321.ba.  .bc...23....",
        "..a.........  ............  ............  ...edcba....  ab...12.....",
    ),
    # 劲弩　抓钩矢 / 连弩 / 钉矢 / 爆裂矢 / 狙矢
    (
        "........167.  ......ed.76.  ....g..f....  ...b....b...  ............",
        ".......17576  .....bc34577  ....fe.dc...  ...cd..ed...  ............",
        ".......64.43  .........43.  .....76.....  .abef.76fc..  ............",
        "........5.32  ....6.......  .....65.....  ..cfg7654gf.  abc.fe...67.",
        ".16.....7.21  ...765...67.  ..a..54..b..  ..ef7654fed.  ....cfe..567",
        ".754....fe..  .16745de5676  ..bc.43.de..  bcfg6543gfdc  ..de12345677",
        "..6534.ed...  1754..bc.43.  ..cd.32.ef..  .de6543feda.  ..abcd23565.",
        "...765dc....  .5423.......  .abd175cgea.  ..f543defg..  ....cb...34.",
        "..23456.....  ..32.....76.  bcde7654fdea  .bfg32..edc.  ...ba...2...",
        ".123..45.bc.  ...1..ef4567  .cb..32..ba.  ..e12..dc...  cdefg.......",
        "ab1....3ab..  ab....cde32.  ..bcdefedc..  ...efedc....  ab..........",
        ".bc.........  .bc.........  ...abcdef...  ....cba.....  ............",
    ),
)


def skill_frame():
    """沿用技能格占位框的切角坐标，内底实心。"""
    outline = ImageColor.getrgb(SKILL_FRAME) + (255,)
    field = ImageColor.getrgb(SKILL_FIELD) + (255,)
    image = Image.new("RGBA", (16, 16))
    image.paste(field, (1, 1, 15, 15))
    for i in range(2, 14):
        for point in ((i, 0), (i, 15), (0, i), (15, i)):
            image.putpixel(point, outline)
    for point in ((1, 1), (1, 14), (14, 1), (14, 14)):
        image.putpixel(point, outline)
    return image


def draw_skills():
    base = skill_frame()
    skills = {}
    for c, row in enumerate(SKILL_PIXELS, start=1):
        ink = {k: ImageColor.getrgb(WEAPON_PALETTE[k]) + (255,) for k in "1234567"}
        ink.update({k: ImageColor.getrgb(v) + (255,)
                    for k, v in zip("abcdefg", SKILL_ACCENTS[c - 1])})
        strips = [line.split() for line in row]
        if len(strips) != 12 or any(len(strip) != 5 for strip in strips):
            raise ValueError(f"第 {c} 类的五招矩阵排布错误")
        for k, design in enumerate(zip(*strips), start=1):
            if len(design) != 12 or any(len(line) != 12 for line in design):
                raise ValueError(f"c{c}k{k} 中央刻纹尺寸错误")
            icon = base.copy()
            for y, line in enumerate(design, start=2):
                for x, token in enumerate(line, start=2):
                    if token != ".":
                        icon.putpixel((x, y), ink[token])
            skills[f"c{c}k{k}"] = icon
    return skills


def save_previews(sprites, skills):
    """预览只装配现有图和刚绘制的 HUD，所有采样均为最近邻。"""
    root = ART_DIR.parent
    refs = []
    with Image.open(root / "ref" / "ref_blades.png") as source:
        # 参考板前三把剑：铁、钻石、下界合金。各为 6 倍显示的 16 格。
        for left in (48, 192, 336):
            tile = source.crop((left, 48, left + 96, 144)).convert("RGBA")
            refs.append(tile.resize((16, 16), Image.Resampling.NEAREST))
    item_dir = root.parents[1] / "resourcepack/assets/rpg/textures/item"
    for name in ("eternal_knife", "chill_gale_knife", "resolute_tempest_knife"):
        with Image.open(item_dir / (name + ".png")) as item:
            # 第二把现有原图为 15 格，留一格透明边以保留原像素。
            icon = Image.new("RGBA", (16, 16))
            icon.alpha_composite(item.convert("RGBA"), ((16-item.width)//2, (16-item.height)//2))
            refs.append(icon)

    class_row = [sprites[name] for name in CLASS_ORDER]
    status_row = [sprites[name] for name in STATUS_ORDER]
    tile_pitch = 48
    width = (len(CLASS_ORDER) - 1) * tile_pitch + 16

    def arrange(rows, background, row_pitch):
        height = (len(rows) - 1) * row_pitch + 16
        board = Image.new("RGBA", (width, height), background)
        for y, row in enumerate(rows):
            for x, icon in enumerate(row):
                board.alpha_composite(icon, (x * tile_pitch, y * row_pitch))
        return board

    skill_rows = [[skills[f"c{c}k{k}"] for k in range(1, 6)] for c in range(1, 8)]
    large = arrange([refs, class_row, status_row, *skill_rows], (0, 0, 0, 0), 48)
    large.resize((large.width * 6, large.height * 6), Image.Resampling.NEAREST).save(ART_DIR / "preview.png")
    arrange([class_row, status_row], "#3A3A40", 24).convert("RGB").save(ART_DIR / "preview_1x.png")


def validate_hud(sprites):
    expected = (*CLASS_ORDER, *STATUS_ORDER)
    if set(sprites) != set(expected):
        raise ValueError("图标名单不符")
    results = {}
    for name in expected:
        image = sprites[name]
        if image.size != (16, 16) or image.mode != "RGBA":
            raise ValueError(f"{name} 尺寸或模式不符")
        colors = image.getcolors(256)
        hex_colors = {f"#{r:02X}{g:02X}{b:02X}" for _, (r, g, b, a) in colors if a}
        alpha_values = sorted({rgba[3] for _, rgba in colors})
        bbox = image.getchannel("A").getbbox()
        left, top, right, bottom = bbox
        dimensions = [right - left, bottom - top]
        if alpha_values != [0, 255] or not 14 <= len(hex_colors) <= 24 or "#000000" in hex_colors:
            raise ValueError(f"{name} 透明、色数或描边检查失败")
        if name in CLASS_ORDER and not all(12 <= n <= 14 for n in dimensions):
            raise ValueError(f"{name} 轮廓尺寸不符：{dimensions}")
        anchors = GOLD_ANCHORS if name in CLASS_ORDER else REQUIRED_COLORS[name]
        if not anchors.issubset(hex_colors):
            raise ValueError(f"{name} 缺少指定颜色：{anchors - hex_colors}")
        results[name] = {
            "size": list(image.size), "visible_color_count": len(hex_colors), "alpha_values": alpha_values,
            "bbox_xyxy_exclusive": list(bbox), "bbox_size": dimensions,
            "opaque_pixels": sum(n for n, rgba in colors if rgba[3]),
            "required_colors": sorted(anchors), "sha256": None,
        }

    ready = sprites["slot_ready"]
    cooldown = sprites["slot_cd"]
    same_alpha = ready.getchannel("A").tobytes() == cooldown.getchannel("A").tobytes()
    center_ok = all(
        image.crop((3, 3, 13, 13)).getcolors() == [(100, (16, 0, 16, 255))]
        for image in (ready, cooldown)
    )
    if not same_alpha or not center_ok:
        raise ValueError("槽框轮廓或十格数字区不符")
    return {
        "icon_count": len(results), "icons": results,
        "slot_ready_cd_alpha_identical": same_alpha,
        "slot_centers_are_10x10_100010": center_ok,
    }


def validate_skills(skills):
    frame = skill_frame()
    alpha_mask = frame.getchannel("A").tobytes()
    border = [(x, y) for y in range(16) for x in range(16)
              if not (2 <= x < 14 and 2 <= y < 14)]
    if len(skills) != 35:
        raise ValueError("技能格应有七类五招")
    results = {}
    motifs = set()
    for c, accents in enumerate(SKILL_ACCENTS, start=1):
        for k, role in enumerate(SKILL_ROLES, start=1):
            key = f"c{c}k{k}"
            icon = skills[key]
            if (icon.mode != "RGBA" or icon.size != (16, 16)
                    or icon.getchannel("A").tobytes() != alpha_mask
                    or any(icon.getpixel(p) != frame.getpixel(p) for p in border)):
                raise ValueError(f"{key} 底框不一致")
            colors = {f"#{r:02X}{g:02X}{b:02X}" for _, (r, g, b, a) in icon.getcolors() if a}
            gold = len(colors.intersection(WEAPON_PALETTE[s] for s in "1234567"))
            accent = len(colors.intersection(accents))
            if not (14 <= len(colors) <= 24 and gold >= 5 and accent >= 5 and SKILL_FIELD in colors):
                raise ValueError(f"{key} 色数或材质层次不符")
            # 比较图案的剪影，防止用相同构图换色顶替另一招。
            field = ImageColor.getrgb(SKILL_FIELD)
            motif = tuple(icon.getpixel((x, y))[:3] != field
                          for y in range(2, 14) for x in range(2, 14))
            if motif in motifs:
                raise ValueError(f"{key} 与另一技能共用剪影")
            motifs.add(motif)
            results[key] = {
                "path": f"icons/{key}.png", "name": SKILL_NAMES[c-1][k-1], "role": role,
                "size": list(icon.size), "visible_color_count": len(colors),
                "gold_steps": gold, "accent_steps": accent,
                "alpha_values": sorted({rgba[3] for _, rgba in icon.getcolors()}),
                "bbox_xyxy_exclusive": list(icon.getchannel("A").getbbox()), "sha256": None,
            }
    return results


def main():
    sprites = {**draw_classes(), **draw_slots()}
    validation = validate_hud(sprites)
    skills = draw_skills()
    skill_results = validate_skills(skills)
    validation["hud_count"] = len(sprites)
    validation["skill_count"] = len(skills)
    validation["icon_count"] = len(sprites) + len(skills)
    validation["skill_frames_identical"] = True
    validation["skill_silhouettes_unique"] = True
    validation["icons"].update(skill_results)
    HUD_DIR.mkdir(parents=True, exist_ok=True)
    for name, image in sprites.items():
        path = HUD_DIR / (name + ".png")
        image.save(path)
        validation["icons"][name]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    skill_dir = ART_DIR.parent / "icons"
    skill_dir.mkdir(exist_ok=True)
    for name, image in skills.items():
        path = skill_dir / (name + ".png")
        image.save(path)
        validation["icons"][name]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    save_previews(sprites, skills)
    (ART_DIR / "validation.json").write_text(
        json.dumps(validation, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
