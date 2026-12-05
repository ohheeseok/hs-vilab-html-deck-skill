## Ledger

- Fig. 1 — use: 13. 대표 그림. 모델별 최고 점수와 생성 길이를 함께 표시.
- Fig. 2 — use: 7. 생성, one-step 추정, 내부 업데이트별 prompt masking을 한 도식으로 다시 그림.
- Fig. 3 — use: 15. 두 벤치마크의 모델별 막대와 shot 수 유지.
- Fig. 4 — use: 19. 생성 길이별 effective token 수와 평가 정확도 비교.
- Fig. 5 — use: 17. 보상 대비 생성 수 세 패널과 wall-clock 패널을 한 화면에 배치.
- Fig. 6 — use: 18. GSM8K에서 prompt masking 확률 5종의 학습 곡선 비교.
- Table 1 — use: 13, 14, 19, 21. 과제별 결과, 통합 모델 비교 기준, 길이별 반례.
- Table 2 — use: 14. 통합 모델의 과제별 정확도와 Table 1 대비 차이.
- Table 3 — use: 16, 21. 초기화별 코딩 성능 변화와 HumanEval 반례.
- Algorithm 1 — use: 11. 줄 3–10을 rollout과 내부 업데이트로 배치.
- Fig. 7 — cut: 초기화별 학습 보상은 Table 1의 평가 정확도와 다른 지표이며, 학습 곡선 비교 시간은 추정기 절제인 Fig. 5–6에 배정.
- Algorithm 2 — use: 12. s1K의 response masking, loss, 파라미터 갱신.
- App. E — use: 20, 21. 76-star flag, bakery, puppies의 정답과 생성 과정 검산.

## Sections

- summary: 요약 (2장, 0:45)
- background: 배경 (3–6장, 4:15)
- method: 방법 (7–12장, 6:30)
- results: 결과 (13–16장, 3:15)
- analysis: 분석 (17–20장, 3:15)
- closing: 정리와 토론 (21–22장, 1:45)

1920×1080 HTML 기준. 표지 0:15를 포함해 발표 20분. 구간은 하단 진행 표시줄에만 표시한다. 대표 인터랙션은 7장 한 곳이며, 17장의 Fig. 5는 정적으로 유지한다.

## Slides

### 1. d1의 추론 강화 학습

- section: none
- message: 이 발표에서는 d1이 masked dLLM의 응답을 어떻게 채점하고 그 추정치를 RL에 쓰는지 살펴봅니다.
- on-slide facts: *d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning* · Siyan Zhao, Devaansh Gupta, Qinqing Zheng, Aditya Grover · arXiv:2504.12216v2 · VILAB 논문 세미나 · [발표자 이름]
- source: p. 1
- block: `lead` 중앙, 하단 `note`에 저자·세미나 정보
- assets: 논문 제목과 저자 정보
- interaction: none

### 2. d1의 접근과 기여

- section: summary
- message: d1은 masked dLLM에서 응답의 log-probability를 한 번의 forward로 추정해 GRPO를 적용하고, reasoning trace SFT와 결합합니다.
- on-slide facts: 논문이 하는 일 한 문장 자리 · 기여 3개 — mean-field와 one-step 추정, 내부 업데이트마다 random prompt masking을 쓰는 diffu-GRPO, s1K SFT → diffu-GRPO의 d1과 과제별 평가
- source: 초록, §1–3, pp. 1–5
- block: 어두운 statement 레이아웃, `lead` 위에 핵심 문장 자리, `cards` 아래 3열
- assets: none
- interaction: none

### 3. dLLM과 추론 강화의 연구 흐름

- section: background
- message: d1은 masked diffusion 언어 모델에 GRPO를 적용하면서 기존 추론 강화 연구와 만납니다.
- on-slide facts: dLLM — 연속 잠재 diffusion [5, 16] → masked diffusion · DiffuLLaMA · LLaDA · Dream · Block Diffusion / 추론 강화 — reasoning trace SFT의 s1·LIMO, RL의 PPO·GRPO·DeepSeek-R1-Zero / discrete diffusion의 RL — concrete score matching 기반 policy gradient [51]. 하단 질문 — 반복 unmasking으로 생성한 응답의 log-probability를 온라인 RL에서 어떻게 구할까?
- source: §5, p. 9, App. B, p. 15, 참고문헌 [4, 15, 17, 28, 30, 37, 38, 48, 49, 51]
- block: `groups` 3열 + 하단 `callout`
- assets: 관련 연구 목록
- interaction: none

