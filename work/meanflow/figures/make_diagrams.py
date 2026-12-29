"""Writes the static diagrams and the Algorithm 1-2 stepper of the MeanFlow deck.

  mean1d.svg   v(tau) = 2 tau: area under v over [0.2, 0.8] = rectangle of height u = 1 (illustrative)
  jvp.svg      the Jacobian [d_z u, d_r u, d_t u] times the tangent (v, 0, 1) (Eq. 7-8)
  alg.svg      Algorithm 1-2 lines beside the equations they compute (stepper, steps 0-3)
Usage: python make_diagrams.py  (writes beside itself)"""
from pathlib import Path

D = Path(__file__).resolve().parent
NS = 'xmlns="http://www.w3.org/1999/xhtml"'
BLUE, HEAD, GREY, WARM = "var(--color-accent)", "var(--color-text-heading)", "var(--color-text-muted)", "var(--color-warm)"


def fo(x, y, w, h, cls, text, attrs="", style=""):
    st = f' style="{style}"' if style else ""
    return (f'<foreignObject {attrs}x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}">'
            f'<div {NS} class="{cls}"{st}>{text}</div></foreignObject>')


def save(name, vb, title, desc, parts):
    k = name.split(".")[0]
    (D / name).write_text(
        f'<svg class="diagram" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{k}-t {k}-d">\n'
        f'<title id="{k}-t">{title}</title>\n<desc id="{k}-d">{desc}</desc>\n' + "\n".join(parts) + "\n</svg>\n",
        encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- mean1d
X = lambda tau: 90 + 600 * tau
Y = lambda v: 420 - 180 * v
r, t = 0.2, 0.8
p = [f'<path d="M{X(r)} {Y(0)}L{X(r)} {Y(2*r)}L{X(t)} {Y(2*t)}L{X(t)} {Y(0)}Z" fill="var(--hs-grey-15)"/>',
     f'<path d="M{X(0)} {Y(1)}H{X(r)}" stroke="{GREY}" stroke-width="2" stroke-dasharray="7 6" fill="none"/>',
     f'<rect x="{X(r)}" y="{Y(1)}" width="{X(t)-X(r)}" height="{Y(0)-Y(1)}" fill="{BLUE}" fill-opacity="0.16" stroke="{BLUE}" stroke-width="4"/>',
     f'<path d="M{X(0)} {Y(0)}L{X(1)} {Y(2)}" stroke="{GREY}" stroke-width="5" fill="none"/>',
     f'<path d="M{X(t)} {Y(2*t)}V{Y(1)}" stroke="{GREY}" stroke-width="3" stroke-dasharray="9 6" fill="none"/>',
     fo(X(.5) - 90, Y(.42) - 20, 180, 40, "fo fo-c", "넓이 0.6"),
     f'<path d="M{X(0)} 40V{Y(0)}H{X(1)+30}" stroke="{HEAD}" stroke-width="3" fill="none"/>',
     fo(X(1) - 190, 34, 160, 40, "fo fo-r", "$v(\\tau)=2\\tau$"),
     fo(X(.5) - 170, Y(1) - 50, 160, 44, "fo fo-h", "$u=1$"),
     fo(20, Y(1) - 20, 56, 40, "fo fo-r fo-muted", "1"), fo(20, Y(2) - 20, 56, 40, "fo fo-r fo-muted", "2"),
     fo(20, Y(0) - 20, 56, 40, "fo fo-r fo-muted", "0"),
     fo(X(r) - 80, Y(0) + 8, 160, 40, "fo fo-c", "$r=0.2$"), fo(X(t) - 80, Y(0) + 8, 160, 40, "fo fo-c", "$t=0.8$"),
     fo(X(1) + 34, Y(0) - 22, 40, 40, "fo", "$\\tau$"),
     f'<circle cx="{X(t)}" cy="{Y(1.6)}" r="10" fill="{GREY}"/>',
     fo(X(t) - 230, Y(1.6) - 26, 210, 40, "fo fo-r", "$v(t)=1.6$")]
save("mean1d.svg", "10 26 760 446", "1차원 예에서 순간 속도와 평균 속도 (설명용)",
     "순간 속도 v = 2τ의 그래프. r = 0.2에서 t = 0.8까지 아래 넓이는 0.6이고, 같은 폭에서 넓이가 같은 직사각형의 높이는 평균 속도 u = 1이다. 구간 끝의 순간 속도는 1.6이다.", p)

# ---------------------------------------------------------------- jvp
p = []
cols = [(30, 300, "$\\partial_z u$", "$z$ 방향", BLUE, "var(--hs-sky-blue-10)"), (340, 70, "$\\partial_r u$", "$r$", GREY, "var(--hs-grey-06)"),
        (420, 70, "$\\partial_t u$", "$t$", HEAD, "var(--hs-blue-10)")]
for x, w, lab, k, c, f in cols:
    dash = ' stroke-dasharray="8 6"' if k == "$r$" else ""
    p.append(f'<rect x="{x}" y="70" width="{w}" height="250" rx="6" fill="{f}" stroke="{c}" stroke-width="3"{dash}/>')
    p.append(fo(x - 10, 174, w + 20, 44, "fo fo-c fo-h", lab))
p.append(fo(500, 172, 40, 44, "fo fo-c fo-h", "×"))
for y, h, lab, c, f in ((40, 210, "$v$", BLUE, "var(--hs-sky-blue-10)"), (260, 52, "0", GREY, "var(--hs-grey-06)"), (322, 52, "1", HEAD, "var(--hs-blue-10)")):
    dash = ' stroke-dasharray="8 6"' if lab == "0" else ""
    p.append(f'<rect x="550" y="{y}" width="70" height="{h}" rx="6" fill="{f}" stroke="{c}" stroke-width="3"{dash}/>')
    p.append(fo(550, y + h / 2 - 22, 70, 44, "fo fo-c fo-h", lab))
p.append(fo(626, 172, 40, 44, "fo fo-c fo-h", "="))
p.append(f'<rect x="680" y="70" width="76" height="250" rx="6" fill="var(--color-bg)" stroke="{HEAD}" stroke-width="4"/>')
p.append(fo(672, 160, 92, 72, "fo fo-c fo-h", "$\\dfrac{du}{dt}$"))
p.append(fo(30, 326, 470, 40, "fo fo-c fo-muted", "Jacobian"))
p.append(fo(485, 380, 200, 40, "fo fo-c fo-muted", "tangent"))
save("jvp.svg", "14 30 760 396", "Jacobian과 tangent (v, 0, 1)의 곱",
     "u를 z, r, t로 미분한 세 묶음의 Jacobian에 tangent (v, 0, 1)을 곱하면 전미분 du/dt가 된다. r 방향은 0이라 빠지고 t 방향은 1이다.", p)

# ---------------------------------------------------------------- alg
GROUPS = [
    (0, 40, ["t, r = sample_t_r()", "e = randn_like(x)", "z = (1 - t) * x + t * e", "v = e - x"],
     ["", "", "$z_t=(1-t)\\,x+t\\,\\epsilon$", "$v_t=\\epsilon-x$"]),
    (1, 236, ["u, dudt = jvp(fn, (z, r, t), (v, 0, 1))"], ["$\\frac{du}{dt}=v_t\\,\\partial_z u_\\theta+\\partial_t u_\\theta$"]),
    (2, 312, ["u_tgt = v - (t - r) * dudt", "error = u - stopgrad(u_tgt)", "loss = metric(error)"],
     ["$u_{\\mathrm{tgt}}=v_t-(t-r)\\frac{du}{dt}$", "$\\|u_\\theta-\\mathrm{sg}(u_{\\mathrm{tgt}})\\|_2^2$"]),
    (3, 506, ["e = randn(x_shape)", "x = e - fn(e, r=0, t=1)"], ["", "$z_0=z_1-u_\\theta(z_1,0,1)$"]),
]
LH, W = 40, 1010
p = [fo(0, 0, 500, 36, "fo fo-muted", "Algorithm 1 학습"),
     fo(0, 466, 500, 36, "fo fo-muted", "Algorithm 2 1-step 생성", attrs='data-from-step="3" ')]
for k, y, code, eqs in GROUPS:
    h = LH * len(code) + 20
    g = [f'<rect x="2" y="{y}" width="{W-4}" height="{h}" rx="6" fill="var(--hs-grey-06)"/>' if k != 1 else
         f'<rect x="2" y="{y}" width="{W-4}" height="{h}" rx="6" fill="var(--hs-sky-blue-10)" stroke="{BLUE}" stroke-width="3"/>']
    for i, c in enumerate(code):
        g.append(fo(20, y + 10 + i * LH, 520, LH, "fo", c))
    # an equation sits on the code line that computes it; the loss spans the last two lines
    spots = {2: ((0, 1), (1, 2))}.get(k, tuple((i, 1) for i in range(len(eqs))))
    for (i, n), e in zip(spots, eqs):
        if e:
            g.append(fo(570, y + 10 + i * LH, W - 590, LH * n, "fo", e))
    p.append(f'<g data-from-step="{k}">' + "".join(g) + "</g>")
save("alg.svg", f"0 0 {W} 612", "Algorithm 1·2의 코드와 대응하는 식",
     "학습 코드의 네 줄은 보간 z_t와 조건부 속도 v_t, jvp 한 줄은 전미분 du/dt, 다음 세 줄은 회귀 목표와 손실에 대응한다. 생성 코드는 네트워크를 한 번 호출한다.", p)
print("ok")
