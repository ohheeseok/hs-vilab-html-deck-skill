## Ledger

- Fig. 1 — use: 17. 학습 연산량과 one-step FID의 관계, IMM의 2-NFE 구분.
- Fig. 2 — use: 4. conditional flow와 marginal flow의 경로 차이.
- Fig. 3 — use: 5, 6. 접선과 현의 animation 원형, 두 시점에 따른 평균 속도장.
- Fig. 4 — use: 18. 모델 크기와 학습 기간에 따른 FID 변화.
- Table 1(a) — use: 13. \(r\ne t\) 비율 ablation.
- Table 1(b) — use: 14. JVP tangent 교란 실험.
- Table 1(c) — use: 12. positional embedding 선택 근거.
- Table 1(d) — use: 12. time sampler 선택 근거.
- Table 1(e) — use: 12. adaptive loss weighting 선택 근거.
- Table 1(f) — use: 16. 기본 CFG scale ablation.
- Table 2 — use: 17, 18, 20. ImageNet 비교, NFE 구분, 본문·부록과의 수치 대조.
- Table 3 — use: 19. unconditional CIFAR-10 비교.
- Algorithm 1 — use: 11. 회귀 목표와 실제 학습 코드의 대응.
- Algorithm 2 — use: 11, 15. 기본 sampling과 CFG sampling의 동일한 호출 횟수.
- Fig. 5 — cut: 저자가 선별한 생성 예시이며 Fig. 1에도 생성 이미지가 있어 별도 정성 결과 슬라이드 생략.
- Table 4 — use: 12, 16, 18, 20. 모델별 학습 설정, CFG 적용 구간, 파라미터 수 대조.
- Table 5 — use: 16. 유효 CFG scale을 고정한 \(\kappa\) ablation.

## Sections

- `s1`: 문제 설정 (2–4)
- `s2`: 평균 속도 (5–9)
- `s3`: 학습과 검증 (10–14)
- `s4`: 생성과 성능 (15–18)
- `s5`: 한계와 토론 (19–21)

총 21장 · 1,200초 · 1920×1080 HTML. 표지는 진행 표시줄 없음. 2장부터 하단 진행 표시줄에 현재 구간과 위치 표시. 인터랙티브 3장(5, 6, 11), 대표 인터랙션은 5장. 어두운 statement 형식은 2장과 20장에만 사용.

## Slides

### 1. MeanFlow와 한 단계 생성

- section: none
- time: 15초
- message: 오늘은 MeanFlow가 평균 속도를 어떻게 학습해 한 번의 네트워크 호출로 이미지를 생성하는지 살펴봅니다.
- on-slide facts: 원제 *Mean Flows for One-step Generative Modeling* · Zhengyang Geng, Mingyang Deng, Xingjian Bai, J. Zico Kolter, Kaiming He · CMU / MIT · arXiv:2505.13447v1 · 2025.05.19 · VILAB 논문 세미나 · 발표자 [이름]
- source: p. 1, 제목·저자·arXiv 표기.
- block: `split(62:38)` — 좌 `lead` + 서지정보, 우 `diagram` 단일 곡선과 두 끝점을 잇는 현.
- assets: Fig. 3 왼쪽을 바탕으로 다시 그린 SVG.
- interaction: none

### 2. MeanFlow의 핵심 아이디어

- section: s1
- time: 35초
- message: MeanFlow는 순간 속도와 평균 속도의 관계를 회귀 목표로 바꿔 별도의 teacher 없이 한 단계 생성 모델을 학습합니다.
- on-slide facts:
  - 요약 한 문장 — 순간 속도에서 유도한 항등식으로 구간 평균 속도를 직접 학습한다.
  - 기여 ① 두 시점의 평균 속도장 \(u(z_t,r,t)\) 정의.
  - 기여 ② MeanFlow Identity와 JVP를 이용한 적분 없는 학습.
  - 기여 ③ CFG를 포함한 1-NFE sampling.
  - 대표 지표 **FID 3.43** · ImageNet 256×256 · XL/2 · 240 epochs · CFG · 1-NFE · FID-50K.
- source: Abstract, §§1, 4, 5.2, pp. 1–2, 3–6, 8–9, Table 2, Table 4.
- block: 어두운 statement · `split(68:32)` — 좌 `lead` + `bullets` 3개, 우 `deltas` 지표 1개.
- assets: none
- interaction: none

### 3. 한 단계 생성 모델의 연구 흐름

