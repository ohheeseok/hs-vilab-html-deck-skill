"""Draw figures/overview_bagel.svg — the finished picture (beat 4) of the BAGEL overview.

Built on Fig. 2 (two experts, shared multi-modal self-attention) and Fig. 15(a) / Sec. 2.3 (what a
later token may see); beat 0 is the External Diffuser design of Sec. 2.1 (no figure draws it).
One interleaved training sample: text, image 1 (noised VAE, clean VAE, ViT), text, image 2 (noised
VAE, being generated). Token counts per group are illustrative.

Storyboard (overview_bagel.anim.js):
0  External Diffuser (Sec. 2.1): LLM/VLM -> a few condition tokens -> separate diffusion model.
1  One sequence (Sec. 2.1-2.2): the two-module pipeline leaves; text and image tokens appear in
   one row (text, noised VAE, clean VAE, ViT, text, noised VAE).
2  MoT hard routing (Sec. 2.4, Fig. 2): two expert columns; text and ViT tokens go to the Und.
   expert, VAE tokens to the Gen. expert.
3  Shared attention (Sec. 2, Fig. 2): one self-attention bar joins the two experts' QKV and feeds
   both FFNs, in every layer.
4  What a later token sees (Sec. 2.3, Fig. 15a): later text / image 2 attend to image 1's clean VAE
   and ViT; image 1's noised VAE is not seen (dimmed, crossed).
"""
from pathlib import Path

W = Path(__file__).resolve().parents[1]
OUT = W / "figures/overview_bagel.svg"

UND = "var(--hs-blue)"
GEN = "var(--color-accent)"
GREY = "var(--hs-grey-70)"
TS, STEP, GG = 40, 50, 34          # token size, pitch, gap between groups
ROW_Y = 380

GROUPS = [("텍스트", 3, "text"), ("noised VAE", 3, "noised"), ("clean VAE", 3, "clean"),
          ("ViT", 3, "vit"), ("텍스트", 2, "text"), ("noised VAE", 3, "noised")]


# The slide draws this 1700-wide picture about 0.83x (its height is the limit, with the beat row
# under it), so labels are set at 30 / 34 px to land at 24 px or more on stage.
FS = {"fo-h": 34, "fo-box": 34}


def fo(x, y, w, text, cls="fo", h=40, anim=None, hidden=False):
    a = f' data-anim="{anim}"' if anim else ""
    if hidden:
        a += ' opacity="0" visibility="hidden"'
    size = max([FS[c] for c in cls.split() if c in FS] or [30])
    y, h = y - 4, h + 8                                   # same centre, room for the larger line
    return (f'<foreignObject{a} x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h}">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" class="{cls}" style="font-size:{size}px">{text}</div></foreignObject>')


# token positions
x = 370
gpos = []                          # (x0, x1, kind, [token x])
for name, n, kind in GROUPS:
    xs = [x + i * STEP for i in range(n)]
    gpos.append((x, xs[-1] + TS, kind, xs))
    x = xs[-1] + TS + GG


def token(tx, kind):
    if kind == "text":
        return f'<rect x="{tx}" y="{ROW_Y}" width="{TS}" height="{TS}" rx="6" fill="var(--color-surface)" stroke="{UND}" stroke-width="3"/>'
    if kind == "vit":
        return f'<rect x="{tx}" y="{ROW_Y}" width="{TS}" height="{TS}" rx="6" fill="{UND}" stroke="{UND}" stroke-width="3"/>'
    if kind == "clean":
        return f'<rect x="{tx}" y="{ROW_Y}" width="{TS}" height="{TS}" rx="6" fill="{GEN}" stroke="{GEN}" stroke-width="3"/>'
    return (f'<rect x="{tx}" y="{ROW_Y}" width="{TS}" height="{TS}" rx="6" fill="var(--hs-sky-blue-10)" '
            f'stroke="{GEN}" stroke-width="3" stroke-dasharray="7 5"/>')