### 4. Masked dLLM의 학습과 생성

- section: background
- message: LLaDA는 가려진 토큰의 원래 값을 예측하도록 학습하고, 생성할 때는 이 예측을 여러 단계에 걸쳐 반복합니다.
- on-slide facts:
  - Forward \(x_0\to x_t\) · 원래 토큰 유지 확률 \(\alpha_t=1-t\) · 마스크 확률 \(t\) · \(t=1\)에서 전부 마스킹. Reverse · 이미 드러난 위치 유지 · \(f_\theta\)로 마스크 위치 예측 · \(t\)가 감소하며 unmasking.
  - Eq. 1 · LLaDA NELBO, 데이터 NLL의 상계
    \[
    -\mathbb E_{\substack{t\sim U[0,1),\,x_0\sim p_{\rm data}\\
    x_t\sim q_{t|0}(\cdot\mid x_0)}}
    \left[\frac1t\sum_{k=1}^{|x_t|}
    \mathbf1[x_t^k=\mathrm{mask}]\log f_\theta(x_0^k\mid x_t)\right].
    \]
  - 기호 · \(x_0,x_t\) 원본·오염 시퀀스 · \(q_{t|0}\) forward 마스킹 분포 · \(k\) 위치 · \(f_\theta\) 양방향 예측기 · \(\mathbf1\) 마스크 위치 선택 · \(1/t\) 가중치. 계산값 · 마스킹된 위치의 원래 토큰에 대한 가중 NLL.
- source: §2.1, pp. 2–3, Eq. 1, App. C, p. 16, Eqs. 5–8. 유지·마스킹 확률은 §2.1과 Eq. 5 기준.
- block: `split` 40:60, 좌 `diagram`, 우 `equation`
- assets: forward/reverse 토큰 도식, Eq. 1
- interaction: none

### 5. GRPO의 advantage와 목적함수

- section: background
- message: GRPO는 같은 질문에서 뽑은 응답들의 보상으로 advantage를 구하고, 토큰별 likelihood ratio와 reference policy에 대한 시퀀스 KL로 정책을 갱신합니다.
- on-slide facts:
  - Eq. 2 · 논문이 쓰는 표준편차 정규화 없는 advantage
    \[
    A_i^k(\pi)=r_i(\pi)-\operatorname{mean}_{j=1}^{G}r_j(\pi),
    \qquad 1\le k\le |o_i|.
    \]
  - Eq. 3 · clipping이 적용된 토큰별 항의 평균과 시퀀스 KL
    \[
    \mathcal L_{\rm GRPO}(\theta)=
    \mathbb E_{\substack{q\sim\mathcal D\\o_{1:G}\sim\pi_\theta(\cdot\mid q)}}
    \left[\frac1G\sum_{i=1}^{G}\frac1{|o_i|}\sum_{k=1}^{|o_i|}
    \min\!\left(\rho_i^k A_i^k,\operatorname{clip}(\rho_i^k,1-\epsilon,1+\epsilon)A_i^k\right)
    -\beta D_{\rm KL}[\pi_\theta(\cdot\mid q)\Vert\pi_{\rm ref}(\cdot\mid q)]\right].
    \]
  - 기호 · \(q\sim\mathcal D\) 질문 · \(G\) 응답 수 · \(o_i^k,o_i^{<k}\) 응답 토큰과 앞 토큰들 · \(r_i\) 응답 보상 · \(A_i^k\) 응답 안에서 모든 위치에 공통 · \(\rho_i^k=\pi_\theta(o_i^k\mid q,o_i^{<k})/\pi_{\theta_{\rm old}}(o_i^k\mid q,o_i^{<k})\) · current/old/reference 정책 · \(\epsilon\) clipping 폭 · \(\beta\) KL 가중치.
- source: §2.2, p. 3, Eqs. 2–3. Eq. 3의 기대값 표기는 인쇄본의 \(\pi_\theta\)를 유지. §2.2의 rollout 설명과 Algorithm 1 줄 5는 old policy에서 샘플링.
- block: `split` 32:68, 좌 `equation` Eq. 2, 우 `equation` Eq. 3과 기호. **대본용 가상 수치** \(G=4,\ r=(0,1,1,2)\), 평균 \(1\), advantage \((-1,0,0,+1)\).
- assets: Eqs. 2–3
- interaction: none