- section: s1
- time: 55초
- message: 기존 연구는 생성 단계를 줄이기 위해 teacher의 지식이나 같은 경로에서의 출력 관계를 학습에 활용해 왔습니다.
- on-slide facts:
  - **반복 생성** — DDPM, Score SDE, Flow Matching, Rectified Flow · 시간별 noise 또는 velocity · 반복적 수치 계산.
  - **Few-step 학습** — Progressive Distillation, DMD · 사전 학습한 teacher 활용 / Consistency Models, iCT · 같은 경로의 여러 시점에서 동일한 데이터 끝점 예측.
  - **두 시점 모델** — Flow Map Matching · 구간 변위 / Shortcut · 서로 다른 step 크기의 self-consistency / IMM · 두 시점의 stochastic interpolant 관계.
  - 표기 연결 — Consistency Models는 \(r=0\) 고정, 두 시점 모델은 시작·도착 시점 모두 사용.
  - 마지막 줄 — **Teacher와 수치 적분 없이 한 구간의 이동량을 어떻게 학습할 수 있을까?**
- source: §2, p. 2, §4.1 Relation to Prior Work, pp. 5–6, References [3, 13, 19, 28, 30, 39, 43, 45, 46, 50, 52].
- block: `groups` 3열 + 하단 `callout` 발표 질문.
- assets: 연구 갈래별 모델명과 시간축 기호.
- interaction: none

### 4. Flow Matching의 한 걸음 오차

- section: s1
- time: 65초
- message: 개별 데이터와 노이즈를 직선으로 연결해도 marginal flow는 휘어질 수 있어 한 번의 Euler step에 오차가 생깁니다.
- on-slide facts:
  - 선형 보간 \(z_t=(1-t)x+t\epsilon\), sample-conditional velocity \(v_t=\epsilon-x\).
  - 같은 \(z_t\)를 지나는 여러 \((x,\epsilon)\) 쌍.
  - \(v(z_t,t)=\mathbb E[v_t\mid z_t,t]\), \(\dot z_t=v(z_t,t)\).
  - 정확한 이동 \(z_r=z_t-\int_r^t v(z_\tau,\tau)d\tau\).
  - Euler 한 걸음 \(\hat z_r=z_t-(t-r)v(z_t,t)\).
  - 생성 방향 \(1\to0\), 곡률의 원인에 ground-truth marginal field 자체도 포함.
- source: §3, pp. 2–3, Fig. 2, Eq. 1–2 및 Eq. 2 아래 Euler 설명.
- block: `split(52:48)` — 좌 `figureNumbered` conditional / marginal, 우 `equation` 2개 + `compare` 정확한 이동과 Euler 근사.
- assets: Fig. 2 전체 크롭, Eq. 1–2, 적분과 Euler 식.
- interaction: none

### 5. 곡선 위의 접선과 현

- section: s2
- time: 45초
- message: 같은 출발점에서도 순간 속도로 이동한 점과 구간 평균 속도로 이동한 점은 서로 다를 수 있습니다.
- on-slide facts:
  - 하나의 고정된 marginal trajectory, \(z_t\), \(z_r\), \(r<t\).
  - 순간 속도 \(v(z_t,t)\), 평균 속도 \(u(z_t,r,t)\).
  - 역방향 이동 벡터 \(-(t-r)v\), \(-(t-r)u\).
  - Euler 도착점 \(\hat z_r\)과 실제 도착점 \(z_r\).
- source: §3, p. 3, §4.1, pp. 3–5, Fig. 3 왼쪽, Eq. 2–3, 12.
- block: `animation` 전체 화면 SVG + 우하단 `equation` 현재 beat의 식 한 줄. **대표 인터랙션**.
- assets: Fig. 3 왼쪽을 재구성한 곡선, 접선, 현, 끝점, 오차 선분. \(v\)와 \(u\)의 양의 방향은 \(r\to t\), 생성 이동 화살표는 \(t\to r\)로 구분.
- interaction: animation — reveals: 순간 속도를 한 구간에 그대로 적용할 때 생기는 오차와 평균 속도가 정확한 변위를 표현하는 이유. beats:
  1. 곡선 위에 \(z_t,z_r\) 두 점 표시. 근거 §3 Eq. 2.
  2. \(z_t\)에서 접선 \(v(z_t,t)\) 출현. 근거 Fig. 3 왼쪽.
  3. 역방향 Euler 화살표가 \(\hat z_r\)까지 연장. 근거 §3 Euler 근사.
  4. \(z_t\)와 \(z_r\)를 잇는 현 \(-(t-r)u\) 출현. 근거 Eq. 3, 12.
  5. 두 도착점 사이 오차 선분 강조. 근거 §3 마지막 문단, Fig. 3의 기하적 관계.

