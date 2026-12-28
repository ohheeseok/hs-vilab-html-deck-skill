# Research — checked at the source

agy research (review/research.md) → each fact checked by Claude against the original (arXiv API abstracts and
comments, GitHub raw files, Hugging Face model card raw README), 2026-12-07. Only this file feeds a slide,
marked `external`.

| # | fact | source | checked | note |
|---|---|---|---|---|
| R1 | arXiv comments: "37 pages, 17 figures"; no venue | https://arxiv.org/abs/2505.14683 (API) | yes | do not name a venue |
| R2 | Code: github.com/ByteDance-Seed/Bagel, LICENSE = Apache License 2.0 | raw LICENSE | yes | |
| R3 | Checkpoint ByteDance-Seed/BAGEL-7B-MoT, 7B active / 14B total, Apache 2.0; fine-tuned from Qwen2.5-7B-Instruct and siglip-so400m-14-384, uses the FLUX.1-schnell VAE | HF model card README (raw) | yes | paper §2.2 says "VAE model from FLUX" without naming schnell; card names schnell |
| R4 | IntelligentBench not released: EVAL.md has "# IntelligentBench / TBD" | raw EVAL.md | yes | issues #24/#152 not opened by me — not used |
| R5 | Wei et al. 2022 (TMLR): "an ability is emergent if it is not present in smaller models but is present in larger models", so it "cannot be predicted simply by extrapolating" smaller models | arXiv 2206.07682 abstract | yes | scale axis = model size there; BAGEL moves the axis to training tokens of one run |
| R6 | Schaeffer et al. 2023: emergent abilities appear from the researcher's choice of metric; nonlinear/discontinuous metrics produce apparent emergence, linear/continuous ones smooth changes | arXiv 2304.15004 abstract | yes | BAGEL p. 14 itself mentions metrics possibly giving "spurious signs of emergence, albeit unlikely" |
| R7 | MoT (Liang et al., TMLR 2025): decouples non-embedding parameters by modality (FFN, attention matrices, layer norm) with global self-attention over the full sequence | arXiv 2411.04996 abstract | yes | |
| R8 | Zebra-CoT (2507.16746): 182,384 interleaved reasoning traces; fine-tuning Bagel-7B yields interleaved visual reasoning chains | abstract | yes | |
| R9 | NoHumansRequired (2507.14119): releases Bagel-NHR-Edit, a fine-tuned Bagel | abstract | yes | |
| R10 | Hyper-Bagel (2509.18824): speculative decoding + multi-stage diffusion distillation; >2× speedup on understanding | abstract | yes | other speed numbers not checked |
| R11 | SRUM (2510.12784, ECCV 2026): self-rewarding post-training for UMMs | abstract | partly | BAGEL numbers (82.18→88.37) not in the abstract — not used |

Rejected / not used
- LlamaFusion and Transfusion one-liners: not re-fetched; the deck cites them only as the paper does (§2.1).
- [10] (2504.05979): agy found no explicit gap claim in the abstract; the deck keeps the paper's own wording (§1).
- VQVA/IntelligentBench (360 samples): a different group's dataset; not BAGEL's.
