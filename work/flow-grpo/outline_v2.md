## Ledger

- Fig. 1 — cut: (a)는 GenEval 학습 곡선, (b)–(c)는 GenEval 보상으로 학습한 KL 적용 모델의 DrawBench 막대그래프. 결과는 14번·19번에서 Table 1–2와 과제별 이미지로 제시.
- Fig. 2 — use: 8. 네 컵 프롬프트와 병렬 SDE rollout을 개념도에 반영. 목적함수 표기는 6번 발표자 메모에서 Eq. 5와 대조.
- Fig. 3 — use: 14. 기린 개수와 곰·벤치 배치 예시.
- Fig. 4 — use: 16. GenEval 정렬 방법 비교.
- Fig. 5 — use: 20. PickScore의 그룹 크기 ablation.
- Fig. 6 — use: 19. GenEval·OCR·PickScore 상태별 크롭.
- Fig. 7 — use: 18(a), 20(b). GenEval의 rollout 스텝 수와 OCR의 노이즈 강도 ablation.
- Table 1 — use: 14. 모델 계열별 GenEval 결과 8행.
- Table 2 — use: 15, 19. 과제별 test 결과와 DrawBench 품질·선호도.
- Table 3 — use: 17. T2I-CompBench++의 개선과 Texture 하락.
- Table 4 — use: 17. 미학습 객체 클래스와 개수 조건.
- Fig. 8 — use: 16. PickScore에서 DDPO·ReFL과 비교.
- Fig. 9 — use: 18. OCR·PickScore 곡선 판독을 캡션과 대본에 반영.
- Fig. 10 — use: 20. 초기 노이즈 ablation 결과 한 줄.
- Fig. 11 — cut: FLUX.1-Dev 결과는 15번에서 평가 프롬프트가 명시된 Table 7로 제시.
- Fig. 12 — cut: 곡선의 시각화는 생략. KL 적용 시 초기 보상 상승 지연은 19번 캡션과 21번 토론의 근거.
- Fig. 13 — cut: GenEval 정성 예시는 14번 Fig. 3과 19번 Fig. 6에서 제시.
- Fig. 14 — cut: OCR의 KL 비교는 19번 Fig. 6의 우주선 조종석 예시로 제시.
- Fig. 15 — cut: PickScore의 seed 간 다양성 비교는 19번 Fig. 6에서 제시.
- Fig. 16 — cut: GenEval 학습 경과 이미지 생략. 21번에서 App. C.7의 샘플링 조건을 인용.
- Fig. 17 — cut: OCR 학습 경과 이미지 생략. 15번 test 결과와 19번 KL 비교를 사용.
- Fig. 18 — cut: PickScore 학습 경과 이미지 생략. 15번 test 결과와 19번 seed 비교를 사용.
- Fig. 19 — use: 18. 동일 타일의 ODE 40 / SDE 40 / SDE 10 / SDE 5 전환.
- Table 5 — cut: ORW의 학습 중 점수 표 생략. 16번은 Fig. 4와 Fig. 8의 비교에 집중.
- Table 6 — cut: 표 자체는 생략. 21번에서 다양성 측정의 표본 구성과 비교 범위를 인용.
- Table 7 — use: 15. PickScore로 학습한 FLUX.1-Dev의 DrawBench 결과.
- App. A 유도 — use: 9–12, 21. Fokker–Planck 조건, 역시간 drift, score 치환, 이산화와 보장 범위.

## Sections

- `summary` — 요약 (2번, 30초)
- `background` — 배경 (3–7번, 255초)
- `method` — 방법 (8–13번, 410초)
- `results` — 결과 (14–17번, 195초)
- `analysis` — 분석 (18–20번, 180초)
- `discussion` — 정리와 토론 (21–22번, 120초)

표지 10초를 포함해 **22장, 1,200초**. 1920×1080 HTML, 하단 진행 표시줄, 구간 구분 전용 슬라이드 없음. 인터랙션은 **3장**이며 8번이 대표 인터랙션이다. 클리커는 슬라이드 이동과 8번 beat 진행에 사용하고, 18·19번의 토글은 숫자키와 화면 버튼으로 조작한다.

## Slides

### 1. Flow-GRPO
- section: 없음
- message: 오늘은 Flow-GRPO가 연속 flow 모델에서 GRPO에 필요한 스텝별 정책 확률을 어떻게 얻는지 살펴봅니다.
- on-slide facts: *Training Flow Matching Models via Online RL* · Jie Liu, Gongye Liu 외 · NeurIPS 2025 · VILAB 논문 세미나 · `[발표자 이름]`
- source: p. 1, 제목·저자·학회 각주
- block: `lead` 중앙 제목 · 하단 발표 정보
- assets: none
- interaction: none
- time: 10초

### 2. Flow-GRPO 요약
- section: `summary`
- message: Flow-GRPO는 결정론적 flow를 스텝별 전이 밀도를 계산할 수 있는 SDE로 바꿔 online GRPO를 적용합니다.
- on-slide facts: 기여 세 카드. ① 연속시간 marginal을 보존하는 ODE→SDE 변환과 Gaussian 정책 ② Denoising Reduction, SD3.5-M 학습 rollout 10스텝·평가 40스텝 ③ GenEval·OCR·PickScore 과제별 개선, KL에 따른 품질·다양성과 학습 시간 변화
- source: Abstract, §1 pp. 1–2, §4 p. 5, §5.2–5.3 pp. 6–9, Table 2
- block: 어두운 statement · 상단 `lead` · 하단 `cards` 3개
- assets: none
- interaction: none
- time: 30초

### 3. T2I 정렬과 LLM의 RL
- section: `background`
- message: Flow-GRPO는 LLM에서 쓰인 그룹 기반 정책 업데이트를 이미지 생성에 적용하면서 연속 flow의 샘플러를 바꿉니다.
- on-slide facts:
  - T2I 정렬 다섯 갈래. 미분 가능한 보상으로 직접 fine-tuning(ReFL) · RWR(Flow-RWR, ORW) · DPO 계열(Diffusion-DPO, Flow-DPO) · PPO 계열 policy gradient(DDPO) · training-free(Sampling Demons).
  - LLM의 RL. PPO · value network를 따로 학습하지 않는 GRPO · DeepSeek-R1.
  - 동시 연구. [56] **F5R-TTS**는 flow의 velocity 분포에서 Gaussian 평균·분산을 예측하도록 재학습한 뒤 GRPO 적용. [57] **Inference-Time Scaling for Flow Models via Stochastic Generation and Rollover Budget Forcing**은 SDE 확률성을 추론 시간 스케일링에 사용.
  - 직전 세미나 연결 한 줄. d1은 masked diffusion LLM의 응답 확률을 one-step으로 추정하고, Flow-GRPO는 연속 flow의 디노이징 전이 밀도를 구성.
  - 화면 마지막 줄. **연속 flow에서 스텝별 정책 확률과 탐색을 어떻게 얻는가?**