### 6. 두 시점으로 정한 평균 속도장

- section: s2
- time: 65초
- message: 평균 속도는 주어진 순간 속도장과 두 시점이 결정하는 학습 대상이며 구간을 나누어도 변위의 합이 보존됩니다.
- on-slide facts:
  - \(t\) 현재 시점, \(r\) 도착 시점, \(0\le r<t\le1\).
  - \[
    u(z_t,r,t)\equiv\frac{1}{t-r}\int_r^t v(z_\tau,\tau)\,d\tau
    \]
  - 경계 \(\lim_{r\to t}u(z_t,r,t)=v(z_t,t)\).
  - \(r<s<t\)에서 변위의 가법성
    \[
    (t-r)u(z_t,r,t)
    =(t-s)u(z_t,s,t)+(s-r)u(z_s,r,s).
    \]
  - 정의에 네트워크 파라미터 없음 · 직접 정답을 계산하려면 경로 적분 필요.
- source: §4.1 Average Velocity, pp. 3–4, Eq. 3, Fig. 3.
- block: `split(53:47)` — 좌 `equation` 정의·경계·가법성, 우 `toggle` + `figure` 동일 크기 속도장.
- assets: Fig. 3 오른쪽 세 subplot 각각 크롭. 원본의 \(r,t\) 표기와 화살표 범위 유지.
- interaction: toggle — reveals: 현재 시점이 바뀌면 평균 속도장의 방향과 크기도 달라지는 구조. states: \(t=0.5\) → \(t=0.7\) → \(t=1.0\). 근거 Fig. 3. 클리커로 순차 전환.

### 7. MeanFlow Identity의 유도

- section: s2
- time: 80초
- message: 평균 속도의 정의에 구간 길이를 곱하고 경로를 따라 미분하면 적분을 계산하지 않고도 두 속도의 관계를 얻습니다.
- on-slide facts:
  - 전제 \(r\) 고정, \(dr/dt=0\), \(u=u(z_t,r,t)\).
  - ① 구간 길이 곱하기
    \[
    (t-r)u=\int_r^t v(z_\tau,\tau)d\tau.
    \]
  - ② 좌변에 곱의 미분, 우변에 미적분학의 기본정리 적용
    \[
    u+(t-r)\frac{du}{dt}=v(z_t,t).
    \]
  - ③ \(u\)에 대해 정리
    \[
    \boxed{u=v-(t-r)\frac{du}{dt}}.
    \]
  - \(r=r(t)\)일 때 추가되는 하한 항 \(-v(z_r,r)\,dr/dt\).
- source: §4.1 The MeanFlow Identity, p. 4, Eq. 4–6, 각주 2.
- block: `split(72:28)` — 좌 `equation` 3단 유도, 우 `process` 연산 3단계 + 하단 `callout` \(r\) 고정 조건.
- assets: Eq. 4–6 LaTeX. \((t-r)\), \(du/dt\), 적분 상한에 일관된 강조색.
- interaction: none

### 8. 항등식의 충분성과 경계조건

- section: s2
- time: 55초
- message: 평균 속도에 구간 길이를 곱하면 구간이 사라질 때 변위가 0이므로 미분 과정에서 생길 수 있는 적분 상수가 정해집니다.
- on-slide facts:
  - \(S(z_t,r,t)=(t-r)u(z_t,r,t)\).
  - Eq. 6에서 \(dS/dt=v(z_t,t)\).
  - \[
    S(z_t,r,t)=\int_r^t v(z_\tau,\tau)d\tau+C,
    \qquad S|_{t=r}=0\Rightarrow C=0.
    \]
  - \(u\)가 대각선에서 유한한 경우의 경계조건 · \(S\) 직접 모델링 시 별도 조건 필요.
  - **설명용 계산** — \(v(\tau)=2\tau,\ r=0.2,\ t=0.8\).
    \[
    u=t+r=1,\qquad
    v(t)-(t-r)\frac{du}{dt}=1.6-0.6\times1=1.
    \]
- source: App. B.3, pp. 15–16, Eq. 23–24, §4.1 Eq. 3–6. 숫자 예시는 해당 정의에 직접 대입한 발표용 계산.
- block: `split(60:40)` — 좌 `equation` 충분성 증명 + `compare` 경계조건, 우 `panel` + `equation` 설명용 계산.
- assets: Eq. 23–24, 1차원 \(v(\tau)\) 계산식.
- interaction: none

