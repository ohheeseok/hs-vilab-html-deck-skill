## Ledger

- Fig. 1 — use: 2. 대표 그림 전체. GenEval과 DrawBench 곡선은 방향만 표시.
- Fig. 2 — use: 7, 21. 7에서 네 컵 예시를 다시 그려 경로와 정책 계산을 애니메이션으로 구현. 21에서 목적함수 표기를 Eq. 5와 대조.
- Fig. 3 — use: 15. 기린 네 마리와 곰 왼쪽의 벤치 예시 크롭.
- Fig. 4 — use: 17. GenEval 정렬 방법 비교. 순위는 곡선 근거로 표시.
- Fig. 5 — use: 20, 21. PickScore에서 \(G=6,12,24\)의 학습 경과 및 App. B.3의 기본값과 대조.
- Fig. 6 — use: 19. GenEval·OCR의 품질 저하와 PickScore의 seed 간 다양성 저하 예시.
- Fig. 7 — use: 18(a), 20(b). Denoising Reduction과 OCR 잡음 크기 ablation.
- Table 1 — use: 15. GenEval Overall 막대와 SD3.5-M 기준 세부 지표 차이.
- Table 2 — use: 16, 19, 21. 과제별 test 성능, DrawBench 품질, PickScore의 보상·평가 중복.
- Table 3 — use: 17. T2I-CompBench++의 2D-Spatial 상승과 Texture 하락.
- Table 4 — use: 17. 미학습 객체 클래스 및 개수 평가.
- Fig. 9 — use: 18. OCR과 PickScore의 Denoising Reduction 곡선.
- Fig. 12 — use: 19. KL 유무에 따른 세 과제의 학습 곡선.
- Fig. 19 — use: 18. 동일 프롬프트의 네 샘플링 조건을 비교하는 토글.
- App. A 유도 — use: 10–12, 21. Fokker–Planck, score–velocity 관계, 역시간 이산화, 보장 범위.

## Sections

- `summary`: 요약 (2번, 0:35)
- `background`: 배경 (3–6번, 3:25)
- `method`: 방법 (7–14번, 8:20)
- `results`: 결과 (15–17번, 2:50)
- `analysis`: 분석 (18–20번, 3:30)
- `discussion`: 정리와 토론 (21–22번, 1:05)

표지 0:15 포함 총 20:00. 1920×1080 HTML 덱, 하단 진행 표시줄, 구간 구분 슬라이드 없이 22장. 인터랙션은 7번과 18번 두 장이며 대표 인터랙션은 7번.

## Slides

### 1. Flow-GRPO
- section: 없음
- message: 오늘은 Flow-GRPO가 연속 flow 모델에서 GRPO에 필요한 스텝별 정책 확률을 어떻게 얻는지 살펴봅니다.
- on-slide facts: 논문 부제 *Training Flow Matching Models via Online RL* · Jie Liu, Gongye Liu 외 · NeurIPS 2025 · VILAB 논문 세미나 · 발표자 `[이름]`
- source: p. 1
- block: `lead` 중앙 제목, 하단 발표 정보
- assets: none
- interaction: none

### 2. Flow-GRPO 요약
- section: `summary`
- message: Flow-GRPO는 결정론적 flow에 스텝마다 확률을 부여해 이미지 생성 모델을 online GRPO로 후학습합니다.
- on-slide facts: 기여 3개 — 시각별 marginal을 보존하는 ODE→SDE 변환과 Gaussian 정책 · 학습 rollout \(T=10\), 평가 \(T=40\) · SD3.5-M에서 과제 보상 개선 및 KL에 따른 품질·다양성 변화. Fig. 1은 GenEval 학습 곡선과 DrawBench 품질·선호도 곡선을 함께 표시하며 축에서 수치를 추정하지 않음.
- source: Abstract, §1 pp. 1–2, Fig. 1(a)–(c), §4 p. 5
- block: 어두운 statement · `split 44:56` · 왼쪽 `lead`와 `bullets` · 오른쪽 `figure`
- assets: Fig. 1(a)–(c) 전체, 패널 이름·축·범례 포함
- interaction: none

### 3. T2I 정렬과 LLM의 RL
- section: `background`
- message: 이 논문은 T2I 정렬에 LLM의 그룹 상대 정책 업데이트를 가져오면서 연속 flow에 맞는 정책 확률 계산을 마련합니다.
- on-slide facts:
  - T2I 정렬 다섯 갈래 — 미분 가능한 보상으로 직접 fine-tuning, Reward Weighted Regression(RWR), DPO 계열, PPO 계열 policy gradient(DDPO 등), training-free alignment.
  - LLM의 RL — PPO, value network를 두지 않는 GRPO, DeepSeek-R1.
  - 동시 연구 — [56] F5R-TTS는 TTS flow에서 velocity의 Gaussian 평균·분산을 예측하도록 재학습하고 GRPO 적용. [57] *Inference-Time Scaling for Flow Models via Stochastic Generation and Rollover Budget Forcing*은 SDE 확률성을 추론 시간 스케일링에 사용.
  - 직전 세미나 연결 한 줄 — d1은 masked diffusion LLM의 응답 확률을 one-step으로 추정하고, Flow-GRPO는 연속 flow의 디노이징 전이 밀도를 구성.
  - 화면 마지막 줄 — **연속 flow의 각 디노이징 스텝에서 GRPO 정책 확률비를 어떻게 구하는가?**