- source: §2 p. 3, §5.2 pp. 6–7, App. C.1 pp. 19–21, [12], [53], [56]–[57]. d1은 직전 VILAB 세미나 맥락.
- block: `groups` 3열 · d1 연결 한 줄 · 최하단 `callout`
- assets: none
- interaction: none
- time: 45초

### 4. Rectified Flow와 디노이징 MDP
- section: `background`
- message: Rectified flow의 velocity는 디노이징 경로를 만들고, MDP에서는 그 경로의 다음 잠재 상태를 행동으로 봅니다.
- on-slide facts:
  - Eq. 1 \(\displaystyle x_t=(1-t)x_0+t x_1,\quad t\in[0,1]\).
  - Eq. 2 \(\displaystyle \mathcal L(\theta)=\mathbb E_{t,x_0,x_1}\!\left[\|v-v_\theta(x_t,t)\|^2\right],\qquad v=x_1-x_0.\)
  - MDP 도식. 상태 \(s_t=(c,t,x_t)\) · 행동 \(a_t=x_{t-1}\) · 정책 \(\pi_\theta(a_t\mid s_t)=p_\theta(x_{t-1}\mid x_t,c)\) · 환경은 선택된 상태로 결정론적으로 전이 · 초기 프롬프트와 Gaussian 노이즈 · 종료 이미지 \(x_0\)에서만 \(R(x_0,c)\).
- source: §3 p. 3, Eq. 1–2, “Denoising as an MDP”
- block: `split 54:46` · 왼쪽 `equation`과 데이터–노이즈 보간선 · 오른쪽 `diagram`으로 상태·행동·종료 보상 연결
- assets: Eq. 1–2, 보간선과 디노이징 MDP 도식
- interaction: none
- time: 55초
- notes:
  - symbols: Eq. 1–2의 \(t\)는 연속시간, \(x_1\)은 노이즈 끝점, \(x_0\)는 데이터 끝점. MDP의 \(t\)는 이산 스텝 인덱스이며 초기 상태는 \(x_T\). \(c\)는 궤적에서 고정되는 프롬프트.
  - derivation: Eq. 1의 \(t\) 미분이 회귀 목표 \(v\). Eq. 2는 이 목표와 모델 예측 사이의 제곱오차를 계산. 생성은 연속시간 \(1\to0\), MDP는 \(T\to0\).

### 5. GRPO의 그룹 advantage
- section: `background`
- message: GRPO는 같은 프롬프트에서 생성한 이미지들의 종료 보상을 그룹 안에서 표준화해 각 궤적의 advantage를 구합니다.
- on-slide facts:
  - Eq. 3 요지 \(\displaystyle \max_\theta\ \mathbb E_{\tau\sim\pi_\theta}\!\left[\sum_{t=0}^{T}\left(R(s_t,a_t)-\beta D_{\mathrm{KL}}\big(\pi_\theta(\cdot\mid s_t)\Vert\pi_{\mathrm{ref}}(\cdot\mid s_t)\big)\right)\right].\)
  - Eq. 4 \(\displaystyle \hat A_t^i=\frac{R_i-\operatorname{mean}_{j=1}^{G}R_j}{\operatorname{std}_{j=1}^{G}R_j},\qquad R_i=R(x_0^i,c).\)
  - 프롬프트 하나 → 이미지 \(G\)개 → 이미지별 종료 보상 → 그룹 정규화.
- source: §3 p. 3, §4 p. 4, Eq. 3–4
- block: 상단 `equation` 2개 · 하단 `process` 4단계
- assets: Eq. 3–4, 그룹 보상 도식
- interaction: none
- time: 50초
- notes:
  - symbols: \(\tau\)는 궤적, \(\beta\)는 KL 계수, \(\pi_{\mathrm{ref}}\)는 기준 정책. \(G\)는 프롬프트당 이미지 수, \(i\)는 이미지·궤적 인덱스.
  - derivation: Eq. 3은 보상에서 상태별 KL 비용을 뺀 기대값. Eq. 4는 같은 프롬프트 안의 평균을 빼고 표준편차로 나눈다. 종료 보상으로 계산한 advantage를 해당 궤적의 디노이징 스텝에 공통 적용.
  - 설명용 가상 수치: \(G=4\), 보상 \((0,0.5,0.5,1)\). 평균 \(0.5\), 모집단 표준편차 약 \(0.354\), advantage 약 \((-1.41,0,0,1.41)\).

### 6. GRPO 목적함수와 확률비
- section: `background`
- message: 각 스텝에서 현재 정책과 수집 정책의 밀도비로 업데이트를 계산하고, 기준 정책과의 KL을 비용으로 더합니다.
- on-slide facts:
  - Eq. 5 인쇄본의 기대값과 합 범위.
    \[
    \begin{aligned}
    \mathcal J_{\mathrm{Flow\text{-}GRPO}}(\theta)
      &=\mathbb E_{c\sim\mathcal C,\ \{x^i\}_{i=1}^G\sim\pi_{\theta_{\rm old}}(\cdot\mid c)}
             [f(r,\hat A,\theta,\epsilon,\beta)],\\
    f(r,\hat A,\theta,\epsilon,\beta)
      &=\frac1G\sum_{i=1}^G\frac1T\sum_{t=0}^{T-1}
      \left[
      \min\!\left(r_t^i\hat A_t^i,\operatorname{clip}(r_t^i,1-\epsilon,1+\epsilon)\hat A_t^i\right)
      -\beta D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\rm ref})
      \right].
    \end{aligned}
    \]
  - \(\displaystyle r_t^i(\theta)=\frac{p_\theta(x_{t-1}^i\mid x_t^i,c)}{p_{\theta_{\rm old}}(x_{t-1}^i\mid x_t^i,c)}\).
  - 식 옆 라벨. 현재 정책 · rollout 수집 정책 · KL 기준 정책.