### 9. 전미분과 JVP의 계산 방향

- section: s2
- time: 70초
- message: 평균 속도의 전미분은 입력 세 개가 경로를 따라 변하는 방향 \((v,0,1)\)에 대한 JVP 한 번으로 계산할 수 있습니다.
- on-slide facts:
  - JVP = Jacobian-vector product · 입력의 특정 변화 방향에 따른 출력 변화율.
  - \[
    \frac{du}{dt}
    =(\partial_z u)\frac{dz_t}{dt}
    +(\partial_r u)\frac{dr}{dt}
    +(\partial_t u)\frac{dt}{dt}.
    \]
  - \[
    (\dot z_t,\dot r,\dot t)=(v(z_t,t),0,1).
    \]
  - \[
    J_{(z,r,t)}u
    \begin{bmatrix}v\\0\\1\end{bmatrix}
    =(\partial_z u)v+\partial_tu.
    \]
  - ImageNet latent 예시 — 입력 차원 \(4096+1+1\), 출력 차원 \(4096\).
  - 입력 방향 미분과 파라미터 \(\theta\)에 대한 학습 gradient 구분.
- source: §4.1 Computing Time Derivative, pp. 4–5, Eq. 7–8, §5.1 JVP Computation, p. 7.
- block: `split(58:42)` — 좌 `equation` 전미분, 우 `diagram` Jacobian 세 열 묶음과 tangent의 곱.
- assets: Eq. 7–8, \(4096\times4098\) 행렬의 축약 SVG. \(z,r,t\)와 \(v,0,1\)을 색으로 대응.
- interaction: none

### 10. 평균 속도의 회귀 목표

- section: s3
- time: 80초
- message: 회귀 목표의 순간 속도 항이 선형이므로 조건부 평균을 이용해 관측 가능한 sample velocity로 학습할 수 있습니다.
- on-slide facts:
  - 미지의 \(u\)와 미분 항을 \(u_\theta\), \(D u_\theta\)로 근사.
  - \[
    \mathcal L=\mathbb E\|u_\theta-\operatorname{sg}(u_{\rm tgt})\|_2^2.
    \]
  - \[
    u_{\rm tgt}=v-(t-r)[(\partial_z u_\theta)v+\partial_tu_\theta].
    \]
  - \(v_t=\epsilon-x\), \(\mathbb E[v_t\mid z_t,t]=v(z_t,t)\).
  - \[
    u_{\rm tgt}^{\rm sample}
    =v_t-(t-r)[(\partial_z u_\theta)v_t+\partial_tu_\theta].
    \]
  - 고정된 \((z_t,r,t),\theta\)에서 sample target의 조건부 평균 = marginal target.
  - `sg` 적용 범위는 target 전체 · JVP를 통한 고차 gradient 계산 생략.
  - \(r=t\)이면 \(u_{\rm tgt}=v_t\).
- source: §3 Eq. 1 및 conditional Flow Matching 설명, p. 3, §4.1 Training with Average Velocity, p. 5, Eq. 9–11. 조건부 평균 관계는 Eq. 10–11의 선형성에서 전개.
- block: `split(65:35)` — 좌 `equation` Eq. 9–11, 우 `process` marginal → sample → stop-gradient.
- assets: Eq. 9–11, 조건부 기댓값 식. \(v\to v_t\) 두 위치 동시 강조.
- interaction: none

### 11. 학습 코드와 한 단계 생성

- section: s3
- time: 65초
- message: 학습에서는 JVP로 목표를 만들고 생성에서는 평균 속도 네트워크를 한 번만 호출합니다.
- on-slide facts:
  - Algorithm 1의 핵심 연산
    - `t, r = sample_t_r()` · `e = randn_like(x)`
    - `z = (1-t)*x + t*e` · `v = e-x`
    - `u, dudt = jvp(fn, (z,r,t), (v,0,1))`
    - `u_tgt = v - (t-r)*dudt`
    - `error = u - stopgrad(u_tgt)` · `loss = metric(error)`
  - Algorithm 2 — \(z_r=z_t-(t-r)u_\theta(z_t,r,t)\), \(\hat x=\epsilon-u_\theta(\epsilon,0,1)\).
  - JVP 학습 비용 — FM 0.045 → MeanFlow 0.052 sec/iter, 약 16% 증가 · B/4 · JAX · TPU v4-8.
