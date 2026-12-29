# Research, checked at the source by the conductor (Claude), 2026-12-28

| id | fact | source opened | disagreed / caution |
|---|---|---|---|
| R1 | NeurIPS 2025 Main Conference, Oral. arXiv has v1 only (2025-05-19, "Tech report"). | proceedings.neurips.cc abstract page; neurips.cc/virtual/2025 poster 115487 ("Oral Poster"); arXiv API | — |
| R2 | The NeurIPS PDF corrects v1's Table 4: M/2 params 497.8M → 308M, L/2 FLOPs 119.0G → 80.9G. All other decimals are the same (number-by-number diff of both PDFs). | NeurIPS PDF p. 21 against v1 p. 14 | so the mismatch is a v1 typo, not a discussion point. Fig. 1's axis already implied ≈ 81G for L/2 |
| R3 | The NeurIPS PDF still prints SiT 2.15 in Sec. 5.2 and 2.06 in Table 2. In the SiT paper 2.15 is the ODE sampler and 2.06 the SDE sampler (cfg = 1.5, 7M steps, batch 256). | arXiv 2401.08740 HTML, Table 7 | 7M steps ≈ 1,400 epochs is our conversion, not printed there |
| R4 | The NeurIPS PDF adds "(formally, forward-mode auto-diff)" to App. B.4's "backward" pass. JAX documents `jax.jvp` as a forward-mode JVP. | NeurIPS PDF; docs.jax.dev | v1 only says "backward pass" |
| R5 | NeurIPS checklist, Limitations: answer "No"; "we do not claim flawless generative quality". | NeurIPS PDF checklist | — |
| R6 | Official JAX code, MIT licence, checkpoint for MF-B/4 only; B/4 80-epoch FID reported/reproduced 61.09/60.75 (no CFG), 20.15/20.24 (ω = 2, κ = 0). | github.com/Gsunshine/meanflow README | README prints 61.09, the paper 61.06 |
| R7 | Improved Mean Flows (Geng, Lu, Wu, Shechtman, Kolter, He; arXiv 2512.02012): the original target is network-dependent "and therefore does not constitute a standard regression problem"; the conditional velocity e − x enters the prediction through the JVP; the training-time CFG scale is fixed, which "sacrifices flexibility". Recast as a v-loss with a predicted v in the JVP. iMF-XL/2 1-NFE FID 1.72 (610M). | arXiv 2512.02012 HTML | iMF also changes architecture and conditioning: 3.43 → 1.72 is not the loss alone |
| R8 | AlphaFlow (Zhang et al., arXiv 2510.20771): the loss splits into trajectory flow matching and trajectory consistency, whose gradients are strongly negatively correlated (cosine typically below −0.4); r = t supervision mitigates the conflict. XL/2+ 1-NFE 2.58. | arXiv HTML | — |
| R9 | Kim et al. (arXiv 2511.19065): a well-formed instantaneous velocity is a prerequisite for learning the average velocity. XL 1-NFE 2.87. | arXiv HTML | — |

Not used: Duality Models (2602.17682), not opened.
