"""Makes the pictures for the devlog post of 2026-12-08, "Seventeen notes from one evening".

Every picture is the game's own frame (captures the builders took for the owner in C:\\Playground\\UP\\RTS\\Builds).
A "still" is fitted to 16:9. A "stack" is two full frames of the same camera, cut to the same box and stacked,
the old one on top, with a plain BEFORE / AFTER tag (as make_post_media.py does for its side-by-side pairs).
This file stands beside make_post_media.py and changes none of its pictures.

Usage: python -I tools/make_post_media_1208.py
Writes assets/img/<name>-lg.jpg (up to 1600 px wide) and -md.jpg (800 px wide).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SITE = Path(__file__).resolve().parents[1]
B = Path(r"C:\Playground\UP\RTS\Builds")
IMG = SITE / "assets" / "img"
FONT = Path(r"C:\Windows\Fonts\bahnschrift.ttf")

# name on the site -> ("still", source) or ("stack", before, after, crop box in the 1920 x 1080 frame)
SHOTS = {
    "train_black": ("still", B / "TryOut4/tryout4_3_train_axis_black.png"),
    "train_green": ("still", B / "TryOut4/tryout4_2_train_allied_green.png"),
    "station_crates": ("still", B / "TryOut4/tryout4_1_station_crates.png"),
    "wall_named": ("still", B / "TryOut5/tryout5_3_house_wall.png"),
    "track_marks": ("still", B / "GroundMarks/snow_05_tank_curve_new.png"),
    "low_view": ("still", B / "LowView/lowview_own_squad.png"),
    "trees_fade_ba": ("stack", B / "Playtest1206/trees_1_squad_before.png", B / "Playtest1206/trees_1_squad_after.png",
                      (240, 190, 1520, 910)),
    "size_ba": ("stack", B / "NoPassThrough/pass_3_tank_through_squad_after.png", B / "TryOut6/tryout6_1_sizes.jpg",
                (300, 150, 1580, 870)),
}
SIZES = {"lg": 1600, "md": 800}


def fit16x9(im, w):
    h = w * 9 // 16
    k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def tag(im, text):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(str(FONT), 30)
    try:
        f.set_variation_by_name("Bold")  # Bahnschrift is a variable font
    except Exception:
        pass
    pad = 12
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    d.rectangle((16, 16, 16 + r - l + 2 * pad, 16 + b - t + 2 * pad), fill=(28, 30, 24))
    d.text((16 + pad - l, 16 + pad - t), text, font=f, fill=(236, 226, 196))
    return im


def stacked(before, after, box):
    a = Image.open(before).convert("RGB")
    b = Image.open(after).convert("RGB")
    if a.size != (1920, 1080) or b.size != (1920, 1080):
        raise SystemExit("a stack needs two 1920 x 1080 frames: %s %s, %s %s" % (before.name, a.size, after.name, b.size))
    a, b = a.crop(box), b.crop(box)
    gap = 8
    out = Image.new("RGB", (a.width, a.height * 2 + gap), (28, 30, 24))
    out.paste(tag(a, "BEFORE"), (0, 0))
    out.paste(tag(b, "AFTER"), (0, a.height + gap))
    return out


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    total = 0
    for name, shot in SHOTS.items():
        kind = shot[0]
        im = Image.open(shot[1]).convert("RGB") if kind == "still" else stacked(shot[1], shot[2], shot[3])
        for size, w in SIZES.items():
            out = IMG / f"{name}-{size}.jpg"
            if out.exists() and name not in ALLOW_OVERWRITE:
                raise SystemExit("would overwrite a picture that is already on the site: %s" % out.name)
            if kind == "still":
                pic = fit16x9(im, w)
            else:  # a stacked pair: no upscaling past its own width
                w = min(w, im.width)
                pic = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            pic.save(out, quality=82 if size == "lg" else 78, optimize=True, progressive=True)
            total += out.stat().st_size
            print("  %s  %d x %d  %d KB" % (out.name, pic.width, pic.height, out.stat().st_size // 1024))
    print("post pictures: %d files, %d KB" % (len(SHOTS) * len(SIZES), total // 1024))


# Names this script itself made on an earlier run may be written again; nothing else on the site is ever overwritten.
ALLOW_OVERWRITE = set()

if __name__ == "__main__":
    import sys
    if "--again" in sys.argv:
        ALLOW_OVERWRITE = set(SHOTS)
    main()
