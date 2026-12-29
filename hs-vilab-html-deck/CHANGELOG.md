# Changelog

## 0.10.3 — 2026-12-29

**A ninth paper: MeanFlow** ("Mean Flows for One-step Generative Modeling", arXiv 2505.13447v1;
`work/meanflow`, 22 slides, 1225 s). The thread is the identity: instantaneous against average
velocity (the overview animation on slide 5), the MeanFlow Identity derived line by line, its time
derivative as a JVP, the regression target with stop-gradient, and Algorithms 1–2 as a stepper; then
the ablations, CFG inside the velocity field, ImageNet and CIFAR-10. codex drafted, revised and did
the Korean edit; agy critiqued, verified twice, researched and reviewed the captures twice; Claude
conducted. The deck passes QA at 1920x1080 and 1024x768.

**`delegate.py` takes the reasoning effort from the environment.** `HSDECK_CODEX_EFFORT` and
`HSDECK_AGY_EFFORT` (both default `high`, as before) join the two model variables; the effort was
fixed in the code, so a run could not ask for `medium`.

Left for the engine, found by the visual review: the short connector of the vertical `process`, the
weak contrast of the current step number, and the colour of math in chart titles.

## 0.10.2 — 2026-12-28

**Math on a dark spot of a light slide takes the text's colour.** Since 0.9.1 every inline formula on
a light slide was near-black, including those inside white labels: *z* and *z_t* on the blue boxes of
vlm-repgen 5, and the formula in the selected toggle of d1 12 and fk-steering 19 (2.15:1 on navy).
The selected toggle and any diagram label that sets its own `color:` now pass it on to their math.

`qa_render.py`'s contrast check read text nodes only, and math is an SVG without one, so it never saw
these. It now holds math in HTML to 4.5:1 against its background, and math in a diagram label to the
label's own colour; on the old styles it reports all three slides. The eight decks were rebuilt and
pass QA at 1920x1080 and 1024x768.

## 0.10.1 — 2026-12-28

**The diagram labels 0.10.0's size check caught are fixed.** Eleven slides in the seven earlier decks
drew their diagrams at 0.78–0.97 of their size, so 24 px labels came out at 18.8–23.4 px. The fonts
were left alone; each diagram now fits its place at full size or a little over:

- **Shorter drawings for the slides whose height is the limit** (overview animations): d1 8,
  fk-steering 5, self-flow-full 5 lose blank margin and slack between rows; in vlm-repgen 5 the VLM
  and generation rows move up beside the encoder.
- **Narrower drawings for split columns:** d1 4 and fk-steering 10 are redrawn to the column's width;
  fk-steering 9 and flow-grpo 11 crop their side margins (fk-steering 9's "증가량 0.6" now sits inside
  the plot).
- **A wider figure column** (`cols` 5:3 instead of 3:2) for the steppers of d1 11, rae 14 and repa 7.

No numbers, claims or script lines changed. All eight decks pass QA at 1920x1080 and 1024x768.

## 0.10.0 — 2026-12-27

**An eighth paper: BAGEL** ("Emerging Properties in Unified Multimodal Pretraining", arXiv
2505.14683v3; `work/bagel`, 22 slides, 1200 s). The thread is the emergence claim: what a unified
model's tokens and experts are (the three token sets of one image, MoT), how training runs from PT
to CT, then when each ability appears along one model's training tokens (Fig. 7) and at which
checkpoint intelligent editing works (Fig. 9). The discussion takes up what the curves cannot
separate: the paper's two boundaries (2.5T in Table 3, about 3T in Fig. 7) and the several settings
that change together at CT. codex drafted, revised and did the Korean edit; agy critiqued, verified
(outline and `deck.json`), researched and reviewed the captures twice; Claude conducted.

What the run changed in the skill:

- **Text inside an SVG is measured at the size it is drawn.** `qa_render.py`'s 24 px floor missed two
  cases: HTML in a diagram's `<foreignObject>` was not scaled with its SVG (28 px labels drawn at 15
  passed), and an SVG limited by its height was scaled by its box width instead of the smaller ratio.
- **`bars` fits a narrow column.** `width` sets the chart's own width, so its labels stay 24 px in a
  split column (a 1000-wide chart drew its axis at 17 px); `decimals` prints values as the paper
  does; ticks stay at least 80 units apart, so labels no longer run together.
- **`diagram` takes `height`,** as `figure` does: a strip under a toggle keeps its size instead of
  shrinking to the space left over.