- source: §4 p. 4, Eq. 5, Fig. 2
- block: 상단 전체 폭 `equation` · 하단 확률비 `equation`과 세 정책 `cards`
- assets: Eq. 5와 \(r_t^i\), 정책별 역할 라벨
- interaction: none
- time: 70초
- notes:
  - symbols: \(\mathcal C\)는 프롬프트 분포, \(\theta_{\rm old}\)는 rollout 수집 시점의 파라미터, \(\epsilon\)은 clipping 폭. 두 밀도는 같은 상태에서 같은 행동을 평가. KL은 해당 상태의 두 조건부 정책을 비교.
  - derivation: \(r_t^i\hat A_t^i\)와 clipping을 적용한 항 중 작은 값을 택하고 KL 비용을 뺀 뒤 스텝과 그룹에 걸쳐 평균. 설명용 가상 수치 \(r=1.5,\epsilon=0.2,\hat A=+1\)이면 두 항은 \(1.5\)와 \(1.2\), 선택값은 \(1.2\).
  - 표기 메모: 인쇄된 합은 \(t=0,\ldots,T-1\)이고 인쇄된 확률비에 그대로 대입하면 \(t=0\)에서 \(x_{-1}\)이 생긴다. 또한 Fig. 2의 KL 상대는 \(\pi_{\theta_{\rm old}}\), Eq. 5의 상대는 \(\pi_{\rm ref}\). 두 차이는 대본에서만 짚는다.

### 7. ODE 샘플링의 한계
- section: `background`
- message: ODE는 초기 노이즈가 주어지면 다음 상태가 정해져 스텝별 정책 밀도 계산과 탐색에 문제가 생깁니다.
- on-slide facts:
  - Eq. 6 \(\displaystyle \mathrm dx_t=v_t(x_t)\,\mathrm dt\).
  - 확률 계산. §4가 지적한 divergence 추정 비용 \(\nabla_x\!\cdot v_t\).
  - 탐색. 초기 seed를 바꾸면 경로가 달라지지만, 같은 프롬프트와 같은 상태에서 다시 시작하면 스텝 자체에서 새 노이즈가 생기지 않음.
- source: §4 “From ODE to SDE” pp. 4–5, Eq. 5–6
- block: `split 48:52` · 왼쪽 `equation`과 고정 경로 `diagram` · 오른쪽 `cards` 2개
- assets: Eq. 6, 같은 시작점에서 같은 경로를 재현하는 도식
- interaction: none
- time: 35초
- notes:
  - symbols: \(v_t\)는 학습된 velocity field, \(\mathrm dt\)는 시간 변화, \(\nabla_x\cdot v_t\)는 velocity Jacobian의 trace.
  - derivation: 발표자 보충. 연속 ODE가 운반하는 marginal 밀도의 로그 변화에는 divergence가 들어간다. 이산 샘플러에서 상태를 고정하면 한 스텝 조건부 전이는 Dirac이므로 Eq. 5의 Gaussian 같은 일반 밀도비를 바로 쓸 수 없다. 두 설명을 구분한다.

### 8. Flow-GRPO 샘플링 개요
- section: `method`
- message: SDE는 같은 상태에서 여러 다음 상태를 탐색하게 하고, 그 한 스텝의 분포가 GRPO에 필요한 정책 밀도를 제공합니다.
- on-slide facts: 프롬프트 “A photo of four cups” · ODE 기준 경로 · SDE 분기 · Gaussian의 평균·표준편차 · \(G\)개 rollout의 보상과 \(\hat A\). 캡션 출처 표기 **Fig. 2와 Sec. 4를 바탕으로 한 개념도**.
- source: Fig. 2 p. 4, §4 Eq. 4·6–9 pp. 4–5, App. C.3 pp. 21–22
- block: 전체 폭 `diagram` + `animation` · 하나의 도식에서 클릭당 한 변화
- assets: 네 컵 예시를 포함한 SVG 개념도, 경로·Gaussian·rollout 그룹 4상태
- interaction: animation — **대표 인터랙션**. reveals: 결정론적 경로에 스텝별 선택지가 생기고, 그 선택지의 밀도를 읽어 정책 업데이트에 쓰는 과정.
  - **Beat 0 · 시작 화면** — 고정된 초기 노이즈에서 출발하는 ODE 경로 한 줄을 완성 상태로 표시. 같은 시작점에서 경로가 재현됨. §4 Eq. 6.
  - **Beat 1 · 경로 분기** — 같은 시작점의 경로가 SDE의 스텝별 노이즈로 갈라짐. §4 Eq. 7–8.
  - **Beat 2 · 한 스텝 확대** — 한 분기점이 평균과 표준편차가 표시된 Gaussian으로 바뀌고 선택된 다음 상태의 위치에서 밀도를 읽음. §4 Eq. 9.
  - **Beat 3 · 그룹 정규화** — 별도 묶음에 서로 다른 초기 노이즈로 시작한 \(G\)개 rollout을 표시하고 종료 이미지의 보상을 \(\hat A\)로 변환. Fig. 2, Eq. 4, App. C.3.
- time: 55초
- notes:
  - symbols: 화면 기호는 그룹 크기 \(G\)와 advantage \(\hat A\)만 사용. Gaussian에는 평균·표준편차를 글자로 표시.
  - derivation: Beat 1은 한 시작점을 고정해 스텝별 탐색을 보여 주는 예시. Beat 3은 논문의 실제 그룹 구성. 연속시간 marginal 조건은 9번에서 설명.

### 9. Fokker–Planck와 marginal 조건
- section: `method`
- message: SDE의 노이즈가 밀도를 퍼뜨리는 효과를 drift로 상쇄하면 ODE와 같은 밀도 변화식을 얻습니다.
- on-slide facts:
  - SDE의 밀도 변화, Eq. 12 \(\displaystyle \partial_t p_t=-\nabla\!\cdot(f_{\mathrm{SDE}}p_t)+\tfrac12\nabla^2(\sigma_t^2p_t)\).
  - ODE의 밀도 변화, Eq. 13 \(\displaystyle \partial_t p_t=-\nabla\!\cdot(v_tp_t)\).
  - 두 식의 우변을 일치시키는 forward drift, Eq. 16 \(\displaystyle f_{\mathrm{SDE}}=v_t+\tfrac12\sigma_t^2\nabla\log p_t\).
  - score \(\nabla\log p_t\)의 정의 · 같은 초기 marginal · 연속시간 조건.