- source: §2 p. 3, [12] p. 11, [56]–[57] p. 14. d1은 직전 세미나 맥락.
- block: `groups` 3열 · 하단 `callout`
- assets: none
- interaction: none

### 4. Rectified Flow의 보간과 학습
- section: `background`
- message: Rectified flow는 데이터와 노이즈를 잇는 직선에서 목표 velocity를 만들고 모델이 그 velocity를 회귀하도록 학습합니다.
- on-slide facts:
  - Eq. 1 \(\displaystyle x_t=(1-t)x_0+t x_1,\quad t\in[0,1]\).
  - Eq. 2 \(\displaystyle \mathcal L(\theta)=\mathbb E_{t,x_0,x_1}\!\left[\|v-v_\theta(x_t,t)\|^2\right],\quad v=x_1-x_0.\)
  - \(x_0\) 데이터, \(x_1\) 초기 노이즈, \(x_t\) 보간 상태, \(v_\theta\) 모델이 예측하는 velocity. Eq. 1은 학습 입력 위치, Eq. 2는 velocity 회귀 오차를 계산. 생성 시간 방향 \(1\to0\).
- source: §3 p. 3, Eq. 1–2
- block: `split 58:42` · 왼쪽 `equation` · 오른쪽 `diagram`으로 보간과 생성 방향 표시
- assets: Eq. 1–2, \(t=0,1\) 보간 도식
- interaction: none

### 5. 디노이징의 MDP
- section: `background`
- message: 디노이징 모델의 행동은 다음 잠재 상태를 고르는 일이고, 보상은 마지막 이미지에서 한 번 주어집니다.
- on-slide facts: 상태 \(s_t=(c,t,x_t)\) · 행동 \(a_t=x_{t-1}\) · 정책 \(\pi_\theta(a_t\mid s_t)=p_\theta(x_{t-1}\mid x_t,c)\) · 환경 전이는 선택된 행동을 다음 상태에 반영 · 초기 조건은 프롬프트 \(c\)와 Gaussian 노이즈 · 종료 이미지 \(x_0\)에서만 \(R(x_0,c)\). 이산 스텝 인덱스 \(T\to\cdots\to0\), \(c\)는 한 rollout에서 고정.
- source: §3 p. 3, “Denoising as an MDP”
- block: `split 56:44` · 왼쪽 `process` · 오른쪽 `cards`로 상태·행동, 정책·전이, 종료 보상 배치
- assets: 디노이징 궤적 도식
- interaction: none

### 6. ODE 샘플링과 정책 확률
- section: `background`
- message: ODE 샘플러에서는 주어진 상태에서 다음 상태가 하나로 정해져 GRPO에 필요한 전이 밀도와 스텝별 탐색을 얻기 어렵습니다.
- on-slide facts:
  - Eq. 6 \(\mathrm dx_t=v_t(x_t)\,\mathrm dt\). \(v_t\)는 학습된 velocity field, \(\mathrm dt\)는 시간 변화, \(\mathrm dx_t\)는 그에 따른 상태 변화. 초기 노이즈와 프롬프트를 고정하면 경로가 고정.
  - 확률 계산 — 결정론적 한 스텝의 조건부 전이는 Dirac이며 Eq. 5의 일반적인 밀도비를 바로 형성할 수 없음. §4는 ODE에서 확률 계산의 비용을 divergence 추정과 연결.
  - 탐색 — 서로 다른 초기 seed는 서로 다른 경로를 만들 수 있고, 같은 중간 상태에서 다시 출발하면 스텝 자체의 새 난수는 없음.
- source: §4 “From ODE to SDE” pp. 4–5, Eq. 5–6
- block: `split 48:52` · 왼쪽 `equation`과 경로 `diagram` · 오른쪽 `cards` 2개
- assets: Eq. 6, 초기 노이즈를 고정한 ODE 경로 도식
- interaction: none

