#!/usr/bin/env python3
"""Screenshots of the built site for the README files of the two repositories.

    python site/gen_readme_screenshots.py --html site/_build/html

Serves the build on a local port, captures each page with a headless Chrome
or Edge in the light and the dark theme, crops it and writes
site/source/_static/readme/<name>[_dark].png. Sphinx copies that folder into
the site, so both repositories show the same files. Needs Pillow and a
Chromium browser (on the PATH, or given with --browser).
"""
import argparse
import functools
import http.server
import os
import shutil
import subprocess
import tempfile
import threading

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "source", "_static", "readme")
WIDTH, SCALE = 1400, 1.5
# name, page, then left, top, width and height of the crop in CSS pixels
SHOTS = [
    ("home", "index.html", 0, 0, 1400, 1150),
    ("datasets", "dataset_summary.html", 120, 600, 920, 620),
    ("dataset_page", "datasets/modys_video.html", 350, 170, 800, 540),
    ("examples", "auto_examples/index.html", 375, 440, 800, 540),
    ("example_page", "auto_examples/02_first_look/plot_force_gait.html",
     375, 950, 800, 540),
]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def browser(given):
    for b in [given, "chrome", "google-chrome", "chromium", "msedge"]:
        if b and (os.path.isfile(b) or shutil.which(b)):
            return b if os.path.isfile(b) else shutil.which(b)
    raise SystemExit("no Chromium browser found: pass --browser PATH")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", default=os.path.join(HERE, "_build", "html"))
    ap.add_argument("--browser")
    a = ap.parse_args()
    exe = browser(a.browser)
    os.makedirs(OUT, exist_ok=True)
    srv = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(Quiet, directory=a.html))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}/"
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        for suffix, scheme in (("", 1), ("_dark", 0)):
            for name, page, left, top, width, height in SHOTS:
                raw = os.path.join(tmp, "raw.png")
                subprocess.run(
                    [exe, "--headless=new", "--disable-gpu", "--no-first-run",
                     "--hide-scrollbars",
                     f"--user-data-dir={os.path.join(tmp, 'p' + suffix)}",
                     f"--blink-settings=preferredColorScheme={scheme}",
                     f"--force-device-scale-factor={SCALE}",
                     f"--window-size={WIDTH},{top + height + 400}",
                     "--virtual-time-budget=8000", f"--screenshot={raw}",
                     base + page], check=True, capture_output=True)
                im = Image.open(raw).convert("RGB")
                im = im.crop([int(v * SCALE) for v in
                              (left, top, left + width, top + height)])
                # a frame, since a light page is as white as GitHub's
                ImageDraw.Draw(im).rectangle(
                    (0, 0, im.width - 1, im.height - 1),
                    outline="#8c959f", width=2)
                im = im.quantize(256, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE)
                dst = os.path.join(OUT, f"{name}{suffix}.png")
                im.save(dst, optimize=True)
                os.remove(raw)
                print(f"{name}{suffix}.png {os.path.getsize(dst) // 1024} KB")
    srv.shutdown()


if __name__ == "__main__":
    main()
