"""Draw figures/overview_d1.svg — the finished picture (beat 4) of the generation-vs-scoring animation.

Redrawn from Fig. 2 (p. 4) with App. D's decoding: illustrative 8 prompt tokens and 16 completion
tokens, blocks of 8, two tokens unmasked per step (the paper: blocks of 32, 2 per step, N/2 steps).
Row A: generation (iterative unmasking). Row B: scoring (q' + all-mask completion, one f_theta call),
bars = per-token log-probability estimates (illustrative heights), two prompt-mask patterns.
"""
from pathlib import Path

W = Path(__file__).resolve().parents[1]
OUT = W / "figures/overview_d1.svg"

CELL, STEP = 44, 50
PX = 230                      # prompt x
CX = 660                      # completion x
NP, NC = 8, 16
YA, YB = 112, 292             # row tops
FBOX_Y = 362                  # f_theta box
BASE = 548                    # bars baseline
PM1 = [2, 5]                  # masked prompt tokens, update 1 (p_mask = 0.15 -> ~1.2 of 8)
PM2 = [0, 6]                  # update 2
H1 = [62, 88, 40, 75, 96, 54, 70, 30, 84, 66, 92, 48, 58, 80, 36, 72]
H2 = [70, 80, 52, 66, 90, 60, 58, 42, 78, 72, 86, 40, 64, 74, 46, 62]

P_FILL, P_LINE = "var(--hs-blue-10)", "var(--hs-blue)"
C_FILL = "var(--hs-sky-blue-30)"
M_FILL = "var(--hs-grey-70)"
LINE = "var(--color-text-heading)"


def fo(x, y, w, text, cls="fo", h=40, anim=None, hidden=False):
    a = f' data-anim="{anim}"' if anim else ""
    v = ' opacity="0" visibility="hidden"' if hidden else ""
    return (f'<foreignObject{a}{v} x="{x}" y="{y}" width="{w}" height="{h}">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" class="{cls}">{text}</div></foreignObject>')


def cell(x, y, fill, line=None):
    s = f' stroke="{line}" stroke-width="2"' if line else ""
    return f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="6" fill="{fill}"{s}/>'


def cx(i):
    return CX + i * STEP


def px(i):
    return PX + i * STEP


o = []
o.append('<svg class="diagram" viewBox="0 50 1480 510" xmlns="http://www.w3.org/2000/svg" role="img" '
         'aria-labelledby="od1-title od1-desc">')
o.append('<title id="od1-title">응답 생성과 one-step 채점 (Fig. 2를 바탕으로 다시 그림)</title>')
o.append('<desc id="od1-desc">위 줄: 프롬프트 q 뒤에 전부 마스크인 completion을 두고, 반복 unmasking으로 '
         '한 스텝에 두 칸씩 채워 응답 o를 만든다(f_θ 여러 번). 아래 줄: 같은 o를 채점할 때는 completion을 '
         '다시 전부 가리고 프롬프트 일부를 가린 q′를 넣어 f_θ를 한 번 불러 모든 위치의 log-probability를 '
         '동시에 읽는다. 내부 업데이트마다 프롬프트의 가린 위치가 달라지고 추정값도 달라진다. 토큰 수와 막대 '
         '높이는 설명용이다.</desc>')
o.append('<!-- finished picture = beat 4; overview_d1.anim.js starts it from beat 0 (row A all mask, row B '
         'absent). Elements the script moves carry data-anim. -->')

# row labels
o.append(fo(20, YA + 2, 190, "생성", "fo fo-h"))
o.append(fo(PX, YA - 52, NP * STEP - 6, "프롬프트 $q$", "fo fo-c fo-muted"))
o.append(fo(CX, YA - 52, NC * STEP - 6, "completion → 응답 $o$", "fo fo-c fo-muted"))

# row A: prompt + completion (finished: tokens), overlays per step
for i in range(NP):
    o.append(cell(px(i), YA, P_FILL, P_LINE))
for i in range(NC):
    o.append(cell(cx(i), YA, C_FILL))