### 7. Flow-GRPO 샘플링 개요
- section: `method`
- message: 같은 상태에서 SDE의 다음 상태가 분포로 펼쳐지면 그 밀도로 정책을 비교하고, 완성 이미지들의 보상으로 그룹 advantage를 만들 수 있습니다.
- on-slide facts: Fig. 2를 다시 그린 단일 도식 · 프롬프트 “A photo of four cups” · ODE 경로, SDE 분기, 한 스텝 Gaussian, \(G\)개 이미지의 보상과 advantage · \(h>0\)는 역시간 한 스텝의 길이.
- source: Fig. 2 p. 4, Eq. 4·6–9 pp. 4–5, App. A pp. 17–18, App. C.3 p. 21
- block: 전체 폭 `diagram` + `animation` · 시작 화면에는 프롬프트와 초기 노이즈 점
- assets: Fig. 2를 단순화한 SVG 도식, 네 컵 예시, Gaussian 밀도 도식
- interaction: animation — **대표 인터랙션**. reveals: 고정된 경로가 확률적 경로로 바뀌고, 그 변화가 스텝별 정책 밀도를 제공하는 과정.
  1. **ODE 경로** — 고정한 초기 노이즈에서 한 경로를 그린 뒤 재실행 표시가 같은 선 위를 지나감. §4 Eq. 6.
  2. **SDE 분기** — 같은 시작점의 경로가 스텝별 Gaussian 잡음으로 갈라짐. 시각별 marginal 일치는 초기 노이즈까지 평균한 연속시간 분포에 해당함을 시각 단면에 표시. §4 Eq. 7–8, App. A Eq. 12–21.
  3. **한 스텝 확대** — 분기점 하나가 평균 \(\mu_\theta\), 좌표별 표준편차 \(\sigma_t\sqrt h\)인 Gaussian 도식으로 확대되고, 표본 위치에서 밀도를 읽음. §4 Eq. 9.
  4. **그룹 보상** — 완성 이미지 \(G\)개에 보상 \(R_i\)가 붙고 그룹 평균·표준편차를 거쳐 \(\hat A^i\)로 바뀜. 실제 rollout 그룹은 초기 노이즈도 달리함. Fig. 2, Eq. 4, App. C.3.

### 8. 종료 보상과 그룹 advantage
- section: `method`
- message: GRPO는 같은 프롬프트에서 완성한 이미지들의 보상을 그룹 안에서 표준화해 각 궤적의 advantage를 계산합니다.
- on-slide facts:
  - Eq. 3 \(\displaystyle \max_\theta\mathbb E_{\tau\sim\pi_\theta}\!\left[\sum_{t=0}^{T}\left(R(s_t,a_t)-\beta D_{\mathrm{KL}}\big(\pi_\theta(\cdot\mid s_t)\Vert\pi_{\mathrm{ref}}(\cdot\mid s_t)\big)\right)\right].\)
  - Eq. 4 \(\displaystyle \hat A_t^i=\frac{R_i-\operatorname{mean}_{j=1}^{G}R_j}{\operatorname{std}_{j=1}^{G}R_j},\qquad R_i=R(x_0^i,c).\)
  - \(\tau\)는 궤적, \(\beta\)는 KL 강도, \(\pi_{\mathrm{ref}}\)는 기준 정책. \(G\)는 프롬프트당 이미지 수, \(i\)는 이미지 인덱스. Eq. 3은 KL을 포함한 기대 보상, Eq. 4는 이미지의 상대 보상을 계산. 종료 보상으로 얻은 \(\hat A_t^i\)는 같은 궤적의 스텝에 공통 적용.
  - 대본용 가상 예 — \(G=4\), 보상 \((0,0.5,0.5,1)\), 평균 \(0.5\), 모집단 표준편차 약 \(0.354\), advantage 약 \((-1.41,0,0,1.41)\).
- source: §3 p. 3, §4 p. 4, Eq. 3–4
- block: `split 63:37` · 왼쪽 `equation` 2개 · 오른쪽 `process`로 이미지 → 보상 → 그룹 정규화
- assets: Eq. 3–4
- interaction: none

### 9. GRPO 정책 확률비와 clipping
- section: `method`
- message: GRPO는 수집한 각 행동의 현재·이전 정책 밀도비로 업데이트하고, 별도의 기준 정책 KL로 정책 변화를 제약합니다.
- on-slide facts:
  - Eq. 5 \(\displaystyle \mathcal J_{\mathrm{Flow\text{-}GRPO}}(\theta)=\mathbb E_{c,\{x^i\}\sim\pi_{\theta_{\mathrm{old}}}}\!\left[\frac1{GT}\sum_{i=1}^{G}\sum_{t=1}^{T}\!\left(\min\!\left[r_t^i\hat A_t^i,\operatorname{clip}(r_t^i,1-\epsilon,1+\epsilon)\hat A_t^i\right]-\beta D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})\right)\right].\) 합은 화면에서 \(x_t\to x_{t-1}\)의 \(T\)회 전이에 맞춰 재인덱싱.
  - \(\displaystyle r_t^i(\theta)=\frac{p_\theta(x_{t-1}^i\mid x_t^i,c)}{p_{\theta_{\mathrm{old}}}(x_{t-1}^i\mid x_t^i,c)}.\)
  - \(\theta\)는 업데이트 중인 정책, \(\theta_{\mathrm{old}}\)는 rollout 수집 정책, \(\pi_{\mathrm{ref}}\)는 KL 기준. 같은 상태·행동에서 분자와 분모를 평가. \(\epsilon\)은 clipping 폭, \(\hat A_t^i\)는 Eq. 4의 상대 보상. KL도 각 상태에서 계산.