- source: App. A p. 17, Eq. 12–16
- block: `compare`에 Eq. 12·13 `equation` · 가운데 `diagram`으로 확산 항과 drift 보정의 상쇄 표시 · 하단 Eq. 16 `equation`
- assets: Eq. 12·13·16, 상쇄 항 색 표시
- interaction: none
- time: 75초
- notes:
  - symbols: \(p_t\)는 시각 \(t\)의 marginal 밀도, \(f_{\mathrm{SDE}}\)는 forward drift, \(\sigma_t\)는 시간에만 의존하는 노이즈 계수. \(\nabla\!\cdot\)는 공간 divergence, \(\nabla^2\)는 Laplacian, score는 로그 밀도의 공간 기울기.
  - derivation: Eq. 14에서 Eq. 12와 Eq. 13의 우변을 같게 둔다. Eq. 15의 \(\nabla^2(\sigma_t^2p_t)=\sigma_t^2\nabla\!\cdot(p_t\nabla\log p_t)\)를 대입하면 Eq. 16의 drift 보정 항이 확산 항을 상쇄한다. 같은 초기 marginal에서 동일한 밀도 변화식을 따르는 구성이다.

### 10. 역시간 SDE와 score
- section: `method`
- message: 역시간 SDE에 필요한 score를 rectified flow의 velocity로 표현하면 기존 모델로 샘플링 drift를 계산할 수 있습니다.
- on-slide facts:
  - Eq. 7 / App. A Eq. 21 \(\displaystyle \mathrm dx_t=\left[v_t(x_t)-\tfrac12\sigma_t^2\nabla\log p_t(x_t)\right]\mathrm dt+\sigma_t\,\mathrm dw\).
  - App. A Eq. 27 \(\displaystyle \nabla\log p_t(x)=-\frac{x}{t}-\frac{1-t}{t}v_t(x)\).
  - Eq. 8 \(\displaystyle \mathrm dx_t=\left[v_t(x_t)+\frac{\sigma_t^2}{2t}\big(x_t+(1-t)v_t(x_t)\big)\right]\mathrm dt+\sigma_t\,\mathrm dw\).
- source: §4 p. 5, Eq. 7–8, App. A pp. 17–18, Eq. 18–28
- block: 상단 `process`로 역시간 drift → score 치환 → velocity 기반 SDE · 아래 `equation` 두 묶음
- assets: Eq. 7·8·27, forward와 reverse의 score 항 부호 도식
- interaction: none
- time: 85초
- notes:
  - symbols: \(\mathrm dw\)는 논문의 Eq. 7·8·21 표기를 따른 Wiener 증가량. 샘플링은 \(t\)가 감소하는 방향. \(m_t(x)=\mathbb E[x_1\mid x_t=x]\)는 현재 잠재 상태에서의 조건부 초기 노이즈 평균.
  - derivation: Anderson 역시간 관계(Eq. 19)가 forward drift에서 \(\sigma_t^2\nabla\log p_t\)를 빼므로 Eq. 16의 \(+\frac12\)가 Eq. 21의 \(-\frac12\)가 된다. 독립 Gaussian \(x_1\)과 선형 보간에서 조건부 score를 평균하면 \(\nabla\log p_t(x)=-m_t(x)/t\)(Eq. 22–24). \(v_t(x)=\mathbb E[x_1-x_0\mid x_t=x]=(m_t(x)-x)/(1-t)\)(Eq. 25–26). 같은 \(m_t(x)\)를 소거해 Eq. 27을 얻고 Eq. 21에 대입하면 Eq. 8.

### 11. Euler–Maruyama와 Gaussian 정책
- section: `method`
- message: Euler–Maruyama로 이산화하면 현재 상태에서 다음 상태를 뽑는 정책이 등방 Gaussian이 됩니다.
- on-slide facts:
  - Eq. 9의 \(\Delta t\) 표기 유지. Gaussian 노이즈 기호만 \(z\) 사용.
    \[
    x_{t+\Delta t}=x_t+
    \left[v_\theta(x_t,t)+\frac{\sigma_t^2}{2t}
       \big(x_t+(1-t)v_\theta(x_t,t)\big)\right]\Delta t
    +\sigma_t\sqrt{\Delta t}\,z,\qquad z\sim\mathcal N(0,I).
    \]
  - Gaussian 도식의 평균은 위 식의 결정론적 부분. 샘플링은 \(t\)를 줄이는 방향이며 좌표별 분산은 \(\sigma_t^2|\Delta t|\).
  - 노이즈 스케줄 \(\displaystyle \sigma_t=a\sqrt{t/(1-t)}\). 큰 \(t\)의 노이즈 쪽에서 크고 \(t\to0\)에서 0에 접근.
- source: §4 p. 5, Eq. 8–9 및 노이즈 스케줄, App. A p. 18, Eq. 28–29
- block: `split 64:36` · 왼쪽 `equation` · 오른쪽 Gaussian 단면 `diagram`과 노이즈 스케줄
- assets: Eq. 9, 한 좌표의 Gaussian 단면, \(\sigma_t\) 스케줄
- interaction: none
- time: 70초
- notes:
  - symbols: \(\Delta t\)는 원문의 스텝 표기, \(z\)는 표준 Gaussian 벡터, \(I\)는 단위행렬, \(a\)는 전체 노이즈 강도. \(v_\theta\)의 프롬프트 조건은 생략 표기.
  - derivation: 현재 상태의 drift를 스텝 동안 고정하면 결정론적 부분이 평균이 되고 독립 Gaussian 증가량이 공분산을 정한다. 인쇄본 Eq. 9는 \(x_{t+\Delta t}\), drift의 \(\Delta t\), \(\sqrt{\Delta t}\)에 같은 기호를 쓴다. 부호 있는 역시간 증가량을 쓰면 \(\Delta t<0\)이므로 Wiener 분산에는 양의 시간 길이 \(|\Delta t|\)를 사용한다.
  - 설명용 가상 수치: \(a=0.7,t=0.5\)이면 \(\sigma_t=0.7\). \(T=10\)의 균등 스텝을 가정해 \(h=|\Delta t|=0.1\), 한 좌표에서 현재 값 \(1\), drift \(0.5\)라 두면 평균 \(0.95\), 표준편차 약 \(0.221\).

