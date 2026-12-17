# -*- coding: utf-8 -*-
"""Run the code of the user guide and store what it prints and draws.

site/guide/ holds the code blocks of the README, the getting-started page and
the user guide, one file per block. The blocks that share a name before the
first underscore run one after the other in the same session, in file order.
For each block this script writes, under site/source/_static/guide/:

  <block>.py         the code, included in the page
  <block>.txt        what it printed
  <block>.png        the figure it drew, for the light theme
  <block>_dark.png   the same figure for the dark theme

So a page never shows an output that its code did not produce. It needs the
datasets the blocks load (a repository that holds them, or a connection).

Usage: python site/gen_guide_outputs.py [session ...]
"""
import contextlib
import io
import os
import shutil
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

SITE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(SITE))
CODE = os.path.join(SITE, "guide")
OUT = os.path.join(SITE, "source", "_static", "guide")
DARK = {"figure.facecolor": "#14181e", "axes.facecolor": "#14181e",
        "savefig.facecolor": "#14181e", "text.color": "#ced6dd",
        "axes.labelcolor": "#ced6dd", "axes.edgecolor": "#8b949e",
        "xtick.color": "#ced6dd", "ytick.color": "#ced6dd"}


def run(code, name, space):
    """Execute one block; return what it printed and the open figure."""
    plt.close("all")
    printed = io.StringIO()
    with contextlib.redirect_stdout(printed):
        exec(compile(code, name, "exec"), space)
    return printed.getvalue(), (plt.gcf() if plt.get_fignums() else None)


def main(only):
    os.makedirs(OUT, exist_ok=True)
    pd.set_option("display.width", 100)
    plt.show = lambda *a, **k: None
    spaces = {}
    for fn in sorted(os.listdir(CODE)):
        if not fn.endswith(".py") or fn.startswith("._"):
            continue
        name = fn[:-3]
        session = name.split("_")[0]
        if only and session not in only:
            continue
        space = spaces.setdefault(session, {"__name__": "__main__"})
        path = os.path.join(CODE, fn)
        with open(path, encoding="utf-8") as f:
            code = f.read()
        text, fig = run(code, name, space)
        base = os.path.join(OUT, name)
        shutil.copyfile(path, base + ".py")
        if text:
            with open(base + ".txt", "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        if fig is not None:
            fig.savefig(base + ".png", dpi=150, bbox_inches="tight")
            with plt.rc_context(DARK):
                _, fig = run(code, name, space)
                fig.savefig(base + "_dark.png", dpi=150, bbox_inches="tight")
        print(f"{name}: {len(text.splitlines())} lines printed"
              f"{', 1 figure' if fig is not None else ''}")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