- **A card can carry the 해석 label** (`"note": true`), as a list item can; the discussion's
  interpretation card had lost it.

The seven earlier decks rebuild to the same HTML. BAGEL passes QA at both viewports. **The stricter
size check now fails the seven earlier decks** on diagram labels it used to miss, 18.8–23.4 px on
eleven slides, not fixed yet: d1 4, 8, 11; fk-steering 5, 9, 10; flow-grpo 11; rae 14; repa 7;
self-flow-full 5; vlm-repgen 5.

## 0.9.1 — 2026-12-07

**A seventh paper: Flow-GRPO** ("Flow-GRPO: Training Flow Matching Models via Online RL", NeurIPS 2025,
arXiv 2505.05470; `work/flow-grpo`, 22 slides, 1200 s). The thread is how a flow model gets a policy
probability per step: GRPO's ratio and KL (Eq. 4–5), why the ODE sampler has neither, the
Fokker–Planck construction of a marginal-preserving SDE and its reverse-time, velocity-only form
(App. A, Eq. 7–8, 27), Euler–Maruyama's Gaussian step and the closed-form ratio and KL; Denoising
Reduction, the KL toggle (reward hacking per task) and the noise and group-size ablations follow.
The engine was unchanged: the 0.9.0 gates and checks held on a new paper, and no new kind of defect
reached the visual reviewer. Notes from the run:

- One toggle, one canvas: parts of a re-cut figure are scaled to the canvas width, not centred
  small (SKILL.md, figures). The round-1 triage had excused the margin by the parts' aspect; round 2
  showed the aspect explains height only.
