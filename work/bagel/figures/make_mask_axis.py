"""Two static diagrams for the BAGEL deck.

figures/mask.svg — Fig. 15(a) redrawn at block level: one interleaved training sample (text, image 1 as
noised VAE / clean VAE / ViT, text, image 2 as noised VAE). Row = the token that attends (query),
column = what it may see (key). Read cell by cell from Fig. 15(a): text is causal inside its split;
each visual split is full inside; nothing after image 1 sees its noised VAE; image 1's clean VAE does
not see its noised VAE; ViT sees the clean VAE before it.

figures/token_axis.svg — one training-token axis for Fig. 7: the four 85 % points the text gives
(0.18T, 0.68T, 2.64T, 3.61T, Sec. 6) and the two places the stage change is put: 2.5T (Table 3, PT
tokens) and about 3T (Fig. 7 shading, Sec. 6 "resolution increase at 3T").
"""
from pathlib import Path

W = Path(__file__).resolve().parents[1]


def fo(x, y, w, text, cls="fo", h=40):
    return (f'<foreignObject x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h}">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" class="{cls}">{text}</div></foreignObject>')


# ---------------- mask ----------------
LAB = ["텍스트", "noised", "clean", "ViT", "텍스트", "noised"]
KIND = ["text", "gen", "gen", "und", "text", "gen"]
F, C, N = "full", "causal", None
M = [[C, N, N, N, N, N],
     [F, F, N, N, N, N],
     [F, N, F, N, N, N],
     [F, N, F, F, N, N],
     [F, N, F, F, C, N],
     [F, N, F, F, F, F]]
X0, Y0, S = 130, 84, 96
o = ['<svg class="diagram" viewBox="0 -16 720 692" xmlns="http://www.w3.org/2000/svg" role="img" '
     'aria-labelledby="msk-title msk-desc">',
     '<title id="msk-title">학습 시 attention mask (Fig. 15(a)를 블록 단위로 다시 그림)</title>',
     '<desc id="msk-desc">행은 attention을 하는 토큰, 열은 볼 수 있는 토큰. 순서는 텍스트, 이미지 1의 noised VAE, clean VAE, ViT, '
     '텍스트, 이미지 2의 noised VAE. 텍스트는 자기 블록 안에서 causal, 시각 블록은 자기 안에서 전부 본다. 이미지 1의 noised VAE는 '
     '뒤의 어떤 토큰도 보지 않는다. clean VAE는 앞 텍스트만, ViT는 앞 텍스트와 clean VAE를 본다. 뒤 텍스트와 이미지 2는 앞 텍스트, '
     '이미지 1의 clean VAE와 ViT를 본다.</desc>']
# image brackets over the columns
for a, b, lab in ((1, 4, "이미지 1"), (5, 6, "이미지 2")):
    xa, xb = X0 + a * S + 6, X0 + b * S - 6
    o.append(f'<path d="M{xa} 40V32H{xb}V40" stroke="var(--color-border-control)" stroke-width="3" fill="none"/>')
    # the last bracket sits at the right edge: its label right-aligned inside the viewBox
    if (xa + xb) / 2 + 90 > 720:
        o.append(fo(xb - 180 + 6, -6, 180, lab, "fo fo-r fo-muted", 36))
    else:
        o.append(fo((xa + xb) / 2 - 90, -6, 180, lab, "fo fo-c fo-muted", 36))
for j, lab in enumerate(LAB):
    o.append(fo(X0 + j * S, Y0 - 42, S, lab, "fo fo-c"))
    o.append(fo(0, Y0 + j * S + S / 2 - 20, X0 - 14, lab, "fo fo-r"))
for i in range(6):
    for j in range(6):
        x, y = X0 + j * S, Y0 + i * S
        c = M[i][j]
        o.append(f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="var(--color-surface)" '
                 f'stroke="var(--color-border-control)" stroke-width="2"/>')
        if c == F:
            fill = "var(--hs-sky-blue-30)" if KIND[j] != "gen" or j == 2 or j == 5 else "var(--hs-sky-blue-30)"
            o.append(f'<rect x="{x + 4}" y="{y + 4}" width="{S - 8}" height="{S - 8}" rx="4" fill="{fill}"/>')
        elif c == C:
            o.append(f'<path d="M{x + 4} {y + 4}L{x + S - 4} {y + S - 4}H{x + 4}Z" fill="var(--hs-sky-blue-30)"/>')
