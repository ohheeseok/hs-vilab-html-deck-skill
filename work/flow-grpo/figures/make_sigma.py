"""figures/sigma.svg — sigma_t = a * sqrt(t / (1 - t)) with a = 0.7 (Sec. 4, App. B.3), plotted for
t in [0, 0.9]; the curve leaves the plot toward t = 1. Dots at t = 0.1 .. 0.9 (illustrative uniform
grid). Derived from the formula, not a paper figure."""
import math
from pathlib import Path

W = Path(__file__).resolve().parents[1]
A = 0.7
X0, X1, Y0, Y1 = 110, 690, 440, 60          # plot box: t 0..1 on x, sigma 0..2.5 on y
YMAX = 2.5


def px(t):
    return X0 + (X1 - X0) * t


def py(s):
    return Y0 - (Y0 - Y1) * min(s, YMAX) / YMAX


def fo(x, y, w, text, cls="fo", h=40):
    return (f'<foreignObject x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" class="{cls}">{text}</div></foreignObject>')


o = ['<svg class="diagram" viewBox="44 50 688 486" xmlns="http://www.w3.org/2000/svg" role="img" '
     'aria-labelledby="sg-title sg-desc">',
     '<title id="sg-title">노이즈 크기 σ_t = a√(t/(1−t)), a = 0.7</title>',
     '<desc id="sg-desc">가로축 t(0은 이미지, 1은 노이즈), 세로축 σ_t. t = 0에서 0이고, t = 0.5에서 0.7, t = 0.9에서 2.1, '
     't가 1에 가까워지면 끝없이 커진다. 식에서 계산한 곡선이며 논문 그림이 아니다.</desc>']
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1 + 20}" stroke="var(--color-border-control)" stroke-width="3" fill="none"/>')
for s in (0.7, 1.5, 2.1):
    o.append(f'<path d="M{X0} {py(s):.1f}H{X1}" stroke="var(--color-border-subtle)" stroke-width="2" fill="none"/>')
pts = []
t = 0.0
while t <= 0.93:
    pts.append((px(t), py(A * math.sqrt(t / (1 - t)))))
    t += 0.01
o.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) +
         '" stroke="var(--color-accent)" stroke-width="5" fill="none"/>')
o.append(f'<path d="M{px(1):.0f} {Y1}V{Y0}" stroke="var(--color-warm)" stroke-width="3" stroke-dasharray="8 8" fill="none"/>')
for k in range(1, 10):
    tt = k / 10
    o.append(f'<circle cx="{px(tt):.1f}" cy="{py(A * math.sqrt(tt / (1 - tt))):.1f}" r="7" fill="var(--color-text-heading)"/>')
o.append(fo(X0 - 100, py(0.7) - 20, 90, "0.7", "fo fo-r"))
o.append(fo(X0 - 100, py(2.1) - 20, 90, "2.1", "fo fo-r"))
o.append(fo(X0 - 100, Y0 - 20, 90, "0", "fo fo-r"))
o.append(fo(px(0) - 40, Y0 + 12, 80, "0", "fo fo-c"))
o.append(fo(px(0.5) - 40, Y0 + 12, 80, "0.5", "fo fo-c"))
o.append(fo(px(1) - 40, Y0 + 12, 80, "1", "fo fo-c"))
o.append(fo(px(0.12), Y0 + 52, 420, "$t$ (0 이미지 · 1 노이즈)", "fo fo-muted"))
o.append(fo(X0 + 16, Y1 - 4, 300, "$\\sigma_t$, $a=0.7$", "fo fo-h"))
o.append(fo(px(1) - 360, Y1 + 40, 210, "$t\\to1$: 발산", "fo fo-r"))
o.append('</svg>')
(W / "figures/sigma.svg").write_text("\n".join(o), encoding="utf-8")
print("ok")