o.append(f'<path d="M{cx(8) - 3} {YA - 8}V{YA + CELL + 8}" stroke="{LINE}" stroke-width="3" fill="none"/>')
for s in range(8):                              # step s unmasks the two most confident cells of its block
    blk = 0 if s < 4 else 8
    k = s % 4
    pair = [blk + [1, 5, 2, 6][k], blk + [3, 0, 7, 4][k]]
    rects = "".join(f'<rect x="{cx(i)}" y="{YA}" width="{CELL}" height="{CELL}" rx="6" fill="{M_FILL}"/>'
                    for i in pair)
    o.append(f'<g data-anim="s{s + 1}" opacity="0" visibility="hidden">{rects}</g>')
o.append(fo(CX, YA + CELL + 12, NC * STEP - 6,
            "블록 순서로 한 스텝에 두 칸 · $f_\\theta$ 8회", "fo fo-c", anim="lab-gen"))

# row B (appears in beat 2)
AX = cx(13) - 3                                  # o -> row B arrow, clear of the block divider
QX = px(4) - 3                                   # q -> q' arrow
b = ['<g data-anim="rowB">', fo(20, YB + 2, 190, "채점", "fo fo-h")]
for x, y0 in ((AX, YA + CELL + 56), (QX, YA + CELL + 14)):
    b.append(f'<path d="M{x} {y0}V{YB - 14}" stroke="{LINE}" stroke-width="3" fill="none"/>')
    b.append(f'<path d="M{x - 10} {YB - 26}L{x} {YB - 10}L{x + 10} {YB - 26}" stroke="{LINE}" '
             f'stroke-width="3" fill="none"/>')
b.append(fo(AX - 434, YA + CELL + 66, 420, "저장한 $o$를 다시 전부 가림", "fo fo-r fo-muted"))
b.append(fo(QX + 14, YA + CELL + 40, 220, "일부만 가림", "fo fo-muted"))
for i in range(NP):
    b.append(cell(px(i), YB, P_FILL, P_LINE))
for i in range(NC):
    b.append(cell(cx(i), YB, M_FILL))
b.append('</g>')
o += b
for key, idx, vis in (("pm1", PM1, False), ("pm2", PM2, True)):
    rects = "".join(f'<rect x="{px(i)}" y="{YB}" width="{CELL}" height="{CELL}" rx="6" fill="{M_FILL}"/>'
                    for i in idx)
    v = "" if vis else ' opacity="0" visibility="hidden"'
    o.append(f'<g data-anim="{key}"{v}>{rects}</g>')
o.append(fo(PX, YB + CELL + 12, NP * STEP - 6, "업데이트 1의 $q'$", "fo fo-c", anim="it1", hidden=True))
o.append(fo(PX, YB + CELL + 12, NP * STEP - 6, "업데이트 2의 $q'$", "fo fo-c", anim="it2"))
o.append('<g data-anim="fbox">'
         f'<rect x="{CX - 4}" y="{FBOX_Y}" width="{NC * STEP + 2}" height="56" rx="10" fill="var(--color-bg)" '
         f'stroke="{LINE}" stroke-width="3"/>'
         + fo(CX, FBOX_Y + 8, NC * STEP - 6, "$f_\\theta$ 1회: 모든 위치를 동시에", "fo fo-box")
         + f'<path d="M{CX - 4} {BASE}H{CX + NC * STEP - 2}" stroke="var(--color-border-control)" '
           'stroke-width="3" fill="none"/></g>')

# bars (log-prob estimates), two patterns
o.append(fo(20, BASE - 58, 600, "위치별 $\\log f_\\theta(o^k\\mid q'\\oplus\\texttt{mask}\\cdots)$",
            "fo fo-muted", anim="lab-lp"))
for key, hs, vis in (("bars1", H1, False), ("bars2", H2, True)):
    rects = "".join(f'<rect x="{cx(i) + 6}" y="{BASE - h}" width="{CELL - 12}" height="{h}" fill="var(--hs-sky-blue)"/>'
                    for i, h in enumerate(hs))
    v = "" if vis else ' opacity="0" visibility="hidden"'
    o.append(f'<g data-anim="{key}"{v}>{rects}</g>')
o.append("</svg>")
OUT.write_text("\n".join(o), encoding="utf-8")
print("wrote", OUT)