- source: §4.1, p. 5, Algorithm 1–2, Eq. 9–12, App. B.4, p. 16.
- block: `split(60:40)` — 좌 `stepper` Algorithm 1, 우 `equation` 현재 코드에 대응하는 식 + 하단 `compare` 학습 시간.
- assets: Algorithm 1–2 코드 재조판, Eq. 8–12.
- interaction: stepper — reveals: 학습 코드의 각 연산과 수식의 대응, sampling에서 사라지는 JVP와 target 계산. states: ① 보간과 \(v_t\) 구성 → ② JVP와 Eq. 8 → ③ target·stopgrad와 Eq. 9–11 → ④ Algorithm 2와 Eq. 12. 이전 코드는 유지하고 현재 줄만 강조.

### 12. ImageNet 학습 설정과 선택 근거

- section: s3
- time: 60초
- message: 저자들은 작은 B/4 모델에서 시간 쌍의 분포와 표현 방식, 회귀 오차의 가중치를 각각 비교했습니다.
- on-slide facts:
  - 공통 조건 — ImageNet 256×256 · 사전 학습한 VAE tokenizer · latent \(32\times32\times4\) · ViT-B/4 131M · 80 epochs / 400K iterations · batch 256 · CFG 없음 · 1-NFE FID-50K.
  - 시간 쌍 — 독립 추출 → 큰 값 \(t\), 작은 값 \(r\) → \(r\ne t\) 25%, \(r=t\) 75%.
  - Table 1(c) — \((t,t-r)\) 61.06 / \((t,r)\) 61.75 / \(t-r\) only 63.13.
  - Table 1(d) — lognorm\((-0.4,1.0)\) 61.06 / uniform 65.90. 정규분포 표본에 sigmoid 적용.
  - Table 1(e) — \(p=1\) 61.06 / \(p=0.5\) 63.98 / \(p=0\) 79.75.
  - \[
    w=(\|\Delta\|_2^2+c)^{-p},\qquad
    \mathcal L_{\rm adaptive}=\operatorname{sg}(w)\|\Delta\|_2^2.
    \]
  - \(c>0\), 논문 예시 \(10^{-3}\) · 각 time embedding에 2-layer MLP 적용 후 합산 · JVP 입력은 계속 \((z,r,t)\).
- source: §§4.3, 5–5.1, pp. 7–8, Table 1(c–e), App. A, p. 14, Table 4, App. B.2, p. 15, Eq. 22.
- block: 상단 `process` 시간 쌍 구성, 중앙 `cards` 3개(embedding / sampler / loss), 하단 `equation` 가중치. 선택값과 대조값만 발췌.
- assets: Table 1(c–e) 발췌값, Table 4 B/4 설정, Eq. 22.
- interaction: none

### 13. 두 시점의 간격에 대한 ablation

- section: s3
- time: 55초
- message: 이 실험에서는 서로 다른 두 시점을 25% 포함했을 때 한 단계 생성 FID가 가장 낮았습니다.
- on-slide facts:
  - 이론상 대조 조건 \(r=t\Rightarrow(t-r)du_\theta/dt=0\Rightarrow\) Flow Matching.
  - \(r\ne t\) 표본 비율별 FID-50K ↓
    - 0% · FM — 328.91
    - 25% — 61.06
    - 50% — 63.14
    - 100% — 67.32
  - 100%에서도 생성 가능 · 25%는 비교한 네 설정 중 최저.
  - ImageNet 256×256 · ViT-B/4 · 80 epochs · CFG 없음 · 1-NFE.
- source: §4.1 Eq. 11, p. 5, §5.1 From Flow Matching to Mean Flows, p. 7, Table 1(a), p. 8.
- block: `split(33:67)` — 좌 `equation` FM 경계, 우 `bars` 가로 막대 4개. 0% 기준선과 25% 선택값 구분.
- assets: Table 1(a) 전체 수치로 재작성한 FID 막대그래프. 0에서 시작하는 공통 축.
- interaction: none

### 14. JVP 방향을 바꾼 ablation

- section: s3
- time: 55초
- message: 경로에서 시간 변수가 움직이는 방향을 잘못 지정하면 같은 모델에서도 FID가 크게 악화됩니다.
- on-slide facts:
  - 고정 Jacobian \([\partial_z u,\partial_r u,\partial_t u]\).
  - tangent별 FID-50K ↓
    - \((v,0,1)\) — 61.06 · Eq. 8
    - \((v,0,0)\) — 268.06 · \(t\) 변화 누락
    - \((v,1,0)\) — 329.22 · \(r\)만 변화
    - \((v,1,1)\) — 137.96 · \(r,t\) 동시 변화
  - 공간 방향 4096차원 고정 · 시간 방향 두 scalar 교란.
  - ImageNet 256×256 · ViT-B/4 · 80 epochs · CFG 없음 · 1-NFE.
