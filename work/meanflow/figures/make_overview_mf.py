"""Writes figures/overview_mf.svg (the finished picture, last beat) for overview_mf.anim.js.

Usage: python make_overview_mf.py figures/overview_mf.svg
One trajectory of the marginal flow, drawn from Fig. 3 (left) and Fig. 2 (right): noise eps at
tau = 1 on the left, data x at tau = 0 on the right, so generation reads left to right. The curve is a
cubic Bezier in s = 1 - tau, so its derivative at s = 0 is 3(P1 - P0) and one Euler step of length 1
ends exactly at P0 + 3(P1 - P0). The curve bends one way only, so it stays below
its tangent at eps. Shape illustrative, geometry exact.
The gap between the two ends is (t-r)^2 du/dt: Eq. 6 multiplied by (t-r)."""
import sys

out = sys.argv[1]
NS = 'xmlns="http://www.w3.org/1999/xhtml"'
HIDE = 'opacity="0" visibility="hidden" '
P0, P1, P2, P3 = (150, 340), (570, 250), (1100, 150), (1440, 352)
XH = tuple(P0[i] + 3 * (P1[i] - P0[i]) for i in (0, 1))          # Euler end
N = 8                                                            # small steps in beat 0


def short(a, b, d):
    """b moved d towards a, so an arrow head stops at the rim of the dot."""
    L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
    return tuple(b[i] - (b[i] - a[i]) * d / L for i in (0, 1))


def B(s):
    a, b, c, d = (1 - s) ** 3, 3 * s * (1 - s) ** 2, 3 * s * s * (1 - s), s ** 3
    return tuple(a * P0[i] + b * P1[i] + c * P2[i] + d * P3[i] for i in (0, 1))


def dB(s):
    return tuple(3 * ((1 - s) ** 2 * (P1[i] - P0[i]) + 2 * s * (1 - s) * (P2[i] - P1[i]) + s * s * (P3[i] - P2[i]))
                 for i in (0, 1))


def fo(x, y, w, h, cls, text, attrs="", style=""):
    st = f' style="{style}"' if style else ""
    return (f'<foreignObject {attrs}x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h}">'
            f'<div {NS} class="{cls}"{st}>{text}</div></foreignObject>')


BLUE, HEAD, GREY = "var(--color-accent)", "var(--color-text-heading)", "var(--color-text-muted)"
WARM = "var(--color-warm)"
XE, CE = short(P0, XH, 14), short(P0, P3, 16)
p = []
p.append('<defs>' + "".join(
    f'<marker id="mf-{n}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">'
    f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for n, c in (("g", GREY), ("b", BLUE), ("w", WARM))) + '</defs>')
# time axis words
p.append(fo(P0[0] - 100, 412, 260, 40, "fo fo-muted", "$t=1$, 노이즈"))
p.append(fo(P3[0] - 100, 412, 260, 40, "fo fo-muted", "$t=0$, 데이터"))
p.append(fo(620, 412, 460, 40, "fo fo-c fo-muted", "생성 방향 →"))
# the trajectory
p.append(f'<path data-anim="curve" d="M{P0[0]} {P0[1]}C{P1[0]} {P1[1]} {P2[0]} {P2[1]} {P3[0]} {P3[1]}" '
         f'stroke="var(--hs-grey-40)" stroke-width="5" fill="none"/>')
# beat 0: eight small steps along the tangents
small = []
for k in range(N):
    s = k / N
    (x, y), (dx, dy) = B(s), dB(s)
    small.append(f'<path d="M{x:.1f} {y:.1f}L{x + dx / N:.1f} {y + dy / N:.1f}" stroke="{GREY}" stroke-width="4" '
                 f'fill="none" marker-end="url(#mf-g)"/>')
    if k:
        small.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{GREY}"/>')
p.append(f'<g data-anim="small" {HIDE}>{"".join(small)}</g>')
p.append(fo(560, 172, 420, 40, "fo fo-h", "작은 step마다 $v$ 계산", attrs=f'data-anim="lab-small" {HIDE}'))
# beat 1: one Euler step along the tangent at eps
p.append(f'<path data-anim="euler" d="M{P0[0]} {P0[1]}L{XE[0]:.1f} {XE[1]:.1f}" stroke="{GREY}" stroke-width="4" '
         f'stroke-dasharray="14 9" fill="none" marker-end="url(#mf-g)"/>')
p.append(f'<circle data-anim="xhat" cx="{XH[0]}" cy="{XH[1]}" r="12" fill="var(--color-bg)" stroke="{GREY}" stroke-width="4"/>')
p.append(fo(640, 128, 400, 40, "fo fo-h", "순간 속도 $-(t-r)\\,v$", attrs='data-anim="lab-v" ', style="color:var(--color-text-muted)"))
p.append(fo(XH[0] + 26, XH[1] - 24, 240, 40, "fo", "Euler 도착점", attrs='data-anim="lab-xhat" '))
# beat 2: the average velocity, chord from eps to z_r; r slides 1 -> 0
p.append(f'<path data-anim="chord" d="M{P0[0]} {P0[1]}L{CE[0]:.1f} {CE[1]:.1f}" stroke="{BLUE}" stroke-width="6" fill="none" '
         f'marker-end="url(#mf-b)"/>')
p.append(f'<circle data-anim="zr" cx="{P3[0]}" cy="{P3[1]}" r="12" fill="{BLUE}"/>')
p.append(fo(640, 352, 400, 40, "fo fo-h", "평균 속도 $-(t-r)\\,u$", attrs='data-anim="lab-u" '))
p.append(fo(0, 0, 60, 40, "fo fo-c fo-h", "$z_r$", attrs=f'data-anim="lab-zr" {HIDE}'))
# beat 3: the gap is the correction term
p.append(f'<path data-anim="gap" d="M{XH[0]} {XH[1] + 16}L{P3[0]} {P3[1] - 18}" stroke="{WARM}" stroke-width="5" fill="none" '
         f'marker-end="url(#mf-w)"/>')
p.append(fo(1450, 172, 240, 70, "fo fo-h", "$(t-r)^2\\,\\dfrac{du}{dt}$", attrs='data-anim="lab-gap" '))
# end points on top
p.append(f'<circle cx="{P0[0]}" cy="{P0[1]}" r="14" fill="{HEAD}"/>')
p.append(fo(P0[0] - 130, P0[1] - 24, 104, 44, "fo fo-r fo-h", "$z_1=\\epsilon$"))
p.append(f'<circle data-anim="x0" cx="{P3[0]}" cy="{P3[1]}" r="14" fill="{HEAD}"/>')
p.append(fo(P3[0] + 26, P3[1] - 24, 200, 44, "fo fo-h", "$z_0$"))

svg = (f'<svg class="diagram" viewBox="0 28 1696 428" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="mf-t mf-d">\n'
       f'<title id="mf-t">곡선 경로 위의 순간 속도와 평균 속도 (Fig. 3 왼쪽을 바탕으로 다시 그림)</title>\n'
       f'<desc id="mf-d">노이즈 z_1에서 데이터 z_0까지 휘어진 경로. 순간 속도로 한 번에 이동하면 경로를 벗어난 점에 도착하고, '
       f'평균 속도로 이동하면 z_0에 도착한다. 두 도착점의 차이는 (t-r)^2 du/dt다. 경로의 모양은 설명용이다.</desc>\n'
       + "\n".join(p) + "\n</svg>\n")
open(out, "w", encoding="utf-8", newline="\n").write(svg)
print("ok", XH)
