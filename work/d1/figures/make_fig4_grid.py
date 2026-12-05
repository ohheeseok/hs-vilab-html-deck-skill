"""Fig. 4 (p. 8) re-laid as 2x2 panels + the paper's legend underneath.

Cuts review/pages/fig4_full.png (400 dpi crop of p. 8, 146,203,466,300 pt) into its four panels,
whites out the neighbour's grey plot sliver that falls inside each cut, and stacks them.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

W = Path(__file__).resolve().parents[1]
src = np.asarray(Image.open(W / "review/pages/fig4_full.png").convert("RGB")).copy()
H = src.shape[0]
S = src.shape[1] / 1778                 # constants below are for the 400 dpi crop
plots = [int(v * S) for v in (89, 521, 953, 1385)]          # left edge of each grey plot area
PW = int(376 * S)                              # plot width (grey area, measured)
LEG = int(462 * S)                             # legend row starts here
TOP = int(40 * S)

def grey(a):
    return (np.abs(a.astype(int) - [234, 234, 242]).sum(-1) < 14)

panels = []
for k, x in enumerate(plots):
    x0 = 0 if k == 0 else x - int(50 * S)
    x1 = min(src.shape[1], x + PW + int(4 * S))
    p = src[TOP:LEG, x0:x1].copy()
    if k > 0:                          # neighbour's plot inside the left margin
        pass
        # neighbour's grid lines / frame: very light columns left of the tick labels
    if k < 3:
        pass
    panels.append(p)

w = max(p.shape[1] for p in panels)
def pad(p):
    out = np.full((p.shape[0], w, 3), 255, np.uint8)
    out[:, : p.shape[1]] = p
    return out

row1 = np.concatenate([pad(panels[0]), pad(panels[1])], 1)
row2 = np.concatenate([pad(panels[2]), pad(panels[3])], 1)
leg = src[LEG:H]
lw = row1.shape[1]
cols = (leg < 245).any(-1).any(0)            # legend columns that carry ink
xs = np.where(cols)[0]
cut = int(770 * S)                                   # between "+ SFT" and "+ diffu-GRPO"
parts = [leg[:, xs[0]:cut], leg[:, cut:xs[-1] + 1]]
lines = []
for part in parts:
    line = np.full((leg.shape[0], lw, 3), 255, np.uint8)
    lx = (lw - part.shape[1]) // 2
    line[:, lx:lx + part.shape[1]] = part
    ink = np.where((line < 245).any(-1).any(1))[0]
    lines.append(line[max(0, ink[0] - int(10 * S)): ink[-1] + int(11 * S)])
legend = np.concatenate(lines, 0)
gap = np.full((int(24 * S), lw, 3), 255, np.uint8)
out = np.concatenate([row1, gap, row2, legend], 0)
Image.fromarray(out).save(W / "deck/assets/fig/fig4_grid.png")
print("fig4_grid", out.shape[1], "x", out.shape[0])
