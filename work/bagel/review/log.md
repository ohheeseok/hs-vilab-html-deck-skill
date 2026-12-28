# BAGEL — review log

Team: author codex (outline.md) · critic agy (critic.md) · verifier agy (verify.md; first run failed on context
size with the 30 MB PDF, re-run with page images of pp. 6–7, 10–11, 13–19, 31, 34 plus paper.txt) · researcher
agy (research.md → research_verified.md, checked by Claude at arXiv API, GitHub raw, HF raw README).

## Critic

| id | verdict | answer |
|---|---|---|
| C1 | partly | Emergence moves earlier and gets more time, but it stays after the model: Fig. 7(c)(d) compares VAE vs VAE+ViT and its shading is the CT stage, so the audience needs tokens and stages first. Method shrinks from 8 slides to 6 (5+6 merged into the animation and one token slide; 12 folded into 11). |
| C2 | adopt | Terms defined where first used: ViT tokens (meaning, SigLIP2) vs VAE latent (pixels, FLUX) and Rectified Flow in one line on the token slide before experts; hard routing and MoE vs MoT on the animation beat that introduces them; PT/CT spelled out on the stage slide; CFG dropped from the screen; rewriter defined on the GenEval line. |
| C3 | adopt | Animation beat 0 is the design BAGEL argues against: External Diffuser, LLM → a few latent tokens → separate diffusion model (the bottleneck, §2.1). Then one sequence, MoT routing, shared attention, the clean-VAE/ViT rule. Old slide 6 merged. |
| C4 | adopt, changed | Fig. 7 becomes the representative toggle: a fixed common token axis (85 % points, PT/CT boundary) with four states, one panel at a time at projector size. Fig. 9 becomes a toggle by checkpoint (1.5T/2.5T/3.5T/4.5T) with the input column fixed. Fig. 15 stays static (budget 3 of 4). Fig. 8 is cut: Fig. 9 carries the checkpoint story, and the paper calls Fig. 8's later change small ("a small quality improvement after 3.0T"). |
| C5 | adopt | "확인 필요" notes become "논문에 없음". 2.5T (Table 3 PT) vs ~3T (Fig. 7 shading, §6 "resolution increase at 3T") goes on the Fig. 7 slide as a fact and into discussion. |
| C6 | adopt | Fig. 12 leaves the editing slide (it is thinking-on, the bars are thinking-off). Thinking slide shows Overall for RISE (6.1 → 11.9) and KRIS (56.21 → 60.18) and keeps KRIS Logical (52.54 → 48.12) as the counter-example, labelled. |
| C7 | adopt | Closing gets ≥ 3 min: limits 1 min, discussion 2 min. |
| C8 | partly | "Four categories, three named" stays only as one line of a card (it is a real inconsistency, small). Added: GPT-4o is both a compared model (78.9 on IntelligentBench) and the judge; no paired-only vs interleaved ablation; the 2.5T/3T boundary and the CT changes (resolution, interleaved share, context, timestep shift) all at once. Cost card: 14B total weights, three token sets per image in training. GPU-hours "unmeasured" kept as a question, not a claim. |
| C9 | adopt | Table 3 cut to the rows the argument needs; Table 1 kept as a compact table; slide 17 message single. |
| C10 | adopt | Titles name the topic in Korean with terms in English; ≤ 26 chars. |
| C11 | adopt | "interleaved 생성(비디오/웹)"; "DeepSeek-R1 예시"; thinking mode named once as "thinking(Self-CoT)" then "thinking". |
| C12 | adopt | TL;DR contributions as cards; toggles and full-width diagrams break the split runs. |

## Verifier

