"""Makes the pictures for the devlog post of 2026-12-19, "The ground rises".

Game pictures are the game's own frames (land pictures of the terrain work, houses hidden; the dropped ridge blocks).
Concept pictures carry a CONCEPT tag in the picture itself, and the post's captions say Concept as well.
The fitting, the tag and the sizes are those of make_post_media_1208.py; this file adds a sheet of the seven
entrenching tools made from the concept pictures, and changes no picture already on the site.

Usage: python -I tools/make_post_media_1219.py [--again]
Writes assets/img/<name>-lg.jpg (1600 px wide) and -md.jpg (800 px wide).
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_post_media_1208 as media  # noqa: E402

B = media.B
LAND = Path(r"C:\Playground\UP\FRONTS_Art\_work\terrain\look1\pictures")
CONC = B / "Elevation/concepts_2026-12-18"
SHOV = Path(r"C:\Playground\UP\FRONTS_Art\0_concepts\shovels_2026-12-18")

# name -> ("still", source) / ("crop", source, box) / ("stack", before, after, box) / ("concept", source)
SHOTS = {
    # The hero is cut out of the low view: the near ground (a hard-edged stippled sand patch) is left out.
    "hills_low_view": ("crop", LAND / "f2_h1944H/h1944H_G5_low_across_valley.png", (864, 30, 1920, 624)),
    "ridges_dropped": ("still", B / "Ridges/5_middle_zoom_whole_ridge_pitch55.png"),
    "hills_concept": ("concept", CONC / "2_CONCEPT_low_view_hills.png"),
    "hills_whole_map": ("still", LAND / "f2_h1944H/h1944H_G1_whole_map.png"),
    "shovels_concept": ("tools", None),
}

# The tool picture each nation's concept settled on (see RTS/Builds/Shovels/README.md, "Best: ...").
TOOLS = [
    ("USA", "USA/tool.png"), ("UNITED KINGDOM", "UK/tool.png"), ("SOVIET UNION", "USSR/tool.png"),
    ("GERMANY", "GER/tool_2.png"), ("JAPAN", "JPN/tool.png"), ("ITALY", "ITA/tool_3.png"), ("HUNGARY", "HUN/tool_2.png"),
]


def font(size):
    f = ImageFont.truetype(str(media.FONT), size)
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    return f


def label(im, text, size=26):
    d = ImageDraw.Draw(im)
    f = font(size)
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    pad = 8
    x, y = 12, im.height - (b - t) - 2 * pad - 12
    d.rectangle((x, y, x + r - l + 2 * pad, y + b - t + 2 * pad), fill=(28, 30, 24))
    d.text((x + pad - l, y + pad - t), text, font=f, fill=(236, 226, 196))
    return im


def tools_sheet():
    """Seven concept tools on one 16:9 sheet: four on top, three below, each named, CONCEPT in the corner."""
    W, H = 1920, 1080
    out = Image.new("RGB", (W, H), (222, 222, 218))
    gap = 10
    cw = (W - 5 * gap) // 4
    ch = (H - 3 * gap) // 2
    for k, (name, rel) in enumerate(TOOLS):
        im = Image.open(SHOV / rel).convert("RGB")
        k2 = max(cw / im.width, ch / im.height)
        im = im.resize((round(im.width * k2), round(im.height * k2)), Image.LANCZOS)
        x0, y0 = (im.width - cw) // 2, (im.height - ch) // 2
        im = label(im.crop((x0, y0, x0 + cw, y0 + ch)), name)
        row, col = divmod(k, 4)
        x = gap + col * (cw + gap) + (0 if row == 0 else (cw + gap) // 2)
        out.paste(im, (x, gap + row * (ch + gap)))
    return media.tag(out, "CONCEPT")


def build(name, shot):
    kind = shot[0]
    if kind == "stack":
        return media.stacked(shot[1], shot[2], shot[3]), False
    if kind == "tools":
        return tools_sheet(), True
    im = Image.open(shot[1]).convert("RGB")
    if kind == "crop":
        im = im.crop(shot[2])
    if kind == "concept":
        im = media.tag(media.fit16x9(im, 1920), "CONCEPT")
    return im, True


def main(allow):
    media.IMG.mkdir(parents=True, exist_ok=True)
    total = 0
    for name, shot in SHOTS.items():
        im, still = build(name, shot)
        for size, w in media.SIZES.items():
            out = media.IMG / f"{name}-{size}.jpg"
            if out.exists() and name not in allow:
                raise SystemExit("would overwrite a picture that is already on the site: %s" % out.name)
            if still:
                pic = media.fit16x9(im, w)
            else:
                w = min(w, im.width)
                pic = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            pic.save(out, quality=82 if size == "lg" else 78, optimize=True, progressive=True)
            total += out.stat().st_size
            print("  %s  %d x %d  %d KB" % (out.name, pic.width, pic.height, out.stat().st_size // 1024))
    print("post pictures: %d files, %d KB" % (len(SHOTS) * len(media.SIZES), total // 1024))


if __name__ == "__main__":
    main(set(SHOTS) if "--again" in sys.argv else set())
