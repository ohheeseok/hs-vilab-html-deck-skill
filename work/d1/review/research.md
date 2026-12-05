### 1. d1 학회 채택 표기 및 코드 라이선스
- arXiv `Comments` 표기는 `"27 pages, project page at this https URL"`이며 학회 채택 표기는 없음 · https://arxiv.org/abs/2504.12216 · 본문(메타데이터)에서 직접 확인
- NeurIPS 2025(Spotlight) 채택 및 ICML 워크숍 발표 이력이 NeurIPS·OpenReview 검색 결과에서 확인됨(단, 정확한 OpenReview `forum?id` URL과 프로젝트 페이지 내 채택 문구 원문은 확인 못 함) · https://neurips.cc/ , https://openreview.net/ , https://dllm-reasoning.github.io/ · 2차 자료
- 코드 저장소 라이선스는 **Apache-2.0 License**임 · https://github.com/dllm-reasoning/d1 · README/LICENSE에서 직접 확인

### 2. GSM8K 제과점 문제의 정답(`####`)과 split
- **확인 못 함**: `openai/gsm8k`(Hugging Face) 및 `openai/grade-school-math`(GitHub)의 `train.jsonl`/`test.jsonl` 데이터셋 원문을 직접 열람하지 못했으며, 웹 검색 요약 간 `#### 5`와 `#### 10`이 상충하고 split도 원문으로 확인되지 않음 · https://github.com/openai/grade-school-math , https://huggingface.co/datasets/openai/gsm8k · 2차 자료(원문 확인 못 함)

### 3. LLaDA (Nie et al., arXiv:2502.09992)
- **(a) 조건부 log-likelihood Monte Carlo 추정(Algorithm 3) 및 샘플 수**: 응답 $r_0$(길이 $L$)에 대해 $l \sim \text{Uniform}\{1,\dots,L\}$을 추출하고 $r_0$에서 $l$개 토큰을 비복원 균등 마스킹한 $r_l$을 만든 뒤, $(L/l)\sum_{j=1}^{L}\mathbf{1}[r_{l,j}=\text{mask}]\log p_\theta(r_{0,j}\mid p_0, r_l)$을 $n_{mc}$회 평균냄. 단일 토큰 평가(MMLU, CMMLU, C-EVAL 등)는 $n_{mc}=1$, 그 외 다중 토큰 벤치마크(ARC-C, HellaSwag, TruthfulQA, WinoGrande, PIQA, GPQA 등)는 $n_{mc}=128$ 사용 · https://arxiv.org/abs/2502.09992 · 본문에서 직접 확인
- **(b) LLaDA-8B-Instruct 정렬 방식**: **SFT만 수행했고 RL 정렬은 수행하지 않음**. 논문 문장: *"Overall, since we did not perform alignment with reinforcement learning (RL), our results are slightly behind LLaMA3 8B Instruct... Notably, even with only SFT, LLaDA demonstrates impressive instruction-following abilities... We leave RL-based alignment for future work."* · https://arxiv.org/abs/2502.09992 · 본문에서 직접 확인
- **(c) 정의**: **semi-autoregressive 디코딩**은 생성 시퀀스를 여러 블록으로 나누어 좌→우 순차 생성하되 각 블록 내부는 확산 역과정으로 복원하는 방식이며, **low-confidence remasking**은 중간 단계에서 마스킹 토큰을 예측한 뒤 예측 신뢰도가 가장 낮은 일부 토큰을 다시 마스킹하는 전략임 · https://arxiv.org/abs/2502.09992 · 본문에서 직접 확인

### 4. Dr. GRPO (Liu et al., arXiv:2503.20783)
- **제거하는 두 가지 정규화 편향**: (1) 응답 길이 정규화 $1/|o_i|$ (**response-level length bias**), (2) 질문(그룹) 내 보상 표준편차 $\text{std}$ 정규화(**question-level difficulty bias**: 보상 표준편차가 작은 너무 쉽거나 어려운 질문의 그래디언트 비중을 과대 가중)를 편향으로 지목하고 제거함 · https://arxiv.org/abs/2503.20783 · 초록/본문에서 직접 확인
- **$1/|o_i|$에 대한 지적**: 오답(음의 advantage)일 때 응답 길이 $|o_i|$로 나누면 토큰당 페널티가 줄어들어 오답이 점점 길어지도록 유도하고, 정답(양의 advantage)일 때는 더 짧은 응답을 유도하는 최적화 편향을 만든다고 지적함 · https://arxiv.org/abs/2503.20783 · 본문에서 직접 확인

