# 자료조사 원문 확인 (research.md → 이 파일만 슬라이드에 쓴다, provenance `external`)

확인일 2026-12-01. 확인 방법: arXiv API(export.arxiv.org)의 메타데이터·초록, GitHub raw 파일.

| # | 사실 | 출처 | 확인 | 조사 결과와 다른 점 |
|---|---|---|---|---|
| 1 | arXiv comments: "27 pages, project page at https://dllm-reasoning.github.io/". 학회 채택 표기 없음 | https://arxiv.org/abs/2504.12216 | API 메타데이터 직접 | NeurIPS 2025 채택은 2차 자료뿐 → **덱에 쓰지 않음** |
| 1 | 코드 저장소 라이선스 Apache License 2.0 | https://github.com/dllm-reasoning/d1 (LICENSE) | raw 파일 직접 | 같음 |
| 2 | GSM8K bakery 문제는 **test split**(test.jsonl 307행), 정답 `#### 10` (풀이: 40 오전, 20 남음, 20/2 = 10 오후) | https://github.com/openai/grade-school-math (grade_school_math/data/test.jsonl) | 데이터셋 원문 직접 | 조사는 "확인 못 함"(5/10 상충). 원문으로 10 확정 |
| 2 | 76-star flag 정답 `#### 8`, puppies 정답 `#### 35`, 둘 다 test split | 같은 파일 | 원문 직접 | — |
| 2→논문 | App. E는 bakery 문제에서 SFT의 답 10(p. 23)과 d1-LLaDA의 답 5(p. 27)를 **둘 다 초록 상자(정답 표시)**로 그렸다. GSM8K 정답 기준으로 d1-LLaDA 예시(5)는 오답이고, SFT가 5에서 10으로 바꾼 "aha moment"(파란 글씨)가 정답으로 간 경우다. LLaDA-8B-Instruct 512(p. 21)는 5 | 논문 pp. 21, 23, 24, 27 렌더링 | PDF 직접 | — |
| 3 | LLaDA는 사전학습 + SFT 패러다임으로 학습(초록). Instruct 모델은 RL 정렬을 하지 않았다는 본문 문장은 조사 결과 인용 | https://arxiv.org/abs/2502.09992 | 초록 직접, 본문 인용은 2차 | 덱에는 "SFT까지" 정도만, d1 본문("has not undergone post-training")과 함께 |
| 3 | LLaDA Algorithm 3의 MC 추정: l ~ U{1..L}개를 마스킹하고 (L/l)·Σ 마스크 위치 log p 를 n_mc회 평균, 다중 토큰 벤치마크는 n_mc = 128 | https://arxiv.org/abs/2502.09992 | 2차(조사자 본문 확인 주장) | 덱에는 d1 §3.1의 "MC sample size 128"만 쓴다 |
| 4 | Dr. GRPO는 GRPO에 응답 길이를 인위적으로 늘리는 최적화 편향(특히 오답)이 있다고 보고 이를 없앤 Dr. GRPO를 제안 | https://arxiv.org/abs/2503.20783 | 초록 직접 | 1/|o_i|와 std 두 항목 지목은 본문(2차). d1 Eq. 3–4에는 1/|o_i|가 남아 있다(논문 직접) |
| 5 | wd1(arXiv 2507.08838, comments "Accepted to ICLR 2026"): current·old·reference 우도를 매 단계 근사해야 하는 것이 policy ratio에서 큰 분산·추정 오차를 낳는다고 보고, 현재 정책 우도 근사 하나만 쓰는 ratio-free 가중 로그우도 목적식 제안. LLaDA-8B에서 diffu-GRPO를 앞섬 | https://arxiv.org/abs/2507.08838 | 초록 직접 | 같음 |
| 5 | GDPO(arXiv 2510.08554): diffu-GRPO의 one-step unmasking 토큰 우도 추정을 "severely biased"라고 하고, ELBO 기반 시퀀스 우도와 분산을 줄인 적분 근사를 제안 | https://arxiv.org/abs/2510.08554 | 초록 직접 | 같음 |
| 5 | AGRPO(arXiv 2510.04019, comments "ICML 2026"): 기존 방법이 편향된 시퀀스 수준 우도 근사에 기대고 있다고 보고, 디노이징 스텝 단위로 최적화해 학습 정책과 추론 과정을 맞춤 | https://arxiv.org/abs/2510.04019 | 초록 직접 | 같음 |
| 5 | DiFFPO(arXiv 2510.02212): d1 같은 기존 방법을 다루기 쉬운 surrogate policy의 off-policy RL로 묶고, 2단계 우도 근사 + importance sampling 보정 제안 | https://arxiv.org/abs/2510.02212 | 초록 직접 | 같음 |
| 6 | Dream 비교 수치(Fig. 3의 77.2 / 39.6 등)가 base 모델 기준이라는 주장 | Dream 논문·블로그 | 2차 | **덱에 쓰지 않음**. Fig. 3 캡션의 "Dream에서 가져온 8-shot / 4-shot"만 쓴다 |

## App. E bakery 문제의 답 상자 색 (PDF 직접, 정답 GSM8K test `#### 10`)

| 모델 · 길이 512 | 쪽 | 답 | 상자 색 | GSM8K 기준 |
|---|---|---|---|---|
| LLaDA-8B-Instruct | p. 21 | 5 | 빨강(오답) | 오답 — 색과 맞음 |
| LLaDA+SFT | p. 23 | 10 (5에서 바꿈, 파란 aha 문장) | 초록(정답) | 정답 — 색과 맞음 |
| LLaDA+diffu-GRPO | p. 24 | 10 | 빨강(오답) | 정답 — **색이 틀림** |
| d1-LLaDA | p. 27 | 5 (파란 문장 "integer part") | 초록(정답) | 오답 — **색이 틀림** |

같은 답 10이 한 곳은 초록, 한 곳은 빨강이고 5도 마찬가지다. d1-LLaDA의 예시는 오답을 정답으로 표시했다.
