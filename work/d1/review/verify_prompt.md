너는 이 발표 개요의 **검증자**다. 이 개요를 쓰지 않았다. 파일은 만들거나 고치지 말고 결과만 출력하라.

읽을 것(이 폴더): `outline.md`(검토 대상), `paper.pdf`(논문 원본 "d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning", arXiv 2504.12216; 표 수치는 반드시 PDF 쪽에서 확인), `paper.txt`(텍스트 추출본, 표의 행이 한 칸씩 줄로 끊겨 있다).

할 일:
- 개요의 모든 주장·수치·비교·인과관계·식을 논문에서 찾아 쪽과 위치(§, Fig., Table, Eq., App., Algorithm, 각주)를 대라. 찾지 못한 것은 "없음"으로 표시하라.
- 수치는 하나씩 표와 대조하라(행·열, 모델, 생성 길이 128/256/512, 과제별 모델인지 통합 모델인지, 0-shot인지 few-shot인지, 어느 체크포인트인지). Δ는 직접 다시 계산하라.
- 식은 논문의 식과 기호 하나하나 대조하라. 개요가 논문 식을 고쳐 적은 곳(예: Eq. 3 기대값의 π_θ와 π_θold, one-step 식의 mask 개수, Eq. 4의 KL 인자 표기, Algorithm 2의 loss 정규화)이 논문에 인쇄된 것과 같은지, 다르면 그 점이 드러나는지 보라.
- 조건이 빠진 수치, 논문보다 일반화해서 말한 결과, 저자의 해석을 사실처럼 쓴 곳, 개요 작성자의 추론을 논문 주장처럼 쓴 곳을 표시하라.
- 그래프를 읽어서 쓴 서술은 그림을 확대해서 확인하라. 곡선만 근거인 서술은 그렇다고 표시하라.
- 그림 장부가 본문 Fig. 1–6, Table 1–3, Algorithm 1을 빠짐없이 담는지, 각 `use` 슬라이드가 그 그림을 정말 필요로 하는지, cut 이유가 타당한지 보라.
- 특히 확인:
  - 4번: §2.1의 "probability of remaining unmasked is α_t"와 App. C의 "probability that a token transitions to the masked state is α_t" 문장이 서로 맞는지, 개요의 "유지 확률 α_t = 1 − t"가 어느 쪽을 따르는지. Eq. 1의 기대값 범위(U[0,1))와 Eq. 8(U[0,1])
  - 5번: Eq. 2가 표준편차 정규화를 뺀 이유의 논문 문장(Liu et al. 인용)과, Eq. 3의 1/|o_i|가 남아 있는지. 가상 수치 계산
  - 6번: 각주 3과 KL 분해 식
  - 7번 animation: App. D Inference의 디코딩 절차(N/2 스텝, 스텝당 2토큰, 32토큰 블록, confidence 기준), Fig. 2가 실제로 그리는 것(왼쪽·가운데·오른쪽). 이 디코딩 설정이 RL rollout에도 쓰이는지 논문이 말하는지
  - 9번: one-step 식의 입력(q′ ⊕ mask … ⊕ mask, "up to a preset length")과 "LLaDA MC 128 샘플" 문장. p_mask = 0.15 가상 예의 기댓값
  - 10번: Eq. 4 인쇄본과 대조(ϕ 정의, KL 항)
  - 11번: Algorithm 1 줄 3–10, 줄 8의 "prompt p" 표기, App. D.1.1 보상 수치(GSM8K 각 항목, MATH500 형식 보상, Countdown, Sudoku, 코딩)
  - 12번: SFT 20 epochs(§4.1)와 2460 steps(App. D.2), LoRA α(SFT는 256, RL은 64), SFT 학습률·GPU, "padding to max length"
  - 13번: Table 1 각 셀, Fig. 1의 수치와 길이, §4.2의 3.9/4.0/26.2/10.0이 어느 칸 차이인지, "12개 중 11개", "SFT는 7/12"
  - 14번: Table 2 셀과 Table 1 대비 차이 전부 다시 계산. §4.2 본문 "without sacrificing accuracy compared to the per-task diffu-GRPO results"가 표와 맞는지
  - 15번: Fig. 3 막대 값과 괄호 안 shot 수, 캡션의 평가 조건
  - 16번: Table 3 셀과 Δ
  - 17번: Fig. 5의 축, 패널, "같은 보상에 더 짧은 시간" 서술이 그림으로 확인되는지(확대해서)
  - 18번: Fig. 6 범례와 곡선, §4.4 문장, μ = 12 조건, App. D.1의 p_mask = 0.15
  - 19번: Fig. 4 캡션의 effective token 정의, §4.3 "128→256 ∼7.1%, 256→512 ∼2.5%", Sudoku 감소, "no significant CoT length growth"의 근거
  - 20번: App. E의 각 예시(모델, 생성 길이, 답, 그리고 PDF에서 답 상자가 초록(정답)·빨강(오답) 중 어느 색인지). bakery 문제의 SFT 답 10과 d1 답 5가 각각 무슨 색으로 표시됐는지 PDF 23쪽과 27쪽을 확대해 확인하라. puppies 예시의 모델과 생성 길이
  - 21번: 토론 포인트의 사실 전제(§4.1 평가 규칙 "evaluate every 100 steps starting from step 600 and report the best results", 그 평가가 어느 split인지 논문이 말하는지)

출력(한국어, 1100단어 이내): 번호 매긴 지적. 각 지적은 `[V번호] must|should · 슬라이드 n · 개요의 서술 · 논문의 실제(쪽·위치) · 고칠 문구`. 문제 없는 슬라이드는 묶어서 한 줄로 "확인됨: n, m, …".