| id | verdict | answer |
|---|---|---|
| V1 | adopt | The Fig. 7 axis shows both: Table 3's PT/CT split at 2.5T and Fig. 7's shading / §6 text at ~3T, labelled as two sources. Into discussion. |
| V2 | adopt | Each 85 % point names its curve: GenEval 0.68T on "+ Rewriter"; "Original" stays ~42–44 until ~3T and jumps after (curve reading); GEdit 2.64T and IntelligentBench 3.61T on VAE+ViT. The Original jump at the CT boundary goes into discussion: the stage change moves generation too. |
| V3 | adopt | "16 %": the paper does not say relative or absolute, nor how ViT was removed (curve gap ≈ 17 points at 4.5–5T, curve reading). "15 → 45" is the authors' rounding of the curve. |
| V4 | adopt | "all trainable parameters of Qwen2.5 duplicated". |
| V5, V6 | adopt | "논문에 thinking·rewriter 사용 여부 없음" on Fig. 8/9 slides (short, in the caption). |
| V7 | adopt | Code link kept, provenance external (research_verified R2). |
| V8 | adopt | TL;DR: "reach 85 % of their best earlier"; MoT credited to [40, 66]. |
| V9 | adopt | Beat wording: ViT carries the meaning of a preceding image too; later tokens see earlier text and the clean VAE/ViT of earlier images, never their noised VAE. |
| V10 | adopt | Two experts both initialised from Qwen2.5, weights separate, attention computed together. |
| V11 | adopt | Three token sets are the training-time set for interleaved image–text generation; Fig. 15(b) multi-image uses noisy VAE (diffusion forcing). Drop probabilities applied during training to enable CFG at inference. |
| V12 | adopt | Fig. 9 states describe rows separately; the gown row attempts a back view early but loses the stripes/sleeves until 3.5T. |
| V13 | adopt | Overall up (RISE 6.1 → 11.9, KRIS 56.21 → 60.18), logical sub-scores flat or down (1.2 → 1.2; LP 52.54 → 48.12). |
| V14 | adopt | Failure crop keeps all four models' columns of Fig. 17, or the message names only what is shown. |
| V15 | adopt | Summary says "생성(+Rewriter)"; CT change list includes timestep shift 1.0 → 4.0; ledger "use" only where the slide shows the asset. |

## Research (research_verified.md)

Used, external: R2 code licence, R3 checkpoint 7B active / 14B total (also in the paper), R4 IntelligentBench not released
(EVAL.md "TBD") — a discussion fact: the benchmark the main claim rests on cannot be re-run. R5 Wei et al.
definition (model size axis) vs BAGEL's axis (training tokens of one run). R6 Schaeffer et al.: metric choice can
make emergence; the paper itself raises and dismisses this on p. 14 ("albeit unlikely"). R7 MoT [40] one line on the
background slide. R8–R10 follow-ups: one line on the ending or discussion slide at most.

## Target structure (22 slides, 1200 s)

| # | section | slide | block / interaction |
|---|---|---|---|
| 1 | — | cover | Fig. 1 crop |
| 2 | summary | TL;DR | statement, lead + 3 cards |
| 3 | background | unified model의 세 설계 | groups 3 cols + callout question |
| 4 | background | 표준 벤치마크 밖의 능력 | Fig. 1 / Fig. 12 example + emerging definition preview |
| 5 | method | BAGEL 한 장 요약 (overview animation) | animation 5 beats (External Diffuser → one sequence → MoT routing → shared attention → clean VAE/ViT rule) |
| 6 | method | 이미지 한 장의 토큰 세 벌 | ViT vs VAE (+ Rectified Flow one line), three sets, Fig. 15(a) static redraw |
| 7 | method | Dense·MoE·MoT 비교 | Fig. 3 crop + conditions |
| 8 | method | 비디오·웹 interleaved data | Table 1 compact + Fig. 4 examples |
| 9 | method | reasoning-augmented data | 500k, three named + "four" note |
| 10 | method | 네 단계 학습과 PT→CT 변화 | Table 3 reduced; Fig. 5/6 one line each |
| 11 | analysis | emerging 정의와 측정 | definition, four tasks/metrics, IntelligentBench, judges |
| 12 | analysis | Fig. 7 네 과제 곡선 | **toggle 4 states, representative**; common axis with 85 % points, 2.5T vs 3T |
| 13 | analysis | ViT 토큰과 지능형 편집 | VAE vs VAE+ViT, 16 %, GEdit small effect |
| 14 | analysis | checkpoint별 지능형 편집 (Fig. 9) | **toggle 4 states 1.5T…4.5T**, input fixed |
| 15 | results | 이해와 생성 | table (Table 4 excerpt) + GenEval bars |
| 16 | results | 일반 편집과 IntelligentBench | GEdit table + IntelligentBench bars, answered subsets |
| 17 | results | thinking을 넣은 생성과 편집 | deltas + small table incl. sub-scores, one Fig. 13 case |
| 18 | results | world modeling 예 | Fig. 14 crop (navigation/rotation), short |
| 19 | closing | 한계와 실패 사례 | Fig. 17 crop |
| 20 | closing | 정리 | takeaways |
| 21 | closing | 토론 | 4 cards: CT confound + 2.5T/3T + Original jump; GPT-4o judge & compared, benchmark unreleased; emergence axis/metric (Wei vs Schaeffer, p. 14); cost (interpretation) |
| 22 | — | ending | links |

Interactive: 5, 12, 14 (3 of 4). Time: closing (19–21) ≥ 3 min.
