"""The week: the desk the calendar lies on, and what the learner is busy with."""

from kit import *

WOOD = mix(SAND, CLAY, 0.45)


def desk():
    for i in range(-6, 7):
        box((0, i * 1.7, -0.2), (60, 1.66, 0.4), [WOOD, mix(WOOD, INK, 0.93), mix(WOOD, LIGHT, 0.95)][i % 3], 0.05)


def briefcase():
    return [
        box((0, 0, 0.85), (2.5, 0.8, 1.7), CLAY, 0.14),
        box((0, -0.06, 1.3), (2.62, 1.0, 0.92), mix(CLAY, INK, 0.72), 0.12),
        bar([(-0.45, 0, 1.7), (-0.4, 0, 2.05), (0.4, 0, 2.05), (0.45, 0, 1.7)], 0.1, mix(CLAY, INK, 0.5)),
        box((-0.65, -0.57, 0.85), (0.26, 0.1, 0.4), GOLD), box((0.65, -0.57, 0.85), (0.26, 0.1, 0.4), GOLD),
    ]


def dumbbell():
    quarter = (0, math.pi / 2, 0)
    parts = [loft([(-1.2, 0.14, 0.14, 0), (1.2, 0.14, 0.14, 0)], PAPER, 8, turn=quarter)]
    for side in (-1, 1):
        parts.append(loft([(-0.24, 0.62, 0.62, 0), (-0.14, 0.76, 0.76, 0), (0.14, 0.76, 0.76, 0), (0.24, 0.62, 0.62, 0)], SLATE, 8, (side * 0.72, 0, 0), quarter))
        parts.append(loft([(-0.16, 0.42, 0.42, 0), (-0.1, 0.52, 0.52, 0), (0.1, 0.52, 0.52, 0), (0.16, 0.42, 0.42, 0)], RED, 8, (side * 1.16, 0, 0), quarter))
    return [group(parts, (0, 0, 0.95), (0, -0.5, 0.35))]


def dinner():
    plate = [loft([(0, 0.6, 0.6, 0), (0.18, 1.15, 1.15, 0)], LIGHT, 12), loft([(0.13, 0.7, 0.7, 0), (0.2, 0.72, 0.72, 0)], mix(PAPER, SLATE, 0.8), 12)]
    plate += [loft([(0.2, 0.42, 0.34, 0), (0.42, 0.34, 0.26, 0), (0.5, 0.15, 0.1, 0)], CLAY, 8, (-0.15, 0.05, 0)), loft([(0.2, 0.2, 0.2, 0), (0.42, 0.14, 0.14, 0)], GREEN, 7, (0.42, 0.22, 0)), loft([(0.2, 0.17, 0.17, 0), (0.4, 0.1, 0.1, 0)], GOLD, 7, (0.35, -0.28, 0))]
    for x in (-0.12, 0, 0.12):
        plate.append(box((-1.55 + x, 0.62, 0.1), (0.07, 0.6, 0.06), PAPER, 0))
    plate += [box((-1.55, -0.3, 0.1), (0.12, 1.4, 0.06), PAPER, 0), box((-1.55, 0.35, 0.1), (0.34, 0.12, 0.06), PAPER, 0)]
    plate += [box((1.55, 0.3, 0.1), (0.24, 1.2, 0.06), PAPER, 0.05), box((1.55, -0.6, 0.1), (0.14, 0.8, 0.08), mix(CLAY, INK, 0.6), 0)]
    return [group(plate, (0, 0, 0.95), (0.75, 0, 0))]


if wanted("desk"):
    fresh(0.6)
    sun(2.6)
    desk()
    camera((0, 0, 40), (0, 0.001, 0), 14)
    shoot("desk", 1040, 660)
for name, draw in {"plan-work": briefcase, "plan-sport": dumbbell, "plan-family": dinner}.items():
    if wanted(name):
        fresh(0.7)
        sun(2.8)
        draw()
        camera((0, -20, 7), (0, 0, 0.98), 3.9)
        shoot(name, 240, 200, clear=True)
