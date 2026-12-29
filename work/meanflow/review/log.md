# MeanFlow — review log

Team: author codex (gpt-6.3-astra, effort medium: outline.md) · critic agy (gemini-4-neon-high, effort high: critic.md) ·
verifier agy (same model, separate call: verify.md) · researcher agy (research.md → research_verified.md, checked by Claude).

## Critic

| id | verdict | answer |
|---|---|---|
| C1 | adopt | One convention for the deck: noise (t = 1) on the left, data (t = 0) on the right, generation left → right, so a generation arrow is −v or −u. Slide 4 says v_t = ε − x points toward noise. The Fig. 3 slide says its arrows point toward larger t (u itself). |
| C2 | adopt | Animation redesigned: beat 0 = curved path followed by many small steps (Flow Matching); 1 = one Euler step along the tangent misses; 2 = r slides from t = 1 to 0 and the chord starts as the tangent and ends on the data point; 3 = the gap between the two end points is (t−r)² du/dt (Eq. 6 × (t−r)). 75 s. |
| C3 | adopt | Fig. 3 toggle removed; the three right panels are one static strip. Definition and properties become two slides. |
| C4 | adopt | Fig. 1's five generated images on the cover, Fig. 5 (curated, said so) on its own short slide. Fig. 1's scatter is cut: its FID axis repeats Table 2. |
| C5 | adopt | Sufficiency (App. B.3) becomes the last line of the identity slide. The 1-D example moves to the definition slide as a picture (area = rectangle) and checks Eq. 6 in the script. JVP slide says the Jacobian is never built. |
| C6 | adopt | x, ε, t, r defined on slide 4; NFE on slide 3; no coined symbols (D u, u_tgt^sample, U_c, U_∅ dropped); footnote 3 shown for CFG; ω' = ω/(1−κ) derived in one line. |
| C7 | adopt | Title: "r ≠ t 표본 비율 ablation". |
| C8 | adopt | Settings slide: one table of Table 1c–e, chosen value against alternatives. CFG slide keeps Eq. 13, 16, 19, 18. CFG scale: bars for Table 1f, small table for Table 5. |
| C9 | adopt | No deltas on the TL;DR; 2-NFE and scaling split. |
| C10 | partly | 675M vs 676M dropped. The cause the critic gives (second time MLP) is not in the paper, so it is not stated. L/2 FLOPs 119.0G and M/2 497.8M are v1 typos that the NeurIPS PDF corrects (research_verified R2): a script line, not a discussion point. New points: adaptive weight p = 1 breaks the conditional-mean argument (interpretation), target built from the network's own derivatives (R7), CFG scale fixed at training (R7), XL/2+ changes epochs and CFG together. |
| C11 | adopt | Stepper keeps only code and equations, steps from 0; JVP cost moves to the JVP slide. |
| C12 | adopt | SiT-B/4 58.9 and DiT-B/4 68.4 at 250-NFE as a caption reference. |
| C13 | adopt | Slide 3 states the consistency constraint / discretization curriculum against a ground-truth field. The 2-NFE slide says NFE and lists StyleGAN-XL 2.30, SiT+REPA 1.42. |
| C14 | adopt | tone wash on slides 12–14, 16–18, 20. |

## Verifier

| id | verdict | answer |
|---|---|---|
| V1 | adopt | Slide 10 marks the linearity step as our expansion (derived), with its conditions: r sampled independently of (x, ε), unweighted L2. The adaptive weight breaks the second one — a discussion point. |
| V2 | adopt | Eq. 13 → footnote 3 → boundary → Eq. 16 in the paper's own notation; ω = 1 is the no-CFG case. |
| V3 | adopt | "from scratch" is always the generation backbone; the VAE tokenizer is pre-trained. |
| V4, V6 | adopt | XL/2 → XL/2+ changes epochs, ω', ω, κ and the CFG interval. Shown as a small table row / caption and used in discussion. |
| V5 | adopt, changed | L/2 119.0G is a v1 typo: the reading of Fig. 1 (≈ 81G) agrees with the NeurIPS PDF (80.9G). Script line on the scaling slide. |
| V7 | adopt | The 1-D example says ∂_z u = 0, ∂_t u = 1. |
| V8 | adopt | Eq. 12 and Algorithm 2 separated; "약 16% wall-clock"; forward-mode in the script (v1 says "backward pass", the NeurIPS PDF adds "formally, forward-mode auto-diff"). |
| V9 | adopt | "같은 설정에서 tangent만 바꿔 각각 학습". |
| V10, V11 | adopt | iCT dagger and table conditions in captions. |
| V12 | adopt | Ledger rebuilt for the new slide numbers. |

