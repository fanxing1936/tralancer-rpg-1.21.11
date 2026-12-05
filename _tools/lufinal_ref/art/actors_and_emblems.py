from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


ROOT = Path(__file__).resolve().parents[2]
ACTOR = ROOT / "prologue_lucifer_dungeons_ref"
NORMAL_ATLAS = ROOT / "prologue_ref/models/out/lucifer/atlas.png"

PHANTOM = {
    "cloth": ("#363b48", "#505766", "#727988", "#9aa2af", "#c9d0d9", "#e8edf1"),
    "skin": ("#454a57", "#6b727f", "#949ca8", "#bac1cb", "#dae0e8", "#f2f4f7"),
    "hair": ("#323642", "#474d5c", "#656e80", "#828b9d", "#a6afbd"),
    "armor": ("#28313d", "#485461", "#697783", "#8d9aa6", "#b3bfcb", "#dce4ea"),
    "wing": ("#414956", "#687481", "#8e99a6", "#acb7c4", "#cdd6df", "#eff3f6"),
}
MORTAL = {
    "cloth": ("#493527", "#634938", "#85684c", "#a28766", "#c2a780", "#ddc7a1"),
    "skin": ("#684232", "#8b5c44", "#ab7858", "#c69772", "#dfb490", "#edc8a6"),
    "hair": ("#2b221e", "#3d2f28", "#523e33", "#6c5140", "#8b6a52"),
    "boot": ("#332720", "#47372c", "#614938", "#7e6149", "#a17e5c", "#b69670"),
}


def actor_faces(model):
    elements = {item["uuid"]: item for item in model["elements"]}
    groups = {group["uuid"]: group["name"] for group in model["groups"]}

    def walk(tree):
        name = groups[tree["uuid"]].lower()
        if "darkarmor_only" in name or "serpentspear" in name:
            return
        if name.startswith("wing_"):
            material = "wing"
        elif "armor" in name:
            material = "armor"
        elif "finger" in name or "thumb" in name:
            material = "skin"
        elif "_pupil_" in name:
            material = "pupil"
        elif "_iris_" in name:
            material = "iris"
        elif "_mouth_" in name:
            material = "mouth"
        elif "_head_" in name:
            material = "head"
        elif "_leg_" in name:
            material = "boot"
        elif "_arm_" in name:
            material = "sleeve"
        else:
            material = "cloth"

        for child in tree["children"]:
            if isinstance(child, dict):
                yield from walk(child)
            elif child in elements:
                for side, face in elements[child]["faces"].items():
                    if face.get("texture") is not None:
                        yield material, side, tuple(round(v) for v in face["uv"])

    for tree in model["outliner"]:
        yield from walk(tree)


