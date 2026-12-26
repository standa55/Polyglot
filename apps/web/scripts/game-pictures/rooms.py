"""The keys in the flat: every room with its two places, one on the left and one on the right."""

from kit import *

WIDE, HIGH, DEEP = 8.4, 4.2, 4.0


def room(wall, floor):
    box((0, DEEP / 2 + 0.1, 5), (40, 0.2, 14), wall, 0)
    box((0, 0, -0.2), (40, DEEP + 8, 0.4), floor, 0)
    box((0, DEEP / 2 - 0.05, 0.16), (40, 0.12, 0.32), LIGHT, 0.04)
    for x in range(-9, 10):
        box((x * 1.05, 0, 0.0), (0.035, 20, 0.012), mix(floor, INK, 0.75), 0)


def plank(at, size, turn=(0, 0, 0)):
    return box(at, size, WOOD, 0.05, turn)


WOOD, DARK_WOOD = mix(SAND, CLAY, 0.55), mix(CLAY, INK, 0.62)


def picture(x, z, wide=1.3, high=0.95):
    y = DEEP / 2 - 0.06
    box((x, y, z), (wide + 0.24, 0.12, high + 0.24), GOLD)
    box((x, y - 0.05, z), (wide, 0.06, high), mix(SLATE, LIGHT, 0.5), 0)
    a, b = wide / 2, high / 2
    slab([(-a, -b), (a, -b), (a, -b * 0.1), (a * 0.45, b * 0.35), (0.05, -b * 0.25), (-a * 0.4, b * 0.6), (-a, -b * 0.3)], 0.03, SAGE, (x, y - 0.1, z))


def pot(x, y, z=0.0, size=1.0):
    parts = [loft([(0, 0.26, 0.26, 0), (0.55, 0.38, 0.38, 0)], CLAY, 7), loft([(0.5, 0.42, 0.42, 0), (0.64, 0.42, 0.42, 0)], mix(CLAY, LIGHT, 0.8), 7)]
    for i in range(7):
        turn = i * 0.9
        tall = 1.25 + (i % 3) * 0.3
        leaf = shape([(0, 0, 0.5), (0.2, 0.16, tall * 0.75), (0.2, -0.16, tall * 0.75), (0.26, 0, tall * 0.7), (0.62, 0, tall + 0.25)], [(0, 1, 3), (0, 3, 2), (1, 4, 3), (3, 4, 2)], GREEN if i % 2 else SAGE, turn=(0, 0, turn))
        parts.append(leaf)
    group(parts, (x, y, z), scale=size)


def kitchen():
    room(mix(SAGE, PAPER, 0.62), mix(SAND, PAPER, 0.6))
    # The table, laid, and a lamp over it.
    plank((-2.1, -0.2, 1.62), (3.3, 1.8, 0.16))
    for x in (-1.4, 1.4):
        for y in (-0.7, 0.7):
            box((-2.1 + x, -0.2 + y, 0.77), (0.17, 0.17, 1.54), DARK_WOOD)
    loft([(0, 0.3, 0.3, 0), (0.34, 0.68, 0.68, 0)], LIGHT, 9, (-2.75, -0.2, 1.7))
    for x, y, z, color in ((-0.25, 0, 0.42, RED), (0.22, 0.1, 0.42, GOLD), (0, -0.25, 0.46, GREEN), (0.02, 0.05, 0.75, RED)):
        loft([(-0.24, 0.12, 0.12, 0), (0, 0.27, 0.27, 0), (0.24, 0.14, 0.14, 0)], color, 7, (-2.75 + x, -0.2 + y, 1.7 + z))
    loft([(0, 0.2, 0.2, 0), (0.42, 0.25, 0.25, 0)], BLUE, 8, (-1.3, -0.35, 1.7))
    bar([(-1.06, -0.35, 2.04), (-0.9, -0.35, 2.0), (-0.9, -0.35, 1.84), (-1.08, -0.35, 1.8)], 0.045, BLUE)
    bar([(-2.1, 0, 3.6), (-2.1, 0, 6)], 0.03, INK)
    loft([(3.05, 0.72, 0.72, 0), (3.5, 0.26, 0.26, 0), (3.62, 0.12, 0.12, 0)], GOLD, 8, (-2.1, 0, 0))
    loft([(3.0, 0.2, 0.2, 0), (3.06, 0.2, 0.2, 0)], LIGHT, 8, (-2.1, 0, 0), glows=1.5)
    # The cupboard: plates and cups behind the glass.
    at = 2.1
    box((at, 1.1, 2.0), (2.9, 1.5, 3.9), DARK_WOOD), box((at, 1.0, 4.0), (3.15, 1.8, 0.16), WOOD)
    for side in (-1, 1):
        x = at + side * 0.69
        plank((x, 0.32, 2.75), (1.28, 0.12, 2.1)), box((x, 0.25, 2.75), (0.98, 0.06, 1.8), mix(SLATE, INK, 0.7), 0)
        box((x, 0.2, 2.72), (0.98, 0.08, 0.08), WOOD, 0)
        plank((x, 0.32, 0.95), (1.28, 0.12, 1.3)), box((x, 0.24, 0.95), (0.9, 0.06, 0.92), mix(WOOD, LIGHT, 0.85))
        box((at + side * 0.17, 0.18, 1.1), (0.08, 0.12, 0.34), GOLD), box((at + side * 0.17, 0.18, 2.4), (0.08, 0.12, 0.34), GOLD)
        for i in (-0.24, 0.24):
            loft([(0, 0.13, 0.05, 0), (0.36, 0.17, 0.05, 0)], [LIGHT, BLUE, GOLD, LIGHT][(i > 0) + (side > 0) * 2], 8, (x + i, 0.2, 1.88))
            loft([(-0.04, 0.24, 0.24, 0), (0.04, 0.22, 0.22, 0)], PAPER, 10, (x + i, 0.19, 3.05), (math.pi / 2, 0, 0))


