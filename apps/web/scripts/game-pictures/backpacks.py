"""The lost property office: the empty shelf, and each backpack on it as a picture of its own with its shadow."""

from kit import *

# In the order of BACKPACKS in core `map/shelf.ts`.
BAGS = [
    (BLUE, "large", "stripe", "umbrella"),
    (RED, "small", "stripe", "book"),
    (GREEN, "small", "plain", "book"),
    (RED, "large", "star", "headphones"),
    (BLUE, "small", "star", "book"),
    (GREEN, "large", "stripe", "headphones"),
    (RED, "large", "plain", "umbrella"),
    (BLUE, "small", "plain", "umbrella"),
]
STEP, ROW = 4.2, 6.4


def umbrella():
    cloth = mix(SLATE, LIGHT, 0.62)
    return [
        loft([(-2, 0.36, 0.36, 0), (0.2, 0.36, 0.36, 0), (1.15, 0.12, 0.12, 0)], cloth, 7),
        loft([(0.22, 0.4, 0.4, 0), (0.42, 0.38, 0.38, 0)], GOLD, 7),
        bar([(0, 0, 1), (0, 0, 1.6)], 0.06, PAPER),
        bar([(0, 0, 1.5), (0, 0, 2.1), (0.18, 0, 2.38), (0.5, 0, 2.38), (0.68, 0, 2.1), (0.68, 0, 1.85)], 0.14, GOLD),
    ]


def book():
    return [
        box((0, -0.24, 0), (1.4, 0.08, 2.7), CLAY),
        box((0, 0.24, 0), (1.4, 0.08, 2.7), CLAY),
        box((-0.68, 0, 0), (0.09, 0.5, 2.7), CLAY),
        box((0.02, 0, 0), (1.26, 0.42, 2.54), LIGHT, 0),
        box((0.02, -0.29, 0.78), (0.9, 0.04, 0.16), GOLD, 0),
        box((0.02, -0.29, 0.5), (0.6, 0.04, 0.1), GOLD, 0),
    ]


def headphones():
    arc = [(-1.05 * math.cos(i * math.pi / 8), 0, 1.15 * math.sin(i * math.pi / 8)) for i in range(9)]
    parts = [bar(arc, 0.15, PAPER)]
    for side in (-1, 1):
        quarter = (0, side * math.pi / 2, 0)
        parts.append(loft([(0, 0.44, 0.52, 0), (0.24, 0.52, 0.6, 0), (0.42, 0.34, 0.42, 0)], PAPER, 8, (side * 1.0, 0, -0.1), quarter))
        parts.append(loft([(-0.2, 0.4, 0.48, 0), (0, 0.48, 0.56, 0)], mix(SLATE, INK, 0.6), 8, (side * 1.0, 0, -0.1), quarter))
    return parts


def star(at, size):
    outline = [(math.sin(-i * math.pi / 5) * size * (0.45 if i % 2 else 1), math.cos(i * math.pi / 5) * size * (0.45 if i % 2 else 1)) for i in range(10)]
    # Raised in the middle, as a star is cut.
    points = [(0, -0.16, 0)] + [(x, 0, z) for x, z in outline]
    return shape(points, [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)], LIGHT, at=at)


def ring(rings, z):
    """The size of a cut stone at a height."""
    for (low, *under), (high, *over) in zip(rings, rings[1:]):
        if low <= z <= high:
            share = (z - low) / (high - low)
            return [a + (b - a) * share for a, b in zip(under, over)]
    raise ValueError(z)


def stripe(body, low, high):
    sizes = [(z, *ring(body, z)) for z in (low, high)]
    return loft([(z, wide + 0.05, deep + 0.05, y) for z, wide, deep, y in sizes], LIGHT)


