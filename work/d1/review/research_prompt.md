너는 자료조사자다. 웹을 검색해 아래 질문에 답하고, 답마다 출처 URL을 붙여라. 확인하지 못한 것은 "확인 못 함"이라고 써라. 추측하지 마라. 파일은 만들지 말고 결과만 출력하라. 한국어, 1000단어 이내. 여섯 질문에 모두 답하라(앞 질문이 길어지면 줄여서라도 끝까지).

대상 논문: Siyan Zhao, Devaansh Gupta, Qinqing Zheng, Aditya Grover, "d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning", arXiv 2504.12216 (v2, 2025년 6월 3일), UCLA · Meta AI. 방법 이름 diffu-GRPO, 기반 모델 LLaDA-8B-Instruct.

1. arXiv 페이지(https://arxiv.org/abs/2504.12216)와 프로젝트 페이지(https://dllm-reasoning.github.io/), 코드 저장소(https://github.com/dllm-reasoning/d1): 학회 채택 표기(arXiv comments, 프로젝트 페이지, OpenReview에서 직접 확인한 것만), 코드 라이선스.
2. GSM8K(openai/gsm8k, Hugging Face 또는 GitHub 원본)에서 문제 "A bakery produces 60 loaves of bread each day. Two-thirds of the loaves are sold in the morning and half of what is left is sold equally in the afternoon and evening. How many loaves of bread are sold in the afternoon?"의 정답(#### 뒤의 숫자)과 split(train/test). 데이터셋 원문을 직접 본 경우만 답하라.
3. LLaDA(Nie et al., "Large Language Diffusion Models", arXiv 2502.09992): (a) 조건부 log-likelihood를 Monte Carlo로 추정하는 방법(논문 Algorithm 3 또는 해당 절)의 요지와 샘플 수, (b) LLaDA-8B-Instruct가 SFT만 거쳤는지, RL 정렬을 거쳤는지(논문 문장 기준), (c) semi-autoregressive 디코딩과 low-confidence remasking의 정의 한 줄.
4. Liu et al., "Understanding R1-Zero-Like Training: A Critical Perspective"(arXiv 2503.20783, Dr. GRPO): GRPO 목표에서 어떤 두 가지 정규화를 편향으로 지목하고 제거하는지(응답 길이 1/|o_i|와 보상 표준편차 std), 초록 또는 본문 기준. 대상 논문은 std 정규화만 빼고 1/|o_i|는 Eq. 3–4에 남겨 두는데, Dr. GRPO가 1/|o_i|에 대해 무엇이라고 하는지.
5. d1을 직접 인용하고 masked dLLM의 RL에서 log-probability 추정 방식을 바꾸거나 비교한 2025년 후속 연구 2–4편(예: wd1, DiffuCoder의 coupled-GRPO, MMaDA의 UniGRPO, SPG, TraceRL 등): 제목, arXiv 번호, 초록에서 확인한 주장 한 줄. 초록에서 diffu-GRPO 또는 d1과의 관계가 확인되는 것만.
6. Dream 7B(HKU NLP 블로그 https://hkunlp.github.io/blog/2025/dream 또는 Dream 논문): GSM8K와 MATH 점수, few-shot 수(대상 논문 Fig. 3은 Dream에서 가져온 수치를 GSM8K 8-shot, MATH 4-shot이라고 쓴다: Dream 7B 77.2 / 39.6, Qwen2.5 7B 78.9 / 41.1, LLaMA3 8B 55.3 / 18.0 등). 이 수치가 base 모델 기준인지 instruct 기준인지.

형식: 질문 번호별로 `- 사실 · 출처 URL · 확인 수준(초록/본문/README/데이터셋에서 직접 확인 | 2차 자료)`.
