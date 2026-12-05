"""Native-resolution pixel artwork for the Seven Pillars and upgrade motifs.

All geometry is drawn directly on the final 16 or 32 pixel grid.  Concept
references are inspected separately and never sampled or downscaled here.
"""

from pathlib import Path

from PIL import Image, ImageDraw


GRAY = (128, 153, 179, 204, 230, 255)
FIRE = ("#6B183A", "#9C253B", "#D23B35", "#F16A37", "#FFAD49", "#FFE58A")
GOLD = ("#663647", "#875043", "#AF7046", "#D99A4C", "#F4CB70", "#FFF0B3")


def canvas(size=32):
    return Image.new("RGBA", (size, size), (0, 0, 0, 0))


def gray_shading(mask):
    """Six hard, flat value bands with the light coming from upper left."""
    result = canvas(mask.width)
    coordinates = [(x, y) for y in range(mask.height) for x in range(mask.width) if mask.getpixel((x, y))]
    first_band = min(x + y for x, y in coordinates)
    last_band = max(x + y for x, y in coordinates)
    for y in range(mask.height):
        for x in range(mask.width):
            if mask.getpixel((x, y)):
                band = min(5, (x + y - first_band) * 6 // (last_band - first_band + 1))
                value = GRAY[5 - band]
                result.putpixel((x, y), (value, value, value, 255))
    return result


def sigil_mask(lord):
    mask = Image.new("L", (32, 32))
    d = ImageDraw.Draw(mask)
    if lord == "pride":
        d.line([(5, 11), (9, 21), (23, 21), (27, 11), (21, 15), (16, 5), (11, 15), (5, 11)], fill=255, width=2)
        d.line([(9, 25), (23, 25)], fill=255, width=2)
        d.rectangle((15, 2, 16, 3), fill=255)
    elif lord == "envy":
        d.line([(3, 16), (9, 10), (16, 7), (23, 10), (29, 16), (23, 22), (16, 25), (9, 22), (3, 16)], fill=255, width=2)
        d.polygon([(16, 11), (19, 16), (16, 21), (13, 16)], fill=255)
        d.line([(6, 6), (8, 8)], fill=255, width=2)
        d.line([(25, 24), (27, 26)], fill=255, width=2)
    elif lord == "sloth":
        d.line([(5, 4), (3, 11), (5, 19), (10, 23), (21, 23), (26, 19), (29, 11), (27, 4), (25, 13), (20, 17), (11, 17), (7, 13), (5, 4)], fill=255, width=2)
        d.polygon([(16, 25), (19, 28), (16, 31), (13, 28)], fill=255)
    elif lord == "gluttony":
        d.line([(6, 6), (25, 6), (28, 11), (26, 24), (22, 28), (10, 28), (6, 24), (4, 11), (6, 6)], fill=255, width=2)
        d.polygon([(9, 7), (13, 7), (11, 13)], fill=255)
        d.polygon([(19, 7), (23, 7), (21, 13)], fill=255)
        d.line([(10, 22), (16, 19), (22, 22)], fill=255, width=2)
        d.line([(16, 20), (16, 27)], fill=255, width=2)
    elif lord == "wrath":
        d.polygon([(16, 2), (20, 13), (17, 17), (17, 29), (14, 29), (14, 17), (11, 13)], fill=255)
        d.line([(12, 24), (7, 20), (3, 17), (6, 9), (6, 16), (10, 15), (10, 23)], fill=255, width=2)
        d.line([(20, 24), (25, 20), (29, 17), (26, 9), (26, 16), (22, 15), (22, 23)], fill=255, width=2)
    elif lord == "lust":
        d.line([(15, 8), (11, 4), (7, 4), (3, 8), (3, 13), (12, 22), (16, 26), (21, 25), (24, 21), (24, 17), (17, 10), (12, 10), (8, 14)], fill=255, width=2)
        d.line([(17, 8), (21, 4), (25, 4), (29, 8), (29, 13), (20, 22), (16, 29), (11, 26), (8, 22), (8, 18), (15, 11), (20, 11), (24, 15)], fill=255, width=2)
    elif lord == "greed":
        d.line([(16, 3), (28, 15), (16, 28), (3, 15), (16, 3)], fill=255, width=2)
        d.line([(8, 15), (16, 7), (24, 15), (16, 24), (8, 15)], fill=255, width=2)
        d.rectangle((14, 12, 17, 17), fill=255)
        d.line([(3, 25), (8, 25)], fill=255, width=2)
        d.line([(24, 5), (29, 5)], fill=255, width=2)
    return mask


def duet(first, second):
    """Interweave unchanged native-grid marks with a four-pixel offset."""
    first_mask = sigil_mask(first)
    second_mask = sigil_mask(second)
    result = canvas()
    # The diagonal displacement exposes both outlines and their intersection.
    for mask, dx, dy, light in ((first_mask, -2, -2, 230), (second_mask, 2, 2, 179)):
        for y in range(32):
            for x in range(32):
                target = x + dx, y + dy
                if mask.getpixel((x, y)) and 0 <= target[0] < 32 and 0 <= target[1] < 32:
                    value = 255 if result.getpixel(target)[3] else light
                    result.putpixel(target, (value, value, value, 255))
    # Retain the six-value family used by all seven individual marks.
    for y in range(32):
        for x in range(32):
            if result.getpixel((x, y))[3] and result.getpixel((x, y))[0] != 255:
                value = GRAY[5 - min(5, (x + y) // 10)]
                result.putpixel((x, y), (value, value, value, 255))
    return result


def crystal():
    mask = Image.new("L", (32, 32))
    d = ImageDraw.Draw(mask)
    d.polygon([(3, 9), (12, 3), (20, 3), (28, 9), (28, 25), (21, 29), (10, 29), (3, 24)], fill=128)
    d.polygon([(4, 9), (12, 4), (19, 4), (16, 14)], fill=255)
    d.polygon([(19, 4), (27, 9), (17, 14)], fill=230)
    d.polygon([(4, 10), (15, 16), (10, 27), (4, 23)], fill=204)
    d.polygon([(17, 16), (27, 10), (27, 24), (21, 28)], fill=153)
    d.polygon([(16, 16), (20, 28), (11, 28)], fill=179)
    result = canvas()
    for y in range(32):
        for x in range(32):
            value = mask.getpixel((x, y))
            if value:
                result.putpixel((x, y), (value, value, value, 255))
    return result


def chain():
    mask = Image.new("L", (16, 16))
    d = ImageDraw.Draw(mask)
    d.line([(7, 0), (4, 3), (4, 7), (7, 10), (10, 10), (12, 8), (12, 4), (9, 1)], fill=255, width=2)
    d.line([(7, 6), (5, 9), (5, 13), (8, 16), (11, 14), (11, 10), (9, 8)], fill=255, width=2)
    return gray_shading(mask)


def wings():
    mask = Image.new("L", (32, 32))
    d = ImageDraw.Draw(mask)
    left = [(15, 19), (13, 13), (9, 9), (3, 5), (1, 4), (2, 12), (4, 19), (7, 24), (10, 27), (12, 27), (10, 23), (14, 24), (13, 20)]
    d.polygon(left, fill=255)
    d.polygon([(31-x, y) for x, y in left], fill=255)
    # Deliberate one-pixel notches break the large wing into long feathers.
    for points in ([(3, 12), (8, 18), (9, 20)], [(5, 19), (9, 22)], [(10, 14), (12, 18)]):
        d.line(points, fill=0, width=1)
        d.line([(31-x, y) for x, y in points], fill=0, width=1)
    return gray_shading(mask)


def throne():
    mask = Image.new("L", (32, 32))
    d = ImageDraw.Draw(mask)
    d.polygon([(8, 24), (8, 9), (11, 11), (11, 7), (16, 2), (21, 7), (21, 11), (24, 9), (24, 24)], fill=255)
    d.polygon([(11, 21), (11, 11), (16, 6), (20, 11), (20, 21)], fill=0)
    d.line([(16, 11), (16, 21)], fill=255, width=2)
    d.rectangle((4, 18, 8, 25), fill=255)
    d.rectangle((23, 18, 27, 25), fill=255)
    d.rectangle((7, 24, 24, 27), fill=255)
    d.rectangle((7, 27, 10, 30), fill=255)
    d.rectangle((21, 27, 24, 30), fill=255)
    return gray_shading(mask)


def gate():
    mask = Image.new("L", (32, 32))
    d = ImageDraw.Draw(mask)
    d.line([(4, 29), (4, 13), (7, 8), (12, 5), (20, 5), (24, 8), (27, 13), (27, 29)], fill=255, width=2)
    d.line([(8, 28), (8, 13), (11, 10), (15, 8), (15, 29)], fill=255, width=2)
    d.line([(17, 29), (17, 8), (21, 10), (23, 13), (23, 28)], fill=255, width=2)
    d.line([(8, 18), (14, 14)], fill=255, width=1)
    d.line([(18, 14), (23, 18)], fill=255, width=1)
    d.line([(8, 25), (14, 25)], fill=255, width=2)
    d.line([(18, 25), (23, 25)], fill=255, width=2)
    d.line([(2, 7), (7, 5), (11, 5), (16, 8), (21, 5), (25, 5), (30, 7)], fill=255, width=2)
    for polygon in ([(5, 4), (3, 1), (8, 2), (9, 5)], [(11, 5), (11, 1), (15, 3), (15, 6)], [(21, 5), (21, 1), (17, 3), (17, 6)], [(25, 4), (29, 1), (29, 5), (26, 6)]):
        d.polygon(polygon, fill=255)
    return gray_shading(mask)


def flame_sword():
    image = canvas()
    d = ImageDraw.Draw(image)
    d.polygon([(14, 24), (9, 18), (9, 11), (12, 14), (12, 6), (16, 1), (17, 8), (21, 5), (20, 13), (24, 10), (23, 18), (18, 24)], fill=FIRE[0])
    d.polygon([(14, 23), (10, 17), (10, 13), (13, 16), (13, 7), (16, 3), (17, 12), (20, 8), (19, 17), (23, 13), (21, 20), (18, 23)], fill=FIRE[1])
    d.polygon([(14, 23), (12, 18), (14, 16), (14, 8), (16, 5), (17, 16), (19, 13), (18, 20), (17, 23)], fill=FIRE[2])
    d.polygon([(14, 22), (14, 15), (16, 8), (17, 19), (18, 18), (17, 23)], fill=FIRE[3])
    d.polygon([(15, 22), (15, 15), (16, 11), (17, 22)], fill=FIRE[4])
    d.line([(15, 21), (15, 16)], fill=FIRE[5], width=1)
    d.rectangle((9, 23, 23, 25), fill=GOLD[0])
    d.line([(9, 23), (13, 24), (20, 24), (23, 23)], fill=GOLD[2], width=1)
    d.line([(10, 23), (13, 23), (14, 24)], fill=GOLD[4], width=1)
    d.rectangle((14, 25, 18, 29), fill=GOLD[0])
    d.rectangle((14, 25, 16, 28), fill=GOLD[1])
    d.line([(14, 26), (16, 26)], fill=GOLD[3], width=1)
    d.rectangle((14, 29, 18, 30), fill=GOLD[2])
    d.point((14, 29), fill=GOLD[5])
    return image


def render():
    result = {f"sigil_{lord}.png": gray_shading(sigil_mask(lord)) for lord in ("pride", "envy", "sloth", "gluttony", "wrath", "lust", "greed")}
    for first, second in (("envy", "wrath"), ("sloth", "gluttony"), ("lust", "greed")):
        result[f"sigil_duet_{first}_{second}.png"] = duet(first, second)
    result.update({"pillar_crystal.png": crystal(), "chain_seg.png": chain(), "wing_pair.png": wings(), "throne.png": throne(), "eden_gate.png": gate(), "flame_sword.png": flame_sword()})
    return result


if __name__ == "__main__":
    destination = Path(__file__).resolve().parent
    for filename, image in render().items():
        image.save(destination / filename)
