"""Makes the landing page's silent video loops (hero, feature cards, the HQ dossier) from the game's own footage.

Sources (all in-game captures, no HUD unless noted):
  C:\\Playground\\UP\\RTS-merge\\Builds\\Steam\\keyart\\capture   key-art takes, 2560 x 1440
  C:\\Playground\\UP\\RTS-merge\\Builds\\Steam\\media\\capture    Steam media takes, 1920 x 1080

Each loop is cut from one take and closed with a short crossfade from its tail into its head, so it repeats without a
visible jump. The poster is the loop's first frame, so the switch from picture to video does not jump either.

Usage: python -I tools/make_loops.py [name ...]      (ffmpeg on PATH; no names = all)
Writes assets/video/loop_<name>.mp4 and assets/img/loop_<name>-md.jpg (800 px) / -lg.jpg (1600 px).
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
STEAM = Path(r"C:\Playground\UP\RTS-merge\Builds\Steam")
KEY = STEAM / "keyart" / "capture"
CAP = STEAM / "media" / "capture"
VID = SITE / "assets" / "video"
IMG = SITE / "assets" / "img"

# name: (source, start s, length s, crossfade s, output width, crf, crop or None)
# crop is ffmpeg crop=w:h:x:y on the source, before scaling.
# A MONTAGE source is cut together first (soft cuts between shots), then looped like any other take.
HERO_CUT = "hero_cut"
MONTAGES = {
    # the hero reel, ~24 s: it opens on the paratroopers so it matches the still under it (paratroopers-lg.jpg)
    HERO_CUT: (0.35, [  # (dissolve s, [(source, start s, length s), ...])
        (KEY / "KA1_para_wide.mp4",                  5.0, 3.4),   # the chutes open over the river town
        (KEY / "KA2_column_wide.mp4",                1.8, 3.0),   # a Panther rolls up the road
        (CAP / "M_F35_strafing_run_16x9.mp4",        4.8, 3.2),   # bombs walk down a street
        (KEY / "KA3_zrinyi_wide.mp4",                0.0, 2.6),   # the Zrinyi fires
        (CAP / "M_F25_lightning_16x9.mp4",           0.5, 2.8),   # lightning over the dug-in line
        (CAP / "M_F31_pontoon_crossing_16x9.mp4",    9.0, 3.0),   # armour crosses the pontoon bridge
        (CAP / "M_F20_troop_train_16x9.mp4",         6.0, 3.0),   # the troop train
        (CAP / "M_F37_fortified_collapse_16x9.mp4",  2.5, 3.6),   # the fortified block goes up
    ]),
}

LOOPS = {
    "hero":     (HERO_CUT,                                   0.0, None, 0.5, 1600, 29, None),
    "hero_sm":  (HERO_CUT,                                   0.0, None, 0.5, 960, 30, None),   # phones
    "bombers":  (CAP / "M_F27_carpet_street_16x9.mp4",       6.0, 10.0, 0.8, 768, 29, None),
    "house":    (CAP / "M_F24_house_to_bunker_16x9.mp4",     3.0,  7.0, 0.8, 768, 29, None),
    "train":    (CAP / "M_F20_troop_train_16x9.mp4",         5.5,  6.5, 0.8, 768, 29, None),
    "weather":  (CAP / "M_F25_lightning_16x9.mp4",           0.0,  8.0, 0.5, 768, 29, None),
    "zrinyi":   (KEY / "KA3_zrinyi_wide.mp4",                0.0,  7.0, 0.6, 768, 29, None),
    "pacific":  (CAP / "M_F13_rts_pacific_beach_16x9.mp4",   0.0, 10.0, 0.8, 768, 29, "1152:648:40:250"),
    # the HQ dossier: the real HUD, a bombing run drawn and the stamps on the map
    "stamp":    (CAP / "M_F02_hud_carpet_stamp_16x9.mp4",    0.5, 13.0, 0.8, 1280, 27, None),
}


def run(cmd):
    subprocess.run(cmd, check=True)


def duration(ffmpeg, path):
    probe = Path(ffmpeg).with_name("ffprobe" + Path(ffmpeg).suffix)
    out = subprocess.run([str(probe), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         check=True, capture_output=True, text=True).stdout
    return float(out.strip())


_cut_cache = {}


def montage(key, ffmpeg):
    """Cuts a MONTAGES reel to a near-lossless 1600 px intermediate in the temp folder and returns its path."""
    if key in _cut_cache:
        return _cut_cache[key]
    fade, shots = MONTAGES[key]
    out = Path(tempfile.gettempdir()) / f"fronts_{key}.mp4"
    args, chains = [], []
    for i, (src, start, length) in enumerate(shots):
        args += ["-ss", str(start), "-t", str(length), "-i", str(src)]
        chains.append(f"[{i}:v]scale=1600:900:force_original_aspect_ratio=increase:flags=lanczos,crop=1600:900,"
                      f"format=yuv420p,setpts=PTS-STARTPTS,settb=1/30,fps=30[s{i}]")
    prev, t = "s0", shots[0][2]
    for i in range(1, len(shots)):
        t -= fade
        chains.append(f"[{prev}][s{i}]xfade=transition=fade:duration={fade}:offset={t:.3f}[x{i}]")
        prev, t = f"x{i}", t + shots[i][2]
    run([ffmpeg, "-v", "error", "-y", *args, "-filter_complex", ";".join(chains), "-map", f"[{prev}]", "-an",
         "-c:v", "libx264", "-preset", "fast", "-crf", "14", str(out)])
    _cut_cache[key] = out
    return out


def make(name, ffmpeg):
    src, start, length, fade, width, crf, crop = LOOPS[name]
    if src in MONTAGES:
        src = montage(src, ffmpeg)
    if length is None:
        length = duration(ffmpeg, src) - start
    pre = (f"crop={crop}," if crop else "") + f"scale={width}:-2:flags=lanczos,fps=30,format=yuv420p"
    # main = clip[fade..length]; its last `fade` seconds dissolve into head = clip[0..fade],
    # so the loop ends on clip[fade], exactly where it restarts.
    graph = (
        f"[0:v]{pre},split[a][b];"
        f"[a]trim=start={fade},setpts=PTS-STARTPTS,fps=30[main];"
        f"[b]trim=end={fade},setpts=PTS-STARTPTS,fps=30[head];"
        f"[main][head]xfade=transition=fade:duration={fade}:offset={length - 2 * fade:.3f},format=yuv420p[v]"
    )
    out = VID / f"loop_{name}.mp4"
    run([ffmpeg, "-v", "error", "-y", "-ss", str(start), "-t", str(length), "-i", str(src),
         "-filter_complex", graph, "-map", "[v]", "-an",
         "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-profile:v", "high",
         "-movflags", "+faststart", str(out)])
    # the hero keeps its own close-up still (paratroopers-lg.jpg) under the loop, so it needs no poster
    sizes = {} if name.startswith("hero") else {"md": 800} if width <= 800 else {"md": 800, "lg": 1600}
    for tag, w in sizes.items():
        run([ffmpeg, "-v", "error", "-y", "-i", str(out), "-frames:v", "1",
             "-vf", f"scale={min(w, width)}:-2:flags=lanczos", "-q:v", "4", str(IMG / f"loop_{name}-{tag}.jpg")])
    print(f"{name:8s} {out.stat().st_size // 1024:5d} KB  ({length - fade:.1f} s)")


def main():
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        sys.exit("ffmpeg is not on PATH")
    VID.mkdir(parents=True, exist_ok=True)
    IMG.mkdir(parents=True, exist_ok=True)
    names = sys.argv[1:] or list(LOOPS)
    for n in names:
        make(n, ffmpeg)


if __name__ == "__main__":
    main()
