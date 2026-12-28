"""figures/masking.svg — forward masking and reverse unmasking for slide 4 (Sec. 2.1, App. C).

Three rows of eight illustrative tokens: x_0 (clean), x_t at t = 0.5 (about half masked), x_1 (all
masked). Forward arrow down (each token masked with probability t), reverse arrow up (f_theta predicts
the masked positions). Token words are an illustrative sentence, not from the paper.
"""
from pathlib import Path

W = Path(__file__).resolve().parents[1]
WORDS = ["답", "은", "8", "줄", "의", "별", "이", "다"]
ROWS = [("$x_0$", [False] * 8, "$t=0$"),
        ("$x_t$", [False, True, False, True, True, False, True, False], "$t=0.5$"),
        ("$x_1$", [True] * 8, "$t=1$")]
CW, CH, STEP = 56, 56, 64          # 720 wide = the split column, so 24 px labels stay 24 px
X0, Y0, DY = 60, 40, 150

o = ['<svg class="diagram" viewBox="0 30 720 376" xmlns="http://www.w3.org/2000/svg" role="img" '
     'aria-labelledby="mk-title mk-desc">',
     '<title id="mk-title">masked dLLM의 forward 마스킹과 reverse unmasking (설명용)</title>',
     '<desc id="mk-desc">위에서 아래로: 원본 x_0, t = 0.5에서 절반쯤 가려진 x_t, t = 1에서 전부 가려진 x_1. '
     '아래로 가는 화살표는 forward 과정(토큰마다 확률 t로 마스크), 위로 가는 화살표는 reverse 과정(f_θ가 가려진 '
     '위치를 예측해 채움). 토큰은 설명용이다.</desc>',
     '<defs><marker id="mk-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
     'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>']
for r, (lab, mask, tl) in enumerate(ROWS):
    y = Y0 + r * DY
    o.append(f'<foreignObject x="0" y="{y + 8}" width="56" height="40"><div xmlns="http://www.w3.org/1999/xhtml" '
             f'class="fo fo-h">{lab}</div></foreignObject>')
    for i, m in enumerate(mask):
        x = X0 + i * STEP
        if m:
            o.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="8" fill="var(--hs-grey-70)"/>')
        else:
            o.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="8" fill="var(--hs-sky-blue-10)" '
                     f'stroke="var(--color-accent)" stroke-width="2"/>')
            o.append(f'<foreignObject x="{x}" y="{y + 8}" width="{CW}" height="40"><div '
                     f'xmlns="http://www.w3.org/1999/xhtml" class="fo fo-c">{WORDS[i]}</div></foreignObject>')
    o.append(f'<foreignObject x="{X0 + 8 * STEP + 4}" y="{y + 8}" width="140" height="40"><div '
             f'xmlns="http://www.w3.org/1999/xhtml" class="fo fo-muted">{tl}</div></foreignObject>')
# arrows between rows: forward (down, left) and reverse (up, right)
for r in range(2):
    ya, yb = Y0 + r * DY + CH + 10, Y0 + (r + 1) * DY - 10
    o.append(f'<path d="M{X0 + STEP + CW // 2} {ya}V{yb}" stroke="var(--color-border-control)" stroke-width="3" fill="none" '
             f'marker-end="url(#mk-a)"/>')
    o.append(f'<path d="M{X0 + 6 * STEP + CW // 2} {yb}V{ya}" stroke="var(--color-accent)" stroke-width="3" fill="none" '
             f'marker-end="url(#mk-a)"/>')
o.append(f'<foreignObject x="{X0 + STEP + CW // 2 + 16}" y="{Y0 + CH + 26}" width="290" height="40"><div xmlns="http://www.w3.org/1999/xhtml" '
         f'class="fo fo-muted">forward: 확률 $t$로 가림</div></foreignObject>')
o.append(f'<foreignObject x="{X0 + 6 * STEP + CW // 2 + 14}" y="{Y0 + CH + 26}" width="246" height="40"><div xmlns="http://www.w3.org/1999/xhtml" '
         f'class="fo">reverse: $f_\\theta$가 채움</div></foreignObject>')
o.append('</svg>')
(W / "figures/masking.svg").write_text("\n".join(o), encoding="utf-8")
print("ok")