# the column nobody later sees
cx = X0 + S
o.append(f'<rect x="{cx + 2}" y="{Y0 + 2 * S + 2}" width="{S - 4}" height="{4 * S - 4}" fill="none" '
         f'stroke="var(--color-warm)" stroke-width="4" stroke-dasharray="10 8"/>')
o.append('</svg>')
(W / "figures/mask.svg").write_text("\n".join(o), encoding="utf-8")

# ---------------- token axis ----------------
# One label row under the axis and one above, so the strip stays low: the slide gives it about 150 px
# of height under the Fig. 7 toggle, and a taller strip was drawn at 0.62x (labels at 15 px).
AX0, PER, AY = 300, 260, 74     # 0T at x = 300, 260 px per trillion tokens, axis at y = 74
FSZ = 28


def tx(v):
    return AX0 + PER * v


def lab(x, y, w, text, align="c", muted=False):
    cls = "fo" + {"c": " fo-c", "r": " fo-r", "l": ""}[align] + (" fo-muted" if muted else "")
    return (f'<foreignObject x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="38">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" class="{cls}" style="font-size:{FSZ}px">{text}</div></foreignObject>')


a = ['<svg class="diagram" viewBox="0 0 1700 168" xmlns="http://www.w3.org/2000/svg" role="img" '
     'aria-labelledby="tax-title tax-desc">',
     '<title id="tax-title">네 과제가 최고치의 85%에 닿는 학습 토큰과 단계 경계</title>',
     '<desc id="tax-desc">학습 토큰 0T에서 5T까지의 축. 이해 0.18T, 생성(+Rewriter) 0.68T, 일반 편집 2.64T, 지능형 편집 3.61T에 '
     '삼각형. 단계 경계 두 곳: Table 3의 PT 토큰 2.5T, Fig. 7 음영과 본문의 약 3T. 수치는 논문 본문과 표의 값이다.</desc>',
     '<defs><marker id="tax-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
     '<path d="M0 0L10 5L0 10z" fill="var(--color-border-control)"/></marker></defs>']
# rows: boundary labels (top), axis with 85 % triangles, every tick label, the 85 % labels
# (round 2: with 2T-4T missing, "PT 2.5T" over the 2T tick read as the tick's own label)
AY = 66
a.append(f'<path d="M{tx(0)} {AY}H{tx(5) + 70}" stroke="var(--color-border-control)" stroke-width="3" fill="none" '
         f'marker-end="url(#tax-arr)"/>')
a.append(lab(0, AY - 19, 260, "학습 토큰", "l", True))
for k in range(6):
    a.append(f'<path d="M{tx(k)} {AY - 8}V{AY + 8}" stroke="var(--color-border-control)" stroke-width="3"/>')
    a.append(lab(tx(k) - 40, AY + 8, 80, f"{k}T", "c", True))
a.append(f'<path d="M{tx(2.5)} 36V{AY + 10}" stroke="var(--hs-grey-70)" stroke-width="3" stroke-dasharray="7 6"/>')
a.append(lab(tx(2.5) - 520, 0, 510, "PT 2.5T (Table 3)", "r", True))
a.append(f'<path d="M{tx(3.0)} 36V{AY + 10}" stroke="var(--color-warm)" stroke-width="3" stroke-dasharray="7 6"/>')
a.append(lab(tx(3.0) + 10, 0, 560, "고해상도 CT 약 3T (Fig. 7 음영)", "l", True))
PTS = [(0.18, "이해 0.18T", "r"), (0.68, "생성 0.68T (+Rewriter)", "l"),
       (2.64, "일반 편집 2.64T", "c"), (3.61, "지능형 편집 3.61T", "c")]
for v, text, al in PTS:
    x = tx(v)
    a.append(f'<path d="M{x - 12:.0f} {AY - 24}H{x + 12:.0f}L{x:.0f} {AY - 2}Z" fill="var(--color-text-heading)"/>')
    a.append(f'<path d="M{x:.0f} {AY + 4}V{AY + 64}" stroke="var(--color-border-subtle)" stroke-width="2"/>')
    y = AY + 64
    if al == "r":
        a.append(lab(x - 300 + 14, y, 300, text, "r"))
    elif al == "l":
        a.append(lab(x - 14, y, 400, text, "l"))
    else:
        a.append(lab(x - 170, y, 340, text, "c"))
a.append('</svg>')
(W / "figures/token_axis.svg").write_text("\n".join(a), encoding="utf-8")
print("ok")