- The research step again settled facts at the source: the code licence from the repository's
  LICENSE file, three follow-up papers from arXiv abstracts; numbers seen only in summaries (Dream,
  GPT-ImgEval, DiffusionNFT's "0.24") stayed off the slides.
- The Korean editor kept the length budget (79 rows, at most +8 characters).

**Math looks like the paper's.** Equations were set in Arev Sans (chosen in 0.4 to match the weight
of the sans stage text) and coloured navy in display, the text colour inline; the presenter found
them harder to read than the paper's own. Math is now set in Computer Modern — LaTeX's default, the
face the papers print (Flow-GRPO: CMMI, CMR, CMSY, CMEX) — and drawn near-black (`--color-math`,
#1A1A1A) on light slides, display and inline alike; on dark slides it keeps the text colour.
Computer Modern's x-height is 0.77 of Arev's; `MATH_SCALE` 1.30 matched it to the text but read too
large, so it is 1.15 (a little under the text's x-height, as in a paper) and display equations are
set at 40 px instead of 48 (`.equation`). The math cache version moved to 4, preflight checks amsmath instead of
arev, and the seven decks were rebuilt and re-checked at both viewports.

## 0.9.0 — 2026-12-01

**A sixth paper: an RL method for masked diffusion LLMs.** d1 ("d1: Scaling Reasoning in Diffusion
Large Language Models via Reinforcement Learning", arXiv 2504.12216; `work/d1`, 22 slides, 1200 s):
a 20-minute lab seminar whose thread is the log-probability estimator — why GRPO's token ratios and
sequence KL cannot be read off a masked dLLM, the mean-field and one-step estimates with random
prompt masking, diffu-GRPO (Eq. 4, Algorithm 1), and the μ and p_mask ablations (Fig. 5–6) as its
evidence; SFT and the results follow. codex drafted, revised and did the Korean edit; agy critiqued,
verified (outline and `deck.json`), researched and reviewed the captures twice; Claude conducted,
drew the overview animation (generation vs one-step scoring) and the Algorithm 1 stepper, and
checked the research against its sources — the GSM8K test file settled that the appendix marks a
wrong answer (d1's 5 on the bakery problem, gold 10) as correct and a right one as wrong.

What the run changed in the skill:

- **A stepper numbered from 1 is refused.** Steps count from 0; the Algorithm 1 SVG used
  `data-from-step` 1–3, so its last step — the inner loop, the point of the slide — never appeared,
  and no gate noticed (the visual reviewer did, P0). `build_deck.py` now refuses a
  `data-from-step` outside `0..steps−1`.
- **Content stays inside its split column.** Two tables side by side touched ("Sudoku코딩") without
  crossing the stage edge or overlapping a line box; `qa_render.py`'s spill check now also reports
  any element that leaves its own `.split` column.
- **"68.7 / 76.7 / 78.2" is a number cell.** A cell holding one row's 128 / 256 / 512 columns aligned
  left; the number-column test now takes numbers joined by " / ". A cell bold only in parts
  (`**22.1** / **16.7** / 9.5`) is no longer taken for a bold cell (its slashes turned navy), and
  bold inside a cell takes the best-value colour.
- **A callout after ruled groups** gets 24 px more air; it read as a fourth column.
- The five earlier decks rebuilt with the new engine and gates: no mechanical defects, no new
  spill warnings.

## 0.8.0 — 2026-11-27

**A fifth paper, the first one built on theory.** FK steering ("A General Framework for
Inference-time Scaling and Steering of Diffusion Models", ICML 2025, arXiv 2501.06848;
`work/fk-steering`, 21 slides, 1200 s): a 20-minute lab seminar whose thread is the Feynman-Kac
framework itself — the tilted target (Eq. 2), why importance sampling and best-of-n need many
samples, the FK path distribution (Eq. 3–4), the product condition that makes the last marginal the
target (Eq. 5), SMC weights and Algorithm 1, then the three choices (proposal, potential,
intermediate reward) with IS, TDS and SVDD as special cases; the experiments are read as evidence
for those choices. codex drafted, revised and did the Korean edit; agy critiqued, verified (outline
and `deck.json`), researched and reviewed the captures twice; Claude conducted and drew the
overview animation and the potential toggle.

What the run changed in the skill:

- **Script length is a build gate.** The first script ran 7.8 characters a second — about 31 minutes
  for a 20-minute talk — while every slide's `time` added up; nothing flagged it (the references
  pointed to a `make_script_docx.py` that does not exist). `build_deck.py` now refuses a Korean
  script outside 3.0–5.5 characters (no spaces) a second; the five decks so far run 3.8–5.0.
- **Brackets stay with their math.** "…다시 뽑지 않는다($\mathrm{ESS}_t<k/2$)" left ")"
  alone on the next line; `md()` now keeps an opening "(" and closing ")" "]" (and the Korean after
  them) in one unbreakable span with the math.
- **"2.4초" is a number.** The number-column test now accepts 초, 배, ms and s after the value, so time
  columns align right like the others.
- **A compare inside a split** gets a 48 px gap instead of the slide-level 96 px, which had squeezed
  each column of a half-width compare into four-line strips.
- Docs: the gate and the string-literal rule for `lib.node` keys (`qa-checklist.md`); research,
  verifier and Korean-editor notes from this run (`narrative-roles.md`); the overview as a worked
  example and rule 13 (copies need a link, a used marker leaves, lines under nodes) in
  `animation.md`; the FK interactions and the re-laid Fig. 7 in `interaction-rules.md`; the script
  budget in `narrative-rules.md`.
- The four earlier decks rebuilt with the new engine and gates: no mechanical defects.

## 0.7.0 — 2026-11-26

**The Korean editor no longer needs another skill.** Until now step 7 told the conductor to run
`<anti-slop>/scripts/scan_slop.py` and to hand codex the `heeseok-korean-anti-slop` skill's own
files — the one place where "this skill calls no other skill" was not true.

- `scripts/scan_slop.py`: the scanner from heeseok-korean-anti-slop 1.3.0, copied unchanged with a
  provenance note at the top (same output as the original on the Integral deck; MIT, same author,
  recorded in `NOTICE`).
- `references/korean-style.md` is now the editor's whole rulebook. Part A is this skill's own rules
  from four decks — none of which the scanner caught: no coined labels ("통제 비교", "지움/남음",
  "공유의 몫"), say who does what ("VLM이 조건을 줄 때"), summary and discussion items as sentences
  with their facts on the slide, `reveals` that say what is seen, the same words in the picture and
  the beat text, slide references that follow inserted slides, "약" only on curve readings, U+00A0
  for pairs. Part B condenses anti-slop 1.3.0's rules for decks (the eight presentation patterns,
  L1–L3, technical explanation) with its rule IDs kept, and says how to update from a new release.
- `kref/` is now the deck text, the scanner's hits and `korean-style.md`.
- `SKILL.md`, `narrative-rules.md`, `narrative-roles.md`, `README.md`: point to the bundled files.

## 0.6.0 — 2026-11-26

**A fourth paper, with the overview planned from the start.** Integral ("Let Vision-Language Models
Generate Images through Their Representations", arXiv 2611.31237; `work/vlm-repgen`, 21 slides,
1200 s): a 20-minute lab seminar whose thread is the paper's central claim — sharing the visual
representation between understanding and generation helps generative learning beyond what
reconstruction quality explains — followed through its controlled comparisons to what they rule out.
codex drafted and revised, agy critiqued, verified (outline and `deck.json`), researched and
reviewed the captures twice; codex did the Korean edit; Claude conducted.

The deck
- 5: overview animation — a VLM with a separate VAE latent and a generation expert at every layer
  (Fig. 5a and Sec. 3.2's BAGEL), the latent swapped for AF's shared token z, the links thinned to
  every fourth layer (Block-wise MoT), two questions. The brief asked codex for its slot and beats;
  the critic turned the draft's "empty stage plus one arrow per press" into a change of shape.
- 15 (signature): a four-state toggle over Fig. 6a, 6b, 10a, 7 — one axis, each state saying what
  changed and which explanation it aims at. 16: a table of the alternative explanations and whether
  each comparison removes them. Both reviewers found the same point: under text-only LLM conditioning
  the AF latent already beats FLUX.1-VAE under VLM conditioning, so part of the gain may come from the
  latent itself — the first discussion question.
- External, checked at the source: WISE-Verified is judged by Qwen3.5-35B-A3B, the backbone's family
  (benchmark README); GenEval 2's authors consider GenEval saturated (abstract); code and checkpoint
  links from the model card. Three related-work summaries were not opened and not used.
- The critic struck a discussion point resting on two losses that are the same up to a factor
  (RMS-normalised MSE = 2(1 − cos)); the second verification caught synthesis merging GPT-4o-Image
  and GPT-4o, a baseline family miscounted, and a text value written as a curve reading.

Engine
- Table columns: a range (`256–512`, `48–64`), a bound (`≤ 512`) and a `B` suffix (`9.8B`) count as
  numbers and align right (Table 7's step, resolution and GPU columns had aligned left).
- A measurement stays with its unit: `54.9 ms`, `32.2 dB`, `19.0 GiB`, `387.6 TFLOPs`.
- Image-tab toggles: the media column takes its content's height, so the caption sits under a short
  figure instead of at the foot of the slide; `valign: center` now centres a toggle as it does a split.
  Checked by rebuilding Self-Flow with the new engine (both viewports clean, tall tabs unchanged).
- A caption right after a table sits 16 px under it, not 40 px (or 32 px in a split column).

Docs
- `handoff-narrative.md`: the brief template is now the Integral brief — it asks for the overview's
  slot, beats and `reveals`, lists `animation` among the blocks, and ends on an `ending` slide.
- `animation.md`: Integral as a worked example (its SVG is written by `make_overview_integral.py`);
  beat 0 is the design the paper argues against, built from its own words with the source in the
  caption; a counting label changes with what it counts; a link's label sits beside the link; a
  two-line SVG label is two foreignObjects (the build escapes markup).
- `interaction-rules.md`, `narrative-roles.md`, `block-vocabulary.md`: the Integral run's lessons.

## 0.5.0 — 2026-11-26

**Overview animations.** A diagram drawn as a function of time — `render(t)` sets every moving
attribute from t alone, adapted from a handover that analysed a paper project page's SVG explainers —
paced by the clicker: the slide opens still on beat 0, each next key plays one beat (≤ 2.0 s) and
stops, a key during a beat finishes it, previous jumps back, **M** turns motion off on the spot.
Designed with codex (engine and storyboard) and agy (critique), blind to each other
(`work/rae/review/anim/`); codex then reviewed the code (13 findings, 12 taken, 1 rejected).

RAE (`work/rae`, now 22 slides, 1200 s): the text-only "two beliefs" slide became two animations —
SD-VAE's latent becoming RAE's (Fig. 2 redrawn: the 2×2 patch becomes a token, the 256 tokens
stretch 16 → 768 channels, the two questions drop onto the pipeline), then reconstruction and
generation on RAE with the width, schedule shift, decoder noise augmentation and DDT head placed
where they act. Fig. 2 moved there from the RAE slide. No gFID in the overview (the ladder keeps it).

REPA (`work/repa`, now 22 slides, 1200 s): one overview added before the diagnosis slides, from a
second codex/agy round (`work/repa/review/anim/log.md`) — vanilla SiT as one bar of 28 blocks; the
same image, clean, through a frozen DINOv2-B and the input mismatch marked; the bar splits after
block 8 and an alignment line rises from it (training only); two questions. The authors' "later
layers learn details" stays a hypothesis for the discussion slide, not a fact in the picture. The
method stepper now opens on both paths (5 → 4 steps), its later blocks sit on one line with the
first and its inference veil is .62, not .88; two agy visual rounds (`visual_anim_triage_r*.md`). The
user's call: adding 1–2 slides for an overview is fine (`animation.md`, SKILL.md step 6).

Self-Flow (`work/self-flow-full`, now 22 slides, 1200 s): one overview after the encoder-scaling
slide, from a third codex/agy round (`work/self-flow-full/review/anim/log.md`) — REPA-style alignment
first, then the external encoder swapped for the model's EMA teacher with the alignment line
re-routed from the student's middle layer to the teacher's deep one, then the two inputs' noise
levels part; two questions. No "training only" label: App. A.3 evaluates the EMA copy. The related
work slide now asks what Fig. 2(a) answers; the teacher slide's notes attribute the "infer the
noisy tokens" explanation to the authors. Two agy visual rounds (`visual_anim_triage_r*.md`).
`animation.md` gains two rules: place the overview after the slide whose subject it takes apart,
and mark "training only" only where the paper says so.

Engine
- `animation` block: `figures/<name>.svg` (the finished picture: no script, PDF, overview grid) +
  `figures/<name>.anim.js` (`DeckAnim.define(name, (svg, lib) => ({beats, render}))`); beats share the
  stepper's `data-steps`, so the hash `#/n/k`, QA captures and PDF `expand` work unchanged. `side:
  "below"` puts one column per beat under a diagram that spans the slide.
- `lib`: `ramp`, `smooth`, `lerp`, `css`, `mix`, `along`, `set`, `node`, `fade` (opacity, and hidden at
  0 — the PDF check found a swapped-out label still in the text layer).
- A script that is missing, never defines, returns bad beats or throws in `render` gives the slide
  back as a static one (the SVG as drawn, every beat's text) instead of stalling the clicker.
- The overview grid keeps animations finished; a step past the end is clamped; M flips what is in
  effect (OS reduced motion included) and ignores key repeat; a number key moves a toggle's focus
  with its choice.
- Ids in an inlined animation SVG get a per-slide prefix (real `id` attributes and references to
  them only).

Gates and QA
- Build: ≤ 3 animations; one interaction per slide; 3–5 beats with titles; `reveals`, `print`,
  `provenance`; the script calls `DeckAnim.define(name)` and keeps no clock, reads no OS setting,
  listens for no input, writes no text, reaches no network (comments excluded); every `node("key")`
  is drawn in the SVG; one name, one pair of files.
- `qa_render.py`: every stop and the middle of every beat captured and measured
  (`sNN-beat<k>-mid.png`); a beat over 2.0 s fails; each stop and mid-beat time drawn after playing
  from 0 and after a jump must match (attributes compared in name order); an animation that did not
  bind fails.

Visual review (agy, two rounds on the captures, mid-beat frames included): 14 findings, then 3 new
ones from the fixes. Two of round 1's partial rejections were wrong and round 2 said why: the token
bars read as a dotted line because of their **height**, not their length (8 px high now; the 8 : 384
length ratio is the point and stays), and block names can swap in place **inside** the blocks as
well as under them. Lessons in `animation.md`: stagger a stack that grows and it reads as a funnel;
an arrowhead fading in with its line arrives before the line; a line that a later piece crosses is
cut into pieces so only the crossed piece fades (no seam).

Docs: `references/animation.md` (when, how it plays, files, writing one, techniques, QA);
`interaction-rules.md` (animation in the budget; "animation that plays by itself" stays out);
`block-vocabulary.md`, `qa-checklist.md`, SKILL.md; starter files in `assets/templates/`.

## 0.4.0 — 2026-11-25

Third paper: RAE (Diffusion Transformers with Representation Autoencoders, arXiv 2510.11690), a
20-minute, 21-slide seminar deck (`work/rae`) built on "two beliefs, refuted one at a time":
① semantic encoders cannot reconstruct, ② diffusion fails in high-dimensional latents. Signature
stepper: the gFID ladder as each fix is added (23.08 → 4.81 → 4.28 → 2.16, SD-VAE 7.13 drawn as
the baseline); Fig. 6a/6b as image tabs. Everything below was found by running it.

Process
- **The researcher was fenced off the web.** Given `--dir`, `delegate.py` appended "do not use the
  web" to every role, research included; the first research call answered "확인 못 함" five times.
  Research now always searches the web, and a folder is extra reading.
- A reviewer's correction of a curve reading was wrong again (Fig. 6a: it read a label's position
  as the point, 2.6 for ≈ 2.36). `narrative-roles.md`: corrections of curve readings are checked
  on the zoomed figure too.
- A reported ICLR acceptance could not be opened (OpenReview asked for a bot challenge) and was
  not used; two follow-ups by overlapping authors became discussion points.

Engine
- **Build gate: every stage character is in the bundled fonts** (fontTools; preflight reports it).
  ✓/✗ in a table fell back to Segoe UI Symbol and Noto Sans KR. Diagram SVG labels are checked too.
- **`^{sup}` in the inline syntax**: `DiT^{DH}-XL` renders as a superscript and never splits.
- A table column with `—` ("not reported") rows is still a number column (it aligned left beside a
  right-aligned gFID column).
- `valign: center` and statement slides centre with `safe center`: content taller than the body
  starts at the top instead of being pushed up under the title (slide 16, after Fig. 1 moved there).
- `build_deck.py`, `qa_render.py` print UTF-8 (Korean paths came out garbled on a cp949 console).

QA
- `overflow` now includes the side margins: a four-column table ran 94px into the right margin
  while staying on the stage, and passed. SVG children are left to the SVG viewport.
- PDF check: a text-shadow halo prints the same glyphs twice at one place; that copy is no longer
  reported as overlapping text.

Layout lessons (deck.json, not engine): two figures side by side at one `height` need split
columns in the ratio of their aspects, or one of them is held by its width; a tall figure in a
toggle is sized by its height, so the media column should be only as wide as the figure.

## 0.3.1 — 2026-11-24

- **Motion plays by default.** Opening the file with no address parameter used to follow the OS,
  and a presenter PC with Windows animation effects off showed no motion unless `?motion=1` was
  added. The build writes `meta.motion` (default `on`; `auto` follows the OS, `off` never
  animates) into `<html data-motion>`; `?motion=0|1|auto` in the address still wins.

## 0.3.0 — 2026-11-24

Second paper: REPA (ICLR 2025), a 20-minute, 21-slide seminar deck (`work/repa`) with a stepper,
two image-tab toggles and the full team. Everything below was found by running it.

Process
- **[0] asks the same four questions as hs-vilab-deck**: 발표 시간 / 자리·중심 줄기 / 언어 /
  작업 방식 (four boxes: codex draft, agy research, agy visual review, second round). The
  presenter is reused from the last deck, not asked.
- **codex could not read a Google Drive folder.** Its Windows read-only sandbox denied every file
  on the G: drive: the Korean edit came back "access denied", the revision could not open a
  figure. `delegate.py` now stages the read folder on the local temp disk for codex.
- A curve read by a reviewer was wrong again (Fig. 3: layers 6–24, not 4–24; layer 24 above
  vanilla). `narrative-roles.md` keeps the rule: range + "곡선 근거" until the conductor has looked.

Engine
- Cover credit: the asterisk was always printed as "* 공동 1저자"; in REPA it marks equal
  advising. `meta.paper.authorNote` says what it marks; the build refuses `*` without it.
- `valign: "center"` did nothing on a slide whose body is a `split` (the split stretched).
- Deltas share one grid: every value and label starts on the same line.
- A toggle readout without a panel keeps the tallest state's height (the note under it jumped).
- A stepper caption sits under the diagram. A figure given a `height` keeps it.
- A nested split uses a 40px gap. Line keeping: `Fig. 3`, `Table 4`, `FID 5.30`, `= 9.6`, and a
  number after inline math (`$k$ = 10개로`).
- PDF: a stepper with `print: "expand"` gets a page per step — the fully revealed page showed only
  REPA's last step, which greys out the training path.

QA (`qa_render.py`) — three defects it could not see
- a block whose content runs into the next block (a caption pushed under the caption below it);
- a diagram label running past its `<foreignObject>` (SVG was skipped);
- stepper steps after the first were never captured or measured.

Scripts: `deck_text.py` no longer crashes on a cp949 console; `apply_text_edits.py` keeps the
file's indent (the diff shows only edited strings); `extract_figures.py` no longer suggests a
PPT-only block.

## 0.2.0 — 2026-11-24

- **The HTML is the final version.** The build writes one self-contained `<slug>.html` (and
  `<slug>-script.html`) at the top of the work folder — fonts, styles, engine, figures inlined,
  large figures re-encoded as WebP (the 21-slide deck: 8.1 MB). `bundle_html.py`; `qa_render.py
  --html` runs QA on the delivered file.
- **PDF captions ran past the page** on five pages (image toggles): Chromium's paginated layout
  resolves a figure fitted with `max-height:100%` differently from the screen. `export_pdf.py`
  freezes every figure at its screen size before printing and then checks each page (overlapping
  lines, text crossing the progress bar, text beyond the edge); the check was confirmed to catch
  all five pages on a PDF printed without the freeze. The PDF is a render check, not a deliverable.
- **Ending slide**: `layout: "ending"` (감사합니다 / Q&A, presenter, signature, links); the build
  requires the deck to end on one.
- A one-section progress segment never shrinks below its label (a one-slide 정리와 토론 clipped).

## 0.1.0 — 2026-11-24

First end-to-end run: the Self-Flow paper as a 20-minute, 21-slide lab-seminar deck
(`work/self-flow-full`), with codex as author and Korean editor, agy as critic, verifier,
researcher and visual reviewer, Claude conducting.

Added
- `SKILL.md` and `references/` (narrative rules and roles, the codex brief, Korean editing,
  block vocabulary, interaction rules, design system on the stage, QA checklist).
- Blocks: `bullets`, `cards` (ruled columns, not boxes), `callout`, `equation` (display, tags,
  symbol key), `process`, `compare`, `figureNumbered`, `diagram`, `stepper`; toggles over paper
  figures (one image per state) and extra blocks beside the readout (`side`); figure `height`.
- Build gates: slide count = `meta.target_slides`; summed `time` within ±10% of the talk;
  `note` blocks ≤ max(2, ⌈content slides / 4⌉); stepper and image-toggle file checks.
- `deck/script.html`: the speaker script with per-slide time, running total, key sentence and
  toggle cues.
- `export_pdf.py`: vector PDF, one page per slide, toggle states expanded (6a–6d).
- `preflight.py`, `delegate.py` (codex/agy routing with fallback that is always reported),
  `extract_figures.py`, `deck_text.py`, `apply_text_edits.py` (from hs-vilab-deck, adapted).

Fixed — found by running the whole pipeline
- Tables right-aligned word columns: number columns now align right, word columns left
  (detected per column).
- An image toggle let its figure grow to the column width and push past the stage: the image now
  fits the remaining height.
- Four toggle buttons wrapped onto two lines: four or more states use compact buttons, labels
  never wrap.
- `extract_figures.py` crashed printing to a cp949 console.
- QA `collide`: overlapping text lines (or text and an image) anywhere on a slide. The first
  visual round found a caption overlap (P0) that the band check could not see; a figure beside a
  toggle readout no longer shrinks, so a tall column now spills (caught) instead of overlapping.
- A toggle with four or more states puts its buttons on a row across both columns, so the visual
  and the readout can take any ratio; with three or fewer the readout still starts at the top.
- Figures sit on their column's left edge (the mat wraps the image); `valign: "center"` for
  sparse slides; a Korean particle stays on the math before it; a count stays with its unit; `약 625M` and
  `no CFG` do not split.
- `delegate.py`: a brief with the paper inline exceeds the Windows command line for agy; long
  prompts are written into the read folder instead.

Process lessons, written into `references/narrative-roles.md`
- The verifier caught a result written as a win that the figure contradicts (a robotics task
  where the baseline led at 100K).
- Research must be checked at the source: a reported conference acceptance and a baseline number
  were not on the pages cited, a follow-up paper was real and became a discussion point.
- Two verifiers disagreed about a curve (a linear probe "reversing" in late layers); the figure,
  zoomed, showed neither was right. Claims that rest on reading a curve are checked by the
  conductor on the figure.
- The Korean editor merged 표현 (representation, the concept) into "feature"; seven rows were
  rejected. Review the editor's table before applying it.

## Sample stage (before 0.1.0)

Engine, cover, toggle, bars, table, deltas, panels, dark statement slides, motion, HSU signature
from the official vector, two agy visual rounds on a 6-slide sample (`work/self-flow`, removed
from the repo after 0.4.0; the full Self-Flow run is `work/self-flow-full`).