- source: §4 p. 4, Eq. 4–5
- block: `equation` 목적함수 전체 폭 · 하단 `split 48:52`에 확률비 `equation`과 기호 `groups`
- assets: Eq. 5의 목적함수와 정책 확률비
- interaction: none

### 10. Fokker–Planck의 marginal 조건
- section: `method`
- message: SDE의 확산 항을 score를 이용한 drift 보정으로 상쇄하면 ODE와 같은 밀도 변화식을 얻습니다.
- on-slide facts:
  - Eq. 12 SDE \(\displaystyle \partial_t p_t=-\nabla\!\cdot(f_{\mathrm{SDE}}p_t)+\tfrac12\Delta_x(\sigma_t^2p_t)\).
  - Eq. 13 ODE \(\displaystyle \partial_t p_t=-\nabla\!\cdot(v_tp_t)\).
  - Eq. 14 일치 조건 \(\displaystyle -\nabla\!\cdot(f_{\mathrm{SDE}}p_t)+\tfrac12\Delta_x(\sigma_t^2p_t)=-\nabla\!\cdot(v_tp_t)\).
  - Eq. 15 항등식 \(\displaystyle \Delta_x(\sigma_t^2p_t)=\sigma_t^2\nabla\!\cdot(p_t\nabla\log p_t)\).
  - Eq. 16 조건을 만족하는 forward drift \(\displaystyle f_{\mathrm{SDE}}=v_t+\tfrac12\sigma_t^2\nabla\log p_t\).
  - \(p_t\)는 시각 \(t\)의 주변 밀도, \(\sigma_t\)는 시간에만 의존하는 잡음 계수, \(\Delta_x\)는 공간 Laplacian. 앞의 두 식은 밀도의 시간 변화, 뒤의 세 식은 동일한 밀도 변화를 만드는 drift를 계산. 같은 초기 marginal에서 시작하는 연속시간 구성.
- source: App. A p. 17, Eq. 10–17, 특히 Eq. 12–16
- block: `split 51:49` · 왼쪽 `equation` Eq. 12–13 · 오른쪽 `equation` Eq. 14–15 · 하단 `equation` Eq. 16
- assets: App. A Eq. 12–16, Eq. 14에서 상쇄되는 두 항에 같은 색 표시
- interaction: none

### 11. 역시간 SDE와 score
- section: `method`
- message: Rectified flow에서는 score를 velocity로 쓸 수 있으므로 기존 velocity 모델로 역시간 SDE의 drift를 계산합니다.
- on-slide facts:
  - Eq. 7 \(\displaystyle \mathrm dx_t=\left(v_t(x_t)-\tfrac{\sigma_t^2}{2}\nabla\log p_t(x_t)\right)\mathrm dt+\sigma_t\,\mathrm d\bar W_t.\)
  - App. A Eq. 27 \(\displaystyle \nabla\log p_t(x)=-\tfrac{x}{t}-\tfrac{1-t}{t}v_t(x).\)
  - Eq. 8 \(\displaystyle \mathrm dx_t=\left[v_t(x_t)+\tfrac{\sigma_t^2}{2t}\big(x_t+(1-t)v_t(x_t)\big)\right]\mathrm dt+\sigma_t\,\mathrm d\bar W_t.\)
  - \(\mathrm d\bar W_t\)는 역시간 Wiener 증가량. Eq. 7은 밀도를 보존하는 역시간 dynamics, Eq. 27은 \(x_t=(1-t)x_0+t x_1\)과 Gaussian \(x_1\)에서 score를 계산하는 관계, Eq. 8은 score를 대입한 샘플링 식. App. A의 연결 순서 — 일반 보간의 velocity–score 관계(Eq. 25) → rectified flow 계수 대입(Eq. 26) → score를 풀어냄(Eq. 27).
- source: §4 p. 5, Eq. 7–8, App. A pp. 17–18, Eq. 18–28
- block: `split 55:45` · 왼쪽 `equation` Eq. 7·27 · 오른쪽 `equation` Eq. 8과 기호 설명
- assets: Eq. 7–8, App. A Eq. 27
- interaction: none