o = ['<svg class="diagram" viewBox="0 20 1700 600" xmlns="http://www.w3.org/2000/svg" role="img" '
     'aria-labelledby="obg-title obg-desc">',
     '<title id="obg-title">External Diffuser에서 BAGEL의 한 시퀀스로: MoT routing, 공유 self-attention, 앞 이미지 참조 '
     '(Sec. 2.1, Fig. 2, Fig. 15(a)를 바탕으로 다시 그림)</title>',
     '<desc id="obg-desc">처음 화면: LLM 또는 VLM이 소수의 조건 토큰을 만들어 별도의 diffusion 모델에 넘기는 External Diffuser. '
     'BAGEL은 텍스트, 앞 이미지의 noised VAE·clean VAE·ViT, 텍스트, 생성 중인 이미지의 noised VAE를 한 시퀀스에 놓는다. '
     '텍스트와 ViT 토큰은 Und. expert, VAE 토큰은 Gen. expert가 처리하고(hard routing), 두 expert의 QKV는 층마다 한 '
     'self-attention으로 합쳐진 뒤 각자의 FFN으로 간다. 뒤의 텍스트와 이미지 2는 이미지 1의 clean VAE와 ViT를 보고, '
     '이미지 1의 noised VAE는 보지 않는다. 토큰 개수는 설명용이다.</desc>',
     '<defs><marker id="obg-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
     '<path d="M0 0L10 5L0 10z" fill="var(--color-text-heading)"/></marker>'
     '<marker id="obg-arr-acc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
     '<path d="M0 0L10 5L0 10z" fill="var(--color-accent)"/></marker></defs>',
     '<!-- finished picture = beat 4; overview_bagel.anim.js starts it from beat 0 (External Diffuser). -->']

# ---- beat 0: External Diffuser (leaves at beat 1) ----
d = ['<g data-anim="diffuser" opacity="0" visibility="hidden">',
     fo(90, 190, 220, "텍스트·이미지", "fo fo-c fo-muted"),
     f'<path d="M300 210H360" stroke="{GREY}" stroke-width="3" marker-end="url(#obg-arr)"/>',
     f'<rect x="370" y="140" width="380" height="140" rx="14" fill="var(--hs-grey-06)" stroke="{GREY}" stroke-width="3"/>',
     fo(370, 190, 380, "LLM / VLM", "fo fo-box"),
     f'<path d="M750 210H812" stroke="{GREY}" stroke-width="3" marker-end="url(#obg-arr)"/>']
for i in range(4):
    d.append(f'<rect x="822" y="{150 + i * 32}" width="26" height="26" rx="4" fill="var(--hs-grey-40)"/>')
d += [fo(700, 92, 270, "소수의 조건 토큰", "fo fo-c"),
      f'<path d="M858 210H920" stroke="{GREY}" stroke-width="3" marker-end="url(#obg-arr)"/>',
      f'<rect x="930" y="140" width="380" height="140" rx="14" fill="var(--hs-grey-06)" stroke="{GREY}" stroke-width="3"/>',
      fo(930, 190, 380, "외부 diffusion 모델", "fo fo-box"),
      f'<path d="M1310 210H1370" stroke="{GREY}" stroke-width="3" marker-end="url(#obg-arr)"/>',
      fo(1380, 190, 120, "이미지", "fo fo-muted"),
      fo(380, 310, 940, "두 모듈 사이로는 소수의 조건 토큰만 넘어간다 (Sec. 2.1)", "fo fo-c fo-muted"),
      '</g>']
o += d

# ---- beat 2: expert columns and routing lines ----
COL = {"und": (330, 830), "gen": (870, 1370)}
QKV_Y, FFN_Y, BH = 250, 90, 50
cols = ['<g data-anim="experts">']
for k, (x0, x1) in COL.items():
    c = UND if k == "und" else GEN
    cols.append(f'<rect x="{x0}" y="{QKV_Y}" width="{x1 - x0}" height="{BH}" rx="10" fill="var(--color-surface)" stroke="{c}" stroke-width="3"/>')
    cols.append(fo(x0, QKV_Y + 5, x1 - x0, "QKV", "fo fo-c"))
# the expert titles sit just over the QKV on beat 2 and rise to the top on beat 3 (a 175 px gap stood
# between them and the QKV while the FFN and attention were still hidden; visual review round 2)
cols.append('<g data-anim="titles">')
cols.append(fo(330, 30, 500, "Und. expert · 텍스트, ViT", "fo fo-c fo-h"))
cols.append(fo(870, 30, 500, "Gen. expert · VAE", "fo fo-c fo-h"))
cols.append('</g>')
# routing: one line per token group, from the group's centre to its expert's QKV (17 single lines
# crossed 30-odd times in an 80 px band and read as a tangle; visual review round 1)
land = {"und": [], "gen": []}
for gi, (gx0, gx1, kind, xs) in enumerate(gpos):
    land["und" if kind in ("text", "vit") else "gen"].append(gi)