def bedroom():
    room(mix(SLATE, PAPER, 0.55), mix(CLAY, PAPER, 0.55))
    picture(-2.7, 3.3)
    # A bed on high legs: one looks under it.
    for x in (-4.0, -0.35):
        for y in (-1.0, 1.0):
            box((x, y, 0.45), (0.2, 0.2, 0.9), DARK_WOOD)
    box((-4.05, 0, 1.45), (0.2, 2.4, 1.9), DARK_WOOD), box((-0.3, 0, 1.05), (0.18, 2.4, 0.95), DARK_WOOD)
    plank((-2.2, 0, 0.85), (3.7, 2.3, 0.26))
    box((-2.2, 0, 1.15), (3.5, 2.2, 0.4), LIGHT, 0.12)
    box((-3.45, -0.1, 1.55), (0.8, 1.8, 0.42), LIGHT, 0.16, (0, -0.25, 0))
    box((-1.55, 0, 1.24), (2.35, 2.36, 0.42), BLUE, 0.14), box((-2.62, 0, 1.28), (0.42, 2.4, 0.46), LIGHT, 0.14)
    # The chair by the window.
    y = DEEP / 2 - 0.06
    box((2.9, y, 3.0), (2.1, 0.14, 2.2), LIGHT), box((2.9, y - 0.05, 3.0), (1.8, 0.1, 1.9), mix(BLUE, INK, 0.55), 0)
    loft([(0, 0.3, 0.3, 0), (0.05, 0.3, 0.3, 0)], GOLD, 9, (3.3, y - 0.1, 3.45), (math.pi / 2, 0, 0), glows=0.5)
    box((2.9, y - 0.12, 3.0), (0.09, 0.06, 1.9), LIGHT, 0), box((2.9, y - 0.12, 3.0), (1.8, 0.06, 0.09), LIGHT, 0)
    parts = [box((0, 0, 1.25), (1.35, 1.3, 0.16), WOOD), box((0, -0.02, 1.38), (1.2, 1.15, 0.14), RED, 0.06)]
    for x in (-0.57, 0.57):
        parts += [box((x, -0.55, 0.6), (0.15, 0.15, 1.2), WOOD), box((x, 0.57, 1.4), (0.15, 0.15, 2.8), WOOD)]
    parts += [box((0, 0.57, z), (1.1, 0.1, 0.24), WOOD) for z in (1.85, 2.25, 2.65)]
    group(parts, (1.75, -0.4, 0), (0, 0, 0.45))


