"""Draw figures/overview_flow.svg — the finished picture (beat 3) of the ODE vs SDE overview.

A concept diagram built on Fig. 2 and Sec. 4 (not a redraw of Fig. 2): one illustrative 1-D state
over 10 denoising steps. Left: the ODE path from one start (re-run lands on the same path), four SDE
paths from the same start, one step enlarged as a Gaussian. Right: a group of G = 4 rollouts for
"A photo of four cups" (each from its own initial noise, App. C.3) with the GenEval counting reward
1 - |N - 4| / 4 (Sec. 5.1) and the group-normalised advantage (Eq. 4). Cup counts are illustrative.
"""
import math
from pathlib import Path

W = Path(__file__).resolve().parents[1]
OUT = W / "figures/overview_flow.svg"

X0, DX, K = 150, 92, 10            # step k at x = X0 + k*DX, k = 0 (t = 1, noise) .. 10 (t = 0, image)
YS = 300                           # shared start
LINE = "var(--color-text-heading)"


def xk(k):
    return X0 + k * DX


def ode_y(k):
    return YS - 70 * math.sin(k / K * math.pi / 2)


# illustrative SDE offsets per step (fixed numbers, larger early, shrinking toward t = 0)
JIT = [
    [0, -34, -58, -70, -88, -100, -108, -112, -116, -118, -120],
    [0, -10, -6, -24, -36, -40, -48, -52, -55, -57, -58],
    [0, 22, 30, 52, 60, 74, 82, 88, 92, 94, 95],
    [0, 30, 64, 84, 110, 128, 142, 150, 156, 160, 162],
]
GK = 4                             # the enlarged step: from k = 3 to k = 4 on path 2 (index 1)
GP = 1


def sde_pts(j):
    return [(xk(k), ode_y(k) + JIT[j][k]) for k in range(K + 1)]