### 12. 정책 확률비와 KL의 닫힌 꼴
- section: `method`
- message: 세 정책이 같은 공분산을 쓰므로 확률비는 관측 행동과 두 평균 사이의 거리로, KL은 두 정책 평균 사이의 거리로 계산됩니다.
- on-slide facts:
  - Eq. 5·9에서 얻는 로그 확률비 \(\displaystyle \log r_t^i=\frac{\|y-\bar x_{t+\Delta t,{\rm old}}\|^2-\|y-\bar x_{t+\Delta t,\theta}\|^2}{2\sigma_t^2|\Delta t|}\), \(y\)는 rollout에서 관측한 다음 상태.
  - Eq. 9 아래 KL 식의 인쇄 표기.
    \[
    D_{\mathrm{KL}}(\pi_\theta\Vert\pi_{\rm ref})=
    \frac{\|\bar x_{t+\Delta t,\theta}-\bar x_{t+\Delta t,{\rm ref}}\|^2}
         {2\sigma_t^2\Delta t}
    =\frac{\Delta t}{2}\left(\frac{\sigma_t(1-t)}{2t}+\frac1{\sigma_t}\right)^2
      \|v_\theta-v_{\rm ref}\|^2.
    \]
  - 공통 조건. 같은 상태·시간·프롬프트, 공분산 \(\sigma_t^2|\Delta t|I\) 공유. KL 인쇄식의 시간 길이 항은 양의 스텝 길이로 해석.
- source: §4 p. 4 Eq. 5, p. 5 Eq. 9 및 바로 아래 KL 식. 로그 확률비는 두 Gaussian 로그 밀도의 차이.
- block: `split 49:51` · 왼쪽 확률비 `equation` · 오른쪽 KL `equation` · 하단 공통 조건 `callout`
- assets: 로그 확률비, 논문의 KL 닫힌 꼴
- interaction: none
- time: 65초
- notes:
  - symbols: \(\bar x\)는 Gaussian의 평균. `old`는 수집 정책, `ref`는 KL 기준 정책. \(r_t^i=\exp(\log r_t^i)\).
  - derivation: 로그 확률비에서 공통 Gaussian 정규화 항이 소거된다. KL에서 평균을 빼면 공통 \(x_t\)와 \(\frac{\sigma_t^2}{2t}x_t\Delta t\)가 소거되어 \(\bar x_\theta-\bar x_{\rm ref}=\Delta t\big(1+\frac{\sigma_t^2(1-t)}{2t}\big)(v_\theta-v_{\rm ref})\). 이를 제곱해 공통 분산으로 나눈다. 부호 있는 \(\Delta t\)를 사용할 때 KL의 분모와 최종 계수에 들어가는 시간 길이는 \(|\Delta t|\).

### 13. 과제별 보상과 학습 설정
- section: `method`
- message: 세 과제는 같은 SD3.5-M rollout 설정을 기본으로 사용하고 과제별 보상과 KL 계수를 따로 둡니다.
- on-slide facts:
  - 공통 설정. SD3.5-M · 해상도 512 · 학습 SDE \(T=10\), 평가 \(T=40\) · \(G=24,\ a=0.7\) · LoRA \(r=32,\alpha=64\) · NVIDIA A800 24장. KL 사용 시 \(\beta=0.04\) GenEval·OCR, \(0.01\) PickScore.
  - GenEval. 공식 템플릿으로 학습 프롬프트 생성, test 및 객체 순서만 바꾼 변형 제거. Position / Counting / Attribute Binding / Colors / Two Objects / Single Object 비율 \(7:5:3:1:1:0\). Counting \(1-|N_{\rm gen}-N_{\rm ref}|/N_{\rm ref}\), Position·Color는 개수 정답에 부분 보상, 위치·색 정답에 추가 보상.
  - OCR. “A sign that says …” · 학습 20K·test 1K · \(\max(1-N_e/N_{\rm ref},0)\), 같은 식을 test accuracy에도 사용.
  - PickScore. 같은 프롬프트의 이미지 쌍에 대한 사람의 선호 판단으로 학습한 점수.
  - DrawBench 자동 지표. Aesthetic Score(미감), DeQA(저수준 품질), ImageReward·UnifiedReward(선호도). Table 2는 DrawBench PickScore도 별도 보고.
- source: §4 p. 5, §5.1 p. 6, App. B.1·B.3–B.4 pp. 18–19, Table 2 p. 8
- block: `split 38:62` · 왼쪽 공통 설정 `groups` · 오른쪽 보상 `cards` 3개 · 하단 DrawBench 지표
- assets: GenEval Counting·OCR 보상 식
- interaction: none
- time: 60초
- notes:
  - symbols: Counting의 \(N_{\rm gen}\)과 \(N_{\rm ref}\)는 검출·목표 객체 수. OCR의 \(N_e\)와 \(N_{\rm ref}\)는 최소 편집 거리·목표 문자열 길이. LoRA의 \(r\)은 rank이며 Eq. 5의 확률비와 별개.
  - derivation: Counting은 목표 개수로 나눈 개수 오차에 따라 점수를 깎고, OCR은 문자열 길이로 나눈 편집 오차를 사용해 점수 하한을 0으로 둔다. 짧은 rollout으로도 그룹 내 상대 보상에서 학습 신호를 얻는다는 저자 설명을 18번에 연결한다.

