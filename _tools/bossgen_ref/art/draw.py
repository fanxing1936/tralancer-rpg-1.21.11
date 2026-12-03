"""Boss 召唤物与献祭物的原生像素原稿。

运行 python draw.py，在本文件所在目录输出二十张 16×16 PNG。
每个字符占一格。七柱版本只更换字符 1 至 7 对应的残光或裂缝色。
"""

from pathlib import Path

from PIL import Image, ImageColor


HOLY_ROWS = {
    "summons": (
        "................",
        "..........OppO..",
        "....OqqqqptttpO.",
        "...OttttttstqpO.",
        "...OssssssrqOpO.",
        "..OtrrsdeeebpOO.",
        "..OtsrdncbbmbO..",
        "..Otsdnblblamb..",
        ".Ottsdbmldlmca..",
        ".Otsrcbccmbaba..",
        ".Otsrbbblblbba..",
        ".Otsrrbkaabla...",
        ".OttsssKlbkKO...",
        ".OspqtttAaAO....",
        "..OOOppppOO.....",
        "................",
    ),
    "crusade_medal": (
        "................",
        "....agfedcba....",
        "....agffedba....",
        ".....afedca.....",
        "......a..a......",
        "....O654456O....",
        ".....O5432O.....",
        "......O432O.....",
        ".O6O..O432O.O5O.",
        ".O654OO543OO43O.",
        ".O543445432321O.",
        ".O43OO5432OO21O.",
        "..OO..O32O..OO..",
        ".....O4321O.....",
        "....O543211O....",
        "................",
    ),
    "thousand_shard": (
        "................",
        "............OO..",
        "...........Od9O.",
        "..........Odc8O.",
        ".........Odb7O..",
        "........Oda6O...",
        ".......Od985O...",
        "......Odc875O...",
        ".....Odb9764O...",
        "....Oda9864O....",
        "...Odca64O......",
        "..Odb935O.......",
        ".Odc8O2O........",
        "..O6O.1O........",
        "...O..O.........",
        "................",
    ),
    "seven_case": (
        "................",
        "....oooooooooo..",
        "...orssssssssro.",
        "..orssrrrrrrrqo.",
        "..orssArrBrCrqo.",
        "..orssrrrrrrrqo.",
        "..orpsrrrrrrrqo.",
        "..orpsDrrErF135.",
        "..oqpsrrr135564.",
        "..oqpsrrr124p42.",
        "..oqpsrrGrrr132.",
        "..oqpsrrrrrrrqo.",
        "..ophlkkkkjjiho.",
        "...oijkjjiihooo.",
        "....opqqqqqqoo..",
        "................",
    ),
    "solomon_ring": (
        "................",
        "......1356781...",
        "....157776538...",
        "...57654..21....",
        "..6752623.......",
        ".675622g223.....",
        ".75622edc223.81.",
        ".63ffffedddf175.",
        ".632dbg2egc2165.",
        "..322edabe22142.",
        "..32dcf2ecb212..",
        "..3eddddddcf1...",
        "...322cbc221....",
        "....322e221.....",
        ".....32221......",
        "................",
    ),
    "seraph_bone": (
        "................",
        ".............ag.",
        "...........abga.",
        "..........adfga.",
        "........a.afgga.",
        ".......afgffgba.",
        ".......aefgca...",
        ".....a.afgffga..",
        "....afgffgba....",
        "....aefgba......",
        "..a.afgfga......",
        "..agffba........",
        "..arsua.........",
        ".artvwa.........",
        ".asxwa..........",
        "................",
    ),
}

