"""Fig. 19 (p. 29): the same two rows (candy, birthday cake, elevation sign / rabbit, tulips, woman)
from each 3x3 grid, extracted at the embedded 1300 px resolution, for the sampler toggle."""
from pathlib import Path
import pymupdf
from PIL import Image
W = Path(__file__).resolve().parents[1]
d = pymupdf.open(W / "source/paper.pdf")
names = {(117, 202): "ode40", (322, 202): "sde40", (117, 423): "sde10", (322, 423): "sde5"}
for info in d[28].get_image_info(xrefs=True):
    if info["width"] != 1300:
        continue
    b = tuple(round(v) for v in info["bbox"][:2])
    pix = pymupdf.Pixmap(d, info["xref"])
    if pix.n - pix.alpha > 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    im.crop((0, 433, 1300, 1300)).save(W / f"deck/assets/fig/fig19_{names[b]}.png")
print("ok")