- source: §4.1 Eq. 7–8, pp. 4–5, §5.1 JVP Computation, p. 7, Table 1(b), p. 8.
- block: `split(35:65)` — 좌 `diagram` 세 입력의 변화 방향, 우 `bars` 가로 막대 4개. 13장과 같은 FID 축 범위.
- assets: Table 1(b) 전체 수치, 9장의 Jacobian SVG 재사용.
- interaction: none

### 15. CFG를 포함한 평균 속도장

- section: s4
- time: 85초
- message: CFG가 적용된 순간 속도장을 먼저 정의하고 그 평균 속도를 학습하면 생성할 때 조건부 출력을 한 번만 계산하면 됩니다.
- on-slide facts:
  - \(v_c=\mathbb E[v_t\mid z_t,t,c]\), \(v_\varnothing=\mathbb E_c[v_c]\).
  - Eq. 13–16
    \[
    v^{cfg}=\omega v_c+(1-\omega)v_\varnothing,
    \qquad u^{cfg}=v^{cfg}-(t-r)\frac{du^{cfg}}{dt}.
    \]
    \[
    v_\varnothing=u^{cfg}(z_t,t,t).
    \]
  - Eq. 17–19
    \[
    \tilde v_t=\omega v_t+(1-\omega)u_\theta^{cfg}(z_t,t,t),
    \]
    \[
    u_{\rm tgt}=\tilde v_t-(t-r)J u_\theta^{cfg}(\tilde v_t,0,1).
    \]
  - 동일한 stop-gradient 회귀 손실 · class drop 10% · \(\omega=1\)에서 기본 MeanFlow.
  - sampling \(\hat x=\epsilon-u_\theta^{cfg}(\epsilon,0,1\mid c)\).
  - 일반적인 sampling 시 CFG 2회 호출 / MeanFlow CFG 1회 호출.
- source: §4.2, p. 6, Eq. 13–19, 각주 3, Algorithm 2, p. 5.
- block: `split(65:35)` — 좌 `equation` 2묶음(ground-truth field / 학습 target), 우 `compare` sampling 호출 경로.
- assets: Eq. 13–19 축약식, conditional·unconditional 호출을 구분한 SVG.
- interaction: none

### 16. CFG 세기와 조건부 예측의 혼합