HOLY_MATERIALS = {
    "summons": {
        "羊皮纸": {
            "O": "#59442F", "p": "#795D40", "q": "#AE8C58",
            "r": "#D0B17C", "s": "#E6CD9E", "t": "#FFF2C8",
        },
        "火漆": {
            "A": "#401C25", "a": "#5E2029", "b": "#852C35",
            "c": "#A53D43", "d": "#CB5A57", "e": "#E78B78",
        },
        "钥匙压印": {
            "K": "#5A4427", "k": "#8F7430", "l": "#C9A646",
            "m": "#E7CB7E", "n": "#FFF2A8",
        },
    },
    "crusade_medal": {
        "磨损的铁": {
            "1": "#3E4551", "2": "#5A6471", "3": "#8C96A2",
            "4": "#ADB8C2", "5": "#CED7DC", "6": "#F0F0E4",
            "O": "#292D38",
        },
        "红布": {
            "a": "#49252C", "b": "#663139", "c": "#82434A",
            "d": "#A65B60", "e": "#BC7774", "f": "#D69A8E",
            "g": "#EAC3AD",
        },
    },
    "thousand_shard": {
        "冷灰钢": {
            "1": "#373B47", "2": "#464A54", "3": "#57595F",
            "4": "#69717D", "5": "#7B8490", "6": "#8C96A2",
            "7": "#9EA9B7", "8": "#B0BDCA", "9": "#C0CCD8",
            "O": "#2B2C37", "a": "#CEDAE4", "b": "#DFE7ED",
            "c": "#ECF1F3", "d": "#FFFDF2",
        },
    },
    "seven_case": {
        "皮革": {
            "o": "#2A2230", "p": "#49352F", "q": "#6B4B3A",
            "r": "#936C4C", "s": "#C0996B",
        },
        "金搭扣": {
            "1": "#5C4A1E", "2": "#8F7430", "3": "#D4AF37",
            "4": "#C9A646", "5": "#FFD85A", "6": "#FFF2A8",
        },
        "闭合书页": {
            "h": "#685D4B", "i": "#938570", "j": "#BDB18F",
            "k": "#E0D5B4", "l": "#FFF0CC",
        },
        "七柱彩釉": {
            "A": "#5FD68C", "B": "#4F9EF0", "C": "#A7AFC9",
            "D": "#B5D957", "E": "#FF5C52", "F": "#D97AD9",
            "G": "#E6A23C",
        },
    },
    "solomon_ring": {
        "断环金属": {
            "1": "#5C4A1E", "2": "#735C26", "3": "#8F7430",
            "4": "#D4AF37", "5": "#C9A646", "6": "#FFD85A",
            "7": "#FFF2A8", "8": "#FFFADE",
        },
        "青色刻印": {
            "a": "#224E57", "b": "#356C76", "c": "#4D9FAB",
            "d": "#62D9E8", "e": "#91E2EB", "f": "#C9F2F5",
            "g": "#E8F4FF",
        },
    },
    "seraph_bone": {
        "骨质": {
            "a": "#4B4640", "b": "#71675B", "c": "#938878",
            "d": "#BDB397", "e": "#D9D1B7", "f": "#EEE8D3",
            "g": "#FFF8E7",
        },
        "灼痕": {
            "r": "#512A25", "s": "#7E3E30", "t": "#AC4F37",
            "u": "#D96B4B", "v": "#FF805F", "w": "#FFA27B",
            "x": "#FFD0A0",
        },
    },
}

OFFERING_ROWS = {
    "remains": (
        "................",
        ".....1...aa.....",
        ".....2..agha....",
        "......4afggacba.",
        ".....34aeedghga.",
        "....54adefedcba.",
        "....3456755ba...",
        ".....adfgd554...",
        "....adfgcb.45...",
        "...34efgcb34....",
        "..4b6deedba.....",
        ".a456765a.......",
        ".aghfeec554.....",
        "..c.eda.43......",
        "...aa...........",
        "................",
    ),
    "ember": (
        "................",
        "..........aaa...",
        "......aefggba...",
        ".....aeghg3eba..",
        "....a14fgd4baa..",
        "....ade455bbba..",
        "..abedcd5cbbbba.",
        "..acccdd6cbbbba.",
        ".abcdef765541a..",
        ".abedd65bbbbaa..",
        ".abed54bbbbba...",
        "..bcd3c4bbbaa...",
        "...b2ccb43aa....",
        "...b1cbbaa......",
        "....aaaa........",
        "................",
    ),
}

