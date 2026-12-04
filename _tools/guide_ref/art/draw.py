"""从原生 16×16 像素稿生成「破碎大陆 · 旅途」章节图标及背景。"""

from pathlib import Path

from PIL import Image, ImageColor


SIZE = (16, 16)
OUTPUT_DIR = Path(__file__).resolve().parent
GOLD = {"#8F7430", "#C9A646", "#FFF2A8"}

# 每行对应画布的一行，每个字符就是一个像素。句点为透明留白。
ROWS = {
    "ch1": (
        "................",
        ".......ba.......",
        "......bea.......",
        ".....cdea...a...",
        "....cdefb..ab...",
        "...bcefc..adc...",
        "...cdeefbabec...",
        "..bcdgefecbdeba.",
        "..bcdfggffedca..",
        ".23.cdfgffed21..",
        ".47542.ded47651.",
        ".38665434676431.",
        "..2134787654321.",
        ".38766543256531.",
        ".23211....1211..",
        "................",
    ),
    "ch2": (
        "................",
        "..bcdfffedcbaa..",
        ".ac68dcc653bbba.",
        "..ab43a2332b32..",
        "......2712......",
        ".....378663.....",
        "....37865531....",
        "....48655431....",
        "....46554321....",
        "...4865544321...",
        "..466886665531..",
        ".35666555554321.",
        "..221111111212..",
        "......2731......",
        ".......32.......",
        "................",
    ),
    "ch3": (
        "................",
        "............aa..",
        "..aaa......ahha.",
        ".ahhihhggffahha.",
        ".afhhhgggneaeha.",
        ".aehfggglgeaeha.",
        ".aehfgggffeaeha.",
        ".aehfgjffffaeha.",
        ".aehfkgfffeaeha.",
        ".aehfgfffeeaeha.",
        ".aehfkmffeeaeha.",
        ".aeheffflneaeha.",
        ".aghcdfffeddcga.",
        "..cabefeedegaba.",
        "..aaa.......aaa.",
        "................",
    ),
    "ch4": (
        "................",
        "....oooooooooo..",
        "...o265ssss543o.",
        "..op54rrrrrr42o.",
        "..op1rr23turqqo.",
        "..oprr245xvuqqo.",
        "..opr2456xvutqo.",
        "..opr2464wvutqo.",
        "..opr2354vvutqo.",
        "..oprr123vutqqo.",
        "..oprrr12utrq2o.",
        "..op1rrrrrr342o.",
        "..ophlkkkkjjiho.",
        "...oijkjjiihooo.",
        "....oooooooooo..",
        "................",
    ),
    "ch5": (
        "................",
        ".......2........",
        "......672.......",
        ".2...27652....2.",
        ".762..762...452.",
        ".2652.652..4531.",
        "..565365235431..",
        "..655543433321..",
        "..7666885555431.",
        "..0345555443320.",
        "................",
        ".......fd.......",
        "..dc..ebabcde...",
        ".edbabaaabca....",
        "......dba.......",
        "................",
    ),
    "background": (
        "ghhigccdeghhiklf",
        "ghjkkccddghikkjg",
        "ffjkkeeeffghjjhg",
        "dddfghjkllhccddd",
        "dcdeggjlmnpddacd",
        "fcdehhjllmgbbcef",
        "gfeffgghkkgeeffg",
        "hhffdddgggfeghih",
        "ijjgbcddffhijjki",
        "jjkgbcddeeijkklj",
        "fggfdehhiikokfff",
        "cdddeghjjkffgddc",
        "deffgghhhgeegfed",
        "eefghijgcfgggfee",
        "fghhijkfcdhijjhf",
        "ghijhdcddfhijkjg",
    ),
}

