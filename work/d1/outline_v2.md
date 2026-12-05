## Ledger

- Fig. 1 — use: 15. 대표 그림. 네 과제 패널을 전폭으로 배치하고 모델별 최고 생성 길이와 동일 길이 비교를 구분.
- Fig. 2 — use: 8. 반복 생성, one-step 추정, 내부 업데이트별 random prompt masking을 SVG 한 장으로 다시 그림.
- Fig. 3 — use: 18. 두 벤치마크의 모델별 막대를 다시 그리고 shot 수를 유지.
- Fig. 4 — use: 19. 원본 네 패널을 2×2로 재배열하고 축과 범례를 유지.
- Fig. 5 — use: 12. 생성 수 패널은 \(\mu=2,12,24\) toggle, wall-clock 패널은 고정.
- Fig. 6 — use: 13. GSM8K의 \(p_{\rm mask}\) 다섯 조건과 보상 곡선.
- Table 1 — use: 15, 16. 본문 향상 폭에 해당하는 셀과 전체 48개 정확도. 17장의 통합 모델 \(\Delta\)와 19장의 Sudoku 길이 비교에도 원자료로 참조.
- Table 2 — use: 17. 통합 모델의 128·256토큰 정확도와 과제별 모델 대비 \(\Delta\).
- Table 3 — use: 17. 두 초기화의 코딩 정확도와 RL 전후 \(\Delta\).
- Algorithm 1 — use: 11. 줄 3–10. 줄 8의 `prompt p`는 앞서 정의한 \(q\)로 표기하고, 줄 10의 `gradient descent`는 원문 표기 유지.
- Fig. 7 — cut: SFT 초기화별 학습 보상 곡선. 학습 곡선을 설명할 시간은 추정기 ablation인 Fig. 5–6에 배정.
- Algorithm 2 — use: 14. 응답 마스킹, PAD를 포함한 학습 손실, 파라미터 갱신.
- App. E — use: 20. 76-star flag, bakery, puppies 예시의 계산과 원문 발췌. 21장에서는 bakery의 채점 표기를 토론 근거로 참조.

## Sections

- summary: 요약 (2장, 30초)
- background: 배경 (3–7장, 290초)
- method: 방법 (8–14장, 475초)
- results: 결과 (15–18장, 205초)
- analysis: 분석 (19–20장, 105초)
- closing: 정리와 토론 (21–22장, 80초)

1920×1080 HTML 덱. 구간은 하단 진행 표시줄로 표시한다. 별도 구간 구분 슬라이드 없이 표지와 ending을 포함해 22장, 총 1,200초다. 인터랙션은 8·11·12장에 배치하고, 대표 인터랙션은 8장이다.

## Slides

### 1. d1의 추론 강화 학습

- section: none
- time: 15초
- message: 오늘은 d1이 masked dLLM의 응답 확률을 빠르게 추정해 온라인 RL에 쓰는 방법을 살펴봅니다.
- on-slide facts: *d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning* · Siyan Zhao, Devaansh Gupta, Qinqing Zheng, Aditya Grover · arXiv:2504.12216v2 · VILAB 논문 세미나 · [발표자 이름]
- source: p. 1
- block: 중앙 `lead`에 제목, 하단에 저자와 발표 정보
- assets: 논문 제목과 저자 정보
- interaction: none

### 2. d1의 접근과 기여

- section: summary
- time: 30초
- message: d1은 반복 생성이 필요한 masked dLLM에서 응답의 log-probability를 한 번의 forward로 근사해 GRPO를 적용합니다.
- on-slide facts: 논문이 하는 일 한 문장 자리 · 기여 3개 — mean-field와 one-step 추정 / random prompt masking으로 같은 rollout을 여러 번 쓰는 diffu-GRPO / s1K SFT → diffu-GRPO의 d1과 수학·계획 평가
- source: 초록, §1, §3.1–3.3, pp. 1–5
- block: 어두운 statement, 상단 `lead`와 하단 `cards` 3열
- assets: none
- interaction: none

### 3. dLLM과 추론 강화의 연구 흐름

- section: background
- time: 45초
- message: d1은 masked diffusion 언어 모델과 응답 보상으로 추론을 강화하는 연구가 만나는 지점에 있습니다.
- on-slide facts:
  - dLLM · 텍스트의 연속 잠재공간에서 diffusion → masked diffusion · DiffuLLaMA, LLaDA, Dream, Block Diffusion
  - 추론 강화 · reasoning trace SFT의 s1·LIMO · RL의 PPO·GRPO·DeepSeek-R1-Zero
  - discrete diffusion의 RL · concrete score matching에 기반한 policy gradient [51]
  - 하단 질문 · 반복 unmasking으로 만든 응답의 log-probability를 온라인 RL에서 어떻게 구할까?
- source: §5, p. 9, App. B, p. 15, 참고문헌 [4, 15, 17, 24, 28, 30, 37, 38, 48, 49, 51]
- block: `groups` 3열, 하단 `callout`에 발표 질문
- assets: 관련 연구 계보
- interaction: none

### 4. Masked dLLM의 학습과 생성

- section: background
- time: 65초
- message: LLaDA는 가려진 위치의 원래 토큰을 예측하도록 학습하고, 생성할 때는 이 예측을 여러 단계에 걸쳐 반복합니다.
- on-slide facts:
  - Forward \(x_0\to x_t\) · 토큰 유지 확률 \(\alpha_t=1-t\), 마스킹 확률 \(t\) · \(t=1\)에서 전부 마스킹
  - Reverse · 드러난 토큰 유지 · \(f_\theta\)로 마스크 위치 예측 · \(t\)가 감소하면서 반복 unmasking
  - Eq. 1 · 데이터 NLL의 상계인 LLaDA NELBO
    \[
    -\mathbb E_{\substack{t\sim U[0,1),\,x_0\sim p_{\rm data}\\
    x_t\sim q_{t|0}(x_t\mid x_0)}}
    \left[
    \frac{1}{t}\sum_{k=1}^{|x_t|}
    \mathbf 1[x_t^k=\texttt{mask}]\log f_\theta(x_0^k\mid x_t)
    \right].
    \]
