# 자료조사 원문 확인 (research.md → 이 파일만 슬라이드에 쓴다, provenance `external`)

확인일 2026-12-07. 확인 방법: arXiv API(export.arxiv.org)의 메타데이터·초록, GitHub raw 파일.

| # | 사실 | 출처 | 확인 | 조사 결과와 다른 점 |
|---|---|---|---|---|
| 1 | arXiv comments: "Code: https://github.com/yifan123/flow_grpo". 학회 표기는 논문 p. 1 각주(39th NeurIPS 2025) | https://arxiv.org/abs/2505.05470 | API 직접 | 같음 |
| 1 | 코드 라이선스 MIT, "Copyright (c) 2025 Jie Liu" | https://github.com/yifan123/flow_grpo (LICENSE) | raw 파일 직접 | 조사는 2차 자료였으나 원문으로 확인 |
| 2 | DDPO는 디노이징을 다단계 의사결정 문제로 놓고 policy gradient(DDPO)를 쓴다(초록). 한 스텝의 고정 분산 가우시안·η = 1 DDIM, SF/IS 변형은 조사자의 본문 인용 | https://arxiv.org/abs/2305.13301 | 초록 직접, 세부는 2차 | 덱에는 "DDPO는 확률적 샘플러의 가우시안 스텝으로 확률을 계산"을 쓰지 않는다. 필요하면 Flow-GRPO 본문(Sec. 4 "Diffusion models naturally support this")만 쓴다 |
| 3 | Adjoint Matching: 보상 fine-tuning을 stochastic optimal control로 놓고, noise 변수와 생성 표본의 의존 때문에 fine-tuning 중 특정 memoryless noise schedule을 써야 한다고 증명(초록) | https://arxiv.org/abs/2409.08861 | 초록 직접 | memoryless 정의(X_0와 X_1 독립)는 2차. 덱은 초록 문장만 |
| 3 | Stochastic interpolants의 SDE 계열 식 | https://arxiv.org/abs/2303.08797 | 2차 | 덱에 쓰지 않음 |
| 4 | MixGRPO(2507.21802): FlowGRPO·DanceGRPO가 MDP의 모든 디노이징 스텝을 샘플링·최적화해 비효율적이라고 보고, 슬라이딩 윈도우 안에서만 SDE와 GRPO, 밖은 ODE | https://arxiv.org/abs/2507.21802 | 초록 직접 | 같음 |
| 4 | CPS(2509.05952, comments "work in progress"): SDE 샘플링이 뚜렷한 노이즈 아티팩트를 만들고 이는 추론 중 과도한 확률성 때문이라고 분석, DDIM에서 착안한 Coefficients-Preserving Sampling 제안 | https://arxiv.org/abs/2509.05952 | 초록 직접 | "기존 SDE가 CPS의 1차 테일러 근사"는 초록에 없음 → 쓰지 않음 |
| 4 | DiffusionNFT(2509.16117, comments "ICLR 2026 Oral"): 역방향 샘플링을 이산화하는 GRPO류가 solver 제약·forward–reverse 불일치·CFG 통합 문제를 가진다고 보고 forward process에서 학습. "GenEval 0.24 → 0.98 within 1k steps, FlowGRPO 0.95 with over 5k steps and additional CFG" | https://arxiv.org/abs/2509.16117 | 초록 직접 | 같음. 단 0.24는 Flow-GRPO 논문의 SD3.5-M 0.63과 다른 평가 조건으로 보임 — 덱에 수치는 쓰지 않는다 |
| 5 | GenEval 공식 저장소 README에 `prompts/create_prompts.py --seed <SEED> -n <NUM_PROMPTS>` 프롬프트 생성 스크립트 | https://github.com/djghosh13/geneval | README 직접 | 같음. 553개·과제 이름은 2차 → 덱에 쓰지 않음 |
| 6 | GPT-ImgEval의 GPT-4o GenEval 0.84와 웹 인터페이스 수집 방식 | https://arxiv.org/abs/2504.02782 | 2차 | 덱에 쓰지 않음. Table 1 캡션의 "[7] 또는 원 논문에서 가져옴"만 쓴다 |