## Target structure (22 slides, 1200 s)

| # | section | slide | s | block |
|---|---|---|---|---|
| 1 | — | cover (Fig. 1 generated images) | 15 | cover |
| 2 | summary | MeanFlow 요약 | 35 | statement: lead + 3 cards |
| 3 | background | one-step 생성의 연구 흐름 | 55 | groups 3 columns + callout question |
| 4 | background | Flow Matching의 순간 속도 | 65 | split: Fig. 2 / Eq. 1–2; x, ε, t, r, v defined; marginal path curved |
| 5 | background | overview animation (4 beats 0–3, representative) | 75 | animation, below |
| 6 | method | 평균 속도의 정의 | 55 | split: Eq. 3 + symbols / 1-D picture |
| 7 | method | 평균 속도장의 성질 | 50 | Fig. 3 strip + cards (r → t, additivity, no network) |
| 8 | method | MeanFlow Identity의 유도 | 85 | equation 3 lines + process; last line: sufficiency (App. B.3) |
| 9 | method | 전미분과 JVP | 70 | split: Eq. 7–8 / Jacobian × tangent; cost 0.045 → 0.052 |
| 10 | method | 회귀 목표와 stop-gradient | 80 | equation Eq. 9–11 + groups |
| 11 | method | 학습과 1-step 생성 코드 | 65 | stepper 4 steps (0–3) |
| 12 | analysis | r ≠ t 표본 비율 ablation | 50 | bars Table 1a + reading |
| 13 | analysis | JVP tangent ablation | 50 | table Table 1b (tangent, what it assumes, FID) or bars |
| 14 | analysis | 학습 설정별 FID | 45 | Table 1c–e |
| 15 | guidance | CFG를 포함한 속도장 | 80 | equation + compare (NFE) |
| 16 | guidance | CFG scale과 κ | 50 | bars Table 1f + Table 5 |
| 17 | results | ImageNet 1-step 비교 | 55 | bars Table 2 left + Fig. 4 |
| 18 | results | 2-NFE와 다단계 모델 | 50 | table (epochs, NFE, FID), XL/2+ settings |
| 19 | results | 1-NFE 생성 예시 | 25 | Fig. 5, curated |
| 20 | results | CIFAR-10 비교 | 40 | bars Table 3 + conditions |
| 21 | closing | 정리와 토론 | 95 | statement: groups |
| 22 | — | ending | 10 | ending |

Discussion (slide 21): ① evidence — the target contains the network's own derivatives, while the paper says the optimum is in principle independent of the network (external: iMF); ② evidence — XL/2+ changes epochs and CFG settings together, no ablation; every choice is made on the same FID; ③ consequence (interpretation) — p = 1 weight depends on the sampled v_t, so Eq. 11's conditional-mean argument holds only for unweighted L2; ④ consequence — the CFG scale is fixed at training (external: iMF).

## Second verifier (on deck.json)

| id | verdict | answer |
|---|---|---|
| W1, W2 | adopt | Slide 5: the gap is named from the Euler end to z_0; displacement and velocity separated in the script. |
| W3, W5 | adopt | "from scratch, one-step diffusion·flow" on slides 3, 17, 21. |
| W4 | adopt | The sentence on how iMF conditions on the CFG scale was not in research_verified; replaced with what R7 confirms. |
| W6–W9, W11 | adopt | Wording and conditions. |
| W10 | partly | "일부 행" added. Table 5 does not name its model, so the caption does not claim B/4 for it. |
| W12 | keep | The ledger holds one slide per item by design. |