### 12. Euler–Maruyama와 Gaussian 정책
- section: `method`
- message: Euler–Maruyama로 한 번 전진하면 다음 상태의 평균은 drift가 정하고 분산은 잡음 크기와 스텝 길이가 정합니다.
- on-slide facts:
  - Eq. 9의 역시간 표기 정리. \(h=t-t_{\mathrm{next}}>0\), \(\displaystyle \mu_\theta=x_t-h\left[v_\theta(x_t,t)+\frac{\sigma_t^2}{2t}\big(x_t+(1-t)v_\theta(x_t,t)\big)\right]\).
  - \(\displaystyle x_{t-h}=\mu_\theta+\sigma_t\sqrt h\,\varepsilon,\quad \varepsilon\sim\mathcal N(0,I)\quad\Longrightarrow\quad p_\theta(\cdot\mid x_t,c)=\mathcal N(\mu_\theta,\sigma_t^2hI).\)
  - \(t\)는 연속시간 좌표, \(h\)는 양의 스텝 길이, \(\varepsilon\)은 표준 Gaussian 벡터, \(I\)는 단위행렬. 프롬프트 \(c\) 조건은 \(v_\theta\)에 포함. \(\sigma_t=a\sqrt{t/(1-t)}\), \(a\)는 잡음 강도. 원문 Eq. 9의 drift에는 부호 있는 시간 변화량, Gaussian 분산에는 양의 시간 길이를 사용하도록 화면 표기를 정리.
  - 대본용 가상 예 — \(a=0.7,\ t=0.5\)이면 \(\sigma_t=0.7\). \(h=0.04\), 한 좌표에서 \(x_t=1\), drift \(=0.5\)라 두면 평균 \(0.98\), 표준편차 \(0.14\).
- source: §4 p. 5, Eq. 8–9, App. A p. 18, Eq. 28–29
- block: `split 64:36` · 왼쪽 `equation` 2개 · 오른쪽 `diagram`으로 평균과 좌표별 표준편차 표시
- assets: Eq. 9, 한 좌표의 조건부 Gaussian 단면
- interaction: none

### 13. Gaussian 정책의 확률비와 KL
- section: `method`
- message: 같은 공분산을 쓰는 Gaussian 정책에서는 현재·수집 정책의 로그 확률비와 현재·기준 정책의 KL이 각각 평균으로부터의 거리로 계산됩니다.
- on-slide facts:
  - \(\displaystyle \log r_t^i=\frac{\|y-\mu_{\mathrm{old}}\|^2-\|y-\mu_\theta\|^2}{2\sigma_t^2h},\quad y=x_{t-h}^i,\quad r_t^i=e^{\log r_t^i}.\)
  - \(\displaystyle D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\mathrm{ref}})=\frac{\|\mu_\theta-\mu_{\mathrm{ref}}\|^2}{2\sigma_t^2h}=\frac h2\left(\frac{\sigma_t(1-t)}{2t}+\frac1{\sigma_t}\right)^2\|v_\theta-v_{\mathrm{ref}}\|^2.\)
  - \(y\)는 수집한 행동, 세 평균은 동일한 \((x_t,t,c)\)에서 평가, 공분산은 \(\sigma_t^2hI\)로 공통. 첫 식은 관측 행동에서 두 정책을 비교하고, 두 번째 식은 조건부 분포 전체를 비교. \(v_\theta,v_{\mathrm{ref}}\)는 같은 입력의 velocity.
- source: §4 p. 4 Eq. 5, p. 5 Eq. 9와 바로 아래 KL 식. 로그 확률비는 Eq. 9의 Gaussian 밀도를 Eq. 5에 대입한 식.
- block: `split 48:52` · 왼쪽 `equation` 확률비 · 오른쪽 `equation` KL · 하단 공통 조건 `callout`
- assets: 로그 확률비, Gaussian KL 닫힌 꼴
- interaction: none

### 14. 보상과 학습 설정
- section: `method`
- message: 세 과제는 같은 SD3.5-M rollout 설정을 공유하고, 과제별로 보상과 KL 계수를 지정합니다.
- on-slide facts:
  - 공통 설정 — SD3.5-M, 해상도 512, rollout SDE \(T=10\), 평가 \(T=40\), \(G=24\), \(a=0.7\), LoRA \(r=32,\alpha=64\), NVIDIA A800 24장. KL 사용 시 \(\beta=0.04\) GenEval·OCR, \(0.01\) PickScore.
  - GenEval — 공식 템플릿으로 학습 프롬프트 생성. Position·Counting·Attribute Binding·Colors·Two Objects·Single Object 순으로 \(7:5:3:1:1:0\). 테스트 프롬프트와 객체 순서만 바꾼 변형을 학습에서 제거. Counting 보상 \(1-|N_{\rm gen}-N_{\rm ref}|/N_{\rm ref}\), 위치·색은 맞는 개수에 부분 보상과 속성 정답에 추가 보상. \(N_{\rm gen}\)은 검출 개수, \(N_{\rm ref}\)는 목표 개수.
  - OCR — “A sign that says …”, 학습 20K·테스트 1K. \(\max(1-N_e/N_{\rm ref},0)\), \(N_e\)는 최소 edit distance, 이 식의 \(N_{\rm ref}\)는 목표 문자열 길이. 보상과 test accuracy에 동일 식 사용.
  - PickScore — 사람의 이미지 쌍 선호 판단으로 학습한 프롬프트–이미지 점수.
  - DrawBench 자동 지표 — Aesthetic Score(미감), DeQA(저수준 품질), ImageReward·UnifiedReward(선호도 계열). Table 2는 DrawBench PickScore도 별도 보고.
