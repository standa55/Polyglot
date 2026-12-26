"""The way to the museum: two streets cross the one ahead, seen from behind the learner. Houses as core numbers them."""

import random

from kit import *

ROAD, TOWN = 7, 33
SIDE = 11.6
WALLS = [PAPER, mix(CLAY, LIGHT, 0.65), mix(SAND, LIGHT, 0.6), mix(SLATE, LIGHT, 0.6)]


def tree(x, y, size=1.0):
    chance = random.Random(x * 31 + y)
    green = mix(GREEN, SAGE, 0.35 + chance.random() * 0.4)
    trunk = loft([(0, 0.3, 0.3, 0), (1.4, 0.2, 0.2, 0)], mix(CLAY, INK, 0.6), 5)
    crown = loft([(1.0, 0.7, 0.7, 0), (1.7, 1.5, 1.5, 0), (3.0, 1.25, 1.25, 0), (4.1, 0.35, 0.35, 0)], green, 7, start=chance.random())
    group([trunk, crown], (x, y, 0), (0, 0, chance.random() * 3), size * (0.8 + chance.random() * 0.35))


def window(x, y, z, front, lit=False, wide=1.3, high=1.6):
    glass = GOLD if lit else mix(SLATE, INK, 0.55)
    return [
        box((x, y, z), (wide + 0.36, 0.2, high + 0.36), LIGHT, 0),
        box((x, y + front * 0.08, z), (wide, 0.2, high), glass, 0, glows=0.35 if lit else 0),
        box((x, y + front * 0.2, z - high / 2 - 0.2), (wide + 0.6, 0.35, 0.16), LIGHT, 0),
    ]


def house(number, x, y, front):
    """`front`: -1 when it looks down at the viewer, 1 when up, away from them."""
    chance = random.Random(number + 5)
    wall, roof = WALLS[number % 4], [mix(CLAY, INK, 0.8), mix(SLATE, INK, 0.75), mix(RED, CLAY, 0.45)][number % 3]
    wide, deep, high = 12.4 - number % 3 * 0.7, 6.4, 5.4 + number % 2 * 0.8
    parts = [box((0, 0, high / 2), (wide, deep, high), wall, 0), box((0, 0, 0.25), (wide + 0.3, deep + 0.3, 0.5), mix(wall, INK, 0.7), 0)]
    up, over_x, over_y = 3.0, wide / 2 + 0.5, deep / 2 + 0.55
    hip = 0 if number % 4 in (0, 3) else 2.6
    ridge = [(-over_x + hip, 0, high + up), (over_x - hip, 0, high + up)]
    foot = [(-over_x, -over_y, high - 0.2), (over_x, -over_y, high - 0.2), (over_x, over_y, high - 0.2), (-over_x, over_y, high - 0.2)]
    parts.append(shape(foot + ridge, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (3, 2, 1, 0)], roof))
    parts.append(box((wide * 0.27, 0.9, high + 2.6), (1, 1, 2.6), mix(CLAY, INK, 0.65)))
    parts.append(box((wide * 0.27, 0.9, high + 3.95), (1.3, 1.3, 0.25), PAPER, 0))
    for side in (-1, 1):
        face = side * deep / 2
        for column in (-0.36, -0.13, 0.13, 0.36):
            parts += window(column * wide, face, high - 1.6, side, chance.random() < 0.3)
            if side != front or number % 2 == 0 and abs(column) > 0.2:
                parts += window(column * wide, face, 1.9, side, chance.random() < 0.3)
        if side == front:
            parts.append(box((0, face, 1.45), (1.9, 0.3, 2.9), LIGHT, 0))
            parts.append(box((0, face + side * 0.12, 1.35), (1.4, 0.25, 2.7), mix([RED, GREEN, BLUE][number % 3], INK, 0.7)))
            parts.append(box((0, face + side * 0.6, 0.15), (2.4, 1.2, 0.3), PAPER, 0))
            if number % 2:
                for at in (-0.31, 0.31):
                    parts += window(at * wide, face, 1.6, side, True, 3.2, 1.7)
                    stripes = [box(((at * wide) - 1.6 + i * 0.8, face + side * 0.75, 3.05), (0.8, 1.7, 0.14), LIGHT if i % 2 else RED, 0, (side * 0.42, 0, 0)) for i in range(5)]
                    parts += stripes
    group(parts, (x, y, 0))


def car(x, y, color, along="x", turn=0.0):
    parts = [
        loft([(0.35, 2.0, 0.9, 0), (0.6, 2.15, 1.0, 0), (1.05, 2.1, 0.98, 0), (1.15, 1.9, 0.85, 0)], color, 8, start=0.5),
        loft([(1.1, 1.35, 0.85, 0), (1.7, 0.85, 0.65, 0)], mix(SLATE, INK, 0.5), 8),
        loft([(1.68, 0.88, 0.68, 0), (1.76, 0.8, 0.6, 0)], color, 8),
    ]
    for a in (-1.2, 1.2):
        for b in (-0.85, 0.85):
            parts.append(loft([(-0.12, 0.42, 0.42, 0), (0.12, 0.42, 0.42, 0)], INK, 8, (a, b, 0.42), (math.pi / 2, 0, 0)))
    group(parts, (x, y, 0.02), (0, 0, turn + (math.pi / 2 if along == "y" else 0)))


def streets():
    asphalt, line, kerb = mix(SLATE, PAPER, 0.62), LIGHT, PAPER
    grass = mix(SAGE, GREEN, 0.55)
    box((0, 0, -0.6), (200, 200, 0.4), asphalt, 0)
    for x in (-1, 1):
        for low, high in ((-60, -ROAD / 2), (ROAD / 2, TOWN - ROAD / 2), (TOWN + ROAD / 2, TOWN + 60)):
            middle, size = (low + high) / 2, high - low
            at = x * (ROAD / 2 + 40)
            box((at, middle, -0.25), (80, size, 0.5), kerb, 0.12)
            box((at + x * 0.9, middle, -0.2), (80, size - 1.8, 0.5), grass, 0)
    for y in range(-30, 70, 3):
        if not any(abs(y - street) < 5.4 for street in (0, TOWN)):
            box((0, y, -0.39), (0.28, 1.5, 0.03), line, 0)
    for street in (0, TOWN):
        for x in range(-30, 31, 3):
            if abs(x) > 5.4:
                box((x, street, -0.39), (1.5, 0.28, 0.03), line, 0)
        for i in range(6):
            box((-2.75 + i * 1.1, street - 4.6, -0.39), (0.6, 1.7, 0.03), line, 0)


if wanted("town"):
    fresh()
    sun(3.0, (46, 0, -40), 3)
    streets()
    for number in range(8):
        street, right, side = number // 4, number // 2 % 2, number % 2
        # Having turned left one has the upper houses on the right, having turned right on the left.
        above = side != right
        house(number, SIDE * (1 if right else -1), street * TOWN + (8.2 if above else -8.2), -1 if above else 1)
    for x in (-1, 1):
        for y in (16.5, 47.5, -14.6):
            for far in (6.5, 11.5, 16.5):
                tree(x * (far + (y % 2)), y + (far % 3) - 1.2, 0.8)
        tree(x * 19.7, 7.5, 0.75), tree(x * 19.7, TOWN + 7.5, 0.75)
    car(-11, 1.6, RED), car(13.5, 1.6, GOLD), car(10, TOWN + 1.6, BLUE), car(1.7, 15, LIGHT, "y")
    high = math.radians(56)
    camera((0, 16.6 - 100 * math.cos(high), 100 * math.sin(high)), (0, 16.6, 0), 57)
    shoot("town", 860, 1040)