### 6. AR과 dLLM의 log-probability

- section: background
- message: AR에서는 주어진 응답의 토큰별 log-probability를 정책당 한 번의 forward로 얻지만, masked dLLM의 생성 정책은 여러 번의 unmasking을 거쳐 같은 값을 바로 읽을 수 없습니다.
- on-slide facts:
  - AR chain rule · \(\log\pi_{\rm AR}(o\mid q)=\sum_{k=1}^{|o|}\log\pi_{\rm AR}(o^k\mid q,o^{<k})\). \(q\) 프롬프트 · \(o\) 주어진 응답 · \(o^{<k}\) 앞 토큰 · \(\pi_{\rm AR}\) AR 정책. 계산값 · 응답 전체의 정확한 log-probability, 시퀀스 KL에 쓰이는 로그비의 토큰별 분해.
  - Masked dLLM · 순차 분해 부재 · \(M\)단계 생성 정책 \(\pi_\theta\)는 \(f_\theta\) 호출 \(M\)회의 합성 · \(f_\theta\) 한 번의 위치별 예측과 최종 생성 정책의 확률 사이의 간극.
- source: §3, pp. 3–4, 각주 3, p. 4
- block: `split` 50:50, `compare` 안에 AR `equation`과 dLLM `diagram`
- assets: AR chain rule, 반복 unmasking 도식
- interaction: none

### 7. 응답 생성과 확률 추정