- source: §4 p. 5, §5.1 p. 6, App. B.1·B.3–B.4 pp. 18–19, Table 2 p. 8
- block: `split 38:62` · 왼쪽 공통 설정 `groups` · 오른쪽 과제별 `groups` · 하단 DrawBench 지표 한 줄
- assets: GenEval Counting·OCR 보상 식, 설정과 평가 지표 목록
- interaction: none

### 15. GenEval 성능과 생성 예시
- section: `results`
- message: GenEval 규칙 보상으로 학습한 SD3.5-M은 Overall에서 32%p 올랐고, 세부 항목에서는 Position의 상승 폭이 가장 컸습니다.
- on-slide facts:
  - GenEval test Overall 막대 4개 — SD3.5-M 0.63 · SANA-1.5 4.8B 0.81 · GPT-4o 0.84 · SD3.5-M+Flow-GRPO 0.95. Flow-GRPO는 GenEval 과제 모델, KL 사용 조건은 Table 2에서 확인. 외부 모델 값은 [7] 또는 각 원 논문에서 인용.
  - SD3.5-M 기준 세부 지표 — Position \(0.24\to0.99\), **+75%p** · Counting \(0.50\to0.95\), **+45%p** · Attribute Binding \(0.52\to0.86\), **+34%p**.
  - Fig. 3 “A photo of four giraffes”의 목표 개수와 “A photo of a bench left of a bear”의 좌우 관계를 SD3.5-M 전후 이미지에서 확인.
- source: §5.2 p. 6, Table 1·Fig. 3 p. 7, Table 2 p. 8
- block: `split 56:44` · 왼쪽 가로 `bars`와 `deltas` · 오른쪽 2개 프롬프트 `figureNumbered` · 막대 레이블 24px 이상
- assets: Table 1에서 발췌한 Overall 및 세부 점수, Fig. 3의 Counting·Position 열 크롭
- interaction: none

### 16. OCR과 PickScore 성능
- section: `results`
- message: OCR과 PickScore도 각 보상에 맞춰 별도로 학습하면 개선되며, KL을 적용한 모델에서도 개선이 유지됩니다.
- on-slide facts:
  - OCR 보상 모델, OCR test accuracy — SD3.5-M **0.59** · KL 없음 **0.93** · KL 사용 **0.92**. KL 사용 모델의 기준 대비 **+33%p**.
  - PickScore 보상 모델, 과제 test 프롬프트의 PickScore — **21.72 / 23.41 / 23.31** 순으로 기본 / KL 없음 / KL 사용. KL 사용 모델의 기준 대비 **+1.59점**.
  - 같은 PickScore 보상 모델, DrawBench의 PickScore — **22.34 / 23.56 / 23.53**. 과제 test 점수와 평가 프롬프트를 열에서 구분.
- source: §5.1–5.2 p. 6, Table 2 p. 8
- block: `table` 전체 폭 · 하단 `deltas` 두 개에 각 지표와 평가 프롬프트 명시
- assets: Table 2의 SD3.5-M·OCR·Human Preference 행 발췌
- interaction: none

### 17. 정렬 방법 비교와 일반화
- section: `results`
- message: GenEval로 학습한 Flow-GRPO의 이득은 정렬 방법 비교와 별도 구성 평가에서도 관찰되지만, 일반화의 폭은 지표마다 다릅니다.
- on-slide facts:
  - GenEval 정렬 비교 — 동일 \(G\)로 수집한 그룹에서 SFT는 최고 보상 이미지, Flow-DPO는 최고·최저 보상 쌍으로 업데이트. Offline은 수집 모델 고정, online 비교군은 40 학습 스텝마다 갱신. Fig. 4에서 Flow-GRPO가 비교군보다 높고 online DPO가 offline DPO보다 높음 **[곡선 근거]**.
  - T2I-CompBench++ — Table 1과 동일한 GenEval 학습 모델, SD3.5-M 대비 2D-Spatial \(0.2850\to0.5447\) (**+0.2597**), Texture \(0.7338\to0.7236\) (**−0.0102**).
  - 별도 미학습 조건 — 60개 객체 클래스로 학습하고 20개 미학습 클래스에서 Overall \(0.64\to0.90\). 2–4개로 학습한 뒤 5–6개 \(0.13\to0.48\), 12개 \(0.02\to0.12\). 모두 Table 4의 SD3.5-M 대비.
