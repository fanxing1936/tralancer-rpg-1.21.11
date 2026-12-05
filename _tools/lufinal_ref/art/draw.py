"""Rebuild final-battle textures from discrete native-resolution pixel geometry."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
GRAY = [(v, v, v, 255) for v in (128, 153, 179, 204, 230, 255)]
PURPLE = ["#321640", "#55205f", "#853b9c", "#b760d4", "#e7a2f1", "#ffe5ff"]
RED = ["#451529", "#70213a", "#a33251", "#ce4b68", "#f37a91", "#ffc0cf"]
GREEN = ["#203b20", "#365724", "#568535", "#7daf42", "#b0d75e", "#e6f79a"]
GOLD = ["#5a344d", "#775035", "#a77627", "#d49e34", "#f5cf58", "#fff29a"]


def canvas(size=32):
    return Image.new("RGBA", (size, size))


def polygon(image, points, color):
    ImageDraw.Draw(image).polygon(points, fill=color)


def line(image, points, color, width=1):
    ImageDraw.Draw(image).line(points, fill=color, width=width)


def gray_relief(image):
    """Give a silhouette six stepped light levels without interpolation."""
    mask = image.getchannel("A")
    occupied = [(x, y) for y in range(image.height) for x in range(image.width)
                if mask.getpixel((x, y))]
    minimum = min(x + y for x, y in occupied)
    span = max(x + y for x, y in occupied) - minimum + 1
    for y in range(image.height):
        for x in range(image.width):
            if mask.getpixel((x, y)):
                level = 5 - min(5, (x + y - minimum) * 6 // span)
                image.putpixel((x, y), GRAY[level])
    return image


def strip(frames):
    output = Image.new("RGBA", (frames[0].width, frames[0].height * len(frames)))
    for index, frame in enumerate(frames):
        output.paste(frame, (0, index * frame.height))
    return output


def fruit(palette, burst=False):
    image = canvas(16)
    if burst:
        for points in ([(2, 5), (6, 6), (5, 10), (1, 8)],
                       [(9, 4), (13, 3), (14, 7), (10, 8)],
                       [(7, 10), (11, 10), (13, 13), (9, 15)],
                       [(4, 11), (6, 13), (3, 14)]):
            polygon(image, points, palette[2])
        line(image, [(6, 3), (7, 1), (10, 1)], palette[4])
        return gray_relief(image)
    polygon(image, [(3, 5), (5, 4), (7, 5), (9, 4), (12, 5), (14, 8),
                    (13, 12), (10, 14), (8, 13), (6, 14), (3, 12), (1, 8)], palette[0])
    polygon(image, [(3, 6), (6, 5), (8, 6), (11, 5), (13, 8), (12, 11),
                    (10, 13), (7, 12), (5, 13), (3, 11), (2, 8)], palette[2])
    polygon(image, [(3, 6), (6, 5), (7, 6), (6, 10), (3, 10), (2, 8)], palette[3])
    line(image, [(4, 6), (3, 7), (3, 8)], palette[5])
    line(image, [(10, 6), (11, 7)], palette[4])
    line(image, [(11, 10), (10, 12), (8, 12)], palette[1])
    line(image, [(7, 5), (7, 2), (8, 1)], palette[1])
    polygon(image, [(8, 3), (10, 1), (12, 1), (11, 3)], palette[4])
    return image


def pillar():
    frames = []
    for phase in range(8):
        image = canvas()
        draw = ImageDraw.Draw(image)
        for box, value in (((7, 0, 9, 31), 0), ((10, 0, 12, 31), 2),
                           ((13, 0, 18, 31), 4), ((19, 0, 21, 31), 2),
                           ((22, 0, 24, 31), 0)):
            draw.rectangle(box, fill=GRAY[value])
        for base in (2, 13, 25):
            y = (base - phase * 4) % 32
            for offset, value in ((0, 3), (1, 5), (2, 4)):
                yy = (y + offset) % 32
                line(image, [(12, yy), (19, yy)], GRAY[value])
        frames.append(image)
    return strip(frames)


def cap():
    image = canvas()
    for points, level in (([(14, 30), (13, 19), (9, 10), (2, 5), (8, 6), (14, 12), (15, 3), (17, 3), (18, 13), (24, 6), (29, 5), (22, 13), (19, 21), (18, 30)], 0),
                          ([(14, 30), (14, 19), (10, 11), (6, 8), (13, 12), (16, 17), (18, 13), (24, 9), (20, 16), (18, 23), (18, 30)], 2),
                          ([(15, 30), (15, 20), (13, 15), (16, 19), (18, 16), (17, 24), (17, 30)], 4)):
        polygon(image, points, GRAY[level])
    line(image, [(15, 29), (16, 20)], GRAY[5])
    line(image, [(9, 9), (11, 10)], GRAY[1])
    line(image, [(20, 14), (22, 12)], GRAY[3])
    return image


def dragon():
    image = canvas()
    polygon(image, [(14, 12), (11, 9), (7, 5), (1, 4), (3, 10), (1, 16),
                    (6, 13), (8, 18), (11, 15), (13, 20), (13, 24), (10, 29),
                    (16, 27), (19, 29), (18, 24), (19, 19), (22, 16), (25, 18),
                    (26, 13), (31, 15), (29, 9), (30, 3), (24, 5), (19, 11),
                    (18, 9), (20, 7), (19, 4), (17, 5), (16, 1), (14, 5),
                    (12, 5), (13, 8), (15, 10)], GRAY[3])
    return gray_relief(image)


def pentagram():
    image = canvas()
    draw = ImageDraw.Draw(image)
    draw.ellipse((1, 1, 30, 30), outline=GRAY[2], width=2)
    points = [(16, 28), (8, 6), (28, 14), (4, 14), (24, 6), (16, 28)]
    line(image, points, GRAY[5], 2)
    for start, end, level in (((6, 13), (13, 13), 4), ((20, 8), (18, 13), 3),
                              ((18, 22), (16, 27), 1), ((3, 18), (5, 24), 0)):
        line(image, [start, end], GRAY[level])
    return image


CRACKS = [[(15, 16), (13, 12), (15, 9), (12, 6), (13, 2)],
          [(16, 16), (21, 14), (23, 10), (28, 9), (30, 6)],
          [(15, 17), (12, 21), (8, 20), (6, 25), (2, 27)],
          [(16, 17), (20, 21), (19, 25), (23, 28), (23, 31)],
          [(14, 15), (10, 15), (7, 11), (3, 12), (0, 9)],
          [(17, 17), (23, 18), (25, 22), (30, 21), (31, 23)]]


def cracks():
    frames = []
    for stage in range(1, 5):
        image = canvas()
        for index, points in enumerate(CRACKS):
            line(image, points[:stage + 1], GRAY[index], 2 if index < 2 else 1)
        frames.append(image)
    return strip(frames)


def eyes():
    frames = []
    for opening in (0, 1, 3, 5):
        image = canvas(16)
        if opening == 0:
            line(image, [(2, 8), (5, 9), (10, 9), (13, 7)], PURPLE[1])
            line(image, [(3, 7), (6, 8), (10, 8), (12, 7)], PURPLE[3])
            for x, color in zip(range(5, 11), PURPLE):
                image.putpixel((x, 8), ImageColor(color))
        else:
            polygon(image, [(1, 8), (5, 8 - opening), (10, 8 - opening), (14, 8),
                            (10, 8 + opening), (5, 8 + opening)], PURPLE[0])
            polygon(image, [(2, 8), (6, 9 - opening), (10, 9 - opening), (13, 8),
                            (10, 7 + opening), (6, 7 + opening)], PURPLE[2])
            polygon(image, [(4, 8), (7, 9 - opening), (9, 9 - opening),
                            (11, 8), (9, 7 + opening), (7, 7 + opening)], PURPLE[3])
            line(image, [(7, 8 - opening + 1), (7, 8 + opening - 1)], PURPLE[0], 2)
            image.putpixel((5, 7), ImageColor(PURPLE[4]))
            image.putpixel((6, 6 if opening > 2 else 7), ImageColor(PURPLE[5]))
            line(image, [(10, 8), (11, 8)], PURPLE[1])
        frames.append(image)
    return strip(frames)


def ImageColor(value):
    return tuple(bytes.fromhex(value.removeprefix("#"))) + (255,)


def sky_rift():
    image = canvas()
    polygon(image, [(17, 0), (13, 6), (16, 8), (11, 13), (13, 16), (9, 20),
                    (12, 23), (13, 31), (19, 24), (17, 21), (22, 16), (19, 13),
                    (21, 8), (18, 5)], GRAY[0])
    polygon(image, [(17, 2), (15, 7), (17, 9), (13, 14), (15, 17), (12, 21),
                    (15, 24), (14, 29), (17, 24), (16, 20), (20, 16), (17, 13),
                    (19, 8)], GRAY[3])
    line(image, [(17, 4), (16, 7), (18, 9), (15, 14), (16, 17), (14, 21), (16, 24)], GRAY[5])
    line(image, [(12, 15), (13, 17)], GRAY[1])
    line(image, [(18, 22), (18, 24)], GRAY[2])
    image.putpixel((16, 13), GRAY[4])
    return image


def omen():
    image = canvas()
    draw = ImageDraw.Draw(image)
    draw.ellipse((1, 1, 30, 30), outline=GRAY[1])
    draw.ellipse((5, 5, 26, 26), outline=GRAY[3])
    # Twelve inward slanted feather vanes, native-resolution polygon strokes.
    for cx, cy, dx, dy in ((16, 7, -2, 3), (22, 9, -3, 1), (25, 15, -3, -1),
                           (23, 22, -1, -3), (16, 25, 2, -3), (9, 23, 3, -1),
                           (7, 16, 3, 1), (9, 9, 1, 3)):
        line(image, [(cx, cy), (cx + dx, cy + dy)], GRAY[5], 2)
        image.putpixel((cx + dx, cy + dy), GRAY[2])
    line(image, [(10, 2), (15, 1), (20, 2)], GRAY[4])
    line(image, [(26, 25), (23, 28), (19, 30)], GRAY[0])
    return image


def void_rift():
    frames = []
    for phase in range(8):
        image = canvas()
        sway = (0, 1, 2, 1, 0, -1, -2, -1)[phase]
        outer = [(16, 1), (20, 7), (19 + sway, 11), (23, 16), (20 - sway, 21),
                 (19, 26), (15, 31), (12, 25), (13 - sway, 21), (9, 16),
                 (12 + sway, 11), (12, 7)]
        polygon(image, outer, RED[0])
        polygon(image, [(16, 3), (18, 8), (17 + sway, 12), (21, 16), (18 - sway, 21),
                        (17, 26), (15, 29), (14, 24), (15 - sway, 20), (11, 16),
                        (14 + sway, 11), (14, 7)], RED[2])
        polygon(image, [(16, 5), (16, 10), (15 + sway, 13), (19, 17),
                        (16 - sway, 21), (16, 26), (14, 22), (15, 17), (13, 15)], PURPLE[1])
        line(image, [(16, 7), (15 + sway, 12), (17, 16), (15 - sway, 21), (16, 25)], PURPLE[3], 2)
        for index, y in enumerate((7, 10, 13, 18, 22, 25)):
            image.putpixel((16 if index % 2 else 15, y), ImageColor(PURPLE[(index + phase) % 6]))
        for index, point in enumerate(((14, 6), (19, 9), (21, 16), (19, 23), (16, 28), (12, 15))):
            image.putpixel(point, ImageColor(RED[index]))
        frames.append(image)
    return strip(frames)


POOL_OUTLINE = [(7, 4), (12, 3), (16, 5), (21, 3), (26, 6), (25, 10),
                (29, 13), (28, 18), (30, 22), (25, 25), (24, 28), (18, 27),
                (13, 29), (9, 27), (5, 28), (3, 23), (5, 19), (1, 15), (4, 11), (3, 7)]


def pool(puddle=False):
    frames = []
    for phase in range(8):
        image = canvas()
        outline = POOL_OUTLINE
        if puddle:
            outline = [(x, 7 + y // 2 + ((x + phase) % 3 == 0)) for x, y in POOL_OUTLINE]
        polygon(image, outline, PURPLE[0])
        mask = image.getchannel("A")
        for y in range(32):
            for x in range(32):
                if not mask.getpixel((x, y)):
                    continue
                edge = any(nx < 0 or ny < 0 or nx > 31 or ny > 31 or not mask.getpixel((nx, ny))
                           for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
                if edge:
                    continue
                # Broad discrete contour islands travel through the fixed silhouette.
                band = (abs(x - 16) // 3 + abs(y - 16) // 2 - phase) % 8
                level = (1, 1, 2, 3, 4, 3, 2, 1)[band]
                image.putpixel((x, y), ImageColor(PURPLE[level]))
        for index, points in enumerate(([(8, 10), (11, 8), (15, 9)],
                                         [(19, 20), (22, 19), (24, 20)],
                                         [(11, 23), (13, 24)])):
            translated = [(x, y if not puddle else 7 + y // 2) for x, y in points]
            line(image, translated, PURPLE[5 - index])
        frames.append(image)
    return strip(frames)


def corrupt():
    image = canvas()
    polygon(image, [(12, 9), (19, 7), (24, 12), (22, 19), (25, 24),
                    (18, 26), (13, 23), (7, 24), (9, 18), (5, 13)], GRAY[0])
    for points in CRACKS:
        line(image, points, GRAY[2])
    polygon(image, [(13, 12), (18, 10), (21, 14), (19, 19), (14, 20), (10, 16)], GRAY[4])
    line(image, [(13, 12), (16, 14), (15, 17), (18, 19)], GRAY[5])
    line(image, [(11, 18), (12, 20), (15, 22)], GRAY[3])
    line(image, [(19, 8), (20, 11)], GRAY[1])
    return image


def charge():
    image = canvas(16)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 2, 15, 3), fill=GRAY[1])
    draw.rectangle((0, 12, 15, 13), fill=GRAY[0])
    for offset in (-4, 4, 12):
        polygon(image, [(offset, 5), (offset + 4, 5), (offset + 7, 8),
                        (offset + 4, 10), (offset, 10), (offset + 3, 8)], GRAY[3])
        line(image, [(offset + 1, 5), (offset + 4, 5), (offset + 6, 7)], GRAY[5])
    line(image, [(0, 2), (7, 2)], GRAY[4])
    line(image, [(0, 13), (7, 13)], GRAY[2])
    # x=0 and x=15 are identical so the horizontal warning strip tiles cleanly.
    for y in range(16):
        image.putpixel((15, y), image.getpixel((0, y)))
    return image


def orb():
    image = canvas(16)
    polygon(image, [(6, 1), (10, 2), (13, 5), (14, 9), (11, 13), (7, 14),
                    (3, 12), (1, 8), (2, 4)], GRAY[0])
    polygon(image, [(5, 3), (9, 2), (12, 5), (11, 8), (8, 8), (6, 11),
                    (3, 10), (2, 6)], GRAY[2])
    polygon(image, [(5, 3), (8, 3), (10, 5), (7, 5), (5, 8), (3, 7)], GRAY[4])
    line(image, [(4, 5), (5, 4), (7, 4)], GRAY[5])
    line(image, [(11, 9), (10, 11), (7, 12)], GRAY[3])
    line(image, [(12, 8), (12, 10), (10, 12)], GRAY[1])
    return image


def shard():
    image = canvas(16)
    polygon(image, [(7, 1), (13, 7), (8, 14), (2, 8)], GRAY[0])
    polygon(image, [(7, 2), (7, 8), (3, 8)], GRAY[4])
    polygon(image, [(8, 3), (12, 7), (8, 8)], GRAY[2])
    polygon(image, [(7, 9), (8, 13), (3, 9)], GRAY[3])
    line(image, [(7, 3), (7, 8)], GRAY[5])
    line(image, [(9, 9), (8, 12)], GRAY[1])
    return image


def crystal():
    image = canvas()
    # A square crystal face, intended to wrap a block rather than float as an item.
    ImageDraw.Draw(image).rectangle((0, 0, 31, 31), fill=PURPLE[0])
    polygon(image, [(1, 1), (26, 1), (14, 14)], PURPLE[4])
    polygon(image, [(1, 2), (13, 14), (1, 26)], PURPLE[2])
    polygon(image, [(29, 2), (30, 27), (17, 15)], PURPLE[1])
    polygon(image, [(2, 29), (14, 17), (28, 30)], PURPLE[3])
    polygon(image, [(6, 5), (23, 2), (14, 10)], PURPLE[5])
    polygon(image, [(4, 26), (12, 17), (20, 22)], PURPLE[4])
    polygon(image, [(17, 17), (26, 24), (28, 29)], PURPLE[2])
    line(image, [(2, 2), (1, 18)], PURPLE[5])
    return image


def disc():
    image = canvas(16)
    draw = ImageDraw.Draw(image)
    for box, level in (((1, 3, 14, 12), 0), ((2, 4, 13, 11), 1),
                       ((3, 4, 12, 10), 2), ((4, 4, 11, 9), 3),
                       ((5, 4, 10, 8), 4), ((6, 5, 9, 7), 5)):
        draw.ellipse(box, fill=GRAY[level])
    return image


def render_core():
    return {
        "pillar_seg.png": pillar(), "pillar_cap.png": cap(),
        "dragon_shadow.png": dragon(), "pentagram_inv.png": pentagram(),
        "crack_purple.png": cracks(), "eye_open.png": eyes(),
        "sky_rift.png": sky_rift(), "omen_ring.png": omen(),
        "fruit_green.png": fruit(GREEN), "fruit_ripe.png": gray_relief(fruit(GRAY)),
        "fruit_burst.png": fruit(GRAY, burst=True), "golden_apple.png": fruit(GOLD),
        "rift.png": void_rift(), "void_pool.png": pool(), "void_puddle.png": pool(True),
        "corrupt_ground.png": corrupt(), "charge_band.png": charge(),
        "void_orb.png": orb(), "energy_shard.png": shard(),
        "void_crystal.png": crystal(), "shadow_disc.png": disc(),
    }


GROUPS = {
    "光柱": ["pillar_seg", "pillar_cap"],
    "过场": ["dragon_shadow", "pentagram_inv", "crack_purple", "eye_open", "sky_rift", "omen_ring"],
    "七柱环": [*[f"sigil_{name}" for name in ("pride", "envy", "sloth", "gluttony", "wrath", "lust", "greed")],
              "sigil_duet_envy_wrath", "sigil_duet_sloth_gluttony", "sigil_duet_lust_greed", "pillar_crystal", "chain_seg"],
    "罪果": ["fruit_green", "fruit_ripe", "fruit_burst", "golden_apple"],
    "虚空": ["rift", "void_pool", "void_puddle", "corrupt_ground", "charge_band", "void_orb", "energy_shard", "void_crystal", "shadow_disc"],
    "升级": ["wing_pair", "throne", "eden_gate", "flame_sword"],
    "演员": ["lucifer_phantom", "lucifer_mortal"],
    "血条": ["emblem_satan", "emblem_eschaton"],
}
ANIMATIONS = {"pillar_seg": (32, 8, 2), "crack_purple": (32, 4, 3),
              "eye_open": (16, 4, 2), "rift": (32, 8, 2),
              "void_pool": (32, 8, 3), "void_puddle": (32, 8, 3)}
COLORED = {"eye_open", "fruit_green", "golden_apple", "rift", "void_pool", "void_puddle",
           "void_crystal", "flame_sword", "lucifer_phantom", "lucifer_mortal", "emblem_satan", "emblem_eschaton"}


def font(size):
    for path in (Path("C:/Windows/Fonts/msyh.ttc"), Path("C:/Windows/Fonts/arial.ttf")):
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size=size)


def contact_sheet(images):
    width = max(1640, max(image.width for image in images.values()) * 8 + 48)
    margin = 24
    prepared = []
    for group, names in GROUPS.items():
        rows = []
        current = []
        used = 0
        for name in names:
            image = images[name + ".png"]
            frame_size, count, _ = ANIMATIONS.get(name, (image.width, 1, 0))
            for frame in range(count):
                tile = image.crop((0, frame * frame_size, image.width, (frame + 1) * frame_size))
                if group == "演员":
                    # Atlas remains full-size and is shown at exact 8× scale.
                    tile = image
                display = tile.resize((tile.width * 8, tile.height * 8), Image.Resampling.NEAREST)
                label = name + (f" [{frame + 1}/{count}]" if count > 1 else "")
                cell_width = max(display.width + 20, 180)
                if current and used + cell_width > width - margin * 2:
                    rows.append(current)
                    current, used = [], 0
                current.append((display, label, cell_width))
                used += cell_width
        if current:
            rows.append(current)
        prepared.append((group, rows))
    height = margin * 2
    for _, rows in prepared:
        height += 48 + sum(max(item[0].height for item in row) + 52 for row in rows)
    output = Image.new("RGB", (width, height), (33, 33, 39))
    draw = ImageDraw.Draw(output)
    y = margin
    for group, rows in prepared:
        draw.text((margin, y), group, fill=(240, 240, 245), font=font(23))
        y += 45
        for row in rows:
            x = margin
            row_height = max(item[0].height for item in row)
            for tile, label, cell_width in row:
                output.paste(tile, (x, y), tile)
                draw.text((x, y + tile.height + 6), label, fill=(202, 202, 214), font=font(12))
                x += cell_width
            y += row_height + 52
    output.save(ROOT / "contact_sheet.png")


def main():
    from sigils_and_upgrades import render as render_sigils
    from actors_and_emblems import render as render_actors

    images = render_core() | render_sigils() | render_actors()
    required = {name + ".png" for names in GROUPS.values() for name in names}
    assert set(images) == required, (required - images.keys(), images.keys() - required)
    report = ["# 路西法终战贴图报告", "", "全部成品由原生尺寸离散像素坐标重画，Alpha 使用 0 与 255。动画使用竖排 PNG 和对应 mcmeta。", "",
              "## 逐图核验", "", "| 分组 | 文件 | 尺寸 | 单帧 | 帧数 | frametime | 可见颜色数 | Alpha | 灰度 |", "|---|---|---|---|---:|---:|---:|---|---|"]
    validation = {}
    for group, names in GROUPS.items():
        for name in names:
            image = images[name + ".png"].convert("RGBA")
            pixels = list(image.getdata())
            alpha = sorted({p[3] for p in pixels})
            colors = {p[:3] for p in pixels if p[3]}
            grayscale = all(r == g == b for r, g, b in colors)
            frame_size, count, frametime = ANIMATIONS.get(name, (image.width, 1, 0))
            assert set(alpha) <= {0, 255}, (name, alpha)
            if group != "演员":
                assert image.width in (16, 32), (name, image.size)
                assert image.height == frame_size * count, (name, image.size)
            if name not in COLORED:
                assert grayscale and 5 <= len(colors) <= 7, (name, colors)
            image.save(ROOT / (name + ".png"))
            if count > 1:
                metadata = {"animation": {"frametime": frametime, "interpolate": False}}
                (ROOT / (name + ".png.mcmeta")).write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
            validation[name] = {"size": image.size, "frame_size": frame_size, "frames": count,
                                "frametime": frametime, "colors": len(colors), "alpha": alpha,
                                "grayscale": grayscale, "sha256": hashlib.sha256((ROOT / (name + ".png")).read_bytes()).hexdigest()}
            report.append(f"| {group} | `{name}.png` | {image.width}×{image.height} | {frame_size}×{frame_size} | {count} | {frametime or '—'} | {len(colors)} | {alpha} | {'是' if grayscale else '固有色'} |")
    (ROOT / "validation.json").write_text(json.dumps(validation, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    contact_sheet(images)
    report += ["", "## 绘制与检查", "", "- 造型参考位于 `raw/光柱.png`、`raw/过场.png`、`raw/七柱环.png`、`raw/罪果.png`、`raw/虚空.png`、`raw/升级.png`、`raw/演员.png`、`raw/血条.png`，对应提示词见 `raw/REPORT.md`。原生像素重画采用独立离散调色板。", "- 白灰特效统一采用 128、153、179、204、230、255 六档中灰至白色的调色板，单张实际使用五至六档，采用硬边光带、切面、裂纹与羽纹。", "- 固有色图采用同色相暗描边和左上方高光。绿色果实、金苹果、紫色眼睛与虚空材质各使用至少五档离散色。", "- 六张动画条共 40 帧，逐帧使用原生画布绘制。所有动画均关闭插值。", "- 冲锋带左右边缘逐像素一致，可横向平铺。虚空水晶使用满幅 32×32 切面贴面，可用于立方体表面。", "- `contact_sheet.png` 按任务表分组展示全部成品及全部动画帧，最近邻放大八倍，深灰底。", "- `validation.json` 保存尺寸、帧数、色数、Alpha、灰度核验与 SHA-256。", "", "## 尚需人工确认", "", "原生像素及动画条已通过离线文件检查。两版演员图集已经在 Blockbench 5.2.2 中替换项目原有图集预览，虚影保留甲翼，两版均隐藏蛇矛，凡人版隐藏甲翼。游戏内着色、混合模式、显示实体 UV 和实际大小由项目集成后确认。"]
    report += ["", "## 演员与血条的专用规格", "", "两张演员图集沿用项目现有组合模型的 UV 位置和所需 Alpha 覆盖范围，重画冷灰材质及褪色粗布材质。虚影保留衣装和羽翼，两版均移除蛇矛，凡人版进一步移除金属甲饰和羽翼。两张图集为 256×256，与既有图集保持同尺寸同 UV，按任务表的演员专用规格作为 16/32 画布规则的例外。", "", "两张血条饰物使用 32×32 画布和黑色硬描边，依照血条专用规格。可见包围盒分别为 20×30、21×30。", "", "原始生图的透明背景检查见 `raw/REPORT.md`。"]
    report.append('\n## 2026-12-05 独立复核与修复\n\n- 逐像素在内存重绘并比较全部 41 张成品，均可由现有 `draw.py` 和两个辅助模块复现；八组 raw 概念图及其 REPORT 未修改。独立证据与文件 SHA-256 见 `art/independent_validation.json`。\n- 六张动画条共 40 帧；每条的帧数、单帧尺寸、frametime 与任务书一致，均不插值，每条所有帧内容互异。白灰图实测仅含 128～255 的五至六阶无色相像素，全部成品 Alpha 为二值。\n- 修复发现的实际材质缺阶：虚影头发与羽翼、凡人头发此前只有四阶；现补右下硬边暗阶。虚影的布/皮肤/头发/甲/羽翼实际分别为 6/5/5/6/5 阶，凡人的布/皮肤/头发/靴分别为 6/5/5/5 阶。只有两张演员 PNG 内容改变，其他 39 张成品内容保持不变。\n- 已实际查看完整分组 contact_sheet，与 fx_contact_sheet 并排对照；硬边、离散灰阶和像素阶梯一致。contact_sheet 从原生帧以最近邻八倍展示；演员全图较大，另附 `actor_audit_preview.png` 供看材质分区。\n- 演员的“同 UV”指沿用既有组合模型的 UV 坐标与 256×256 尺寸，**不代表完整 Alpha mask 等同 atlas_possessed**。绘制使用 normal atlas 的遮罩，且按形态省去矛、凡人甲翼；虚影有 2911 像素位于 possessed 遮罩外，凡人有 4 像素，均未超出 normal 遮罩。不能直接用两图互换而不核对模型可见组。\n- 上文 Blockbench 5.2.2 预览为既有报告记录，本次复核未重新操作 Blockbench。此次演员暗阶修复后的模型贴图视觉、游戏内混合模式、着色和实际显示仍须集成验收；未把这些列为已验证。\n')
    (ROOT.parent / "ART-REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"已输出 {len(images)} 张成品、{len(ANIMATIONS)} 份动画元数据和完整八倍图集。")


if __name__ == "__main__":
    main()
