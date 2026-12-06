"""在原生 32×32 网格绘制「始与终」，并输出八倍深灰底预览。"""

from pathlib import Path

from PIL import Image, ImageColor


OUTPUT_DIR = Path(__file__).resolve().parent
SIZE = 32
PREVIEW_SCALE = 8
PREVIEW_BACKGROUND = "#29282C"

# 左上为原点。每行 32 格，句点是透明格。
ROWS = (
    "................................",
    "..............................C.",
    "............................CFA.",
    "..........................CFEga.",
    ".........................CFEDfb.",
    ".......................BFFEDfeb.",
    "......................BFGEDfec..",
    ".....................CFGEDffda..",
    "....................CFGEDfedb...",
    "...................BFFEDgfcb....",
    "..................BFFECgfcb.....",
    ".................CFEEChgdb......",
    "................CFEEChfdb.......",
    "...............BFEEDchhb........",
    "..............BFGECgfdb.........",
    "........BC...CFFECgedb..........",
    "......CFBA.BCFFECgfdb...........",
    ".....BFCA.BFFDECffda............",
    ".....CFCA.BFEECfeda.d...........",
    ".....AEDCACEECedca.efa..........",
    "....CFDFDACDCdbba.dfca..........",
    ".....BCDEEDAcba.effca...........",
    "......BCACEbcdefgfba............",
    ".......BBCedgfedba..............",
    "......klkjbeedeca...............",
    ".....BACkj.bdcb.................",
    "....jmlCA...ba..................",
    "...CBkji........................",
    "..CFgci.........................",
    ".Cgfca..........................",
    ".Beba...........................",
    "................................",
)

MATERIALS = {
    "旧金与圣金刃面": {
        "A": "#684623",
        "B": "#926832",
        "C": "#C9A646",
        "D": "#EAB849",
        "E": "#FFD85A",
        "F": "#FFF2A8",
        "G": "#FFF9D7",
    },
    "虚空刃面、裂纹与柄尾晶石": {
        "a": "#321D41",
        "b": "#472655",
        "c": "#5B2C6F",
        "d": "#72448F",
        "e": "#9463B8",
        "f": "#A98BFF",
        "g": "#C4AEFF",
        "h": "#E070FF",
    },
    "葡萄褐皮革": {
        "i": "#39252D",
        "j": "#59343D",
        "k": "#7A4850",
        "l": "#9D6468",
        "m": "#BB857E",
    },
}


def draw_sword():
    if len(ROWS) != SIZE or any(len(row) != SIZE for row in ROWS):
        raise ValueError("剑的像素矩阵必须是 32×32")
    used = set("".join(ROWS)) - {"."}
    palette = {".": (0, 0, 0, 0)}
    for material, ramp in MATERIALS.items():
        if len({ramp[key] for key in used & ramp.keys()}) < 5:
            raise ValueError(f"{material}的实际色阶不足五档")
        for key, color in ramp.items():
            if key in palette:
                raise ValueError(f"材质字符 {key} 重复")
            palette[key] = (*ImageColor.getrgb(color), 255)
    image = Image.new("RGBA", (SIZE, SIZE))
    image.putdata([palette[key] for row in ROWS for key in row])
    return image


def main():
    sword = draw_sword()
    sword.save(OUTPUT_DIR / "begin_end.png")
    enlarged = sword.resize((SIZE * PREVIEW_SCALE, SIZE * PREVIEW_SCALE), Image.Resampling.NEAREST)
    preview = Image.new("RGB", enlarged.size, PREVIEW_BACKGROUND)
    preview.paste(enlarged, mask=enlarged.getchannel("A"))
    preview.save(OUTPUT_DIR / "begin_end_preview.png")


if __name__ == "__main__":
    main()

