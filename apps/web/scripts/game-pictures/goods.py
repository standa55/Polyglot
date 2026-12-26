"""The market stall: a crate of each good on the counter, as core `map/stall.ts` numbers them."""

import random

from kit import *

WOOD = mix(SAND, CLAY, 0.55)


def crate():
    for z in (0.3, 0.86):
        box((0, -1.5, z), (5.2, 0.12, 0.44), mix(WOOD, LIGHT, 0.85)), box((0, 1.5, z), (5.2, 0.12, 0.44), WOOD)
        for x in (-2.6, 2.6):
            box((x, 0, z), (0.12, 3.0, 0.44), WOOD)
    for x in (-2.5, 2.5):
        for y in (-1.42, 1.42):
            box((x, y, 0.58), (0.22, 0.2, 1.16), mix(CLAY, INK, 0.7))
    box((0, 0, 0.42), (5.0, 2.9, 0.1), mix(SLATE, INK, 0.7), 0)


def apple(x, y, z, color, turn):
    parts = [loft([(-0.58, 0.28, 0.28, 0), (-0.3, 0.6, 0.6, 0), (0.12, 0.72, 0.72, 0), (0.45, 0.52, 0.52, 0), (0.5, 0.26, 0.26, 0), (0.34, 0.08, 0.08, 0)], color, 8)]
    parts.append(bar([(0, 0, 0.35), (0.06, 0, 0.62), (0.16, 0, 0.82)], 0.05, mix(CLAY, INK, 0.5)))
    parts.append(shape([(0.06, 0, 0.62), (0.34, 0.15, 0.84), (0.34, -0.15, 0.76), (0.66, 0, 0.8)], [(0, 1, 3), (0, 3, 2)], GREEN))
    group(parts, (x, y, z), turn)


def apples(color):
    chance = random.Random(4)
    places = [(x * 1.32 - 1.98, y * 1.3 - 0.65, 1.0) for y in range(2) for x in range(4)] + [(x * 1.32 - 1.32, 0, 1.95) for x in range(3)]
    for x, y, z in places:
        apple(x, y, z, mix(color, GOLD, 0.86 + chance.random() * 0.14), (chance.random() * 0.7 - 0.35, chance.random() * 0.7 - 0.35, chance.random() * 6))


def loaf(at, turn, long, thick, crust, cuts, sides=8):
    rings = [(-long, thick * 0.3, thick * 0.3, 0), (-long * 0.82, thick * 0.8, thick * 0.75, 0), (-long * 0.4, thick, thick * 0.9, 0), (long * 0.4, thick, thick * 0.9, 0), (long * 0.82, thick * 0.8, thick * 0.75, 0), (long, thick * 0.3, thick * 0.3, 0)]
    parts = [loft(rings, crust, sides, turn=(0, math.pi / 2, 0))]
    for i in range(cuts):
        x = (i - (cuts - 1) / 2) * long * 1.4 / cuts
        top = thick * 0.93
        lens = [(-0.62, 0), (0, 0.24), (0.62, 0), (0, -0.24)]
        parts.append(shape([(x + a * thick * 0.9 + b, a * thick * 0.62, top - abs(a) * thick * 0.3) for a, b in lens], [(0, 1, 2, 3)], mix(LIGHT, GOLD, 0.75)))
        parts[-1].location = (0, -0.16, 0.08)
    group(parts, at, turn)


def white_bread():
    crust = mix(GOLD, CLAY, 0.5)
    for y, z, turn in ((0.75, 1.1, 0.05), (-0.65, 1.15, -0.06), (0.05, 1.95, 0.12)):
        loaf((0, y, z), (0, 0, turn), 2.7, 0.66, crust, 5)


def dark_bread():
    crust, crumb = mix(CLAY, INK, 0.62), mix(CLAY, SAND, 0.6)
    loaf((-0.9, 0.2, 1.45), (0, 0, 0.12), 1.75, 1.12, crust, 3, 9)
    for i in range(2):
        turn = (0.12, 0, 0.75 + i * 0.12)
        group([loft([(-0.13, 1.02, 0.92, 0), (0.13, 1.02, 0.92, 0)], crust, 9, turn=(0, math.pi / 2, math.pi / 2)), loft([(-0.15, 0.88, 0.78, 0), (0.15, 0.88, 0.78, 0)], crumb, 9, turn=(0, math.pi / 2, math.pi / 2))], (1.35 + i * 0.65, -0.35 - i * 0.35, 1.42 - i * 0.05), (-0.25, 0, -0.35))