- section: method
- message: 응답은 반복 unmasking으로 만들고, 이미 생성한 응답의 토큰 확률은 프롬프트를 다시 마스킹해 한 번의 forward로 추정합니다.
- on-slide facts: 같은 \(q,o\)를 유지하는 좌→우 도식 · 실제 생성의 \(f_\theta\) 여러 번 · 마스크 패턴 하나당 추정의 \(f_\theta\) 한 번 · 내부 업데이트별 \(q'\)
- source: Fig. 2, §3.1–3.2, pp. 4–5, App. D Inference, p. 17
- block: 전체 폭 `animation` + `diagram`. Fig. 2를 단순화해 다시 그린 SVG. \(q\)와 \(o\)의 위치는 고정하고, 생성된 \(o\)는 채점 대상 행에 보존.
- assets: Fig. 2 재도식, prompt/completion 토큰 셀, \(f_\theta\) 호출 화살표
- interaction: animation — **대표 인터랙션**. reveals: 생성과 추정의 호출 횟수 차이, 같은 응답을 재사용할 때 바뀌는 추정 입력 ; beats:
  1. \(q\) 뒤에 전부 마스킹된 completion 표시. §3.1, Fig. 2 왼쪽.
  2. 반복 unmasking으로 \(o\) 채우기. 길이 \(N\)이면 \(N/2\) 스텝, 32토큰 블록을 왼쪽부터 처리하고 현재 블록에서 스텝당 confidence 상위 2토큰 공개. App. D, Fig. 2 왼쪽.
  3. 추정기 입력을 \(q'\)와 전부 마스킹된 completion으로 전환. 프롬프트 각 토큰의 마스크 확률 \(p_{\rm mask}\). §3.1, Fig. 2 가운데.
  4. \(f_\theta\) 한 번으로 모든 위치에서 저장해 둔 실제 \(o^k\)의 log-probability 읽기. §3.1, Fig. 2 가운데.
  5. 다음 내부 업데이트의 다른 prompt mask를 겹쳐 표시. 같은 \(q,o\), 달라진 \(q'\)와 추정값. §3.2, Fig. 2 오른쪽. 첫 상태는 진입 시 표시하고 이후 클릭마다 한 상태씩 전진.

### 8. 시퀀스의 mean-field 근사

- section: method
- message: mean-field 근사는 위치별 토큰 확률만으로 응답 전체의 log-probability를 계산할 수 있게 합니다.
- on-slide facts:
  - \[
    \log\pi_\theta(o\mid q)\approx
    \sum_{k=1}^{|o|}\log\pi_\theta(o^k\mid q).
    \]
  - 기호 · \(\pi_\theta\) 반복 디코딩으로 정의되는 정책 · \(q\) 원래 프롬프트 · \(o\) 생성된 응답 · \(o^k\) 위치 \(k\)의 토큰. 계산값 · \(q\)가 주어졌을 때 토큰 위치를 독립으로 두어 얻는 시퀀스 log-probability 근사.
  - Eq. 4와의 연결 · 시퀀스 KL에 필요한 current/reference 시퀀스 확률의 근사 · 위치별 확률의 계산은 다음 장.
- source: §3.1, p. 4, mean-field 근사, §3.2, p. 5, Eq. 4
- block: `split` 65:35, 좌 `equation`, 우 `diagram`에 위치별 로그값 → 합
- assets: mean-field 근사식, 토큰 위치별 합산 도식
- interaction: none

### 9. One-step 토큰 확률 추정

- section: method
- message: 일부가 가려진 프롬프트와 전부 가려진 completion을 넣으면 \(f_\theta\) 한 번으로 기존 응답의 모든 토큰을 채점할 수 있습니다.
- on-slide facts:
  - \[
    \log\pi_\theta(o^k\mid q)\approx
    \log f_\theta(o^k\mid q'\oplus\mathrm{mask}^{|o|}),
    \qquad k=1,\ldots,|o|.
    \]
  - 기호 · \(q'\) 프롬프트 각 토큰을 확률 \(p_{\rm mask}\)로 마스킹한 입력 · \(\oplus\) 연결 · \(\mathrm{mask}^{|o|}\) 응답 길이만큼의 마스크 · \(o^k\) 생성해 둔 채점 대상 토큰. 계산값 · 마스크 패턴 하나, 정책 하나에 대한 위치별 log-probability 추정치.
  - LLaDA의 Monte Carlo 추정 · 128샘플 · 온라인 RL에서 반복 forward로 커지는 계산 그래프와 메모리 비용이라는 저자 설명.
- source: §3.1, p. 4, Fig. 2 가운데, LLaDA [30] Algorithm 3에 대한 본문 설명. \(p_{\rm mask}=0.15\)는 App. D.1, p. 17.
- block: `split` 65:35, 좌 `equation`, 우 `compare`에 LLaDA MC와 one-step의 계산량 근거. **대본용 가상 예** 프롬프트 8토큰, \(p_{\rm mask}=0.15\), 기댓값 1.2토큰, 한 번의 추출에서 두 위치가 가려지는 사례.
- assets: one-step 추정식, 마스킹 입력 예시
- interaction: none

### 10. diffu-GRPO 목적함수

- section: method
- message: diffu-GRPO는 같은 마스킹 입력에서 얻은 추정 확률을 GRPO의 토큰별 ratio와 reference KL에 넣습니다.
- on-slide facts:
  - \[
    \begin{aligned}
    \mathcal L_{\rm diffu\text{-}GRPO}(\theta)
    =\mathbb E_{\substack{q\sim\mathcal D,\ q'\sim\mathrm{masking}(q)\\
                         o_{1:G}\sim\pi_{\theta_{\rm old}}(\cdot\mid q)}}
    \Bigg[&\frac1G\sum_{i=1}^G\frac1{|o_i|}\sum_{k=1}^{|o_i|}
    \min\!\left(
      \frac{\phi_{\pi_\theta}(o_i^k\mid q')}{\phi_{\pi_{\theta_{\rm old}}}(o_i^k\mid q')}A_i^k,\right.\\[-2pt]
      &\left.\operatorname{clip}\!\left(
      \frac{\phi_{\pi_\theta}(o_i^k\mid q')}{\phi_{\pi_{\theta_{\rm old}}}(o_i^k\mid q')},
      1-\epsilon,1+\epsilon\right)A_i^k\right)
    -\beta D_{\rm KL}[\phi_{\pi_\theta}(\cdot\mid q')\Vert
                        \phi_{\pi_{\rm ref}}(\cdot\mid q')]\Bigg].
    \end{aligned}
    \]
  - 기호 · \(\phi_\pi\) 정책 \(\pi\)의 추정 확률, 토큰에는 one-step, 시퀀스에는 mean-field 적용 · \(q\) rollout용 입력 · \(q'\) 추정용 입력 · \(A_i^k\) Eq. 2의 고정 advantage · \(G,i,k\) 응답 수·응답 번호·토큰 위치 · \(\epsilon,\beta\) clipping 폭·KL 가중치.
  - 계산값 · current/old 토큰 확률비의 clipped 목적항과 current/reference 시퀀스 KL.
- source: §3.1–3.2, pp. 4–5, Eq. 4, Algorithm 1 줄 5·8–10
- block: `equation` 전체 폭, 하단 `groups` 2열에 ratio와 KL 기호 설명
- assets: Eq. 4, Eq. 3과 대응하는 두 항의 강조 표시
- interaction: none

### 11. diffu-GRPO의 업데이트 순서

- section: method
- message: 한 번 생성하고 보상을 매긴 응답 묶음을 \(\mu\)번 재사용하며, 내부 업데이트마다 마스킹을 다시 뽑습니다.
- on-slide facts:
  - 줄 3–5 · current를 old로 복사 · 질문 \(q\) 샘플 · old policy로 \(G\)개 응답 생성. 줄 6 · 과제 보상 \(r_i\)와 Eq. 2 advantage 계산.
  - 줄 7–8 · 내부 업데이트 \(\mu\)회 · 매회 \(q'\) 재추출 · \(q,o_{1:G},\pi_{\theta_{\rm old}},A_i^k\) 고정. 줄 9–10 · current/old/reference의 확률 추정 · Eq. 4 계산 · current 정책 gradient update.
  - 보상 예 · GSM8K는 태그·형식·정수 보상과 정확 일치 \(+2\) · MATH500은 답 형식과 정답 \(\boxed{\phantom{x}}\)에 \(+2\) · Countdown은 주어진 수 모두 사용 및 목표 달성 \(1.0\), 수만 맞으면 \(0.1\) · Sudoku는 빈칸 정답 비율 · 코딩은 형식과 unit test 통과 비율 등.
- source: §3.2, p. 5, Algorithm 1 줄 3–10, App. D.1.1, pp. 17–18
- block: `split` 62:38, 좌 `process` 4단계에 rollout과 내부 루프 표시, 우 `bullets` 5개에 과제별 보상
- assets: Algorithm 1 줄 3–10, App. D.1.1 보상 항목
- interaction: none

### 12. s1K SFT와 d1 학습 설정

- section: method
- message: d1은 s1K의 reasoning trace로 LLaDA를 먼저 SFT한 뒤, 그 체크포인트를 diffu-GRPO의 출발점으로 사용합니다.
- on-slide facts:
  - SFT · s1K 1,000문항, 20 epochs, 길이 4096으로 자르고 padding · loss에 PAD 토큰 포함 · reasoning trace의 검산과 되돌아가기.
  - Algorithm 2 줄 2–5 · \((p_0,r_0),t\) 샘플 → response \(r_t\) 마스킹 → 아래 loss 계산 → \(\theta\) 갱신.
    \[
    L(\theta)=-\frac{1}{t|r_0|}\sum_{i=1}^{|r_0|}
    \mathbf1[r_t^i=\mathrm{mask}]\log f_\theta(r_0^i\mid p_0\oplus r_t).
    \]
    \(p_0\) 원래 프롬프트 · \(r_0,r_t\) 원본·마스킹 response · \(t\) 마스킹 시각 · \(i\) 위치. 계산값 · 마스킹된 response 위치의 길이 정규화 가중 NLL.
  - 수학·계획 RL · LLaDA-8B-Instruct 계열 · LoRA \(r=128,\alpha=64\) · 4-bit · A100-80G 8장 · 온라인 생성 256토큰 · \(p_{\rm mask}=0.15\) · 학습률 \(3\times10^{-6}\).
- source: §3.3, p. 5, §4.1, p. 6, App. D.1, p. 17, App. D.2, p. 19, Algorithm 2
- block: `split` 60:40, 좌 `process`와 `equation`으로 SFT, 우 `groups`에 초기화 경로와 RL 설정
- assets: Algorithm 2의 loss, LLaDA → SFT → diffu-GRPO 흐름
- interaction: none

### 13. 과제별 수학·계획 성능

- section: results
- message: 과제별 실험에서 diffu-GRPO를 적용한 두 경로 모두 각자 시작점보다 높았고, d1은 RL 단독을 12개 조건 중 11개에서 앞섰습니다.
- on-slide facts:
  - Fig. 1 · 모델별 최고 길이의 정확도, LLaDA → d1. GSM8K 78.2→82.1(512→512), MATH500 36.2→40.2(512→512), Countdown 20.7→42.2(128→512), Sudoku 11.7→22.1(128→128).
  - §4.2에 적힌 향상 폭을 재현하는 Table 1의 동일 길이 셀. 정확도 %, \(\Delta\)는 %p.

    | 과제 · 생성 길이 | LLaDA | SFT | diffu-GRPO | d1 | d1−LLaDA |
    |---|---:|---:|---:|---:|---:|
    | GSM8K · 512 | 78.2 | 81.1 | 81.9 | 82.1 | +3.9 |
    | MATH500 · 512 | 36.2 | 34.8 | 39.2 | 40.2 | +4.0 |
    | Countdown · 512 | 16.0 | 23.8 | 37.1 | 42.2 | +26.2 |
    | Sudoku · 256 | 6.7 | 8.5 | 12.9 | 16.7 | +10.0 |

  - 공통 평가 · 0-shot greedy · RL은 과제별 학습 · 전체 평가 길이 128/256/512 · base와 SFT는 최종, RL 두 모델은 600 step부터 100 step 간격 평가 중 최고 결과. Fig. 1의 최고 길이 비교에서 Countdown은 +21.5%p, Sudoku는 +10.4%p.
- source: Fig. 1, p. 1, §4.1, Table 1, p. 6, §4.2, pp. 6–7
- block: `split` 43:57, 좌 `figure` 대표 그림, 우 `table`에 본문 향상 폭의 셀과 평가 조건
- assets: Fig. 1 원본 크롭, Table 1의 셀 발췌
- interaction: none

### 14. 과제별 모델과 통합 모델

- section: results
- message: 네 과제를 함께 학습한 모델과 과제별 모델의 정확도 차이는 과제에 따라 방향과 크기가 달라집니다.
- on-slide facts:
  - GSM8K·MATH500·Countdown·Sudoku를 과제별 같은 수의 학습 예시로 맞춰 통합 학습 · diffu-GRPO와 d1 각각 통합 모델 한 개 · Table 2의 평가 길이 128/256.
  - 256토큰 0-shot greedy 발췌. 각 셀은 **통합 정확도 % (과제별 대비 %p)**. RL 결과는 §4.1의 최고 평가 규칙 적용.

    | RL 경로 | GSM8K | MATH500 | Countdown | Sudoku |
    |---|---:|---:|---:|---:|
    | diffu-GRPO | 78.2 (−1.6) | 36.6 (−0.6) | 19.5 (−11.8) | 15.7 (+2.8) |
    | d1 | 81.1 (0.0) | 35.4 (−3.2) | 32.8 (+0.8) | 15.4 (−1.3) |

- source: §4.1–4.2, pp. 6–7, Tables 1–2
- block: `lead`에 통합 학습 구성, 전체 폭 `table`
- assets: Table 2의 256토큰 열, Table 1의 동일 조건 셀
- interaction: none

### 15. 다른 dLLM·AR 모델과 비교

- section: results
- message: Fig. 3에서 d1은 GSM8K 1위와 MATH500 2위이며, 논문 자체 평가와 Dream에서 가져온 비교 수치는 shot 조건이 다릅니다.
- on-slide facts: 각 벤치마크 막대 7개 · 자체 평가 LLaDA와 과제별 d1, 0-shot greedy, Table 1의 512토큰 셀 · GSM8K 78.2→82.1(+3.9%p) · MATH500 36.2→40.2(+4.0%p) · Dream [48]에서 가져온 나머지 모델은 GSM8K 8-shot, MATH500 4-shot · MATH500 최고 막대 Qwen2.5-7B 41.1% · 외부 모델 생성 길이와 체크포인트는 Fig. 3 기준 확인 필요.
- source: §4.1, Table 1, p. 6, Fig. 3과 캡션, p. 8
- block: `split` 50:50, 벤치마크별 `bars`, 각 막대에 shot 수 표시
- assets: Fig. 3의 막대 데이터와 평가 조건
- interaction: none

### 16. 코딩 과제의 diffu-GRPO

- section: results
- message: 코딩 RL의 이득은 두 초기화에서 관찰되지만, base에서 시작한 HumanEval 512토큰 조건에서는 정확도가 3.0%p 내려갑니다.
- on-slide facts:
  - KodCode-Light-RL-10K로 학습한 코딩 모델 · base와 s1K SFT 체크포인트에서 각각 시작 · 0-shot greedy · 초기화 체크포인트 대비 RL 후 정확도 차이, 단위 %p.

    | 초기화 | HumanEval 128 / 256 / 512 | MBPP 128 / 256 / 512 |
    |---|---|---|
    | LLaDA-8B-Instruct | +1.9 / +3.7 / **−3.0** | +5.8 / +4.3 / +1.2 |
    | LLaDA + s1K SFT | +9.8 / +0.6 / +4.9 | +0.4 / +5.0 / +1.6 |

  - 반례 셀 · HumanEval 512, base 최종 37.8% → base 초기화 RL 최고 평가 34.8%. §4.2의 적용 조건 · s1K에 코드 예시가 없어 코딩용 SFT 데이터로 적합하지 않다는 저자 판단.
- source: §4.1, p. 6, §4.2, Table 3, p. 7, App. D.1–D.1.1, pp. 17–18
- block: `split` 72:28, 좌 `table`에 두 벤치마크, 우 `deltas`에 HumanEval 512 한 지표
- assets: Table 3의 두 \(\Delta\) 행과 HumanEval 512 셀
- interaction: none

### 17. Random masking과 내부 업데이트

- section: analysis
- message: GSM8K 학습에서 random masking으로 응답 묶음당 업데이트를 2회에서 12회나 24회로 늘렸을 때, 같은 보상 수준에 더 적은 생성과 더 짧은 시간으로 도달하는 경향이 나타납니다.
- on-slide facts: Fig. 5 왼쪽 세 패널 · \(\mu=2,12,24\) 각각 fixed/random masking · x축 생성한 completion 수 · y축 GSM8K correctness reward. 오른쪽 · random masking의 세 \(\mu\) · x축 wall-clock 시간 · 같은 reward 높이에서 도달 시점 비교. §3.2의 설명 · 내부 업데이트마다 달라지는 \(q'\) · rollout 재사용 · 필요한 외부 반복과 생성 수 감소.
- source: §3.2, p. 5, §4.4, pp. 8–9, Fig. 5, p. 9
- block: `figureNumbered`에 네 패널 고정 배치, 축과 범례 유지. 세 \(\mu\)의 곡선과 공통 시간 비교를 한눈에 봐야 하므로 toggle의 상태 전환 비용이 큼.
- assets: Fig. 5 전체 크롭, 공통 축과 범례
- interaction: none

### 18. Prompt masking 확률 절제

- section: analysis
- message: \(\mu=12\)의 GSM8K 절제에서 가벼운 masking은 보상 곡선을 개선했고, 높은 masking은 학습 후반을 불안정하게 만들었습니다.
- on-slide facts: Fig. 6 · GSM8K correctness reward 대 RL step · \(\mu=12\) · \(p_{\rm mask}=0,0.1,0.3,0.5,0.7\) · \(0.1,0.3\)에서 \(0\) 대비 안정성과 최종 보상 개선 · \(0.5,0.7\) 후반 불안정 · \(0.7\)에서 약 3,000 step 이후 뚜렷한 하락. App. D.1의 본 학습 \(p_{\rm mask}=0.15\), Fig. 6의 시험값 목록에는 미포함.
- source: §4.4, pp. 8–9, Fig. 6, p. 9, App. D.1, p. 17
- block: `split` 70:30, 좌 `figure`에 축과 범례, 우 `bullets`에 추세·절제 조건·본 학습값
- assets: Fig. 6 원본 크롭
- interaction: none

### 19. 생성 길이와 유효 토큰

- section: analysis
- message: 생성 길이를 늘리면 유효 토큰 수는 늘지만, Sudoku 정확도는 네 모델 모두에서 떨어지고 RL 뒤 CoT 길이의 뚜렷한 증가도 관찰되지 않았습니다.
- on-slide facts: Fig. 4 · 유효 토큰은 PAD와 EOS를 제외한 토큰의 평균 · 0-shot, 생성 길이 128/256/512 · MATH500·Countdown·Sudoku에서 방법 간 유효 토큰 수가 대체로 비슷. Table 1 · GSM8K와 MATH500은 길이에 따라 정확도 상승 · 과제별 d1 Sudoku 22.1→16.7→9.5%, 128→512에서 −12.6%p · 해당 RL 결과는 최고 평가 체크포인트. §4.3 · post-RL CoT 길이 증가 미관찰이라는 저자 보고, Fig. 4의 직접 측정값은 유효 토큰 수.
- source: §4.1, Table 1, p. 6, §4.3, Fig. 4, p. 8
- block: `split` 68:32, 좌 `figure`에 Fig. 4, 우 `deltas`에 d1 Sudoku 길이 차이 한 지표와 `bullets`에 측정 정의
- assets: Fig. 4 원본 크롭, Table 1의 d1 Sudoku 3개 셀
- interaction: none

### 20. 검산 사례와 적용 한계

- section: analysis
- message: 부록의 응답에는 검산과 재계산이 나타나지만, bakery 사례처럼 맞았던 답을 검산 중에 틀린 답으로 바꾸기도 합니다.
- on-slide facts:
  - **76-star flag** · \((76-3\cdot8-2\cdot6)/5=8\)줄 · base의 128·512 모두 정답, 512에서 더 상세한 풀이 · SFT 512의 \(8\times5=40\) 역검산과 정답 8.
  - **Bakery** · \((60-40)/2/2=5\)개 · 512토큰에서 base·d1은 5, diffu-GRPO 단독은 10 · SFT는 오후 몫 5까지 계산한 뒤 오후·저녁 합계 10으로 답을 바꿔 오답.
  - **Puppies** · \((3+4)/(8+12)=35\%\) · App. E.4의 d1 예시는 이미 맞는 식을 다시 확인한 뒤 정답 35에 도달 · 예시의 생성 길이는 확인 필요.
  - **적용 한계** · LLaDA의 사전 지정 생성 길이 · RL rollout 256토큰 · 짧거나 긴 추론 경로 탐색이 제약될 수 있다는 저자 설명.
- source: §4.3, pp. 7–8, App. A, p. 15, App. E.1–E.4, pp. 20–27
- block: `cards` 3열에 문제·검산·모델별 결과, 하단 `callout`에 고정 길이 조건
- assets: App. E의 세 문제와 답, 검산·재계산 구간 발췌
- interaction: none

### 21. 정리와 토론

- section: closing
- message: d1의 핵심은 반복 생성과 one-step 채점을 분리한 데 있으며, 토론에서는 이 근사와 평가 절차에 얼마나 의존하는지 살펴볼 수 있습니다.
- on-slide facts:
  - 정리 · mean-field로 시퀀스 확률 구성 · one-step으로 토큰 확률 추정 · random prompt masking으로 rollout을 여러 내부 업데이트에서 재사용.
  - **근거 · 평가 절차** — base·SFT 최종과 RL 최고 체크포인트의 비대칭, 같은 절차에서도 관찰된 HumanEval 512의 −3.0%p. 체크포인트 선택 규칙을 맞추면 과제별 RL 이득은 얼마나 유지되는가?
  - **근거 · 절제 범위** — 본 학습 \(p_{\rm mask}=0.15\), Fig. 6은 \(\mu=12\)에서 \(0,0.1,0.3,0.5,0.7\). \(\mu\)와 \(p_{\rm mask}\)를 함께 바꾸면 Fig. 5의 생성 수 절감이 어느 범위에서 유지되는가?
  - **근거 · 정성 예시** — §4.3의 정답으로 이어지는 자기수정 설명, App. E.2 bakery의 SFT 답 \(5\to10\). 검산 시도 중 실제 정답률을 높이는 경우의 비율은 얼마인가?
  - **대가 · 해석** — 원래 \(q\)에서 반복 unmasking으로 얻은 응답을 \(q'\)에서 한 번에 채점하고 위치별 확률을 곱하는 설계. 생성 정책과의 차이가 likelihood ratio와 시퀀스 KL에 얼마나 반영되는가?
- source: §3.1–3.2, pp. 4–5, §4.1–4.4, pp. 6–9, Table 3, Fig. 5–6, App. D.1, p. 17, App. E.2, p. 23
- block: 어두운 statement 레이아웃, `split` 36:64, 좌 `lead`와 정리 키워드, 우 `groups`에 토론 4개
- assets: none
- interaction: none

### 22. 감사합니다 / Q&A

- section: closing
- message: 감사합니다. 질문과 토론을 받겠습니다.
- on-slide facts: [발표자 이름] · VILAB 논문 세미나 · [논문](https://arxiv.org/abs/2504.12216v2) · [프로젝트](https://dllm-reasoning.github.io/) · [코드](https://github.com/dllm-reasoning/d1)
- source: p. 1, App. D.1, p. 17
- block: `lead`에 감사와 Q&A, 하단 `bullets` 4줄에 발표자·논문·프로젝트·코드
- assets: none
- interaction: none