# 字符只在各自图标内有意义。按材质组织明暗色阶，便于调整局部。
MATERIALS = {
    "ch1": {
        "暗金薪架": {
            "1": "#322428", "2": "#583C2D", "3": "#805332", "4": "#8F7430",
            "5": "#A68A37", "6": "#C9A646", "7": "#DEC477", "8": "#FFF2A8",
        },
        "青蓝魂火": {
            "a": "#123845", "b": "#155665", "c": "#1D7A84", "d": "#27A6AE",
            "e": "#5FD4D2", "f": "#A2EEE5", "g": "#E6FFF6",
        },
    },
    "ch2": {
        "古铜钟": {
            "1": "#322A25", "2": "#584327", "3": "#70562B", "4": "#8F7430",
            "5": "#AB8C36", "6": "#C9A646", "7": "#DEC677", "8": "#FFF2A8",
        },
        "悬挂横梁": {
            "a": "#30252A", "b": "#49332D", "c": "#62432F", "d": "#805D3D",
            "e": "#9E7B50", "f": "#C2A373", "g": "#E6C799",
        },
    },
    "ch3": {
        "卷边羊皮纸": {
            "a": "#493629", "b": "#705035", "c": "#8F7430", "d": "#AD8A46",
            "e": "#C9A646", "f": "#E0C27B", "g": "#EED798", "h": "#FFF2A8",
            "i": "#FFFAE0",
        },
        "虚线墨迹": {
            "j": "#3D2920", "k": "#533927", "l": "#67462C", "m": "#7D5630",
            "n": "#95683A",
        },
    },
    "ch4": {
        "皮面书封": {
            "o": "#2A2230", "p": "#49352F", "q": "#6B4B3A", "r": "#936C4C",
            "s": "#C0996B",
        },
        "圣金封印和包角": {
            "1": "#5C4A1E", "2": "#8F7430", "3": "#A98D3A", "4": "#C9A646",
            "5": "#E2C66F", "6": "#FFF2A8",
        },
        "闭合书页": {
            "h": "#685D4B", "i": "#938570", "j": "#BDB18F", "k": "#E0D5B4",
            "l": "#FFF0CC",
        },
        "暗红蜡印": {
            "t": "#461B24", "u": "#6A2731", "v": "#922F39", "w": "#B85452",
            "x": "#DE8A76",
        },
    },
    "ch5": {
        "旧金": {
            "0": "#3E2D23", "1": "#513A20", "2": "#735424", "3": "#8F7430",
            "4": "#AE8736", "5": "#C9A646", "6": "#E8C76C", "7": "#FFF2A8",
            "8": "#BB973B",
        },
        "裂口岩缘": {
            "a": "#100E17", "b": "#1C1825", "c": "#29232F", "d": "#3F3545",
            "e": "#594B5D", "f": "#746276",
        },
    },
    "background": {
        "暗紫灰碎岩": {
            "a": "#1B1A20", "b": "#1C1C22", "c": "#1D1D23", "d": "#1E1E24",
            "e": "#201F25", "f": "#202026", "g": "#222127", "h": "#232228",
            "i": "#242329", "j": "#25242A", "k": "#26252B", "l": "#27262C",
            "m": "#28272D", "n": "#29282E", "o": "#29272F", "p": "#28282F",
        },
    },
}


def render(name):
    rows = ROWS[name]
    if len(rows) != SIZE[1] or any(len(row) != SIZE[0] for row in rows):
        raise ValueError(f"{name} 的像素稿尺寸有误")

    used = set("".join(rows)) - {"."}
    colors = {}
    for material, ramp in MATERIALS[name].items():
        if colors.keys() & ramp.keys():
            raise ValueError(f"{name} 中的材质共用了像素字符")
        if len({ramp[key] for key in used & ramp.keys()}) < 5:
            raise ValueError(f"{name} 的{material}不足五档")
        colors.update(ramp)
    visible = {colors[key] for key in used}
    if not 14 <= len(visible) <= 24 or "#000000" in visible:
        raise ValueError(f"{name} 的颜色超出规格")

    palette = {key: (*ImageColor.getrgb(value), 255) for key, value in colors.items()}
    palette["."] = (0, 0, 0, 0)
    image = Image.new("RGBA", SIZE)
    image.putdata([palette[key] for row in rows for key in row])
    alpha = image.getchannel("A")
    if name == "background":
        if alpha.getextrema() != (255, 255):
            raise ValueError("页签背景有透明像素")
    else:
        left, top, right, bottom = alpha.getbbox()
        if not (12 <= right - left <= 14 and 12 <= bottom - top <= 14):
            raise ValueError(f"{name} 的图案包围盒超出规格")
        if min(left, top, SIZE[0] - right, SIZE[1] - bottom) < 1:
            raise ValueError(f"{name} 的图案触边")
        if not GOLD <= visible:
            raise ValueError(f"{name} 缺少章节共用的金色")
    return image


if __name__ == "__main__":
    for asset_name in ROWS:
        render(asset_name).save(OUTPUT_DIR / f"{asset_name}.png")

