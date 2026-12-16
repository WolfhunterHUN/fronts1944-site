"""Makes the pictures for the devlog post of 2026-12-16, "Leave the hole where it is".

Every picture is the game's own frame (captures from the test builds in C:\\Playground\\UP\\RTS\\Builds).
The fitting and the sizes are those of make_post_media_1208.py; only the list of pictures is new.

Usage: python -I tools/make_post_media_1216.py [--again]
Writes assets/img/<name>-lg.jpg (1600 px wide) and -md.jpg (800 px wide).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_post_media_1208 as media  # noqa: E402

B = media.B
media.SHOTS = {
    "dug_in": ("still", B / "ScrapeStays/scrape_6_another_tank_hull_down_in_it.png"),
    "backing_out": ("still", B / "ScrapeStays/scrape_2_backing_out_half_way.png"),
    "round_the_scrape": ("still", B / "ScrapeStays/scrape_4_going_round_the_empty_scrape.png"),
    "squad_in_scrape": ("still", B / "ScrapeStays/scrape_7_infantry_behind_the_empty_mound.png"),
    "ranges": ("still", B / "TryOut7/tryout7_2_ranges_squad_and_tank_battle_zoom.png"),
}

if __name__ == "__main__":
    if "--again" in sys.argv:
        media.ALLOW_OVERWRITE = set(media.SHOTS)
    media.main()
