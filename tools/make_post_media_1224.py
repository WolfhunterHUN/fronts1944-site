"""Makes the pictures for the devlog post of 2026-12-24, "A place for every man".

Every picture is the game's own frame, taken by the test builds or by the staged tests behind them.
A "crop" is cut out of one frame. A "pair" is two frames of the same camera, cut to the same box and stacked,
each with a plain tag in its lower left corner; the post's captions say which is which.
The fitting and the sizes are those of make_post_media_1208.py; no picture already on the site is changed.

Usage: python -I tools/make_post_media_1224.py [--again]
Writes assets/img/<name>-lg.jpg (up to 1600 px wide) and -md.jpg (800 px wide).
"""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_post_media_1208 as media  # noqa: E402
import make_post_media_1219 as m1219  # noqa: E402

B = media.B
FACE = Path(r"C:\Playground\UP\FRONTS_Art\_work\t3\tryout24\pictures\face")
PLACES = B / "Soldiers/2026-12-22/places"

# name -> ("still", source) / ("crop", source, box) / ("pair", first, its tag, second, its tag, box)
SHOTS = {
    "place_trench": ("crop", FACE / "uk_trench_new/uk_trench_new_side_t1.png", (420, 235, 1460, 820)),
    "place_ba": ("pair", PLACES / "03_twelve_men_8m_trench_BEFORE_behind.png", "BEFORE",
                 PLACES / "03_twelve_men_8m_trench_AFTER_behind.png", "AFTER", (400, 330, 1520, 760)),
    "place_pinned": ("still", B / "TryOut24/tryout24_12.png"),
    "place_lengthen": ("pair", B / "TryOut24/tryout24_15.png", "DIGGING",
                       B / "TryOut24/tryout24_16.png", "DONE", (372, 72, 1530, 602)),
    "place_ranges": ("still", B / "TryOut24/tryout24_18.png"),
    "place_village": ("still", B / "TryOut21/tryout21_4_village_low_view_high.png"),
}


def pair(first, tag1, second, tag2, box):
    a, b = (Image.open(p).convert("RGB") for p in (first, second))
    if a.size != (1920, 1080) or b.size != (1920, 1080):
        raise SystemExit("a pair needs two 1920 x 1080 frames")
    a, b = m1219.label(a.crop(box), tag1, 30), m1219.label(b.crop(box), tag2, 30)
    gap = 8
    out = Image.new("RGB", (a.width, a.height * 2 + gap), (28, 30, 24))
    out.paste(a, (0, 0))
    out.paste(b, (0, a.height + gap))
    return out


def main(allow):
    total = 0
    for name, shot in SHOTS.items():
        if shot[0] == "pair":
            im = pair(*shot[1:])
        else:
            im = Image.open(shot[1]).convert("RGB")
            if shot[0] == "crop":
                im = im.crop(shot[2])
        for size, w in media.SIZES.items():
            out = media.IMG / f"{name}-{size}.jpg"
            if out.exists() and name not in allow:
                raise SystemExit("would overwrite a picture that is already on the site: %s" % out.name)
            if shot[0] == "pair":  # no upscaling past its own width
                w = min(w, im.width)
                pic = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            else:
                pic = media.fit16x9(im, w)
            pic.save(out, quality=82 if size == "lg" else 78, optimize=True, progressive=True)
            total += out.stat().st_size
            print("  %s  %d x %d  %d KB" % (out.name, pic.width, pic.height, out.stat().st_size // 1024))
    print("post pictures: %d files, %d KB" % (len(SHOTS) * len(media.SIZES), total // 1024))


if __name__ == "__main__":
    main(set(SHOTS) if "--again" in sys.argv else set())
