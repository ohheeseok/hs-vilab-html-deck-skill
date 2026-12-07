"""Fig. 3 (p. 7): row labels + the "four giraffes" and "bench left of a bear" columns, side by side."""
from pathlib import Path
import numpy as np, pymupdf
from PIL import Image
W = Path(__file__).resolve().parents[1]
d = pymupdf.open(W / "source/paper.pdf")
pix = d[6].get_pixmap(dpi=500, clip=pymupdf.Rect(108, 355, 504, 600))
a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
S = pix.width / 2750
cols = [(0, 385), (385, 725), (2305, 2745)]
parts = [a[:, int(x0 * S):int(x1 * S)] for x0, x1 in cols]
gap = np.full((a.shape[0], int(40 * S), 3), 255, np.uint8)
out = np.concatenate([parts[0], parts[1], gap, parts[2]], 1)
Image.fromarray(out).save(W / "deck/assets/fig/fig3_two.png")
print(out.shape)