def backpack(color, size, detail, inside):
    dark, deep = mix(color, INK, 0.72), mix(color, INK, 0.45)
    if size == "large":
        body = [(0, 1.35, 0.8, 0), (0.25, 1.62, 1.02, 0), (2.4, 1.6, 1.0, 0), (3.6, 1.3, 0.75, 0)]
        lid = [(2.95, 1.72, 1.14, 0), (3.35, 1.72, 1.14, 0), (3.95, 1.3, 0.8, 0), (4.1, 0.9, 0.5, 0)]
        pocket = [(0.3, 1.08, 0.34, -0.85), (0.5, 1.2, 0.5, -0.85), (1.25, 1.16, 0.46, -0.85), (1.5, 0.98, 0.3, -0.85)]
        parts = [loft(body, color), loft(lid, dark), loft(pocket, dark), box((0, -1.32, 1.12), (1.2, 0.05, 0.08), GOLD, 0)]
        for side in (-1, 1):
            parts.append(loft([(0.2, 0.3, 0.45, 0), (0.4, 0.42, 0.6, 0), (1.4, 0.4, 0.56, 0), (1.7, 0.24, 0.4, 0)], dark, 8, (side * 1.6, 0, 0)))
            parts.append(box((side * 0.8, -1.02, 2.85), (0.3, 0.12, 1.1), deep))
            parts.append(box((side * 0.8, -1.12, 2.5), (0.42, 0.1, 0.3), GOLD))
        parts.append(bar([(-0.45, 0.2, 4), (-0.36, 0.2, 4.42), (0.36, 0.2, 4.42), (0.45, 0.2, 4)], 0.12, deep))
        if detail == "stripe":
            parts.append(stripe(body, 1.7, 2.3))
        if detail == "star":
            parts.append(star((0, -0.96, 2.18), 0.62))
        places = {"umbrella": (0.95, 0.3, 3.1), "headphones": (0, 0.2, 4.35)}
    else:
        body = [(0, 0.95, 0.6, 0), (0.2, 1.2, 0.8, 0), (1.6, 1.2, 0.8, 0), (2.4, 0.92, 0.62, 0), (2.85, 0.4, 0.3, 0)]
        pocket = [(0.2, 0.8, 0.26, -0.66), (0.35, 0.9, 0.4, -0.66), (0.85, 0.86, 0.36, -0.66), (1.05, 0.7, 0.22, -0.66)]
        parts = [loft(body, color), loft(pocket, dark), box((0, -1.02, 0.78), (0.9, 0.05, 0.08), GOLD, 0)]
        parts.append(bar([(-0.34, 0, 2.7), (-0.26, 0, 3.1), (0.26, 0, 3.1), (0.34, 0, 2.7)], 0.1, deep))
        if detail == "stripe":
            parts.append(stripe(body, 1.2, 1.6))
        if detail == "star":
            parts.append(star((0, -0.78, 1.68), 0.5))
        places = {"umbrella": (0.6, 0.35, 2.55), "book": (0.45, 0.45, 2.9)}
    parts.append(group({"umbrella": umbrella, "book": book, "headphones": headphones}[inside](), places[inside], (0, 0.14 if inside != "headphones" else 0, 0)))
    return group(parts, turn=(0, 0, 0.16 if size == "large" else -0.14))


def store():
    wall, plank = SLATE, mix(SAND, CLAY, 0.6)
    things = [box((0, 1.9, 6), (80, 0.2, 60), wall, 0)]
    things += [box((0, 0, row * ROW - 0.2), (80, 3.6, 0.4), plank) for row in range(-1, 4)]
    return things


for index, bag in enumerate([None, *BAGS]):
    name = f"bag-{index - 1}" if bag else "shelf"
    if not wanted(name):
        continue
    fresh()
    behind = store()
    sun(3.2, (58, 0, -36))
    camera((0, -40, 12.5), (0, 0, 6.05), STEP * 4)
    if bag:
        place = index - 1
        backpack(*bag).location = ((place % 4 - 1.5) * STEP, -0.1, ROW * (1 - place // 4))
        # The shelf only catches the shadow here: this picture is laid over the one of the empty shelf.
        for thing in behind:
            thing.is_shadow_catcher = True
    part = None
    if bag:
        column, row = place % 4, place // 4
        part = (max(0, column / 4 - 0.02), min(1, (column + 1.25) / 4), (1 - row) / 2, (2 - row) / 2)
    shoot(name, 1040, 800, clear=bool(bag), part=part)