FIXED_COLORS = {
    "remains": {
        "a": "#17151D",
        "b": "#27242E",
        "c": "#39343F",
        "d": "#4B4551",
        "e": "#625B66",
        "f": "#807881",
        "g": "#A19A9D",
        "h": "#C2BCB8",
    },
    "ember": {
        "a": "#17131D",
        "b": "#27212F",
        "c": "#3A3143",
        "d": "#4E4358",
        "e": "#665B70",
        "f": "#7E7389",
        "g": "#9C91A4",
        "h": "#B7ADBC",
    },
}

# 路西法、利维坦、亚巴顿、别西卜、萨麦尔、贝利尔、玛门。
# 第三与第五档分别采用项目指定的柱深色、柱亮色。
PILLAR_RAMPS = (
    ("#001B0B", "#003311", "#00491C", "#277F49", "#5FD68C", "#9CE9B7", "#DFF8E7"),
    ("#101E31", "#15344E", "#1B4F72", "#3176AC", "#4F9EF0", "#9FCBFF", "#E1EEFF"),
    ("#252730", "#45464F", "#6A6A70", "#85899A", "#A7AFC9", "#CDD2E1", "#F3F4FA"),
    ("#252D10", "#3D4A17", "#5A6B1E", "#819B36", "#B5D957", "#D4EB94", "#F0F7CD"),
    ("#301311", "#511B16", "#7B241C", "#B73C31", "#FF5C52", "#FFA49A", "#FFE3D8"),
    ("#25172F", "#40214F", "#5B2C6F", "#99509F", "#D97AD9", "#EDB3ED", "#FBE0F8"),
    ("#45310A", "#76590C", "#B7950B", "#CF9C22", "#E6A23C", "#F3CA7C", "#FFF0BF"),
)


def raster(rows, palette):
    """一字符对应一像素；点号代表透明。"""
    if len(rows) != 16 or any(len(row) != 16 for row in rows):
        raise ValueError("矩阵尺寸必须是 16×16")
    inks = {key: (*ImageColor.getrgb(value), 255) for key, value in palette.items()}
    inks["."] = (0, 0, 0, 0)
    pixels = [inks[key] for row in rows for key in row]
    visible = {color for color in pixels if color[3]}
    if not 14 <= len(visible) <= 24 or (0, 0, 0, 255) in visible:
        raise ValueError("可见色数或描边不符合简报")
    image = Image.new("RGBA", (16, 16))
    image.putdata(pixels)
    return image


def combine_materials(rows, materials):
    palette = {}
    symbols = set("".join(rows)) - {"."}
    for material, values in materials.items():
        if palette.keys() & values.keys():
            raise ValueError(f"{material} 的色号符号与另一材质重复")
        used = {color for key, color in values.items() if key in symbols}
        if len(used) < 5:
            raise ValueError(f"{material} 实际使用的色阶不足")
        palette.update(values)
    return palette


def make_items():
    items = {}
    for name, rows in HOLY_ROWS.items():
        items[name] = raster(rows, combine_materials(rows, HOLY_MATERIALS[name]))
    for family, rows in OFFERING_ROWS.items():
        for number, ramp in enumerate(PILLAR_RAMPS, 1):
            palette = combine_materials(rows, {
                "骨质或石壳": FIXED_COLORS[family],
                "残光或余烬": dict(zip("1234567", ramp)),
            })
            items[f"{family}_{number}"] = raster(rows, palette)
    return items


def main():
    output = Path(__file__).resolve().parent
    for name, image in make_items().items():
        image.save(output / f"{name}.png")


if __name__ == "__main__":
    main()