- source: §5.2 pp. 6–8, Fig. 4, §5.3 pp. 9–10, Tables 3–4
- block: `split 50:50` · 왼쪽 Fig. 4 `figure`와 비교 조건 · 오른쪽 Table 3·4 발췌 `table` 2개
- assets: Fig. 4 축·범례 포함, Tables 3–4 발췌
- interaction: none

### 18. Denoising Reduction의 스텝 수
- section: `analysis`
- message: 10스텝 SDE rollout에는 눈에 띄는 품질 손실이 있지만, 세 과제의 KL 없는 ablation에서는 최종 보상을 유지하며 학습 시간을 줄였습니다.
- on-slide facts:
  - Fig. 7(a)와 Fig. 9 — KL 없는 \(T=5,10,40\) 비교. 논문은 \(40\to10\)에서 세 과제 모두 GPU-hours 기준 4배 넘는 가속과 비슷한 최종 보상을 보고. \(T=5\)의 추가 가속은 일관되지 않음.
  - Fig. 19 — 기본 SD3.5-M의 동일 프롬프트 격자. 40스텝 ODE/SDE는 시각적으로 유사하다는 저자 관찰. 10·5스텝 SDE의 색 변화와 세부 흐림 비교. 샘플 격자는 입력 이미지의 품질을, 학습 곡선은 그 rollout으로 달성한 보상을 보여 줌.
- source: §4 p. 5, §5.3 pp. 8–9, Fig. 7(a), App. C.2 p. 21 Fig. 9, App. D pp. 22–23, Fig. 19 p. 29
- block: `split 45:55` · 왼쪽 Fig. 7(a) `figure`와 Fig. 9 두 패널 · 오른쪽 Fig. 19 동일 위치 크롭 `toggle`
- assets: Fig. 7(a)·9의 축과 범례, Fig. 19(a)–(d)의 동일 프롬프트 크롭
- interaction: toggle — reveals: 40스텝 SDE를 같은 위치에 고정해 sampler 변경과 스텝 축소가 샘플에서 어떻게 다르게 보이는지 비교. GPU-hours 곡선은 항상 표시. states: ① SDE 40 / ODE 40 ② SDE 40 / SDE 10 ③ SDE 40 / SDE 5. 클리커로 순서대로 전환.

### 19. KL과 reward hacking
- section: `analysis`
- message: KL은 GenEval과 OCR의 DrawBench 품질 저하 및 PickScore의 시각적 다양성 붕괴를 완화하지만 보상 상승까지 더 많은 학습 스텝이 필요합니다.
- on-slide facts:
  - DrawBench DeQA, **기본 / KL 없음 / KL 사용** — GenEval 보상 모델 \(4.07/2.77/4.01\), OCR 보상 모델 \(4.07/3.66/4.06\). 같은 모델들의 test 과제 점수는 GenEval \(0.63/0.95/0.95\), OCR \(0.59/0.93/0.92\).
  - Fig. 6 “A photo of four apples”와 **“fuel low” 우주선 조종석** — KL을 뺀 GenEval·OCR 모델의 품질 비교. “Abraham Lincoln gives an outdoor speech to large crowd” — PickScore 보상 모델에서 seed를 바꿔도 KL 없는 출력이 유사한 스타일로 모이는 예.
  - Fig. 12 — 세 과제에서 KL의 초기 보상 상승 지연. 유사한 높은 보상에 도달하기까지의 학습 경과를 비교하고, Table 2 및 Fig. 6과 함께 조기 종료와 KL의 차이를 설명.
- source: §5.3 pp. 8–9, Table 2, Fig. 6, App. C.5 pp. 22–23, Fig. 12
- block: `split 48:52` · 왼쪽 `table`과 Fig. 12 `figure` · 오른쪽 Fig. 6 `figureNumbered`
- assets: Table 2의 test·DrawBench DeQA 발췌, Fig. 6의 세 프롬프트, Fig. 12(a)–(c)
- interaction: none