### 14. GenEval 성능과 생성 예시
- section: `results`
- message: GenEval 규칙 보상으로 학습한 SD3.5-M은 Overall이 32%p 올랐고 제시된 세부 항목 중 Position의 상승 폭이 가장 컸습니다.
- on-slide facts:
  - GenEval test, Table 1 발췌. 열 순서 **Overall / Counting / Position / Attribute Binding**.
    - Diffusion: SD-XL \(0.55/0.39/0.15/0.23\), DALL-E 3 \(0.67/0.47/0.43/0.45\).
    - AR: Janus-Pro-7B \(0.80/0.59/0.79/0.66\), GPT-4o \(0.84/0.85/0.75/0.61\).
    - Flow: FLUX.1-Dev \(0.66/0.74/0.22/0.45\), SANA-1.5 4.8B \(0.81/0.86/0.59/0.65\), SD3.5-M \(0.63/0.50/0.24/0.52\), SD3.5-M+Flow-GRPO \(0.95/0.95/0.99/0.86\).
  - SD3.5-M 기준 **Overall +32%p**, **Counting +45%p**, **Position +75%p**. Flow-GRPO 행은 GenEval 과제 모델. Table 1은 KL 조건을 분리하지 않으며 Table 2의 KL 사용·미사용 Overall은 각각 0.95. 다른 백본의 수치는 논문 [7] 또는 각 원 논문 인용치.
  - Fig. 3. “A photo of four giraffes”에서 기본 모델의 기린 3마리와 학습 모델의 4마리. “A photo of a bench left of a bear”에서 기본 모델의 벤치 뒤쪽 곰 배치와 학습 모델의 좌우 배치.
- source: §5.2 p. 6, Table 1·Fig. 3 p. 7, Table 2 p. 8. 두 예시의 개수·배치는 Fig. 3 이미지 판독.
- block: `split 58:42` · 왼쪽 다중 지표 `table`과 Δ 3개 · 오른쪽 기본·학습 모델 두 행의 `figureNumbered`
- assets: Table 1의 8행·4지표, Fig. 3의 Counting·Position 크롭
- interaction: none
- time: 60초

### 15. OCR·PickScore와 FLUX.1-Dev
- section: `results`
- message: SD3.5-M의 OCR과 PickScore는 각 보상으로 학습한 뒤 개선됐고, PickScore로 학습한 FLUX.1-Dev에서도 DrawBench PickScore가 올랐습니다.
- on-slide facts:
  - SD3.5-M · **기본 / KL 없음 / KL 사용**. OCR 보상 모델의 OCR test accuracy \(0.59/0.93/0.92\), KL 사용 모델 **+33%p**. PickScore 보상 모델의 과제 test 프롬프트 PickScore \(21.72/23.41/23.31\), KL 사용 모델 **+1.59점**.
  - FLUX.1-Dev · **기본 / PickScore 보상으로 학습** · DrawBench. PickScore \(22.62\to23.97\) (**+1.35점**), ImageReward \(0.85\to1.32\), DeQA \(4.31\to4.24\). App. C.4·Table 7은 KL 조건을 별도로 명시하지 않음.
- source: §5.1–5.2 p. 6, Table 2 p. 8, App. C.4·Table 7 p. 22
- block: `split 54:46` · 왼쪽 SD3.5-M 과제 test `table` · 오른쪽 FLUX.1-Dev DrawBench `table`
- assets: Table 2 과제 열, Table 7 DrawBench 지표 발췌
- interaction: none
- time: 45초

### 16. 다른 정렬 방법과 비교
- section: `results`
- message: 논문이 비교한 학습 구간에서 Flow-GRPO는 GenEval의 SFT·DPO 계열과 PickScore의 DDPO·ReFL보다 높은 점수에 도달했습니다.
- on-slide facts:
  - GenEval, Fig. 4. 같은 그룹 크기에서 SFT는 최고 보상 이미지, Flow-DPO는 최고·최저 보상 쌍 사용. Offline은 수집 모델 고정, online 비교군은 40 학습 스텝마다 갱신. Online DPO \(\beta=100\) 곡선이 offline DPO 곡선보다 높으며 그림의 offline 범례는 \(\beta=1\). 비교군별 관측 학습 프롬프트 구간 상이.
  - PickScore, Fig. 8. SD3.5-M에 ODE→SDE를 이식한 DDPO는 후반 붕괴. ReFL은 디노이징 후반 \(t\in[30,40]\)에서 보상 gradient를 역전파하며 관측 구간에서 Flow-GRPO보다 낮음.
- source: §5.2 pp. 6–8, Fig. 4, App. C.1 pp. 19–20, Fig. 8. 순위·붕괴는 곡선 판독. Fig. 4의 가로축은 학습 프롬프트 수, Fig. 8의 실제 가로축 표기는 Training Steps.
- block: `split 50:50` · Fig. 4와 Fig. 8 `figure` 나란히 배치 · 각 그림 아래 업데이트 규칙과 조건
- assets: Fig. 4·8의 축과 범례를 포함한 크롭
- interaction: none
- time: 45초
- notes:
  - symbols: Fig. 4의 \(\beta\)는 비교 대상 DPO의 설정. Fig. 8의 \(t\)는 ReFL이 gradient를 연결한 디노이징 스텝.
  - derivation: 동일 그룹 크기로 SFT·DPO의 샘플 선택 규칙을 비교. 별도 PickScore 실험에서는 DDPO에 같은 ODE→SDE 변환을 적용한 조건을 짚는다. §5.2는 online DPO의 \(\beta\)를 지나치게 낮추면 붕괴할 수 있다고 보고한다.

### 17. 다른 벤치마크와 미학습 조건
- section: `results`
- message: GenEval 학습의 이득은 별도 구성 평가와 미학습 조건에서도 관찰되지만 Texture와 12개 객체 결과는 개선 범위를 보여 줍니다.
- on-slide facts:
  - T2I-CompBench++. Table 1과 동일한 GenEval 학습 모델을 SD3.5-M과 비교. 2D-Spatial \(0.2850\to0.5447\) (**+0.2597**), Texture \(0.7338\to0.7236\) (**−0.0102**).
  - 별도 미학습 조건. 60개 클래스로 학습하고 20개 미학습 클래스에서 Overall \(0.64\to0.90\) (**+26%p**). 2–4개 객체로 학습한 조건은 5–6개 평가 \(0.13\to0.48\) (**+35%p**), 12개 평가 \(0.02\to0.12\) (**+10%p**). 모두 해당 평가의 SD3.5-M 기준.
- source: §5.3 pp. 9–10, Tables 3–4. Table 4는 일반화용 별도 학습 조건.
- block: 전체 폭 `table` · 평가 설정 / 지표 / 기본 / 해당 학습 모델 / Δ · Table 3·4의 조건을 행 묶음으로 구분
- assets: Tables 3–4의 5개 지표 발췌
- interaction: none
- time: 45초