### 5. d1/diffu-GRPO를 초록에서 직접 언급하며 log-probability 추정을 변경·비교한 2025년 후속 연구
- **wd1: Weighted Policy Optimization for Reasoning in Diffusion Language Models** (`arXiv:2507.08838`): 정책 비율 계산에 필요한 다중 정책 우도 근사의 분산·오차를 없애려 현재 정책 우도 단일 근사만 쓰는 ratio-free 가중 로그우도 목적식(wd1)을 제안하며, LLaDA-8B에서 diffusion-based GRPO(d1)를 더 낮은 비용으로 능가(최대 +59% 정확도 향상) · https://arxiv.org/abs/2507.08838 · 초록에서 직접 확인
- **Improving Reasoning for Diffusion Language Models via Group Diffusion Policy Optimization (GDPO)** (`arXiv:2510.08554`): diffu-GRPO(Zhao et al., 2025)의 one-step unmasking 토큰 우도 추정이 크게 편향됐다고 지적하며, Semi-deterministic Monte Carlo로 ELBO 추정 분산을 줄인 시퀀스 수준 GDPO로 다수의 수학·추론·코딩 벤치마크에서 diffu-GRPO를 능가 · https://arxiv.org/abs/2510.08554 · 초록에서 직접 확인
- **Simple Policy Gradients for Reasoning with Diffusion Language Models (AGRPO)** (`arXiv:2510.04019`): 편향된 시퀀스 수준 우도 근사 대신 마르코프 성질을 활용해 개별 디노이징 스텝을 최적화하고 새 timestep 추정으로 비편향 그래디언트를 얻는 AGRPO를 제안해 LLaDA 기반 Countdown·Sudoku에서 diffu-GRPO 등 비교 기법을 능가 · https://arxiv.org/abs/2510.04019 · 초록에서 직접 확인
- **DiFFPO: Training Diffusion LLMs to Reason Fast and Furious via Reinforcement Learning** (`arXiv:2510.02212`): d1 등 기존 기법을 대리 정책 오프폴리시 RL 관점으로 통합하고, 더 정확한 2단계 우도 근사와 importance sampling 보정(및 샘플러 공동 학습)을 제안해 정확도와 추론 효율(NFE)을 동시 개선 · https://arxiv.org/abs/2510.02212 · 초록에서 직접 확인

### 6. Dream 7B의 GSM8K·MATH 점수, few-shot 수, Base/Instruct 기준
- **점수 및 few-shot 수**: Dream 7B 논문 Table 1 기준 **GSM8K 8-shot**에서 Dream 7B `77.2`, Qwen2.5 7B `78.9`, LLaMA3 8B `55.3`(LLaDA 8B `70.9`), **MATH 4-shot**에서 Dream 7B `39.6`, Qwen2.5 7B `41.1`, LLaMA3 8B `18.0`임 · https://arxiv.org/abs/2508.15487 , https://hkunlp.github.io/blog/2025/dream/ · 본문에서 직접 확인
- **Base vs Instruct 기준**: 위 수치는 **Base 모델(`Dream-v0-Base-7B`, `Qwen2.5 7B`, `LLaMA3 8B` 등) 기준**임(`Dream-v0-Instruct-7B`는 별도 공개된 SFT 모델이며 GSM8K에서 70%대 후반~약 81.8%로 보고됨) · https://arxiv.org/abs/2508.15487 , https://huggingface.co/Dream-org/Dream-v0-Base-7B , https://huggingface.co/Dream-org/Dream-v0-Instruct-7B · 본문에서 직접 확인(Instruct 수치는 2차 자료)
