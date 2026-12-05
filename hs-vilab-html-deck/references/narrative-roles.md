# Narrative roles — who writes, who checks

A draft checked by its author passes the checks its author already had in mind. Stage [1] is a
small team: one author, reviewers who did not write it and do not see each other's findings, and
the current AI as conductor. (Adapted from hs-vilab-deck; the delegates differ.)

| role | does | reads | writes | filled by |
|---|---|---|---|---|
| **Author** | outline, then one revision | `brief.md` (paper inline) | `outline.md`, `outline_v2.md` | **codex** (`delegate.py text`) |
| **Critic** | structure and craft: does this become a good talk for this room? | `outline.md`, `references/narrative-rules.md`, paper | `review/critic.md` | **agy** (`delegate.py review`) |
| **Verifier** | truth: every claim, number, figure reference, condition — in the paper, where it says | `outline.md` then `deck.json`, `paper.pdf` | `review/verify.md`, `review/verify2.md` | **agy**, a separate call blind to the critic |
| **Researcher** | what the paper cannot say: follow-up work, claims about other papers, code release | `questions` drawn from the draft | `review/research.md` | **agy** with web |
| **Korean editor** | Korean prose after synthesis (plain Korean) | `review/deck_text.md` + `references/korean-style.md` + the bundled scanner's hits | `review/korean.md` (table) | **codex**, or a subagent given the same files |
| **Visual reviewer** | what only the eye sees on the captures | `qa/` + rules | `review/visual*.md` | **agy** |
| **Conductor** | dispatches, answers every finding, synthesises `deck.json`, builds, fixes | all | `review/log.md`, `deck.json` | the current AI |

A missing CLI: `delegate.py` falls back to the other one, and with neither installed the role runs
as a subagent with only that role's inputs. Name every fallback in the delivery.

## The loop

1. **Draft** — codex writes `outline.md` from `brief.md` (`handoff-narrative.md`).
2. **Review, in parallel and blind** — critic and verifier get the draft and the paper, not each
   other. The researcher runs alongside on 3–6 specific questions taken from the draft.
3. **Check the research at its source.** Open every external fact you mean to use on its page and
   write `review/research_verified.md`: the fact, the URL, what disagreed. Only that file feeds a
   slide; mark it `external` on the slide and in the script.
   *Self-Flow run*: agy reported a conference acceptance that the arXiv page does not carry and a
   baseline FID not on the abstract page — both dropped. Its follow-up paper was real and became
   a discussion point.
   *RAE run*: the first research call came back "확인 못 함" five times — given `--dir`,
   `delegate.py` had told it not to use the web; research now always gets the web. A reported
   ICLR acceptance could not be opened (OpenReview asked for a bot challenge, which is not ours to
   pass), so the cover says arXiv. Two follow-ups by overlapping authors went to the discussion:
   at text-to-image scale the wide head and the noisy decoder stopped helping, and RAE needed a
   second model for guidance.
   *Integral run*: the research ran alongside the draft, from questions taken from the paper alone
   (code, the backbone's config, the baselines' own papers, the benchmarks). Its useful find was
   about a benchmark, not the paper: WISE-Verified is judged by Qwen3.5-35B-A3B, the same family as
   Integral's backbone (the benchmark's README) — a limit and a discussion line, marked external.
   Three one-line summaries of related papers were not opened and not used.
   *FK run* (a theory paper): the first answer came back cut off at question 5 of 6 — re-ask the
   missing questions in a second call rather than guess. The useful find was a textbook, not a
   paper: Naesseth et al. §2.2.2 resamples when the ESS falls *below* N/2, the opposite of what the
   paper's App. C.3 prints; the PDF was searched locally to quote the section. It became a
   discussion point marked external.
4. **Answer every finding** in `review/log.md`: accepted, partly, rejected — and why. Put the
   target structure (slide list) at the end of the log.
5. **Revise once** — codex gets: the brief's task and constraints, `# Revision` ("apply every
   accepted finding; list what you did not apply under `## Not applied` with the reason"), its own
   draft, the log, the critic's and verifier's full text, the verified research, the paper.
6. **Gate** (SKILL.md 1b) the revision, then **synthesise** `deck.json` yourself.
7. **Korean editor** → apply its table with `apply_text_edits.py` (a row that changes a number is
   refused).
8. **Verifier again, on `deck.json`** — synthesis and editing are where a number or a claim drifts.
9. Build, QA, **visual reviewer**, fix, repeat once (round 2 checks round 1's fixes and the new
   regressions they caused).

## What each reviewer is told