### 18. Denoising Reduction
- section: `analysis`
- message: 10스텝 rollout은 세부 품질이 낮아져도 그룹 안에서 학습 신호를 얻을 수 있다는 저자 설명과 함께, 동일 점수까지의 GPU-hours를 줄였습니다.
- on-slide facts:
  - 왼쪽 Fig. 7(a). **KL 없는** GenEval에서 \(T=5,10,40\) 비교. 점수 약 \(0.89\) 도달까지 \(T=40\) 약 3,900 GPU-h, \(T=10\) 약 750 GPU-h. \(T=40\) 곡선은 4,000 GPU-h에서 약 \(0.89\)로 끝나 GenEval에서 두 설정의 수렴 후 보상 비교는 확인 필요.
  - Fig. 9 캡션 요지. OCR·PickScore에서도 같은 점수 도달 기준 40→10스텝이 4배 넘게 빠르고, 관측 끝의 보상은 비슷함. 5스텝의 추가 가속은 일관되지 않음.
  - 오른쪽 Fig. 19. SD3.5-M이 생성한 rollout 샘플 비교. 저자 관찰에서 40스텝 ODE·SDE는 시각적으로 유사하며, 10·5스텝 SDE에서 색 변화와 미세 세부 흐림이 보임.
- source: §4 p. 5, §5.3 pp. 8–9, Fig. 7(a), App. C.2 p. 21 Fig. 9, App. D pp. 22–23 Fig. 19 p. 29. GPU-h는 곡선 판독 근삿값.
- block: `split 46:54` · 왼쪽 고정 `figure` Fig. 7(a) · 오른쪽 `toggle`로 동일 위치의 타일 두 장을 크게 표시
- assets: Fig. 7(a) 축·범례, Fig. 19의 `ODE Sampling`·`SDE Sampling (Step = …)` 라벨과 고정 타일 크롭
- interaction: toggle — reveals: ODE 40→SDE 40은 샘플러 변경, SDE 40→10→5는 스텝 축소의 시각적 효과를 보여 준다. 왼쪽 GPU-hours 곡선은 고정. states: **1 ODE 40 / 2 SDE 40 / 3 SDE 10 / 4 SDE 5**. 숫자키·버튼.
- time: 60초
- notes:
  - symbols: \(T\)는 학습 rollout당 디노이징 스텝 수, GPU-h는 누적 GPU-hours.
  - derivation: 곡선에서 같은 세로축 점수에 도달하는 가로축 위치를 비교. Fig. 9에서 OCR 약 \(0.93\)은 750→165 GPU-h, PickScore 약 \(23.4\)는 1,550→280 GPU-h로 판독. App. D는 낮은 품질에서도 그룹 내 상대 보상으로 학습 신호를 얻는다고 설명한다.

### 19. KL과 reward hacking
- section: `analysis`
- message: KL 유무를 비교하면 GenEval·OCR에서는 DrawBench 품질 차이가, PickScore에서는 같은 프롬프트의 seed 간 이미지 차이가 두드러집니다.
- on-slide facts:
  - **GenEval 상태.** GenEval 보상 학습, **기본 / KL 없음 / KL 사용**. 과제 test Overall \(0.63/0.95/0.95\), DrawBench DeQA \(4.07/2.77/4.01\). Fig. 6 “A photo of four apples”의 과제 달성과 이미지 품질 비교.
  - **OCR 상태.** OCR 보상 학습, 같은 열 순서. 과제 test accuracy \(0.59/0.93/0.92\), DrawBench DeQA \(4.07/3.66/4.06\). Fig. 6 우주선 조종석의 “fuel low” 문자열과 배경 품질 비교.
  - **PickScore 상태.** PickScore 보상 학습, 같은 열 순서. 과제 test PickScore \(21.72/23.41/23.31\), DrawBench PickScore \(22.34/23.56/23.53\), DrawBench DeQA \(4.07/4.16/4.22\). Fig. 6의 링컨 야외 연설 예시에서 다른 seed의 출력이 KL 없이 유사한 스타일에 모이는 모습.
  - 공통 캡션 요지. Fig. 12에서 KL 적용 시 초기 보상 상승 지연.
- source: §5.3 pp. 8–9, Table 2 p. 8, Fig. 6 p. 9, App. C.5 p. 22·Fig. 12 p. 23
- block: `toggle` 각 상태 내부 `split 37:63` · 왼쪽 해당 과제 `table` · 오른쪽 해당 프롬프트 `figureNumbered`
- assets: 상태별 Fig. 6 크롭과 Table 2 발췌, PickScore 상태의 seed 비교 타일
- interaction: toggle — reveals: 같은 위치에서 과제별 이미지와 지표를 바꾸면 KL 유무에 따른 품질 차이와 seed 간 다양성 차이를 각각 확인할 수 있다. states: **1 GenEval / 2 OCR / 3 PickScore**. 숫자키·버튼.
- time: 65초

### 20. 노이즈·그룹 크기와 적용 한계
- section: `analysis`
- message: 노이즈와 그룹 크기는 실험에서 학습 안정성을 바꿨고, 기본 설정에서도 일부 프롬프트의 reward hacking은 남았습니다.
- on-slide facts:
  - OCR, Fig. 7(b). \(a=0.1,0.4,0.7,1.0\) 비교. \(a=0.1\)에서 보상 상승이 느리고 \(0.7\to1.0\)에서 추가 이득이 보이지 않음. 더 큰 \(a\)에서 보상 0과 학습 실패는 본문 보고이며 해당 \(a\) 값은 미제시.
  - PickScore, Fig. 5. \(G=6,12\)는 붕괴, \(G=24\)는 관측 구간에서 안정. App. B.3의 세 과제 기본값은 \(G=24\).
  - 초기 노이즈, Fig. 10. SD3.5-M·PickScore 조건에서 rollout마다 다른 초기 노이즈를 쓴 설정이 공통 초기 노이즈 설정보다 높은 보상 유지.
  - §6 한계. KL 사용 시 더 긴 학습과 일부 프롬프트의 잔여 reward hacking. 비디오 확장의 과제는 시간 일관성 보상, 여러 보상의 균형, rollout·학습 비용.