- section: s4
- time: 65초
- message: 저자들은 유효 CFG 세기를 고정한 상태에서도 target에 조건부 예측을 섞으면 FID가 달라진다는 점을 확인했습니다.
- on-slide facts:
  - Eq. 20–21의 대각선 출력 \(U_c=u_\theta^{cfg}(z_t,t,t\mid c)\), \(U_\varnothing=u_\theta^{cfg}(z_t,t,t)\).
  - \[
    \tilde v_t=\omega v_t+\kappa U_c+(1-\omega-\kappa)U_\varnothing,
    \qquad\omega'=\frac{\omega}{1-\kappa}.
    \]
  - **Table 1(f)** · ImageNet 256×256 · B/4 · 80 epochs · 1-NFE · \(\kappa=0\). \(\omega\to\) FID-50K ↓
    - 1.0 → 61.06 / 1.5 → 33.33 / 2.0 → 20.15 / 3.0 → 15.53 / 5.0 → 20.75.
  - **Table 5** · 1-NFE · \(\omega'=2.0\) 고정. \(\kappa\to\) FID ↓
    - 0 → 20.15 / 0.5 → 19.15 / 0.8 → 19.10 / 0.9 → 18.63 / 0.95 → 19.17.
    - Table 1(f)의 \(\omega=2\)와 동일한 기준값. Table 5 자체의 backbone·epoch 재명시 없음.
  - 최종 XL/2 설정 — \(\omega'=2.5,\ \omega=0.2,\ \kappa=0.92\) · CFG 적용 \(t\in[0,0.75]\). \(\kappa\)는 Table 4 관계식으로 계산.
- source: Table 1(f), p. 8, App. A Table 4, p. 14, App. B.1 Eq. 20–21 및 Table 5, p. 15.
- block: 상단 `equation` 혼합 규칙, 하단 `split(50:50)` — `bars` 2개. 각 그래프에 고정 변수와 축 범위 개별 표기.
- assets: Table 1(f), Table 5 전체 수치, Eq. 21, Table 4 XL/2 열.
- interaction: none

### 17. ImageNet의 한 단계 생성 비교

- section: s4
- time: 60초
- message: ImageNet에서 MeanFlow-XL/2는 동일한 1-NFE 조건의 Shortcut과 2-NFE를 쓰는 one-step IMM보다 낮은 FID를 기록했습니다.
- on-slide facts:
  - ImageNet 256×256 · class-conditional · from scratch · FID-50K ↓ · 적용 가능한 모델에 CFG 사용.
  - 1-NFE — iCT-XL/2 34.24, Shortcut-XL/2 10.60, MeanFlow-B/2 6.17, M/2 5.01, L/2 3.84, XL/2 3.43.
  - 1-step / 2-NFE — IMM-XL/2 7.77, CFG 계산 \(1\times2\).
  - MeanFlow 4종 240 epochs · iCT·Shortcut·IMM 학습 epoch은 Table 2 미기재.
  - MeanFlow-XL/2의 상대 FID 감소율 — Shortcut 대비 약 68%, IMM 대비 약 56%. Table 2 값으로 계산.
  - Fig. 1의 가로축 training compute(GFLOPs, log), 세로축 one-step FID.
- source: Fig. 1, p. 1, §5.2, pp. 8–9, Table 2 왼쪽, Table 4.
- block: `split(49:51)` — 좌 `figure` Fig. 1 학습 연산량 산점도, 우 `bars` 1-NFE 6개 + 구분선 아래 IMM 별도 막대.
- assets: Fig. 1 산점도 축·범례 포함 크롭, Table 2 기반 막대그래프. IMM 막대에 `2-NFE` 직접 표기.
- interaction: none

### 18. 모델 크기와 생성 호출 횟수

- section: s4
- time: 55초
- message: MeanFlow는 모델과 학습 규모에 따라 FID가 낮아지고 장기 학습한 XL/2+는 두 번의 호출로 다단계 모델에 가까운 결과를 보입니다.
- on-slide facts:
  - Fig. 4 — ImageNet 256×256 · CFG · 1-NFE · 240 epochs의 FID-50K ↓. B/2 6.17, M/2 5.01, L/2 3.84, XL/2 3.43.
  - Table 2·4 대조용 다중 지표 표

    | 모델 | 학습 epochs | NFE | FID ↓ |
    |---|---:|---:|---:|
    | MeanFlow-XL/2 | 240 | 1 | 3.43 |
    | MeanFlow-XL/2 | 240 | 2 | 2.93 |
    | MeanFlow-XL/2+ | 1,000 | 2 | 2.20 |
    | DiT-XL/2 | 미기재 | 250×2 | 2.27 |
    | SiT-XL/2 | 미기재 | 250×2 | 2.06 |

  - XL/2+ — CFG \(\omega'=2.0\), 적용 구간 \([0.3,0.8]\). XL/2와 학습 기간·CFG 설정 모두 다름.
  - SiT 수치는 Table 2 기준. §5.2 본문과의 불일치는 20장에서 대조.
- source: §5.2, pp. 8–9, Fig. 4, Table 2, App. A Table 4, p. 14.
- block: `split(48:52)` — 좌 `figure` epoch별 추이, 우 `table` 학습 기간·NFE·FID + 하단 `note` XL/2+ 비교 조건.
- assets: Fig. 4 전체 축·범례 포함 크롭, Table 2·4 결합 표. Fig. 4의 중간 epoch 값은 임의로 추출하지 않음.
- interaction: none

### 19. CIFAR-10 결과와 적용 범위

- section: s5
- time: 55초
- message: CIFAR-10에서는 iCT가 MeanFlow보다 낮은 FID를 기록해 ImageNet에서의 우위가 그대로 이어지지 않습니다.
- on-slide facts:
  - CIFAR-10 32×32 · unconditional · pixel space · U-Net 약 55M · CFG 없음 · 1-NFE FID-50K ↓.
  - iCT 2.83 / MeanFlow 2.92 / sCT 2.97 / IMM 3.20 / ECT 3.60.
  - iCT·sCT·IMM·ECT는 EDM preconditioning, MeanFlow는 미사용.
  - MeanFlow — 800K iterations, 10K warm-up, \(r\ne t\) 75%, lognorm\((-2.0,2.0)\), \(p=0.75\).
  - ImageNet의 사전 학습 VAE latent와 CIFAR-10의 직접 pixel 입력 구분.
  - 비교 모델별 학습 기간과 반복 실험 분산은 Table 3 미기재.
- source: §5.2 CIFAR-10 Comparisons, p. 9, Table 3, App. A CIFAR-10, p. 14.
- block: `split(58:42)` — 좌 `bars` 5개, 우 `groups` 2묶음(학습 조건 / 비교 범위). EDM 적용 여부는 막대 옆 기호로 표시.
- assets: Table 3 전체 FID 값, App. A 설정 발췌.
- interaction: none

### 20. MeanFlow의 정리와 토론

- section: s5
- time: 70초
- message: 평균 속도를 학습할 수 있는 수학적 근거와 실제 비교 실험에서 확인된 성능의 범위를 구분해 토론할 필요가 있습니다.
- on-slide facts:
  - **Takeaways**
    - 평균 속도의 정의 → MeanFlow Identity → JVP 기반 회귀.
    - \(r\ne t\) 비율과 tangent ablation으로 학습 목표 검증.
    - CFG를 포함한 1-NFE 생성 · ImageNet과 CIFAR-10의 서로 다른 비교 결과.
  - **토론 ① · 근거 — 보고 수치의 불일치**
    - SiT-XL/2, ImageNet, CFG, \(250\times2\) NFE — §5.2 **2.15** / Table 2 **2.06**.
    - MeanFlow-M/2 파라미터 — Fig. 1·Table 2 **308M** / Table 4 **497.8M**.
    - MeanFlow-XL 파라미터 — Fig. 1 **675M** / Table 2·4 **676M**. 표기 차이의 원인은 확인 필요.
    - 재현 및 연산량 비교에 사용할 기준값.
  - **토론 ② · 근거 — 성능 향상의 원인 분리**
    - XL/2 2-NFE 2.93 → XL/2+ 2-NFE 2.20.
    - 240 → 1,000 epochs, \(\omega'\) 2.5 → 2.0, 적용 구간 \([0,0.75]\to[0.3,0.8]\).
    - 학습 기간과 CFG 변경을 각각 분리한 ablation 부재.
  - **토론 ③ · 근거 — 설정 선택과 성능 평가**
    - Table 1(c–f)·Table 5의 설정 비교와 최종 결과에 모두 FID 사용.
    - 별도 설정 선택용 평가, 반복 seed의 분산, 평균 속도 자체의 근사 오차 미보고.
    - FID 개선과 항등식 만족 정도의 관계.
  - **토론 ④ · 대가, 해석 — CFG를 학습에 포함하는 비용**
    - Eq. 19·21의 target에 guidance 계수 포함, Table 4의 모델별 scale·적용 구간 지정.
    - 배포 후 guidance 강도를 바꾸는 유연성, 추가 학습 필요 여부.
    - B/4의 JVP 비용 16% 증가와 대규모 모델에서의 미측정 비용.
- source: §4.1–4.2, pp. 4–6, §5.1–5.2, pp. 7–9, Fig. 1, Tables 1–5, App. A, B.1, B.4, pp. 14–16. ④는 해당 설계에서 도출한 토론용 해석.
- block: 어두운 statement · `split(32:68)` — 좌 `bullets` takeaways 3개, 우 `cards` 2×2 토론 4개. 카드에는 핵심 대조값과 논점만 배치하고 ④에 `note` 해석 표시.
- assets: Eq. 6 축약식, 본문·표·부록 대조 수치. 수치 불일치는 임의로 교정하지 않고 양쪽 출처 병기.
- interaction: none

### 21. 감사합니다 · Q&A

- section: s5
- time: 10초
- message: 평균 속도장의 정의와 학습 방법, 실험 결과에 관한 질문을 받겠습니다.
- on-slide facts: 감사합니다 / Q&A · 발표자 [이름] · VILAB · Zhengyang Geng et al., *Mean Flows for One-step Generative Modeling* · [arXiv:2505.13447v1](https://arxiv.org/abs/2505.13447v1)
- source: p. 1, 제목·저자·arXiv 식별자.
- block: `split(65:35)` — 좌 `lead` 감사 인사와 Q&A, 발표자·논문 링크, 우 `diagram` 표지의 곡선과 현 재사용. 밝은 배경.
- assets: 1장의 SVG, 논문 링크. 발표자 이름은 제공되지 않아 자리표시자 유지.
- interaction: none