- source: §2.1, pp. 2–3, Eq. 1, App. C, p. 16, Eqs. 5–8. 유지·마스킹 확률은 §2.1과 Eq. 5 기준.
- block: `split` 40:60, 좌 `diagram`에 forward/reverse, 우 `equation`에 Eq. 1과 기호
- assets: 토큰 마스킹 SVG, Eq. 1
- interaction: none
- notes:
  - symbols — \(x_0,x_t\)는 원본과 마스킹 후 시퀀스, \(p_{\rm data}\)는 학습 데이터 분포, \(q_{t|0}\)는 forward 분포, \(k\)는 토큰 위치, \(f_\theta\)는 양방향 예측기. \(q_{t|0}\)와 다음 장의 프롬프트 \(q\)는 서로 다른 기호.
  - derivation — 지시함수로 마스킹된 위치만 선택하고 원래 토큰의 NLL에 \(1/t\)를 곱해 평균. **설명용 가상 수치** \(t=0.25\)면 4배, \(t=0.75\)면 약 1.33배.

### 5. GRPO의 그룹 advantage

- section: background
- time: 55초
- message: d1의 GRPO는 같은 질문에서 뽑은 응답의 평균 보상으로 기준선을 만들고, 각 응답이 그 기준선에서 얼마나 벗어났는지를 advantage로 씁니다.
- on-slide facts:
  - PPO의 학습된 value 함수 \(V(q)\) → GRPO의 \(G\)개 그룹 보상 평균
  - Eq. 2 · 응답 하나의 advantage를 그 응답의 모든 토큰에 부여
    \[
    A_i^k(\pi)=r_i(\pi)-\operatorname{mean}\!\left(\{r_j(\pi)\}_{j=1}^{G}\right),
    \qquad 1\le k\le |o_i|.
    \]
  - d1의 설정 · 그룹 표준편차로 나누는 항 생략 · 상태 의존 정규화가 정책 경사 추정에 만드는 편향, Liu et al. [24]
- source: §2.2, p. 3, Eq. 2, 참고문헌 [24]
- block: `split` 52:48, 좌 `process`로 한 질문에서 그룹 평균까지, 우 `equation`
- assets: Eq. 2, 응답 네 개의 보상 도식
- interaction: none
- notes:
  - symbols — \(q\)는 질문, \(o_i\)는 \(i\)번째 응답, \(G\)는 응답 수, \(r_i\)는 응답 보상, \(k\)는 응답 토큰 위치. 학습에서는 old policy로 뽑은 응답에 Eq. 2 적용.
  - derivation — 그룹 평균은 \(V(q)\)의 \(G\)-샘플 추정치. **설명용 가상 수치** \(G=4,\ r=(0,1,1,2)\), 평균 \(1\), advantage \((-1,0,0,+1)\).

### 6. GRPO의 목적함수

- section: background
- time: 70초
- message: GRPO는 토큰별 current/old 확률비에 clipping을 적용하고, reference에서 멀어지는 정도는 시퀀스 reverse KL로 벌점에 넣습니다.
- on-slide facts:
  - Eq. 3 · 토큰별 clipped 항을 응답 안에서 평균한 뒤 그룹 평균 · 시퀀스 reverse KL 차감
    \[
    \mathcal L_{\rm GRPO}(\theta)=
    \mathbb E_{\substack{q\sim\mathcal D\\o_{1:G}\sim\pi_\theta(\cdot\mid q)}}
    \left[
    \left(\frac1G\sum_{i=1}^{G}\frac1{|o_i|}\sum_{k=1}^{|o_i|}
    \min\!\left(\rho_i^k A_i^k,\,
    \operatorname{clip}(\rho_i^k,1-\epsilon,1+\epsilon) A_i^k\right)\right)
    -\beta D_{\rm KL}\!\left[\pi_\theta(\cdot\mid q)\,\Vert\,\pi_{\rm ref}(\cdot\mid q)\right]
    \right].
    \]
  - \(\rho_i^k=\pi_\theta(o_i^k\mid q,o_i^{<k})/\pi_{\theta_{\rm old}}(o_i^k\mid q,o_i^{<k})\)
  - 샘플링 표기 · Eq. 3 인쇄본의 기대값은 \(\pi_\theta\) · §2.2의 rollout 설명과 Algorithm 1 줄 5는 \(\pi_{\theta_{\rm old}}\)
- source: §2.2, p. 3, Eq. 3, Algorithm 1 줄 5, p. 5
- block: 전폭 `equation`, 하단 `groups` 2열에 ratio·clipping과 reverse KL
- assets: Eq. 3, \(\rho_i^k\) 정의
- interaction: none
- notes:
  - symbols — \(\mathcal D\)는 질문 분포, \(o_i^{<k}\)는 앞 토큰들, \(A_i^k\)는 Eq. 2의 advantage, \(\pi_\theta,\pi_{\theta_{\rm old}},\pi_{\rm ref}\)는 current·old·reference 정책, \(\epsilon\)은 clipping 폭, \(\beta\)는 KL 가중치.
  - derivation — rollout 응답의 각 토큰에서 current/old 확률비 계산 → advantage를 곱한 두 항 중 작은 값 선택 → 평균 → current/reference 시퀀스 KL 차감. 토큰 ratio와 시퀀스 KL에 필요한 정책이 다름.

### 7. AR과 dLLM의 응답 확률