### 20. 잡음·그룹 크기와 적용 한계
- section: `analysis`
- message: 탐색 강도와 그룹 크기는 학습 안정성에 영향을 주며, 적절한 설정에서도 일부 프롬프트의 reward hacking과 비디오 확장 문제가 남습니다.
- on-slide facts:
  - OCR, Fig. 7(b) — \(a=0.1,0.4,0.7,1.0\) 비교. \(0.1\)에서 보상 향상이 느리고, \(0.7\to1.0\)의 추가 이득은 관찰되지 않음. 더 큰 잡음에서 보상 0 및 학습 실패는 §5.3의 서술이며, 해당 \(a\) 수치는 제시되지 않음.
  - PickScore, Fig. 5 — \(G=6,12\)는 불안정해지다 붕괴, \(G=24\)는 관찰 구간에서 안정. App. B.3의 기본값은 세 과제 공통 \(G=24\).
  - §6 한계 — KL 적용 시 더 긴 학습, 일부 프롬프트의 잔여 reward hacking. 비디오 확장에는 시간 일관성 등을 반영하는 보상 설계, 여러 보상의 균형, rollout·학습 비용 문제가 남음.
- source: §5.3 pp. 8–9, Figs. 5·7(b), §6 p. 10, App. B.3 p. 19
- block: `split 50:50` · Fig. 7(b)와 Fig. 5를 `figure`로 나란히 · 하단 한계 `groups`
- assets: Fig. 7(b), Fig. 5의 축·범례 포함 크롭
- interaction: none

### 21. 정리와 토론
- section: `discussion`
- message: 스텝별 Gaussian이 GRPO의 계산을 가능하게 했고, 실험을 해석하려면 연속시간 보장과 실제 rollout, 그리고 보상과 평가의 관계를 함께 봐야 합니다.
- on-slide facts:
  - 정리 — ODE → 시각별 marginal을 보존하는 SDE → Gaussian 전이의 확률비·KL. SD3.5-M에서 10스텝 학습 rollout, 과제 성능 개선, KL에 따른 학습 시간·품질·다양성 변화.
  - **근거 — 목적함수와 시간 표기.** Fig. 2는 KL의 상대를 \(\pi_{\theta_{\rm old}}\)로, Eq. 5는 \(\pi_{\rm ref}\)로 적음. Eq. 9는 \(x_{t+\Delta t}\)와 \(\sqrt{\Delta t}\)를 함께 사용. 수집 정책·기준 정책·양의 스텝 길이를 나눠 쓰면 실제 학습 절차를 어떻게 재현할 수 있는가?
  - **근거 — marginal 보장의 적용 범위.** App. A는 연속시간 유도. \(a>0\)이면 \(\sigma_t=a\sqrt{t/(1-t)}\)는 \(t\to1^{-}\)에서 발산. 학습은 10스텝 SDE이고 C.7의 고정 프롬프트 학습 경과 이미지는 40스텝 ODE. 실제 이산 시간표에서 시작점을 어떻게 처리하고, 학습 rollout의 시각별 marginal 오차를 어떻게 측정할 것인가?
  - **근거 — 보상과 평가의 독립성.** Table 2의 PickScore 학습 행에서 test PickScore는 \(21.72\to23.41/23.31\), DrawBench PickScore는 \(22.34\to23.56/23.53\) (기본 → KL 없음/있음). Fig. 6은 KL 없는 모델의 seed 간 다양성 저하를 보여 줌. GenEval에서도 중복 제거 후 학습·test가 공식 템플릿을 공유함. 보상과 독립적인 평가자, 템플릿 밖 프롬프트, seed 간 다양성 측정은 각각 어떤 결론을 시험하는가?
  - **대가 — 해석.** Fig. 5의 \(G\) ablation은 PickScore 한 과제이고 B.3은 세 과제에 \(G=24\)를 적용. \(T=10\)이면 프롬프트당 \(24\times10=240\)개 샘플 전이를 수집. 같은 GPU-hours에서 프롬프트당 이미지 수와 서로 다른 프롬프트 수의 배분을 바꾸면 advantage의 안정성과 일반화가 어떻게 달라지는가?
- source: Fig. 2·Eq. 5 p. 4, Eq. 9 p. 5, §5.1 p. 6, Table 2·Fig. 5 p. 8, Fig. 6 p. 9, App. A pp. 17–18, App. B.3 p. 19, App. C.7 p. 22
- block: 어두운 statement · 위쪽 `lead`와 짧은 `process` · 아래 `cards` 2×2에 토론 근거 배치
- assets: Fig. 2 목적함수 작은 크롭, Eq. 5·9 해당 항, Table 2 PickScore 발췌, Fig. 5 조건 라벨
- interaction: none

### 22. 감사합니다 · Q&A
- section: `discussion`
- message: 이제 정책 확률 계산과 실험 설계에서 남은 쟁점을 함께 토론하겠습니다.
- on-slide facts: 감사합니다 / Q&A · `[발표자 이름]`, VILAB · [논문 PDF](https://arxiv.org/pdf/2505.05470v5) · [공식 코드](https://github.com/yifan123/flow_grpo)
- source: p. 1, 논문 식별자 및 코드 링크
- block: `lead` 중앙 · 발표자와 링크는 하단 두세 줄
- assets: none
- interaction: none