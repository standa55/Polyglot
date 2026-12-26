"""Draws the pictures and lays them into public/path as webp."""

import os
import runpy
import tempfile
from pathlib import Path

os.environ["OUT"] = tempfile.mkdtemp()

from PIL import Image, ImageChops  # noqa: E402

HERE = Path(__file__).parent
SHELF = HERE.parents[1] / "public" / "path"
SHELF.mkdir(exist_ok=True)
for scene in ("backpacks", "town", "rooms", "goods", "desk"):
    runpy.run_path(str(HERE / f"{scene}.py"))
for shot in sorted(Path(os.environ["OUT"]).glob("*.png")):
    picture = Image.open(shot)
    if shot.stem.startswith("bag-"):
        # Its own place on the shelf, with room for its shadow: `GameShelf` lays it back by the same numbers.
        place = int(shot.stem[4:])
        left, top = place % 4 * 260 - 20, place // 4 * 400
        picture = picture.crop((left, top, left + 340, top + 400))
        # The shadow runs on to both sides, so it has to fade before the cut.
        fade = Image.new("L", (340, 1))
        fade.putdata([round(255 * min(1, x / 18, (339 - x) / 55)) for x in range(340)])
        picture.putalpha(ImageChops.multiply(picture.getchannel("A"), fade.resize(picture.size)))
    picture.save(SHELF / f"{shot.stem}.webp", quality=86, method=6)