def bathroom():
    wall = mix(SLATE, LIGHT, 0.42)
    room(wall, mix(SLATE, INK, 0.75))
    y = DEEP / 2 - 0.02
    for x in range(-12, 13):
        box((x * 0.7, y, 5), (0.03, 0.03, 14), LIGHT, 0)
    for z in range(1, 9):
        box((0, y, z * 0.7), (40, 0.03, 0.03), LIGHT, 0)
    # The door stands open towards the viewer, dark behind it.
    box((-2.0, y - 0.05, 1.9), (2.3, 0.16, 3.9), LIGHT), box((-2.0, y - 0.1, 1.85), (1.9, 0.14, 3.7), INK, 0)
    leaf = [box((0.95, 0, 1.85), (1.9, 0.12, 3.6), PAPER)]
    leaf += [box((0.95, -0.07, z), (1.3, 0.06, h), mix(PAPER, CLAY, 0.82)) for z, h in ((0.95, 1.2), (2.65, 1.5))]
    leaf.append(loft([(0, 0.09, 0.09, 0), (0.16, 0.12, 0.12, 0)], GOLD, 7, (1.68, -0.06, 1.8), (math.pi / 2, 0, 0)))
    group(leaf, (-2.95, y - 0.2, 0), (0, 0, -0.8))
    # The shelf under the mirror, and a towel.
    box((2.0, y - 0.05, 3.35), (1.9, 0.12, 1.4), GOLD), box((2.0, y - 0.1, 3.35), (1.65, 0.1, 1.15), mix(SLATE, LIGHT, 0.25), 0)
    slab([(-0.5, -0.5), (-0.2, -0.5), (0.45, 0.5), (0.15, 0.5)], 0.02, LIGHT, (1.8, y - 0.17, 3.35))
    plank((2.0, 1.35, 2.05), (3.0, 1.1, 0.14))
    box((0.8, 1.55, 1.85), (0.12, 0.7, 0.3), DARK_WOOD), box((3.2, 1.55, 1.85), (0.12, 0.7, 0.3), DARK_WOOD)
    loft([(0, 0.24, 0.24, 0), (0.5, 0.24, 0.24, 0), (0.62, 0.1, 0.1, 0), (0.8, 0.12, 0.12, 0)], SAGE, 8, (0.9, 1.3, 2.12))
    loft([(0, 0.2, 0.2, 0), (0.38, 0.24, 0.24, 0)], LIGHT, 8, (1.65, 1.25, 2.12))
    bar([(1.6, 1.25, 2.3), (1.45, 1.25, 2.95)], 0.045, BLUE), bar([(1.7, 1.25, 2.3), (1.85, 1.25, 2.9)], 0.045, RED)
    for z, color in ((0.12, RED), (0.36, PAPER)):
        box((2.75, 1.3, 2.12 + z), (0.95, 0.8, 0.23), color, 0.08)
    bar([(1.3, 1.5, 1.5), (2.7, 1.5, 1.5)], 0.045, GOLD)
    box((2.0, 1.42, 1.0), (0.95, 0.1, 1.05), LIGHT), box((2.0, 1.37, 0.68), (0.95, 0.06, 0.16), BLUE, 0)


def living():
    room(mix(CLAY, PAPER, 0.42), mix(SAND, INK, 0.75))
    picture(-2.0, 3.35, 1.7, 0.95)
    loft([(0, 3.4, 1.6, 0), (0.05, 3.4, 1.6, 0)], mix(SLATE, PAPER, 0.7), 12, (-0.6, -0.9, 0))
    # The sofa stands off the wall.
    seat = mix(RED, CLAY, 0.55)
    parts = [box((0, 0.55, 1.15), (3.5, 0.6, 1.75), seat, 0.14), box((0, -0.15, 0.55), (3.5, 1.5, 0.6), mix(seat, INK, 0.85), 0.08)]
    parts += [box((x, -0.22, 1.0), (1.62, 1.35, 0.36), mix(seat, LIGHT, 0.88), 0.1) for x in (-0.83, 0.83)]
    parts += [box((x, -0.1, 0.9), (0.5, 1.7, 1.2), mix(seat, INK, 0.9), 0.14) for x in (-1.95, 1.95)]
    parts += [box((x, y, 0.12), (0.16, 0.16, 0.26), DARK_WOOD) for x in (-1.95, 1.95) for y in (-0.75, 0.6)]
    parts.append(box((-1.15, -0.05, 1.5), (0.85, 0.28, 0.8), GOLD, 0.1, (-0.3, 0.2, 0.15)))
    group(parts, (-2.0, 0, 0))
    # The lamp, a table beside it, a plant.
    at = 1.75
    loft([(0, 0.52, 0.52, 0), (0.14, 0.42, 0.42, 0)], DARK_WOOD, 8, (at, 0.4, 0)), bar([(at, 0.4, 0.1), (at, 0.4, 3.0)], 0.06, DARK_WOOD)
    loft([(2.75, 0.85, 0.85, 0), (3.75, 0.45, 0.45, 0)], GOLD, 9, (at, 0.4, 0), glows=0.25)
    loft([(1.25, 0.62, 0.62, 0), (1.37, 0.62, 0.62, 0)], WOOD, 9, (3.1, 0.2, 0)), loft([(0, 0.12, 0.12, 0), (1.3, 0.08, 0.08, 0)], DARK_WOOD, 6, (3.1, 0.2, 0))
    loft([(0, 0.4, 0.4, 0), (0.08, 0.4, 0.4, 0)], DARK_WOOD, 8, (3.1, 0.2, 0))
    pot(3.1, 0.2, 1.37, 0.85)


for name, draw in {"room-0": kitchen, "room-1": bedroom, "room-2": bathroom, "room-3": living}.items():
    if wanted(name):
        fresh(0.7)
        sun(2.4, (42, 0, -36), 6)
        draw()
        camera((0, -40, 9.8), (0, 0, 2.1), WIDE)
        shoot(name, 800, 460)