for k, gis in land.items():
    x0, x1 = COL[k]
    c = UND if k == "und" else GEN
    for j, gi in enumerate(gis):
        gx0, gx1 = gpos[gi][0], gpos[gi][1]
        lx = x0 + (x1 - x0) * (j + 1) / (len(gis) + 1)
        cols.append(f'<path d="M{(gx0 + gx1) / 2:.0f} {ROW_Y - 4}L{lx:.0f} {QKV_Y + BH}" stroke="{c}" stroke-width="5" '
                    f'stroke-linecap="round" fill="none"/>')
cols.append('</g>')
o += cols

# ---- beat 3: shared self-attention ----
att = ['<g data-anim="attn">',
       f'<rect x="330" y="170" width="1040" height="50" rx="10" fill="var(--hs-sky-blue-10)" stroke="var(--color-text-heading)" stroke-width="3"/>',
       fo(330, 175, 1040, "공유 self-attention · 층마다 모든 토큰이 함께", "fo fo-c fo-h")]
# the FFN boxes come in with the shared attention: on beat 2 they floated above the QKV with no arrow
for k, (x0, x1) in COL.items():
    c = UND if k == "und" else GEN
    att.append(f'<rect x="{x0}" y="{FFN_Y}" width="{x1 - x0}" height="{BH}" rx="10" fill="var(--color-surface)" stroke="{c}" stroke-width="3"/>')
    att.append(fo(x0, FFN_Y + 5, x1 - x0, "FFN", "fo fo-c"))
for x0, x1 in COL.values():
    xm = (x0 + x1) / 2
    att.append(f'<path d="M{xm:.0f} {QKV_Y}V226" stroke="var(--color-text-heading)" stroke-width="3" marker-end="url(#obg-arr)"/>')
    att.append(f'<path d="M{xm:.0f} 170V146" stroke="var(--color-text-heading)" stroke-width="3" marker-end="url(#obg-arr)"/>')
att.append('</g>')
o += att

# ---- beat 1: the token row (drawn after the lines so tokens sit on top) ----
seq = ['<g data-anim="seq">']
for gi, (x0, x1, kind, xs) in enumerate(gpos):
    grp_attr = ' data-anim="old-noised"' if gi == 1 else ""
    seq.append(f'<g{grp_attr}{" opacity=" + chr(34) + "0.4" + chr(34) if gi == 1 else ""}>')
    seq += [token(tx, kind) for tx in xs]
    seq.append('</g>')
    seq.append(fo((x0 + x1) / 2 - 87, ROW_Y + 48, 174, GROUPS[gi][0], "fo fo-c"))
# image brackets
for (a, b), lab in (((gpos[1][0], gpos[3][1]), "이미지 1"), ((gpos[5][0], gpos[5][1]), "이미지 2")):
    seq.append(f'<path d="M{a} 470V480H{b}V470" stroke="var(--color-border-control)" stroke-width="3" fill="none"/>')
    seq.append(fo((a + b) / 2 - 90, 484, 180, lab, "fo fo-c fo-muted"))
seq.append('</g>')
o += seq

# ---- beat 4: what a later token sees ----
g2x0, g2x1 = gpos[1][0], gpos[1][1]
tgt = (gpos[2][1] + gpos[3][0]) / 2            # between clean VAE and ViT of image 1
src = (gpos[4][0] + gpos[5][1]) / 2            # under the later text and image 2
see = ['<g data-anim="see">',
       f'<rect x="{gpos[2][0] - 8}" y="{ROW_Y - 8}" width="{gpos[3][1] - gpos[2][0] + 16}" height="{476 - ROW_Y + 8}" rx="10" '
       f'fill="none" stroke="{GEN}" stroke-width="4"/>',
       f'<path d="M{g2x0 + 10} {ROW_Y - 6}L{g2x1 - 10} {ROW_Y + TS + 6}M{g2x1 - 10} {ROW_Y - 6}L{g2x0 + 10} {ROW_Y + TS + 6}" '
       f'stroke="var(--color-warm)" stroke-width="5"/>',
       f'<path d="M{src:.0f} 536C{src:.0f} 612 {tgt:.0f} 612 {tgt:.0f} 484" stroke="{GEN}" stroke-width="4" fill="none" '
       f'marker-end="url(#obg-arr-acc)"/>',
       fo(1290, 532, 410, "뒤 토큰이 보는 앞 이미지", "fo fo-h"),
       fo(1290, 576, 410, "clean VAE · ViT", "fo"),
       '</g>']
o += see
o.append("</svg>")
OUT.write_text("\n".join(o), encoding="utf-8")
print("wrote", OUT, [(g[0], g[1]) for g in gpos])