- section: background
- time: 55초
- message: AR은 주어진 응답을 정책당 한 번의 forward로 채점하지만, masked dLLM은 생성 정책 자체가 여러 번의 unmasking으로 정의돼 같은 값을 바로 읽을 수 없습니다.
- on-slide facts:
  - AR · chain rule과 reverse KL의 로그비 분해
    \[
    \log\pi_{\rm AR}(o\mid q)
      =\sum_{k=1}^{|o|}\log\pi_{\rm AR}(o^k\mid q,o^{<k}).
    \]
    \[
    D_{\rm KL}[\pi_\theta(\cdot\mid q)\Vert\pi_{\rm ref}(\cdot\mid q)]
    =\mathbb E_{o\sim\pi_\theta(\cdot\mid q)}
    \left[\sum_{k=1}^{|o|}\log
    \frac{\pi_\theta(o^k\mid q,o^{<k})}{\pi_{\rm ref}(o^k\mid q,o^{<k})}\right].
    \]
  - Masked dLLM · 위와 같은 순차 분해의 부재 · \(M\)단계 생성 정책 \(\pi_\theta\)는 \(M\)회의 \(f_\theta\) 호출로 구성
- source: §3, pp. 3–4, p. 4 각주 3
- block: `split` 60:40, `compare` 안에 AR `equation`과 dLLM `diagram`
- assets: AR chain rule, reverse KL 분해식, 반복 unmasking 도식
- interaction: none
- notes:
  - symbols — \(q\)는 프롬프트, \(o\)는 채점할 응답, \(o^k\)는 \(k\)번째 토큰, \(o^{<k}\)는 그 앞 토큰들, \(M\)은 디코딩 단계 수.
  - derivation — 생성된 응답 전체가 주어지면 AR의 causal forward 한 번으로 모든 위치의 조건부 log-probability를 읽을 수 있음. 합은 시퀀스 log-probability, current와 reference의 차이를 응답 분포에서 평균하면 reverse KL.

### 8. 반복 생성과 one-step 채점