- source: §5.3 pp. 8–9, Figs. 5·7(b), §6 p. 10, App. B.3 p. 19, App. C.3 pp. 21–22·Fig. 10
- block: `split 50:50` · Fig. 7(b)와 Fig. 5 `figure` · 하단 초기 노이즈 한 줄과 한계 `groups`
- assets: Fig. 7(b)·Fig. 5 축·범례 크롭
- interaction: none
- time: 55초
- notes:
  - symbols: \(a\)는 \(\sigma_t\) 스케줄의 강도, \(G\)는 프롬프트당 rollout 수. 초기 노이즈는 SDE가 매 스텝 추가하는 노이즈와 구분.
  - derivation: \(a\), \(G\), 초기 노이즈 비교는 서로 다른 ablation이다. Fig. 7(b)의 KL 유무는 검토 기록에서 KL 없음으로 분류했으며 제공된 본문·범례에서 확인 필요.

### 21. 정리와 토론
- section: `discussion`
- message: Flow-GRPO의 핵심은 Gaussian 전이로 스텝별 정책 확률을 얻는 데 있고, 실제 학습과 평가에서는 그 전이를 쓰는 조건이 달라집니다.
- on-slide facts:
  - 정리 흐름. **ODE → marginal 보존 SDE → Gaussian 전이 → 확률비·KL**. SD3.5-M의 10스텝 학습 rollout과 과제별 성능 개선.
  - **Ablation의 적용 범위.** \(T\) 비교는 KL 없음, \(a\) 비교는 OCR, \(G\) 비교는 PickScore. \(a\) ablation의 KL 유무는 확인 필요. 토론 초점은 세 과제의 KL 적용 학습에도 같은 \(T,a,G\) 선택이 유효한지.
  - **Marginal 보장과 실제 rollout.** 연속시간·marginal에 대응하는 참 velocity의 보장, 10스텝 Euler–Maruyama, 10·5스텝 샘플의 색 변화·흐림, C.7의 평가 이미지용 40스텝 ODE. \(a>0\)에서 \(t\to1^-\)이면 \(\sigma_t\) 발산. 토론 초점은 시작점 처리와 이산 marginal 오차 측정.
  - **보상과 평가의 독립성.** PickScore 학습·PickScore 평가의 중복, GenEval 학습·test의 공식 템플릿 공유와 중복 제거, Table 1 외부 모델 인용치와 과제별 LoRA 모델의 조건 차이. DrawBench의 다른 지표와 T2I-CompBench++도 보고됨. 토론 초점은 같은 보상 수준에서 KL과 조기 종료의 품질·다양성 비교.
  - **학습과 배포의 샘플러 차이** · `note` 해석. SDE 10스텝 정책을 최적화하고 ODE 40스텝으로 생성할 때 최적화 이득이 얼마나 전달되는지, 스텝별 탐색 비용을 어디에서 줄일 수 있는지.
- source: Eq. 7–9, §5.1·5.3, Tables 1–3, Figs. 5·6·7·9·12·19, App. A·B.3·C.1·C.5·C.7·D
- block: 어두운 statement · 상단 `lead`와 `process` · 하단 `cards` 2×2 · 네 번째 카드에만 `note`
- assets: 요약 흐름 도식
- interaction: none
- time: 110초
- notes:
  - symbols: \(T\)는 스텝 수, \(a\)는 노이즈 강도, \(G\)는 프롬프트당 rollout 수.
  - derivation: App. A의 보장은 연속시간 구성에 대한 것이다. App. D의 이미지 차이는 이산 샘플의 정성 예시이며 marginal 오차의 직접 측정은 제시되지 않는다. \(\sigma_t\)가 발산하는 끝점에서 첫 스텝을 어떻게 처리했는지는 논문에 설명이 없다. C.7의 40스텝 ODE 명시는 해당 평가 이미지에 적용된다.
  - 비교 범위: KL과 early stopping이 경험적으로 다르다는 것은 저자 해석. KL 없이 일찍 멈춘 체크포인트의 DrawBench 품질·다양성 직접 비교는 제시되지 않는다. Table 6은 DrawBench 50프롬프트 × 64장으로 기본 SD3.5-M·ORW·Flow-GRPO의 다양성을 정량 비교했으며, KL 유무를 비교한 표는 아니다.
  - external · `research_verified` · 네 번째 토론의 대본 참고. 일부 스텝에만 SDE·GRPO를 쓰는 비용 절감 사례. [MixGRPO](https://arxiv.org/abs/2507.21802)
  - external · `research_verified` · 추론 중 SDE 확률성에서 생기는 노이즈 아티팩트 분석. [CPS](https://arxiv.org/abs/2509.05952)
  - external · `research_verified` · 역방향 샘플링의 이산화 대신 forward process에서 학습하는 접근. [DiffusionNFT](https://arxiv.org/abs/2509.16117)

### 22. 감사합니다 · Q&A
- section: `discussion`
- message: 이제 정책 확률 계산과 실험 설계에서 남은 쟁점을 함께 토론하겠습니다.
- on-slide facts: 감사합니다 / Q&A · `[발표자 이름]`, VILAB · [논문 PDF](https://arxiv.org/pdf/2505.05470v5) · [공식 코드](https://github.com/yifan123/flow_grpo)
- source: 논문 p. 1, arXiv:2505.05470v5, 논문에 기재된 코드 링크
- block: `lead` 중앙 · 발표자와 링크 하단 두세 줄
- assets: none
- interaction: none
- time: 10초

## Not applied

- **Fig. 7(b)의 KL 없음 단정.** 검토 기록은 이 조건을 KL 없음으로 분류한다. 제공된 §5.3은 KL 제외를 Denoising Reduction 비교에 명시하고 Fig. 7(b)의 설명과 범례에는 KL 조건을 적지 않아, 20·21번에 확인 필요로 표시했다.
- **C6의 Fig. 12 동시 표시 제안.** 19번 토글은 상태별 Fig. 6과 Table 2에 화면을 배정했다. Fig. 12의 초기 학습 지연은 캡션과 토론 근거에 반영했다.
- **C9의 `wash` 지정.** 검토 기록이 지정한 `deck.json` 단계의 설정이다. 이번 출력은 슬라이드 개요까지다.