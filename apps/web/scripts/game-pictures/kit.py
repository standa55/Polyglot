"""What the pictures of the Path's riddles are built of. They are cut out of facets like the emblems of the rewards: flat
matt sides, the light from the left, the few colours of `styles/picture.css` and no textures (owner, 2026-12-26: neither
flat drawings nor lifelike renders).

  python -m venv <folder> && <folder>/bin/pip install bpy numpy pillow
  <folder>/bin/python apps/web/scripts/game-pictures/draw.py [name ...]        # into public/path
"""

import math
import os
import sys

import bpy
from mathutils import Vector

OUT = os.environ.get("OUT", "/tmp")
SAMPLES = int(os.environ.get("SAMPLES", "24"))
SCALE = float(os.environ.get("SCALE", "1"))

INK, LIGHT, PAPER, GOLD = "1b1d1f", "fefaf1", "f2eee1", "f1c253"
CLAY, SAGE, SAND, SLATE = "996649", "477260", "9a7d38", "486285"
BLUE, RED, GREEN = "2f5f96", "d0675a", "5f9e62"


def wanted(name):
    return not sys.argv[1:] or any(name.startswith(asked) for asked in sys.argv[1:])


def mix(one, other, share):
    """`share` of the first colour, the rest of the second."""
    pairs = [(int(one[i : i + 2], 16), int(other[i : i + 2], 16)) for i in (0, 2, 4)]
    return "".join(f"{round(a * share + b * (1 - share)):02x}" for a, b in pairs)


def linear(color):
    parts = [int(color[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts) + (1,)


def fresh(around=0.55):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples, scene.cycles.use_denoising, scene.cycles.max_bounces = SAMPLES, True, 4
    # Any other transform would shift the colours of the palette.
    scene.view_settings.view_transform = "Standard"
    scene.world = bpy.data.worlds.new("world")
    scene.world.use_nodes = True
    behind = scene.world.node_tree.nodes["Background"]
    behind.inputs[0].default_value, behind.inputs[1].default_value = linear("dfe6f2"), around


def paint(color, glows=0.0):
    name = f"{color}-{glows}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    side = material.node_tree.nodes["Principled BSDF"]
    side.inputs["Base Color"].default_value = linear(color)
    side.inputs["Roughness"].default_value = 0.9
    side.inputs["Specular IOR Level"].default_value = 0.15
    side.inputs["Emission Color"].default_value = linear(color)
    side.inputs["Emission Strength"].default_value = glows
    return material


def shape(points, faces, color, bevel=0.0, at=(0, 0, 0), turn=(0, 0, 0), glows=0.0):
    data = bpy.data.meshes.new("shape")
    data.from_pydata(points, [], faces)
    data.update()
    thing = bpy.data.objects.new("shape", data)
    bpy.context.collection.objects.link(thing)
    data.materials.append(paint(color, glows))
    if bevel:
        # One segment: the edge itself is a facet.
        cut = thing.modifiers.new("cut", "BEVEL")
        cut.width, cut.segments, cut.limit_method = bevel, 1, "ANGLE"
    thing.location, thing.rotation_euler = at, turn
    return thing


def box(at, size, color, bevel=0.04, turn=(0, 0, 0), glows=0.0):
    x, y, z = (side / 2 for side in size)
    points = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return shape(points, faces, color, min(bevel, *(side * 0.3 for side in size)), at, turn, glows)


def loft(rings, color, sides=8, at=(0, 0, 0), turn=(0, 0, 0), start=0.5, glows=0.0):
    """A cut stone: rings one above another, (z, half width, half depth, y), each of a few sides."""
    points, faces = [], []
    for z, wide, deep, y in rings:
        for i in range(sides):
            angle = math.tau * (i + start) / sides
            points.append((math.cos(angle) * wide, y + math.sin(angle) * deep, z))
    for row in range(len(rings) - 1):
        for i in range(sides):
            j = (i + 1) % sides
            faces.append((row * sides + i, row * sides + j, (row + 1) * sides + j, (row + 1) * sides + i))
    last = (len(rings) - 1) * sides
    faces += [tuple(reversed(range(sides))), tuple(range(last, last + sides))]
    return shape(points, faces, color, 0, at, turn, glows)


def slab(outline, deep, color, at=(0, 0, 0), turn=(0, 0, 0), bevel=0.0):
    """An outline (x, z) cut out of a board `deep` thick, facing the viewer."""
    count = len(outline)
    points = [(x, y, z) for y in (-deep / 2, deep / 2) for x, z in outline]
    faces = [tuple(range(count)), tuple(reversed(range(count, 2 * count)))]
    faces += [(i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count)]
    return shape(points, faces, color, bevel, at, turn)


def bar(path, thick, color, sides=6):
    """A strap or a rod along a path, straight from point to point."""
    data = bpy.data.curves.new("bar", "CURVE")
    data.dimensions, data.bevel_depth, data.use_fill_caps = "3D", thick, True
    data.bevel_resolution = max(0, sides // 2 - 2)
    line = data.splines.new("POLY")
    line.points.add(len(path) - 1)
    for dot, place in zip(line.points, path):
        dot.co = (*place, 1)
    line.use_smooth = False
    thing = bpy.data.objects.new("bar", data)
    bpy.context.collection.objects.link(thing)
    data.materials.append(paint(color))
    return thing


def group(things, at=(0, 0, 0), turn=(0, 0, 0), scale=1.0):
    parent = bpy.data.objects.new("group", None)
    bpy.context.collection.objects.link(parent)
    for thing in things:
        thing.parent = parent
    parent.location, parent.rotation_euler, parent.scale = at, turn, (scale,) * 3
    return parent


def sun(power=3.2, turn=(48, 0, -38), soft=5):
    data = bpy.data.lights.new("sun", "SUN")
    data.energy, data.angle, data.color = power, math.radians(soft), linear("fff3e2")[:3]
    thing = bpy.data.objects.new("sun", data)
    bpy.context.collection.objects.link(thing)
    thing.rotation_euler = [math.radians(angle) for angle in turn]


def camera(at, to, wide):
    """Without perspective, as a drawing: `wide` is the longer side of what is seen."""
    data = bpy.data.cameras.new("camera")
    data.type, data.ortho_scale, data.clip_end = "ORTHO", wide, 500
    thing = bpy.data.objects.new("camera", data)
    bpy.context.collection.objects.link(thing)
    thing.location = at
    thing.rotation_euler = (Vector(to) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = thing


def shoot(name, width, height, clear=False, part=None):
    """`part`: only this much of the picture is drawn (left, right, bottom, top, from 0 to 1), the rest stays clear."""
    render = bpy.context.scene.render
    render.resolution_x, render.resolution_y, render.film_transparent = int(width * SCALE), int(height * SCALE), clear
    render.image_settings.file_format, render.image_settings.color_mode = "PNG", "RGBA" if clear else "RGB"
    if part:
        render.use_border = True
        render.border_min_x, render.border_max_x, render.border_min_y, render.border_max_y = part
    render.filepath = os.path.join(OUT, f"{name}.png")
    bpy.ops.render.render(write_still=True)
    print("shot", name, flush=True)