def poly(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def fo(x, y, w, text, cls="fo", h=40, anim=None):
    a = f' data-anim="{anim}"' if anim else ""
    if anim == "lab-rerun":
        a += ' opacity="0" visibility="hidden"'
    return (f'<foreignObject{a} x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" class="{cls}">{text}</div></foreignObject>')


o = ['<svg class="diagram" viewBox="0 0 1600 560" xmlns="http://www.w3.org/2000/svg" role="img" '
     'aria-labelledby="ofl-title ofl-desc">',
     '<title id="ofl-title">ODE 경로, SDE 경로, 한 스텝의 가우시안, 그룹 advantage (Fig. 2와 Sec. 4를 바탕으로 한 개념도)</title>',
     '<desc id="ofl-desc">왼쪽: 노이즈(t = 1)에서 이미지(t = 0)까지 10스텝. ODE는 같은 시작점에서 다시 돌려도 같은 경로 하나를 '
     '지난다. SDE는 같은 시작점에서 스텝마다 가우시안 노이즈가 더해져 경로 네 개로 갈라진다. 한 스텝을 확대하면 다음 상태는 '
     '평균과 폭이 정해진 가우시안이고, 뽑힌 점의 밀도를 계산할 수 있다. 오른쪽: "A photo of four cups"에 대해 각자 다른 초기 '
     '노이즈로 만든 이미지 네 장, 컵 수 3, 4, 4, 2, GenEval 개수 보상 0.75, 1, 1, 0.5, 그룹 안에서 평균을 빼고 표준편차로 '
     '나눈 advantage −0.30, +0.90, +0.90, −1.51. 경로 모양과 컵 수는 설명용이다.</desc>',
     '<!-- finished picture = beat 3; overview_flow.anim.js starts it from beat 0 (the ODE path only). -->']

# axis: steps
o.append(f'<path d="M{xk(0)} 500H{xk(K)}" stroke="var(--color-border-control)" stroke-width="3" fill="none"/>')
for k in range(K + 1):
    o.append(f'<path d="M{xk(k)} 492V508" stroke="var(--color-border-control)" stroke-width="3"/>')
o.append(fo(xk(0) - 90, 512, 180, "$t=1$ 노이즈", "fo fo-c fo-muted"))
o.append(fo(xk(K) - 90, 512, 180, "$t=0$ 이미지", "fo fo-c fo-muted"))
o.append(fo(xk(3), 512, xk(7) - xk(3), "디노이징 10스텝 →", "fo fo-c fo-muted"))

# ODE path + re-run
ode = [(xk(k), ode_y(k)) for k in range(K + 1)]
o.append(f'<path data-anim="ode" d="{poly(ode)}" stroke="var(--hs-grey-70)" stroke-width="5" fill="none"/>')
o.append(f'<path data-anim="ode2" d="{poly(ode)}" stroke="var(--color-text-heading)" stroke-width="4" '
         f'stroke-dasharray="14 10" fill="none" opacity="0" visibility="hidden"/>')
o.append(fo(xk(3), ode_y(3) - 64, 360, "다시 돌려도 같은 경로", "fo fo-muted", anim="lab-rerun"))
o.append(fo(xk(K) + 18, ode_y(K) - 20, 200, "ODE", "fo fo-muted", anim="lab-ode"))

# SDE paths (drawn under the nodes)
for j in range(4):
    o.append(f'<path data-anim="sde{j + 1}" d="{poly(sde_pts(j))}" stroke="var(--color-accent)" stroke-width="4" '
             f'fill="none"/>')
o.append(fo(xk(K) + 18, sde_pts(3)[-1][1] - 20, 200, "SDE", "fo", anim="lab-sde"))
o.append(f'<circle cx="{xk(0)}" cy="{YS}" r="11" fill="{LINE}"/>')
o.append(fo(xk(0) - 120, YS - 96, 240, "같은 시작점", "fo fo-c"))

# Gaussian at step GK on path GP: bell bulging right of the step line, mean where the drift lands
px, py = sde_pts(GP)[GK]
mx, my = xk(GK), ode_y(GK) + JIT[GP][GK - 1] - 4       # mean: previous offset carried by the drift
sd = 30
bell = []
for i in range(41):
    y = my - 3 * sd + i * (6 * sd / 40)
    bell.append((mx + 90 * math.exp(-0.5 * ((y - my) / sd) ** 2), y))
g = ['<g data-anim="gauss">',
     f'<path d="M{mx} {my - 3 * sd - 10}V{my + 3 * sd + 10}" stroke="{LINE}" stroke-width="3" fill="none"/>',
     f'<path d="{poly(bell)}" stroke="var(--color-warm)" stroke-width="4" fill="none"/>',
     f'<path d="M{mx} {my}H{mx + 90}" stroke="var(--color-warm)" stroke-width="3" stroke-dasharray="6 6" fill="none"/>',
     f'<circle cx="{px:.1f}" cy="{py:.1f}" r="10" fill="var(--color-warm)" stroke="{LINE}" stroke-width="3"/>',
     f'<path d="M{mx + 50} {my - 1.1 * sd:.0f}L{mx + 120} 60" stroke="var(--color-warm)" stroke-width="3" fill="none"/>',
     fo(mx + 128, 2, 360, "다음 상태의 분포: 가우시안", "fo"),
     fo(mx + 128, 40, 360, "뽑힌 점의 밀도 → 확률비", "fo fo-muted"),
     '</g>']
o += g

# group panel
GX, GY = 1210, 40
grp = [f'<g data-anim="grp">',
       f'<rect x="{GX - 20}" y="{GY}" width="400" height="470" rx="14" fill="var(--hs-grey-06)" '
       f'stroke="var(--color-border-control)" stroke-width="3"/>',
       fo(GX, GY + 10, 360, "“A photo of four cups”", "fo fo-h"),
       fo(GX, GY + 54, 360, "$G=4$, 각자 다른 초기 노이즈", "fo fo-muted"),
       fo(GX + 170, GY + 100, 90, "보상", "fo fo-c fo-muted"),
       fo(GX + 270, GY + 100, 100, "$\\hat A$", "fo fo-c fo-muted")]
cups = [3, 4, 4, 2]
rew = ["0.75", "1.00", "1.00", "0.50"]
adv = ["−0.30", "+0.90", "+0.90", "−1.51"]
for i in range(4):
    y = GY + 156 + i * 74
    icons = "".join(f'<rect x="{GX + 6 + c * 38}" y="{y + 6}" width="28" height="30" rx="5" fill="var(--hs-sky-blue-30)" '
                    f'stroke="var(--color-accent)" stroke-width="2"/>' for c in range(cups[i]))
    grp.append(icons)
    grp.append(fo(GX + 170, y, 90, rew[i], "fo fo-c"))
    col = "fo fo-c fo-h"
    grp.append(fo(GX + 270, y, 100, adv[i], col))
grp.append('</g>')
o += grp
o.append("</svg>")
OUT.write_text("\n".join(o), encoding="utf-8")
print("wrote", OUT)
