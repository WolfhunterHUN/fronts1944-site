"""Makes the pictures for one devlog post from the game's own captures.

Every picture is the game's own frame (the captures the builders took for the owner in C:\\Playground\\UP\\RTS\\Builds).
Before/after pairs (two 960 x 540 halves side by side, each with a builder's label in its top-left corner) are cut
apart, the builder's label strip is trimmed off, and the halves are stacked, the old one on top, with a plain
BEFORE / AFTER tag, so both are big enough to compare on a phone.

Usage: python -I tools/make_post_media.py
Writes assets/img/<name>-lg.jpg (1600 px wide) and -md.jpg (800 px wide).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SITE = Path(__file__).resolve().parents[1]
B = Path(r"C:\Playground\UP\RTS\Builds")
IMG = SITE / "assets" / "img"
FONT = Path(r"C:\Windows\Fonts\bahnschrift.ttf")

# post 2026-12-04 "Sky and horizon": name on the site -> (kind, source)
SHOTS = {
    "sky_rail": ("still", B / "Sky/stills/f_eu_film_rail_out.png"),
    "sky_village_ba": ("pair", B / "Sky/pairs/before_after_eu_film_sherman.png"),
    "sky_edge_ba": ("pair", B / "Sky/pairs/before_after_eu_film_edge_low.png"),
    "sky_storm": ("still", B / "Sky/stills/f_storm_film_edge_low.png"),
    "sky_pacific": ("still", B / "Sky/stills/f_pac_film_edge_low.png"),
    "burning_tank": ("still", B / "BurningTanks/burn_2_fire.png"),
    "two_to_a_window": ("still", B / "HouseFighting/windows2/windows_2_after.png"),
    "craters_merge": ("still", B / "Craters/craters_3_barrage_after.png"),
}
SIZES = {"lg": 1600, "md": 800}
HALF_W, TRIM = 960, 50  # each half of a pair; the builder's label strip at the top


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


def stacked(src):
    im = Image.open(src).convert("RGB")
    before = im.crop((0, TRIM, HALF_W, im.height))
    after = im.crop((im.width - HALF_W, TRIM, im.width, im.height))
    gap = 8
    out = Image.new("RGB", (HALF_W, before.height * 2 + gap), (28, 30, 24))
    out.paste(tag(before, "BEFORE"), (0, 0))
    out.paste(tag(after, "AFTER"), (0, before.height + gap))
    return out


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    total = 0
    for name, (kind, src) in SHOTS.items():
        im = Image.open(src).convert("RGB") if kind == "still" else stacked(src)
        for size, w in SIZES.items():
            out = IMG / f"{name}-{size}.jpg"
            if kind == "still":
                pic = fit16x9(im, w)
            else:  # a stacked pair: no upscaling past its own width
                w = min(w, im.width)
                pic = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            pic.save(out, quality=82 if size == "lg" else 78, optimize=True, progressive=True)
            total += out.stat().st_size
    print("post pictures: %d files, %d KB" % (len(SHOTS) * len(SIZES), total // 1024))


if __name__ == "__main__":
    main()
