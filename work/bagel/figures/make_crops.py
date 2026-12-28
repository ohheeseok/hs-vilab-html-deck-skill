"""Paper crops for the BAGEL deck -> deck/assets/fig/. Coordinates are PDF points (612 x 792 pages),
read from renders of each page; captions are left out (the slide writes its own).

Composites (Fig. 9 checkpoint states, Fig. 13(b) row) are re-assembled from cells of one figure:
every state of one toggle has the same canvas, each cell scaled to the same cell box."""
from pathlib import Path

import pymupdf
from PIL import Image

W = Path(__file__).resolve().parents[1]
OUT = W / "deck/assets/fig"
OUT.mkdir(parents=True, exist_ok=True)
doc = pymupdf.open(W / "source/paper.pdf")


def render(page, box, dpi):
    pix = doc[page - 1].get_pixmap(dpi=dpi, clip=pymupdf.Rect(*box))
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def crop(name, page, box, dpi=400):
    im = render(page, box, dpi)
    im.save(OUT / f"{name}.png")
    print(name, im.size)


# Fig. 1 free-form manipulation strip (left four images)
crop("fig1_freeform", 2, (27, 290, 338, 395))
# Fig. 3 CE / MSE loss with insets
crop("fig3", 6, (80, 75, 532, 238))
# Fig. 4 (a) video and (b) web pipelines with their data examples
crop("fig4", 9, (80, 75, 532, 222))
# Fig. 7 panels, shown one at a time across the slide: 800 dpi
for k, box in {"a": (95, 74, 272, 208), "b": (335, 74, 516, 208),
               "c": (95, 224, 272, 357), "d": (335, 224, 516, 357)}.items():
    crop(f"fig7{k}", 13, box, dpi=800)
# Fig. 14 one navigation row and the rotation row
crop("fig14_nav", 24, (37, 240, 585, 289))
crop("fig14_rot", 24, (47, 349, 585, 448))
# Fig. 17: upper block (header + four text-to-image rows), lower block (header, seagull, bottle swap)
crop("fig17_t2i", 33, (214, 20, 578, 292))
crop("fig17_edit", 33, (124, 432, 578, 575))

# Fig. 9: rows knitting / gown / smoothie; columns input, 1.5T, 2.5T, 3.5T, 4.5T
COLS = [(111, 195), (206, 290), (301, 385), (394, 480), (489, 575)]
ROWS = {"knit": (70, 137), "gown": (343, 410), "smoothie": (414, 476)}
CELL = (640, 500)          # every cell fitted into this box, centred on white
GAP = 28


def cell(page, x, y, inset=2.5):
    """One picture of a grid: the box minus `inset` pt on every side (drops the grey cell frame),
    then trimmed to the picture."""
    im = render(page, (x[0] + inset, y[0] + inset, x[1] - inset, y[1] - inset), 600)
    # trim the white margin around the picture
    bg = Image.new("RGB", im.size, (255, 255, 255))
    from PIL import ImageChops
    bb = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    if bb:
        im = im.crop(bb)
    im.thumbnail(CELL, Image.LANCZOS)
    return im


def sheet(grid, cw=None, rh=None):
    """grid[row][col] pictures -> one canvas: each column as wide as its widest picture, each row as
    tall as its tallest, pictures centred in their slot, GAP between slots and no outer margin."""
    cw = cw or [max(r[j].width for r in grid) for j in range(len(grid[0]))]
    rh = rh or [max(im.height for im in r) for r in grid]
    canvas = Image.new("RGB", (sum(cw) + GAP * (len(cw) - 1), sum(rh) + GAP * (len(rh) - 1)), (255, 255, 255))
    y = 0
    for i, r in enumerate(grid):
        x = 0
        for j, im in enumerate(r):
            canvas.paste(im, (x + (cw[j] - im.width) // 2, y + (rh[i] - im.height) // 2))
            x += cw[j] + GAP
        y += rh[i] + GAP
    return canvas


# laid out wide: the three questions side by side, inputs on the top row, the checkpoint's outputs
# under them. Every state uses the same column widths (the input row sets them; outputs share sizes).
grids = {ck: [[cell(15, COLS[0], y) for y in ROWS.values()], [cell(15, COLS[j], y) for y in ROWS.values()]]
         for j, ck in enumerate(["1p5", "2p5", "3p5", "4p5"], start=1)}
CW = [max(g[r][c].width for g in grids.values() for r in range(2)) for c in range(3)]
RH = [max(g[r][c].height for g in grids.values() for c in range(3)) for r in range(2)]
for ck, grid in grids.items():
    canvas = sheet(grid, CW, RH)
    canvas.save(OUT / f"fig9_{ck}.png")
    print("fig9", ck, canvas.size)

# Fig. 13(b) cabinet row: input, result, result with thinking (the trace text left out)
canvas = sheet([[cell(22, (127, 209), (524, 606), 0.5), cell(22, (218, 300), (524, 606), 0.5), cell(22, (448, 530), (524, 606), 0.5)]])
canvas.save(OUT / "fig13_cabinet.png")
print("fig13", canvas.size)

# Fig. 12 first row: input car and BAGEL's interior (thinking mode, says the caption)
canvas = sheet([[cell(21, (106, 193), (43, 108)), cell(21, (198, 285), (43, 108))]])
canvas.save(OUT / "fig12_car.png")
print("fig12", canvas.size)