- section: method
- time: 60초
- message: 같은 응답을 반복 unmasking으로 생성한 뒤, 내부 업데이트마다 프롬프트를 새로 가려 토큰 확률을 한 번에 읽습니다.
- on-slide facts: 설명용 토큰 도식 · \(q\) 원래 프롬프트 · \(o\) 생성된 응답 · \(|o|\) 응답 길이 · \(q'\) 일부 마스킹한 프롬프트 · \(p_{\rm mask}\) 프롬프트 토큰별 마스킹 확률 · App. D의 추론 설정을 재현한 생성 단계, RL rollout에 동일 설정을 적용했는지는 논문 미기재
- source: Fig. 2, §3.1–3.2, pp. 4–5, App. D Inference, p. 17
- block: 전폭 `animation`과 `diagram`. Fig. 2를 단순화해 다시 그린 SVG. 생성된 \(o\)를 채점 대상 행에 보존.
- assets: Fig. 2 재도식, 토큰 셀, \(f_\theta\) 호출 화살표
- interaction: animation — **대표 인터랙션**. reveals: 생성에는 여러 호출이 필요하고, 채점에는 정책과 마스크 패턴당 한 호출이 필요함. 같은 \(q,o\)에서 내부 업데이트마다 달라지는 입력은 \(q'\).
  1. 진입 직후 · \(q\) 뒤에 비어 있는 completion 마스크 셀 표시. Fig. 2 왼쪽, §3.1.
  2. 반복 unmasking으로 \(o\) 채우기 · App. D의 semi-autoregressive 추론을 따라 왼쪽 32토큰 블록부터 처리하고, 현재 블록에서 confidence 상위 2토큰씩 공개, 총 \(|o|/2\) 스텝. 블록 규칙의 근거는 App. D Inference.
  3. 추정 입력으로 전환 · completion을 전부 가리고 \(q\) 일부를 \(p_{\rm mask}\)로 가린 \(q'\) 표시. Fig. 2 가운데, §3.1.
  4. \(f_\theta\) 한 번 호출 · 저장한 \(o^k\)의 log-probability를 모든 위치에서 동시에 읽기. Fig. 2 가운데, §3.1.
  5. 다음 내부 업데이트 · 같은 \(q,o\)에서 새 prompt mask와 달라진 추정값 표시. Fig. 2 오른쪽, §3.2. 진입 이후 클리커로 한 beat씩 전진.

### 9. 시퀀스와 토큰의 확률 추정

- section: method
- time: 80초
- message: d1은 응답 위치별 확률을 한 번에 추정하고, 그 로그값들을 합쳐 시퀀스 log-probability를 근사합니다.
- on-slide facts:
  - Mean-field · 원래 프롬프트 \(q\)에서 위치별 주변확률의 곱을 시퀀스 확률로 근사
    \[
    \log\pi_\theta(o\mid q)\approx
    \sum_{k=1}^{|o|}\log\pi_\theta(o^k\mid q).
    \]
  - One-step · 미리 정한 길이까지 completion을 마스킹하고, 위치 \(k\)에서 이미 생성된 \(o^k\) 채점
    \[
    \log\pi_\theta(o^k\mid q)\approx
    \log f_\theta(o^k\mid q'\oplus\texttt{mask}\oplus\dots\oplus\texttt{mask}),
    \qquad 1\le k\le |o|.
    \]
  - 식에서 도출 · completion 입력이 모두 마스크이므로 \(o^k\)의 추정치는 다른 completion 위치의 실제 토큰 값 \(o^{\ne k}\)에 조건화되지 않음.
  - 호출 수 비교 · **App. D의 256토큰 생성** \(256/2=128\)회 forward · **LLaDA의 MC 우도 추정** 128샘플, 반복 forward에 따른 계산 그래프와 메모리 부담이라는 저자 설명 · **one-step 채점** 정책·마스크 패턴당 1회 forward
- source: §3.1, Fig. 2, p. 4, App. D Inference, p. 17
- block: `split` 65:35, 좌 `equation` 2개, 우 `groups`에 생성·MC 추정·one-step 채점의 호출 단위
- assets: mean-field 식, one-step 식, 마스킹 입력 도식
- interaction: none
- notes:
  - symbols — \(\pi_\theta\)는 반복 생성 정책, \(f_\theta\)는 한 번의 unmasking 예측기, \(q'\)는 무작위로 가린 프롬프트, \(\oplus\)는 연결, \(o^k\)는 채점 대상 토큰.
  - derivation — 먼저 시퀀스 확률을 위치별 확률의 곱으로 근사한 뒤, 각 위치별 확률에 동일한 마스킹 입력의 예측값을 대입. **설명용 가상 예** 프롬프트 8토큰에 \(p_{\rm mask}=0.15\)를 적용하면 평균 1.2토큰이 가려지며, 한 번의 추출에서는 두 위치가 가려질 수 있음.

### 10. diffu-GRPO 목적함수

- section: method
- time: 75초
- message: diffu-GRPO는 동일한 \(q'\)에서 읽은 추정 확률을 토큰별 current/old ratio와 시퀀스 current/reference KL에 넣습니다.
- on-slide facts:
  - Eq. 4 · 원래 \(q\)로 rollout · 같은 \(q'\)로 세 정책 채점
    \[
    \begin{aligned}
    \mathcal L_{\text{diffu-GRPO}}(\theta)
    =\mathbb E_{\substack{q\sim\mathcal D,\;q'\sim\mathrm{masking}(q)\\
                         o_{1:G}\sim\pi_{\theta_{\rm old}}(\cdot\mid q)}}
    \Bigg[&\frac1G\sum_{i=1}^{G}\frac1{|o_i|}\sum_{k=1}^{|o_i|}
    \min\!\left(
    \frac{\phi^{\pi_\theta}(o_i^k\mid q')}{\phi^{\pi_{\theta_{\rm old}}}(o_i^k\mid q')}A_i^k,\right.\\[-2pt]
    &\left.
    \operatorname{clip}\!\left(
    \frac{\phi^{\pi_\theta}(o_i^k\mid q')}{\phi^{\pi_{\theta_{\rm old}}}(o_i^k\mid q')},
    1-\epsilon,1+\epsilon\right)A_i^k
    \right)\\
    &-\beta D_{\rm KL}\!\left[
    \phi^{\pi_\theta}(\cdot\mid q')\,\Vert\,\phi^{\pi_{\rm ref}}(\cdot\mid q')
    \right]\Bigg].
    \end{aligned}
    \]
  - Eq. 3과 대응 · ratio에는 one-step 토큰 확률 · KL에는 mean-field 시퀀스 확률
- source: §3.1–3.2, pp. 4–5, Eq. 4, Algorithm 1 줄 5·8–10
- block: 전폭 `equation`, 하단 `groups` 2열에 두 항과 필요한 정책
- assets: Eq. 4, Eq. 3과 대응하는 색 강조
- interaction: none
- notes:
  - symbols — \(\phi^{\pi}\)는 정책 \(\pi\)의 추정 확률, \(q'\)는 마스킹한 프롬프트, \(A_i^k\)는 rollout에서 구해 고정한 advantage, \(\epsilon\)은 clipping 폭, \(\beta\)는 KL 가중치.
  - derivation — 위치 \(k\)에는 one-step 확률, 시퀀스에는 위치별 확률의 곱을 대입. **설명용 가상 수치** ratio \(1.5\), \(\epsilon=0.2\), \(A_i^k=+1\)이면 비클립 항 \(1.5\), 클립 항 \(1.2\), \(\min=1.2\).

### 11. diffu-GRPO의 내부 업데이트

- section: method
- time: 80초
- message: random prompt masking은 한 번 생성한 응답 묶음을 내부 업데이트마다 다른 입력으로 보여 주어, 저자들이 더 큰 \(\mu\)를 시도할 수 있게 한 장치입니다.
- on-slide facts:
  - 줄 3–6 · current를 old로 복사 → 질문 \(q\) 샘플 → 응답 \(G\)개 rollout → 보상과 advantage 계산
  - 줄 7–10 · \(q,o_{1:G},\pi_{\theta_{\rm old}},A_i^k\) 고정 → 매회 \(q'\) 재추출 → current·old·reference 채점 → Eq. 4 계산과 `gradient descent` · 내부 루프 \(\mu\)회
  - §3.2의 딜레마 · 큰 \(\mu\)에서 배치 내 과적합 위험, 작은 \(\mu\)에서 느린 수렴 · 외부 반복마다 값비싼 생성 · 같은 쌍의 여러 마스킹 입력을 정규화·데이터 증강으로 보는 저자 설명
  - 과제별 보상 · GSM8K 태그·형식·정수와 정답 일치 \(+2\) · MATH500 형식과 \(\boxed{\cdot}\) 안 정답 \(+2\) · Countdown 주어진 수만 정확히 써서 목표 달성 \(1.0\), 수 조건만 충족 \(0.1\) · Sudoku 빈칸 정답 비율 · 코딩 형식과 unit test 통과 비율 등
- source: §3.2, Algorithm 1 줄 3–10, p. 5, App. D.1.1, pp. 17–18
- block: `split` 65:35, 좌 `process`와 `stepper`에 알고리즘, 우 `bullets`에 보상 구성
- assets: Algorithm 1 줄 3–10 재배치, App. D.1.1 보상 항목
- interaction: stepper — reveals: 어느 시점에 생성 비용을 내고, 어떤 값이 내부 업데이트 사이에 유지되며, 어느 입력만 다시 뽑는지. states: ① rollout과 보상 계산 → ② 재사용할 값 고정 → ③ 매회 \(q'\)를 바꾸며 내부 루프 \(\mu\)회.
- notes:
  - symbols — \(G\)는 질문당 응답 수, \(\mu\)는 rollout 묶음당 내부 업데이트 수, \(r_i\)는 응답 보상, \(A_i^k\)는 그룹 평균을 뺀 보상. 줄 8의 프롬프트는 \(q\)로 통일. 줄 10의 descent는 업데이트에 쓰는 손실을 내리는 방향으로 설명.
  - derivation — **설명용 가상 수치** gradient update를 240회로 고정하면 \(\mu=2\)는 외부 반복 120회, \(\mu=12\)는 20회. 매 외부 반복에서 rollout 묶음을 한 번 생성하는 경우의 산술 예이며 Fig. 5의 실측 수치는 아님.

### 12. Random prompt masking과 μ

- section: method
- time: 70초
- message: GSM8K에서는 random prompt masking으로 \(\mu\)를 12나 24까지 늘렸을 때, \(\mu=2\)보다 적은 생성과 짧은 시간으로 같은 보상 수준에 도달하는 구간이 나타납니다.
- on-slide facts:
  - 왼쪽 · \(\mu=2,12,24\) 각각의 fixed/random 비교 · x축 생성 completion 수, y축 GSM8K correctness reward · 세 패널 전반에서 random 우세, fixed는 \(\mu=12,24\)에서 정체·하락 구간
  - 오른쪽 · random prompt masking의 세 \(\mu\)를 wall-clock 시간으로 비교 · 같은 보상 높이에서 도달 시점 비교 · 약 8–17시간 중반에는 \(\mu=24\)가 \(\mu=12\) 아래로 내려가는 구간
  - Fig. 5에서 fixed mask 구성과 \(p_{\rm mask}\) 값은 미기재
- source: §3.2, p. 5, §4.4, pp. 8–9, Fig. 5와 캡션, p. 9
- block: `split` 54:46, 좌 `toggle`에 동일 크기의 원본 `figure` 세 상태, 우 wall-clock `figure` 고정. 각 패널 축과 범례 유지.
- assets: Fig. 5 원본 패널 4개 크롭
- interaction: toggle — reveals: \(\mu\)만 바꿔 fixed/random의 보상 궤적을 같은 자리에서 비교하고, 옆의 고정 패널에서 생성 수 차이가 실제 시간에서도 나타나는지 확인. states: \(\mu=2\) → \(\mu=12\) → \(\mu=24\). 세 상태마다 기준 축과 오른쪽 패널 유지.

### 13. 마스킹 확률 ablation

- section: method
- time: 45초
- message: \(\mu=12\)의 GSM8K ablation에서는 낮은 마스킹 확률이 최종 보상을 조금 높였고, 높은 마스킹 확률에서는 후반 변동이 커졌습니다.
- on-slide facts:
  - 조건 · GSM8K correctness reward 대 RL step · \(\mu=12\) · \(p_{\rm mask}=0,0.1,0.3,0.5,0.7\)
  - 곡선 · \(0.1,0.3\)의 최종 보상은 \(0\)보다 조금 높음 · \(0\)은 변동이 작음 · \(0.5,0.7\)은 후반 불안정 · \(0.7\)은 약 2,300–2,500 step 하락 및 3,000 step 이후 급락
  - 본 학습 · \(p_{\rm mask}=0.15\) · Fig. 6 시험값에는 미포함
- source: §4.4 본문과 Fig. 6, pp. 8–9, App. D.1, p. 17
- block: `split` 68:32, 좌 `figure`, 우 `bullets`에 곡선과 조건
- assets: Fig. 6 원본 크롭, 축·범례
- interaction: none
- notes: derivation — 안정성은 §4.4 본문과 곡선을 기준으로 설명. Fig. 6 캡션은 \(0.1,0.3\)이 \(0\)보다 안정성도 개선한다고 서술.

### 14. s1K SFT와 실험 설정

- section: method
- time: 65초
- message: d1은 s1K로 SFT한 LLaDA 체크포인트에서 diffu-GRPO를 시작하며, 평가에서는 초기화 모델과 RL 모델에 다른 체크포인트 보고 규칙을 적용합니다.
- on-slide facts:
  - SFT · LLaDA-8B-Instruct, s1K 추론 문항 1,000개, 20 epochs · 4096 토큰에서 절단 및 모델 최대 길이까지 padding · PAD 토큰에도 loss
  - Algorithm 2 줄 2–5 · \((p_0,r_0),t\) 샘플 → response만 마스킹 → 마스크 위치의 가중 NLL → 파라미터 갱신
    \[
    L(\theta)=-\frac{1}{t|r_0|}\sum_{i=1}^{|r_0|}
    \mathbf1[r_t^i=\texttt{mask}]\,\log f_\theta(r_0^i\mid p_0\oplus r_t).
    \]
  - 수학·계획 RL · LLaDA-8B-Instruct 또는 s1K SFT 초기화 · 온라인 생성 256토큰 · LoRA \(r=128,\alpha=64\) · 4-bit · A100-80G 8장 · \(p_{\rm mask}=0.15\) · 학습률 \(3\times10^{-6}\)
  - 평가 · 0-shot greedy, 128/256/512토큰 · base·SFT는 최종 체크포인트 · RL은 600 step부터 100 step 간격으로 평가해 최고 점수 보고
- source: §3.3, p. 5, §4.1, p. 6, App. D.1–D.2, pp. 17–19, Algorithm 2
- block: `split` 53:47, 좌 `process` 및 `equation`에 SFT, 우 `groups`에 RL 설정과 평가 규칙
- assets: Algorithm 2 줄 2–5와 loss, SFT → diffu-GRPO 흐름
- interaction: none
- notes:
  - symbols — \(p_0\)는 프롬프트, \(r_0,r_t\)는 원래 응답과 가려진 응답, \(t\sim U(0,1)\)은 마스킹 시각, \(i\)는 응답 위치. 여기서 \(r_0,r_t\)는 응답을 뜻하며 RL의 보상 \(r_i\)와 구분.
  - derivation — \(p_0\)는 유지하고 Eq. 5로 \(r_t\) 생성 → 마스크 위치의 NLL을 \(t|r_0|\)로 정규화. 작은 배치에서 PAD 학습량을 확보하고 모델이 응답 종료를 익히도록 4096까지 padding.
  - SFT 설정 — 평가용 1% 제외, 2,460 steps · LoRA \(r=128,\alpha=256\) · 학습률 \(10^{-5}\) · A6000 2장.

### 15. 수학·계획의 최고 정확도

- section: results
- time: 45초
- message: 모델마다 가장 높은 점수를 낸 길이에서 비교하면 d1이 네 과제 모두 LLaDA를 앞섰고, 본문 향상 폭은 동일 길이의 별도 비교에서 나옵니다.
- on-slide facts:
  - Fig. 1 · LLaDA → 과제별 d1, 모델별 최고 길이와 정확도. GSM8K 78.2→82.1% (512→512), MATH500 36.2→40.2% (512→512), Countdown 20.7→42.2% (128→512, \(+21.5\) %p), Sudoku 11.7→22.1% (128→128, \(+10.4\) %p).
  - §4.2 본문 수치를 재현하는 Table 1의 **동일 길이** 셀. GSM8K 512에서 78.2→82.1 (\(+3.9\) %p) · MATH500 512에서 36.2→40.2 (\(+4.0\) %p) · Countdown 512에서 16.0→42.2 (\(+26.2\) %p) · Sudoku 256에서 6.7→16.7 (\(+10.0\) %p).
  - 평가 조건 · 0-shot greedy · LLaDA 최종 · 과제별 d1 최고 보고값, 600 step부터 100 step 간격 평가
- source: Fig. 1, p. 1, §4.1, Table 1, p. 6, §4.2, p. 7
- block: 상단 전폭 `figure` 4패널, 하단 `groups`에 동일 길이 \(\Delta\)와 평가 조건
- assets: 대표 그림 Fig. 1 원본, Table 1의 본문 향상 폭 계산 셀
- interaction: none

### 16. 과제별 모델의 길이별 정확도

- section: results
- time: 55초
- message: Table 1에서 diffu-GRPO를 적용한 두 모델은 모두 각자의 시작점을 앞섰고, d1은 RL 단독 모델을 12개 조건 중 11개에서 앞섰습니다.
- on-slide facts:
  - 정확도 %, 각 칸의 순서 **128 / 256 / 512토큰**. 0-shot greedy, 과제별 RL. base·SFT는 최종, RL은 600 step부터 100 step 간격 평가 중 최고값.

    | 모델 | GSM8K | MATH500 | Countdown | Sudoku |
    |---|---:|---:|---:|---:|
    | LLaDA-8B-Instruct | 68.7 / 76.7 / 78.2 | 26.0 / 32.4 / 36.2 | 20.7 / 19.5 / 16.0 | 11.7 / 6.7 / 5.5 |
    | LLaDA + SFT | 66.5 / 78.8 / 81.1 | 26.2 / 32.6 / 34.8 | 20.3 / 14.5 / 23.8 | 16.5 / 8.5 / 4.6 |
    | LLaDA + diffu-GRPO | 72.6 / 79.8 / 81.9 | 33.2 / 37.2 / 39.2 | 33.2 / 31.3 / 37.1 | 18.4 / 12.9 / **11.0** |
    | d1-LLaDA | 73.2 / 81.1 / 82.1 | 33.8 / 38.6 / 40.2 | 34.8 / 32.0 / 42.2 | 22.1 / 16.7 / **9.5** |

  - 시작점 대비 · diffu-GRPO > LLaDA 12/12 · d1 > SFT 12/12 · SFT > LLaDA 7/12
  - d1 − diffu-GRPO의 유일한 하락 조건 · Sudoku 512, \(9.5-11.0=-1.5\) %p
- source: §4.1–4.2, Table 1, pp. 6–7
- block: 전폭 정적 `table`, 하단 `callout`에 Sudoku 512 비교
- assets: Table 1 전체 48개 정확도
- interaction: none

### 17. 통합 학습과 코딩 평가

- section: results
- time: 65초
- message: 네 과제 통합 학습과 코딩으로 확장한 실험에서는 모델과 평가 길이에 따라 성능이 떨어지는 조건도 있었습니다.
- on-slide facts:
  - 통합 모델 · GSM8K·MATH500·Countdown·Sudoku의 학습 예시 수를 과제별로 맞춰 학습 · 셀은 **통합 정확도 % (Table 2 − Table 1, %p)** · 같은 모델 유형·과제·길이끼리 비교

    | 통합 모델 · 길이 | GSM8K | MATH500 | Countdown | Sudoku |
    |---|---:|---:|---:|---:|
    | diffu-GRPO · 128 | 72.4 (−0.2) | 30.2 (−3.0) | 27.7 (−5.5) | 22.9 (+4.5) |
    | diffu-GRPO · 256 | 78.2 (−1.6) | 36.6 (−0.6) | 19.5 (**−11.8**) | 15.7 (+2.8) |
    | d1 · 128 | 75.1 (+1.9) | 29.8 (−4.0) | 30.1 (−4.7) | 21.9 (−0.2) |
    | d1 · 256 | 81.1 (0.0) | 35.4 (−3.2) | 32.8 (+0.8) | 15.4 (−1.3) |

  - 직접 재계산 · 128토큰 6/8 하락, 256토큰 5/8 하락 · 전체 **11/16 하락, 4/16 상승, 1/16 동률** · 최대 하락 \(19.5-31.3=-11.8\) %p · Table 2에 512 미제시 · §4.2의 “without sacrificing accuracy” 서술과 대조
  - 코딩 모델 · KodCode-Light-RL-10K로 학습 · 정확도 %, 각 칸 **128 / 256 / 512토큰**. \(\Delta\)는 직전 초기화 체크포인트 대비 %p.

    | 모델 | HumanEval | MBPP |
    |---|---:|---:|
    | LLaDA-8B-Instruct | 27.4 / 35.3 / 37.8 | 36.2 / 41.2 / 40.4 |
    | + diffu-GRPO | 29.3 / 39.0 / **34.8** | 42.0 / 45.5 / 41.6 |
    | \(\Delta\) | +1.9 / +3.7 / **−3.0** | +5.8 / +4.3 / +1.2 |
    | LLaDA + s1K SFT | 21.3 / 32.3 / 32.9 | 40.1 / 39.7 / 41.2 |
    | + diffu-GRPO | 31.1 / 32.9 / **37.8** | 40.5 / 44.7 / 42.8 |
    | \(\Delta\) | +9.8 / +0.6 / +4.9 | +0.4 / +5.0 / +1.6 |

  - HumanEval · s1K SFT에서 세 길이 모두 base 대비 하락 · SFT+RL의 512는 base와 37.8%로 동률 · base+RL의 512는 \(−3.0\) %p · s1K의 코드 예시 부재를 적용 한계로 제시한 저자 판단
  - 공통 평가 · 0-shot greedy · base·SFT 최종, RL 최고 보고값
- source: §4.1–4.2, Tables 1–3, pp. 6–7, App. D.1–D.1.1, pp. 17–18
- block: `split` 53:47, 좌 통합 모델 `table`, 우 코딩 `table`. 각 표 하단에 조건과 반례 한 줄씩.
- assets: Tables 2–3 원점수, Table 1 동일 조건에서 다시 계산한 통합 모델 \(\Delta\)
- interaction: none

### 18. 다른 dLLM·AR 모델과 비교

- section: results
- time: 40초
- message: Fig. 3에서 과제별 d1은 GSM8K 1위와 MATH500 2위이며, 이 순위에는 서로 다른 shot 조건의 평가가 함께 들어 있습니다.
- on-slide facts:
  - GSM8K 막대 · Deepseek-7B 17.4, Mistral-7B 52.1, LLaMA3-8B 55.3, Dream-7B 77.2, LLaDA-8B 78.2, Qwen2.5-7B 78.9, d1-LLaDA-8B 82.1%
  - MATH500 막대 · 같은 모델 순서로 6.0, 13.1, 18.0, 39.6, 36.2, 41.1, 40.2%
  - LLaDA·과제별 d1 · 논문 자체 평가, 두 과제 모두 0-shot greedy, Table 1의 512토큰 셀 · LLaDA 최종, d1 최고 보고값
  - 그 외 5개 모델 · 논문이 Dream [48]에서 인용 · GSM8K 8-shot, MATH500 4-shot · 생성 길이와 체크포인트는 d1 논문 미기재
- source: §4.1, Table 1, p. 6, Fig. 3과 캡션, p. 8
- block: `split` 50:50, 벤치마크별 `bars` 7개씩, 각 막대에 shot 수 표시
- assets: Fig. 3의 두 벤치마크 수치와 shot 라벨
- interaction: none

### 19. 생성 길이와 유효 토큰

- section: analysis
- time: 50초
- message: 생성 길이를 늘리면 유효 토큰은 늘어나지만, 더 긴 출력을 허용했을 때 정확도가 어떻게 달라지는지는 과제마다 다릅니다.
- on-slide facts:
  - Fig. 4 · 유효 토큰은 PAD와 EOS를 제외한 토큰의 생성당 평균 · 0-shot, 128/256/512토큰 · MATH500·Countdown·Sudoku에서 모델별 평균이 대체로 비슷
  - 곡선 근거 · GSM8K 512에서 LLaDA + diffu-GRPO 약 310개, base 약 225개 · 그래프 판독값
  - 정확도 · GSM8K·MATH500은 네 모델 모두 길이에 따라 상승 · Sudoku는 네 모델 모두 하락 · 과제별 d1의 Sudoku 22.1→16.7→9.5%, 128→512에서 **−12.6 %p** · 0-shot greedy, RL 최고 보고값
  - §4.3의 저자 관찰 · RL 후 뚜렷한 CoT 길이 증가 미관찰 · 별도 CoT 길이 지표 미제시
  - App. A의 한계 · 사전 지정 생성 길이, RL rollout 256토큰 · 짧거나 긴 추론 경로 탐색을 제약할 수 있다는 저자 설명
- source: §4.1, Table 1, p. 6, §4.3, Fig. 4, p. 8, App. A, p. 15
- block: `split` 68:32, 좌 `figure`를 2×2로 재배열했다는 캡션과 공통 범례, 우 `deltas`와 `bullets`
- assets: Fig. 4 네 패널 크롭, d1 Sudoku 길이별 정확도 라벨
- interaction: none

### 20. GSM8K의 검산 사례

- section: analysis
- time: 55초
- message: 생성 응답에서 검산과 답 변경을 확인할 수 있으며, bakery 사례에서는 논문의 답 상자 색을 데이터셋 정답과 직접 대조해야 합니다.
- on-slide facts:
  - **76-star flag** · \((76-3\times8-2\times6)/5=8\)줄 · LLaDA-8B-Instruct 128·512 모두 정답, 512에서 더 상세한 식 · SFT 512에서 \(8\times5=40\)으로 역검산. “This matches the number of stars in the remaining rows”
  - **Bakery** · 오전 \(60\times2/3=40\), 남은 20, 절반 10 · 문제의 문장을 오후와 저녁에 그 10개를 균등 분배한다는 뜻으로 읽으면 오후 5 · **external** GSM8K test의 공식 채점 답은 10. SFT 512는 “However, this seems incorrect” 뒤에 오후 몫을 \(20/2=10\)으로 다시 해석. 512토큰 답과 상자 색은 base **5·빨강**, SFT **10·초록**, diffu-GRPO **10·빨강**, d1 **5·초록**. GSM8K 기준 SFT와 diffu-GRPO는 정답, base와 d1은 오답.
  - **Puppies** · \((3+4)/(8+12)\times100=35\%\) · “Let’s recheck the steps.” 뒤에도 같은 계산으로 정답 35 · App. E.4에 실린 상자, 상자 자체의 모델명·생성 길이 미기재
  - **external** 세 문항 모두 GSM8K test · 공식 답 8, 10, 35
- source: §4.3, pp. 7–8, App. E의 색 범례 p. 19, E.1–E.4 pp. 20–27. **external** GSM8K `grade_school_math/data/test.jsonl`, bakery 307행. [GSM8K 원본 저장소](https://github.com/openai/grade-school-math)
- block: `cards` 3열. Bakery 열에서 답·원문 상자 색·공식 채점 결과를 나란히 표시.
- assets: App. E의 세 문제와 짧은 영어 원문 발췌, bakery 원본 상자 색
- interaction: none

### 21. 정리와 토론

- section: closing
- time: 70초
- message: diffu-GRPO가 확보한 rollout 재사용의 이득을 바탕으로, 추정 오차와 평가 절차가 결과 해석에 어떤 영향을 주는지 토론할 수 있습니다.
- on-slide facts:
  - **정리** · mean-field로 시퀀스 확률 구성 → one-step으로 위치별 확률 추정 → random prompt masking으로 같은 응답 묶음을 여러 내부 업데이트에 사용
  - **근거 ① 평가 절차** · base·SFT 최종 vs RL의 600 step 이후 100 step 간격 최고값 · GSM8K 평가는 test split, 최고값 선택용 별도 split은 미기재 · 체크포인트 선택 규칙을 맞추면 향상 폭이 얼마나 달라질까?
  - **근거 ② 실제 설정과 ablation** · 본 학습 \(p_{\rm mask}=0.15\)는 Fig. 6에 미포함 · Fig. 6은 \(\mu=12\) 고정 · 본 학습의 \(\mu,G,\beta,\epsilon\)은 논문 미기재 · \(p_{\rm mask}\)와 \(\mu\)를 함께 바꾸면 Fig. 5의 생성 수 절감은 어느 범위에서 유지될까?
  - **근거 ③ 예시 채점** · bakery의 10과 5는 각각 초록·빨강 양쪽에 등장 · GSM8K 채점 답 10 · 동일한 기준으로 예시를 채점하면 검산이 정답률을 높인다는 근거는 얼마나 남을까?
  - **대가 ④ 해석** · 다른 completion 토큰의 실제 값이 빠진 \(q'\) 입력에서 한 번에 채점 · 원래 \(q\)에서의 반복 생성과 다른 조건 · d1은 one-step과 MC 사이의 추정 오차를 측정하지 않음 · 이 오차가 ratio와 KL에 얼마나 전달될까?
- source: §3.1–3.2, pp. 4–5, §4.1, p. 6, §4.4, Fig. 5–6, pp. 8–9, App. D.1–D.1.1, pp. 17–18, App. E, pp. 21–27. **external** bakery의 공식 채점 답. [GSM8K 원본 저장소](https://github.com/openai/grade-school-math)
- block: 어두운 statement, `split` 34:66, 좌 `lead`와 정리 흐름, 우 `groups`에 토론 4개. ④에만 `note`로 해석 표시.
- assets: none
- interaction: none
- notes: **external**, 토론 ④의 후속 연구 초록 각 한 줄 — GDPO는 one-step 추정의 큰 편향을 지적하고 ELBO 기반 시퀀스 우도를 제안. wd1은 current·old·reference 우도 근사에 따른 ratio의 분산·오차를 지적하고 ratio-free 목적식을 제안. AGRPO는 디노이징 스텝 단위로 최적화해 학습 정책과 추론 과정을 맞춤. [GDPO](https://arxiv.org/abs/2510.08554) · [wd1](https://arxiv.org/abs/2507.08838) · [AGRPO](https://arxiv.org/abs/2510.04019)

### 22. 감사합니다 / Q&A

- section: closing
- time: 10초
- message: 감사합니다. 질문과 토론을 받겠습니다.
- on-slide facts: [발표자 이름] · VILAB 논문 세미나 · 논문과 프로젝트 링크 · 코드 링크 및 **external** Apache-2.0
- source: p. 1, App. D.1, p. 17, **external** 코드 저장소 `LICENSE`. [논문](https://arxiv.org/abs/2504.12216v2) · [프로젝트](https://dllm-reasoning.github.io/) · [코드](https://github.com/dllm-reasoning/d1)
- block: 중앙 `lead`에 감사와 Q&A, 하단 `bullets`에 발표자와 링크
- assets: none
- interaction: none

## Not applied

- **C5·C9의 Table 1 toggle** — 덱의 toggle은 그림 상태용이므로 전체 48개 값을 정적 표에 올렸다. Fig. 5의 세 상태 비교에는 toggle을 적용했다.
- **C6의 결과 슬라이드 `tone: "wash"` 지정** — 조정 기록에 따라 구현 단계에서 결정할 항목으로 남겼다.
- **C8의 Fig. 7 토론 후보** — App. D.1의 Sudoku 3,800 step과 Fig. 7의 더 긴 가로축 차이는 21장에 넣지 않았다. 해당 곡선을 덱에서 생략했고, 토론은 지정된 네 항목에 시간을 배정했다.
- **C9의 생성 완료 상태로 시작하는 animation** — 빈 completion을 짧게 먼저 보여 주고, 그 자리에서 반복 생성이 일어나는 모습을 보여 주는 구성을 택했다.
- **최고 체크포인트를 test split에서 골랐다는 단정** — App. D.1.1은 GSM8K의 test 평가를 명시한다. 체크포인트 선택에 별도 split을 사용했는지는 확인할 수 없어, 21장에는 두 사실을 구분해 적었다.