Each prompt names the folder it may read and says "do not create or edit files; print the result".
Ask for numbered findings with severity (`must` / `should`), the slide, and the paper location.

**Critic** — not the author; judge the talk for this room: titles introduce rather than conclude;
one message per slide; TL;DR second; a seminar ends on discussion points found in the paper
(inconsistencies between sections, unmeasured claims, a metric both tuned on and reported, a
missing ablation); the leading thread carries the middle; method slides carry the paper's concrete
facts; no two slides say the same thing; time per slide; block choice and legibility at 1024×768;
whether each interaction reveals more than a static slide; what a strong deck would have that this
one lacks. *Integral run*: it struck a discussion point that set the paper's "cosine-distance" loss
against the appendix's RMS-normalised MSE — the two are the same up to a factor of 2 — and asked
for the deck's spine to be organised by the alternative explanation each controlled comparison
rules out; that became a table slide ("지운 설명과 남은 설명").

**Verifier** — not the author; every claim, number, comparison and causal link, with page and
location; recompute every Δ; flag numbers without their condition (benchmark, setting, model size,
step, CFG) and results stated more generally than the paper states them; check the figure ledger
covers every main-body figure and table. *Self-Flow run*: it caught a robotics task where the
baseline actually led at 100K, written as a win. *Integral run*, on `deck.json`: synthesis had
merged two rows the paper keeps apart (GPT-4o-Image in Table 3, GPT-4o in Table 4), folded BAGEL
into the wrong baseline family (Sec. 3.2 lists six, not five), and written a value from the text
(0.18) with the "약" of a curve reading. Give the verifier the deck, not only the outline.
*FK run*, on the outline: it recomputed the spacing of Fig. 2's FLOPs axis (0.30 per doubling of k)
and showed the axis labelled ×10^14 is read as log10 — confirmed on the zoomed figure, it moved the
figure from "use" to "cut" with that reason. On `deck.json` it caught that the SSD-LM toxicity
classifiers were fine-tuned on x̂_t, not on noisy x_t (App. B.2), and that a schedule ending in t = 0
contradicted the slide saying Algorithm 1 never resamples at t = 0.

**A finding that rests on reading a curve is checked by you, on the figure, zoomed.** In the
Self-Flow run the first verifier said a linear probe reversed in late layers and the second said
it reversed at two layers; the figure, enlarged, showed Self-Flow above at every layer. The slide
had already been written from the first claim. When two reviewers disagree, or a claim says a
result "reverses", crop the figure and look before you write.
It happened again on REPA: the outline said "all layers 4–24" and "layers 20–24 match vanilla"; the
zoomed Fig. 3 has points from layer 6, and at layer 24 REPA is above vanilla again. Any claim taken
from a curve is written with its range and marked "곡선 근거" until you have looked.
And on RAE, in the second verification of `deck.json`: the verifier "corrected" an alt text from
DiT^DH-L ≈ 2.4 to ≈ 2.6 on Fig. 6a. Zoomed, the point sits below the 2.5 gridline (≈ 2.36); the
verifier had read the label, which is printed above its point. A reviewer's correction of a curve
reading is a claim like any other: look before you apply it.
On FK the verifier corrected the reading of a sample grid (Fig. 3) and was half right: the baseline
had failed the colours rather than swapped them, but the yellow bird it said was missing from the
third row is there. A picture's content is checked on the zoomed crop like a curve.

**Korean editor** — see `korean-style.md`. FK run: given the paper as well (`kref/paper.txt`, so it can tell
what a compressed phrase stands for), codex returned 112 rows, and most on-screen rows got longer —
every actor and object spelled out. Applied as written they would have overflowed three slides.
The conductor keeps the edit's direction and its length budget: a slide line stays a slide line.

d1 run: told the length budget in the prompt (a slide line stays as long or shorter; notes too),
codex returned 90 rows and all but one were the same length or shorter. Rejected rows were the ones
that dropped a particle or an actor to get there ("오차는 재지 않았다" — who did not measure what).

**Research and the appendix** — d1 run: the researcher could not settle a GSM8K answer from search
snippets (5 and 10 both quoted); the dataset's own file on GitHub did (test split, `#### 10`), and that
turned a qualitative appendix example into a discussion point: the paper marks d1's wrong answer
green and diffu-GRPO's right one red. When a slide leans on an example's correctness, check the
answer at the dataset, not in the paper's colours. The verifier also misread bar colours once
(Fig. 4, GSM8K 512): the conductor reads the zoomed figure before adopting a reading.

**Visual reviewer** — see `qa-checklist.md` § visual.
