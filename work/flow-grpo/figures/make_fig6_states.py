"""Fig. 6 (p. 9) split into the three KL toggle states: apples (GenEval), "fuel low" cockpit (OCR),
Lincoln speech (PickScore, first two rows of seeds). The column header row is kept above the first
two. All three are padded onto one canvas so the toggle does not jump."""
from pathlib import Path
import numpy as np, pymupdf
from PIL import Image
W = Path(__file__).resolve().parents[1]
d = pymupdf.open(W / "source/paper.pdf")
pg = d[8]
def grab(r, dpi=600):
    p = pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(*r))
    return np.frombuffer(p.samples, np.uint8).reshape(p.height, p.width, p.n)[:, :, :3]
head = grab((118, 87.2, 280, 105))
apples = grab((118, 105, 280, 159))
fuel = grab((118, 168, 280, 227))
lincoln = grab((296, 87.2, 496, 199))
states = {"geneval": np.concatenate([head, apples], 0), "ocr": np.concatenate([head, fuel], 0),
          "pick": lincoln}
H = max(a.shape[0] for a in states.values()); Wd = max(a.shape[1] for a in states.values())
for k in ("geneval", "ocr"):                             # same width as the Lincoln crop
    a = states[k]
    h = round(a.shape[0] * Wd / a.shape[1])
    states[k] = np.asarray(Image.fromarray(a).resize((Wd, h), Image.LANCZOS))
for k, a in states.items():
    c = np.full((H, Wd, 3), 255, np.uint8)
    x = (Wd - a.shape[1]) // 2
    y = (H - a.shape[0]) // 2
    c[y:y + a.shape[0], x:x + a.shape[1]] = a
    Image.fromarray(c).save(W / f"deck/assets/fig/fig6_{k}.png")
print(Wd, H)