def shade(material, side, u, v, x, y, width, height):
    # The atlas retains existing UV slots and alpha coverage. All paint below
    # is assigned from geometry and a new discrete palette, without reading RGB.
    lit = side in {"up", "north", "east"}
    # Keep a genuine darkest rim on hair and feather material; the interior
    # already provides four lighter steps on the original UV slots.
    if material in {"hair", "wing"} and (u == width - 1 or v == height - 1):
        return 0
    smaller = min(width, height)
    if smaller <= 2:
        return 2 + int(lit) + ((x + y) % 2)
    if material == "wing":
        if (u + v // 3) % 5 == 2:
            return 5 if lit else 4
        return min(4, 1 + int(lit) + (u + v // 2) % 3)
    if material == "hair":
        return min(4, 1 + int(lit) + int((u + v // 3) % 4 < 2) + int(v < 2))
    if material == "armor":
        if u == 0 or v == 0:
            return 5 if lit else 4
        if u == width - 1 or v == height - 1:
            return 0
        if 3 * u + 2 * v < max(width, height):
            return 4
        return 1 + int(lit) + int(u < width // 2)
    if material == "skin":
        return min(5, 1 + int(lit) + int(u < width // 2) + int(v < height // 2) * 2)
    if v == height - 1:
        return 0
    if v == height - 2:
        return 4
    if u == 0 and lit:
        return 5
    if (u + v // 4) % 6 == 0:
        return 4
    return 1 + int(lit) + int((x * 3 + y) % 11 == 0) + int(u < width // 2)


def paint_actor(visible, faces, mortal):
    atlas = Image.new("RGBA", visible.size)
    pixels = atlas.load()
    mask = visible.load()
    palettes = MORTAL if mortal else PHANTOM
    colors = {
        key: tuple(tuple(bytes.fromhex(tone[1:])) + (255,) for tone in palette)
        for key, palette in palettes.items()
    }
    # Smaller rectangles carry facial features and need to win shared UV slots.
    order = {"head": 1, "pupil": 2, "iris": 2, "mouth": 2}
    for material, side, rectangle in sorted(faces, key=lambda face: order.get(face[0], 0)):
        if mortal and material in {"armor", "wing"}:
            continue
        x0, x1 = sorted(rectangle[::2])
        y0, y1 = sorted(rectangle[1::2])
        width, height = x1 - x0, y1 - y0
        for y in range(y0, y1):
            for x in range(x0, x1):
                if not mask[x, y]:
                    continue
                u, v = x - x0, y - y0
                kind = material
                if material == "head":
                    hair_edge = 4 + int((u // 2) % 3 == 1) if width >= 12 else 2
                    kind = "hair" if side == "up" or v < hair_edge else "skin"
                elif material == "sleeve":
                    kind = "skin" if v >= height - max(1, height // 4) else "cloth"
                elif material == "boot":
                    kind = "boot" if mortal and v >= height * 2 // 3 else "cloth"
                if kind in {"pupil", "iris", "mouth"}:
                    eye_hue = (56, 43, 34, 255) if mortal else (66, 74, 86, 255)
                    light = (211, 190, 164, 255) if mortal else (224, 232, 238, 255)
                    pixels[x, y] = light if kind == "iris" and u == 0 else eye_hue
                else:
                    palette = colors[kind]
                    index = shade(kind, side, u, v, x, y, width, height)
                    pixels[x, y] = palette[min(index, len(palette) - 1)]
    return atlas


def outlined(emblem):
    border = Image.new("RGBA", emblem.size, "#000000")
    border.putalpha(emblem.getchannel("A").filter(ImageFilter.MaxFilter(3)))
    border.alpha_composite(emblem)
    return border


def satan_emblem():
    image = Image.new("RGBA", (32, 32))
    draw = ImageDraw.Draw(image)
    draw.polygon([(15, 2), (18, 7), (17, 10), (20, 8), (24, 3), (24, 7),
                  (22, 12), (24, 14), (24, 17), (21, 20), (22, 22), (18, 25),
                  (15, 29), (13, 25), (9, 22), (10, 20), (7, 17), (7, 14),
                  (9, 12), (7, 7), (7, 3), (11, 8), (14, 10), (13, 7)],
                 fill="#530e25")
    draw.polygon([(7, 5), (10, 9), (14, 11), (15, 15), (12, 17), (8, 14),
                  (10, 13)], fill="#a5243e")
    draw.polygon([(24, 5), (22, 10), (20, 12), (23, 14), (21, 16), (17, 14),
                  (18, 11)], fill="#8a1933")
    draw.polygon([(15, 8), (19, 13), (22, 14), (20, 19), (18, 22),
                  (15, 27), (12, 22), (10, 18), (9, 15), (13, 14)], fill="#3a134b")
    draw.polygon([(15, 11), (20, 14), (18, 17), (17, 22), (15, 25), (13, 21),
                  (11, 17), (11, 15)], fill="#70237f")
    draw.polygon([(13, 15), (15, 13), (16, 15), (15, 17), (13, 18)], fill="#ad44b1")
    draw.line([(8, 7), (10, 10), (13, 11)], fill="#e34c56")
    draw.line([(15, 3), (15, 7), (14, 8)], fill="#ff887e")
    draw.line([(7, 14), (10, 16)], fill="#d5374a")
    draw.line([(8, 17), (11, 20), (10, 22), (14, 25), (15, 28)], fill="#b82942")
    draw.line([(24, 15), (21, 18), (20, 21), (17, 24)], fill="#bd3048")
    draw.line([(13, 15), (15, 18), (14, 20), (16, 23), (15, 25)], fill="#e070ff")
    draw.line([(15, 18), (17, 16), (19, 16)], fill="#ba4ed1")
    draw.point([(13, 15), (15, 18)], fill="#f5baff")
    return outlined(image)


def eschaton_emblem():
    image = Image.new("RGBA", (32, 32))
    draw = ImageDraw.Draw(image)
    draw.polygon([(15, 2), (19, 9), (18, 13), (21, 16), (22, 6), (24, 11),
                  (23, 18), (23, 20), (19, 22), (18, 25), (15, 29), (12, 25),
                  (11, 22), (7, 20), (7, 18), (6, 11), (8, 6), (9, 16),
                  (12, 13), (11, 9)], fill="#351649")
    draw.polygon([(15, 3), (18, 9), (15, 13), (12, 9)], fill="#a84bd1")
    draw.polygon([(15, 4), (15, 9), (12, 9)], fill="#e1a7f1")
    draw.polygon([(15, 9), (18, 9), (15, 13)], fill="#792e9d")
    draw.line([(8, 7), (7, 11), (8, 18), (12, 19), (15, 16), (18, 19),
               (22, 18), (23, 11), (22, 7)], fill="#9550bc", width=2)
    draw.line([(8, 8), (8, 12), (8, 17)], fill="#d997ec")
    draw.line([(22, 10), (22, 15), (22, 17)], fill="#b972db")
    draw.line([(8, 20), (12, 21), (15, 23), (18, 21), (22, 20)], fill="#b972db")
    draw.polygon([(15, 14), (19, 19), (15, 24), (11, 19)], fill="#6c258c")
    draw.polygon([(15, 15), (18, 19), (15, 23), (12, 19)], fill="#c15be6")
    draw.polygon([(15, 15), (15, 19), (12, 19)], fill="#efbff8")
    draw.polygon([(15, 19), (18, 19), (15, 23)], fill="#8f3cbb")
    draw.polygon([(15, 24), (17, 25), (15, 28), (13, 25)], fill="#9550bc")
    draw.line([(14, 25), (15, 24)], fill="#e1a7f1")
    return outlined(image)


def render():
    model = json.loads((ACTOR / "prologue_lucifer.bbmodel").read_text(encoding="utf-8"))
    faces = list(actor_faces(model))
    with Image.open(NORMAL_ATLAS) as normal, Image.open(ACTOR / "atlas_possessed.png") as reference:
        if normal.size != reference.size:
            raise ValueError("The normal and possessed costumes no longer share their UV dimensions.")
        visible = normal.getchannel("A")
    return {
        "lucifer_phantom.png": paint_actor(visible, faces, mortal=False),
        "lucifer_mortal.png": paint_actor(visible, faces, mortal=True),
        "emblem_satan.png": satan_emblem(),
        "emblem_eschaton.png": eschaton_emblem(),
    }