def soft_cheese():
    rind, paste = LIGHT, mix(GOLD, LIGHT, 0.4)

    def wedge(start, end, radius, high, at):
        count = 8
        ring = [(math.cos(start + (end - start) * i / count) * radius, math.sin(start + (end - start) * i / count) * radius) for i in range(count + 1)]
        points = [(0, 0, 0), (0, 0, high)] + [(x, y, z) for z in (0, high) for x, y in ring]
        n = count + 1
        out = [(2 + i, 3 + i, 3 + n + i, 2 + n + i) for i in range(count)]
        top = [(1, *range(2 + n, 2 + 2 * n)), (0, *reversed(range(2, 2 + n)))]
        shape(points, out + top, rind, 0.07, at)
        for side, angle in ((0, start), (count, end)):
            x, y = ring[side]
            away = 0.012 if side == 0 else -0.012
            nx, ny = math.sin(angle) * away, -math.cos(angle) * away
            shape([(x * 0.03 + nx, y * 0.03 + ny, 0.1), (x * 0.94 + nx, y * 0.94 + ny, 0.1), (x * 0.94 + nx, y * 0.94 + ny, high - 0.1), (x * 0.03 + nx, y * 0.03 + ny, high - 0.1)], [(0, 1, 2, 3)], paste, at=at)

    wedge(-0.55, math.tau - 1.75, 1.75, 0.95, (-0.5, 0.1, 1.0))
    wedge(-1.75, -0.6, 1.75, 0.95, (0.3, -0.35, 1.0))


def hard_cheese():
    paste, rind = mix(GOLD, SAND, 0.82), mix(CLAY, GOLD, 0.7)
    outline = [(-2.3, -1.15), (2.0, -0.95), (2.2, 0.2), (1.75, 1.25)]
    points = [(x, y, z) for z in (0, 1.75) for x, y in outline]
    sides = [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    thing = shape(points, [(3, 2, 1, 0), (4, 5, 6, 7), *sides], paste, 0, (0.1, -0.2, 0.95))
    shape([(x * 1.02, y * 1.02, z) for z in (-0.02, 1.77) for x, y in outline[1:]] , [(0, 1, 4, 3), (1, 2, 5, 4)], rind, at=(0.12, -0.2, 0.95))
    # Holes with facets of their own.
    for x, z, size in ((-1.2, 0.5, 0.2), (-0.45, 1.15, 0.3), (0.15, 0.45, 0.24), (0.85, 1.05, 0.34), (1.5, 0.45, 0.26), (-0.9, 1.45, 0.16)):
        y = -1.15 + (x + 2.3) / 4.3 * 0.2
        hole(thing, (x, y, z), size)
    for x, y, size in ((-0.7, -0.55, 0.22), (0.6, 0.0, 0.34), (1.35, -0.45, 0.22), (1.4, 0.6, 0.2)):
        hole(thing, (x, y, 1.75), size)


def hole(thing, at, size):
    stone = loft([(-size, size * 0.4, size * 0.4, 0), (-size * 0.4, size, size, 0), (size * 0.4, size, size, 0), (size, size * 0.4, size * 0.4, 0)], mix(SAND, INK, 0.85), 8)
    stone.location = [a + b for a, b in zip(at, thing.location)]
    stone.hide_render = True
    cut = thing.modifiers.new("hole", "BOOLEAN")
    cut.object, cut.operation, cut.material_mode = stone, "DIFFERENCE", "TRANSFER"


GOODS = [lambda: apples(RED), lambda: apples(GREEN), white_bread, dark_bread, soft_cheese, hard_cheese]
for number, draw in enumerate(GOODS):
    if wanted(f"good-{number}"):
        fresh(0.65)
        sun(2.9, (46, 0, -38), 4)
        box((0, 0, -0.2), (60, 40, 0.4), mix(SLATE, LIGHT, 0.75), 0)
        crate()
        draw()
        camera((0, -34, 23), (0, 0, 0.95), 7.4)
        shoot(f"good-{number}", 640, 400)
