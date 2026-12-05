"""Fig. 5 (p. 9) cut into one image per mu panel for the toggle, plus the wall-clock panel.

Panels 2 and 3 share panel 1's y axis in the paper; each state image gets panel 1's y-axis
strip (label + ticks) so the three states have the same axis and the same aspect.
"""
from pathlib import Path
import numpy as np
from PIL import Image

W = Path(__file__).resolve().parents[1]
src = np.asarray(Image.open(W / "review/pages/fig5_full.png").convert("RGB"))
S = src.shape[1] / 1956               # coordinates below are for the 400 dpi crop
out = W / "deck/assets/fig"

def frame_left(x_from, x_to):
    """left frame line of a plot: the first column between x_from and x_to that is dark for
    more than a third of the image height (axis frames are; tick labels and text are not)"""
    x_from, x_to = int(x_from * S), int(x_to * S)
    dark = (src[:, x_from:x_to].astype(int).sum(-1) < 300).sum(0)
    return x_from + int(np.argmax(dark > src.shape[0] / 3))

f1 = frame_left(100, 200)
f2 = frame_left(560, 640)
f3 = frame_left(1000, 1080)
f4 = frame_left(1470, 1530)
strip = src[:, : f1]                    # y-axis label + ticks of panel 1
width = int(565 * S) - f1                        # panel 1 frame + tick overhang
states = {
    "fig5_mu2": src[:, : f1 + width],
    "fig5_mu12": np.concatenate([strip, src[:, f2: f2 + width]], 1),
    "fig5_mu24": np.concatenate([strip, src[:, f3: f3 + width]], 1),
}
for name, a in states.items():
    a = a.copy()
    a[: int(86 * S), -int(40 * S):] = 255             # the next panel's title starts inside the cut
    Image.fromarray(np.ascontiguousarray(a)).save(out / f"{name}.png")
    print(name, a.shape[1], "x", a.shape[0])
a = f3 + width - int(40 * S)                             # panel 4's title starts left of its frame
th = int(86 * S)                                         # title rows (above the frame)
wall = np.concatenate([strip, src[:, f4:]], 1).copy()    # shares panel 1's y axis too
wall[:th] = 255
title = src[:th, a:]
x0 = strip.shape[1] - (f4 - a)
wall[:, :][:th, x0: x0 + title.shape[1]] = title[:, : wall.shape[1] - x0]
k = strip.shape[1]                                       # the x tick "0" straddles the frame
r0, r1 = int(405 * S), int(430 * S)
wall[r0:r1, k - int(14 * S): k] = src[r0:r1, f4 - int(14 * S): f4]
Image.fromarray(np.ascontiguousarray(wall)).save(out / "fig5_wall.png")
print("fig5_wall", wall.shape[1], "x", wall.shape[0], "frames", f1, f2, f3, f4)
