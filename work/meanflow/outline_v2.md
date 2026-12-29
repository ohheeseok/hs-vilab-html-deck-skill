## Ledger

- Fig. 1 — use: 1. 상단 생성 이미지 5장만 사용. 학습 연산량 산점도는 17장의 FID 비교와 중복되어 제외.
- Fig. 2 — use: 4. conditional flow와 marginal flow의 경로 차이.
- Fig. 3 — use: 5, 6, 7. 접선과 현의 animation 원형, 평균 속도의 기하학적 정의, 세 시점의 속도장.
- Fig. 4 — use: 17. 모델 크기와 학습 기간에 따른 1-NFE FID.
- Table 1(a) — use: 12. \(r\ne t\) 표본 비율 ablation.
- Table 1(b) — use: 13. JVP tangent ablation.
- Table 1(c) — use: 14. positional embedding 비교.
- Table 1(d) — use: 14. time sampler 비교.
- Table 1(e) — use: 14, 21. adaptive loss weighting 비교와 조건부 평균 논의.
- Table 1(f) — use: 16. \(\kappa=0\)에서 CFG scale 비교.
- Table 2 — use: 2, 17, 18, 21. ImageNet 성능, NFE, 비교 모델과 학습 조건 대조.
- Table 3 — use: 20. unconditional CIFAR-10 비교.
- Algorithm 1 — use: 11. 학습 코드와 Eq. 8–11 대응.
- Algorithm 2 — use: 11, 15. 기본 1-step sampling과 CFG 적용 후 호출 횟수.
- Fig. 5 — use: 19. 저자가 선별한 ImageNet 생성 예시.
- Table 4 — use: 2, 12, 13, 14, 16, 17, 18, 19, 21. 모델별 학습 조건, CFG 설정, 출판본 정정 사항.
- Table 5 — use: 16. 유효 CFG scale을 고정한 \(\kappa\) ablation.

## Sections

- `s1`: 배경과 문제 (2–5)
- `s2`: 평균 속도 (6–11)
- `s3`: 실험 검증 (12–14)
- `s4`: 조건부 생성 (15–16)
- `s5`: 성능과 한계 (17–20)
- `s6`: 정리와 토론 (21)

**총 22장 · 1,200초 · 1920×1080 HTML**

- 표지와 ending은 구간 없음. 2–21장은 하단 진행 표시줄로 현재 구간과 위치 표시.
- 인터랙티브 2장. 대표 인터랙션은 5장의 `animation`, 보조 인터랙션은 11장의 `stepper`. 모두 클리커 다음 키로 진행.
- 어두운 statement는 2장과 21장에만 적용. 증거 중심 슬라이드 12–14, 16–18, 20장은 `tone: wash`.
- 시간축은 왼쪽 noise \(t=1\), 오른쪽 data \(t=0\). 생성 방향은 왼쪽에서 오른쪽. 속도 \(v,u\)와 생성 방향의 이동 벡터 \(-(t-r)v,-(t-r)u\)를 구분.
- 페이지 번호는 제공된 arXiv v1 기준. 출판본 정정 및 후속 연구는 제공된 `research_verified`의 R 번호로 별도 표시.
- `message`는 발표자 발화용 한 문장. `on-slide facts`는 화면 구성에 필요한 사실·기호·수치 목록.

## Slides

### 1. MeanFlow와 한 단계 생성

- section: none
- time: 15초
- message: 오늘은 MeanFlow가 평균 속도를 학습해 한 번의 네트워크 호출로 이미지를 생성하는 과정을 살펴봅니다.
- on-slide facts:
  - *Mean Flows for One-step Generative Modeling*
  - Zhengyang Geng, Mingyang Deng, Xingjian Bai, J. Zico Kolter, Kaiming He
  - CMU · MIT · NeurIPS 2025 Oral
  - VILAB 논문 세미나 · 발표자 [이름]
  - ImageNet 256×256 · MeanFlow 1-step 생성 이미지 5장
- source: p. 1, 제목·저자·Fig. 1. 학회 정보는 research_verified R1.
- block: 상단 `lead` + 서지정보, 하단 `figure` 가로 이미지 스트립. 밝은 배경.
- assets: Fig. 1의 생성 이미지 5장 크롭. 산점도와 축 제외.
- interaction: none

### 2. MeanFlow 요약

- section: s1
- time: 35초
- message: MeanFlow는 순간 속도와 평균 속도 사이의 항등식을 이용해 teacher 없이 한 단계 생성 모델을 학습합니다.
- on-slide facts:
  - 요약 한 문장 — 순간 속도에서 유도한 항등식으로 구간 평균 속도를 직접 학습한다.
  - 기여 ① 출발 시점과 도착 시점으로 정의하는 평균 속도장
  - 기여 ② 경로 적분·distillation·curriculum 없이 생성 백본 학습
  - 기여 ③ 조건부 guidance를 포함한 네트워크 한 번 호출
  - **FID 3.43** · ImageNet 256×256 · MeanFlow-XL/2 · 240 epochs · CFG · 단일 호출 · FID-50K
- source: Abstract, §§1, 4, 5.2, pp. 1–2, 3–6, 8–9, Tables 2, 4.
- block: 어두운 statement · 상단 `lead`, 중앙 `cards` 3개, 하단 `callout` 대표 FID와 평가 조건. 큰 숫자는 FID 하나만 사용.
- assets: none
- interaction: none

### 3. One-step 생성의 연구 흐름

- section: s1
- time: 55초
- message: MeanFlow가 풀려는 문제는 같은 경로에서 출력이 일치하도록 만드는 학습 규칙에 수학적 근거를 부여하는 것입니다.
- on-slide facts:
  - **반복 생성**
    - DDPM · Score SDE · Flow Matching · Rectified Flow
    - 시간별 noise 또는 순간 속도 예측
    - 수치 적분을 통한 반복 생성
  - **Few-step 학습**
    - Progressive Distillation · DMD — 사전 학습 teacher
    - Consistency Models · iCT — 같은 경로의 여러 시점에서 동일한 데이터 끝점 예측
    - 일부 consistency 학습법의 discretization curriculum과 학습 불안정성
  - **두 시점 모델**
    - Flow Map Matching — 구간 변위
    - Shortcut · IMM — 두 시점 또는 시간 간격 사이의 self-consistency
    - MeanFlow — 네트워크와 독립적으로 정의한 평균 속도장
  - NFE(Number of Function Evaluations) — 이미지 생성에 필요한 모델 평가 횟수
  - 마지막 줄 — **Teacher와 수치 적분 없이 한 구간의 이동량을 어떻게 학습할 수 있을까?**
- source: §§1–2, pp. 1–2, §4.1 Relation to Prior Work, pp. 5–6, §5, p. 7.
- block: `groups` 3열 + NFE 정의 한 줄 + 하단 `callout` 발표 질문.
- assets: 연구 갈래별 대표 모델명, 반복 호출과 단일 호출을 구분하는 소형 `diagram`.
- interaction: none

### 4. Flow Matching의 순간 속도

- section: s1
- time: 65초
- message: 개별 데이터와 노이즈의 보간 경로가 직선이어도 marginal flow는 휘어질 수 있어 큰 Euler step 하나로는 정확한 도착점을 구하기 어렵습니다.
- on-slide facts:
  - \(x\sim p_{\rm data}\) 데이터, \(\epsilon\sim p_{\rm prior}\) 노이즈
  - \(t\) 현재 시점, \(r\) 도착 시점, \(0\le r<t\le1\)
  - 선형 보간과 sample-conditional velocity
    \[
    z_t=(1-t)x+t\epsilon,\qquad v_t=\epsilon-x.
    \]
  - \(v_t\)의 방향은 data → noise, 생성 방향은 noise → data.
  - 같은 \(z_t\)에 대응하는 여러 \((x,\epsilon)\) 쌍과 marginal velocity
    \[
    v(z_t,t)=\mathbb E[v_t\mid z_t,t],\qquad
    \frac{dz_t}{dt}=v(z_t,t).
    \]
  - 정확한 이동과 Euler 근사
    \[
    z_r=z_t-\int_r^t v(z_\tau,\tau)d\tau,\qquad
    \hat z_r=z_t-(t-r)v(z_t,t).
    \]
  - ground-truth marginal trajectory 자체의 곡률
- source: §3, pp. 2–3, Fig. 2, Eq. 1–2 및 Euler 근사 설명.
- block: `split(50:50)` — 좌 `figureNumbered` conditional / marginal 경로, 우 `equation` 2묶음 + `compare` 적분과 Euler 근사.
- assets: Fig. 2 전체. 회색 prior와 빨간 data의 범례 유지. 그림 아래 생성 방향 \(1\to0\)과 식의 속도 방향 \(0\to1\)을 별도 표기.
- interaction: none

### 5. 곡선 위의 접선과 현

- section: s1
- time: 75초
- message: 곡선의 출발점에서 접선을 따라가는 대신 두 끝점을 잇는 현을 알면 한 번에 정확한 도착점까지 이동할 수 있습니다.
- on-slide facts:
  - 고정된 marginal trajectory 하나
  - 왼쪽 \(z_1=\epsilon\), 오른쪽 \(z_0\), 현재 시점 \(t=1\)
  - 순간 속도 \(v(z_t,t)\), 평균 속도 \(u(z_t,r,t)\)
  - Euler 이동 \(-(t-r)v\), 실제 변위 \(-(t-r)u\)
  - 두 도착점의 차이
    \[
    z_r-\hat z_r=(t-r)(v-u)=(t-r)^2\frac{du}{dt}.
    \]
  - 마지막 등식은 8장 Eq. 6에서 유도할 관계의 예고
- source: §3, p. 3, §4.1, pp. 3–5, Fig. 3 왼쪽, Eq. 2–3, 6, 12. 오차 벡터는 Eq. 6과 12의 결합으로 도출.
- block: 전체 화면 `animation` + 하단 `equation` 현재 상태의 식 한 줄. **대표 인터랙션**.
- assets: Fig. 3 왼쪽을 바탕으로 재구성한 SVG. 곡선, 위치 표식, 접선, 현, Euler 도착점, 오차 벡터. 속도와 역방향 이동 화살표의 색·부호 구분.
- interaction: animation — reveals: 순간 속도의 국소 정보가 구간 전체의 변위와 달라지는 과정과 MeanFlow Identity의 보정항이 갖는 기하학적 의미. beats:
  0. **초기 화면** — 곡선을 따라 여러 작은 Euler step이 놓인 상태. Flow Matching의 반복 생성 경로. 근거 §3 Eq. 2 및 수치 적분 설명.
  1. **한 걸음으로 확대** — 작은 step들이 출발점의 접선 방향으로 합쳐지며 단일 Euler 화살표가 실제 도착점에서 벗어남. 근거 §3 마지막 문단.
  2. **구간을 연속적으로 확장** — \(r\)이 \(t=1\) 근처에서 0까지 이동하고, 짧은 현이 접선 방향에서 회전·신장하며 데이터 끝점에 도달. 기존 Euler 화살표는 옅게 유지. 근거 Fig. 3, Eq. 3, 12.
  3. **오차 벡터로 변환** — 두 도착점 사이 선분을 \((t-r)^2du/dt\) 벡터로 강조. 근거 Eq. 6, 12에서 직접 도출.
  
  각 상태에서 정지. 다음 키 한 번에 한 상태만 진행하고 마지막 상태 다음에 6장으로 이동.

### 6. 평균 속도의 정의

- section: s2
- time: 55초
- message: 평균 속도는 주어진 경로에서 두 시점 사이의 변위를 구간 길이로 나눈 값입니다.
- on-slide facts:
  - 현재 위치 \(z_t\), 도착 시점 \(r\), 현재 시점 \(t\)
  - Eq. 3
    \[
    \boxed{
    u(z_t,r,t)=\frac{1}{t-r}
    \int_r^t v(z_\tau,\tau)\,d\tau
    }
    \]
  - \(v\)가 정하는 ODE 경로 위의 적분
  - 변위 \(z_t-z_r=(t-r)u\)
  - 직접적인 학습 정답 계산에 필요한 경로 적분
  - **설명용 1차원 예시**
    \[
    v(\tau)=2\tau,\qquad r=0.2,\quad t=0.8
    \]
    \[
    \int_{0.2}^{0.8}2\tau\,d\tau=0.60,\qquad
    u=\frac{0.60}{0.60}=1.
    \]
  - 사다리꼴 면적과 높이 1인 직사각형 면적의 일치
- source: §4.1 Average Velocity, pp. 3–4, Eq. 3, Fig. 3 왼쪽. 1차원 예시는 발표용 계산.
- block: `split(54:46)` — 좌 `equation` 정의와 기호 설명, 우 `diagram` 속도–시간 그래프와 등면적 직사각형 + 계산식.
- assets: Eq. 3 LaTeX, \(v(\tau)=2\tau\) SVG. 그래프의 시간축은 수학적 적분 순서 \(r\to t\)로 표시하고 생성 경로 도식과 구분.
- interaction: none

### 7. 평균 속도장의 성질

- section: s2
- time: 50초
- message: 평균 속도를 정의하면 구간이 짧아질 때의 경계조건과 구간을 나누었을 때의 일관성이 함께 따라옵니다.
- on-slide facts:
  - Fig. 3의 평균 속도장 \(u(z,r,t)\) — \(t=0.5,\ 0.7,\ 1.0\)
  - 그림 속 화살표는 \(u\) 자체의 방향, 생성 이동은 \(-(t-r)u\)
  - **경계조건**
    \[
    \lim_{r\to t}u(z_t,r,t)=v(z_t,t).
    \]
  - **변위의 가법성** — \(r<s<t\)
    \[
    \begin{aligned}
    (t-r)u(z_t,r,t)
    &=(t-s)u(z_t,s,t)\\
    &\quad +(s-r)u(z_s,r,s).
    \end{aligned}
    \]
  - **학습 대상** — \(u=\mathcal F[v]\), 정의에 네트워크 파라미터 없음
  - Consistency Models의 데이터 끝점 고정 조건 \(r=0\)과 두 시점 조건의 차이
- source: §4.1 Average Velocity 및 Relation to Prior Work, pp. 3–4, 5–6, Eq. 3, Fig. 3.
- block: 상단 `figure` 세 subplot 정적 스트립, 하단 `cards` 3개 — 경계조건 / 가법성 / 네트워크 독립성.
- assets: Fig. 3 오른쪽 세 subplot. 원본의 시점·범례·화살표 유지. 가법성 수식 별도 조판.
- interaction: none

### 8. MeanFlow Identity의 유도

- section: s2
- time: 85초
- message: 평균 속도의 정의를 경로를 따라 미분하면 적분이 사라지고 순간 속도와 평균 속도의 전미분만 남습니다.
- on-slide facts:
  - 전제 — \(r\) 고정, \(dr/dt=0\), \(u=u(z_t,r,t)\)
  - **① 구간 길이 곱하기 · Eq. 4**
    \[
    (t-r)u=\int_r^t v(z_\tau,\tau)d\tau.
    \]
  - **② 양변을 \(t\)로 미분 · Eq. 5**
    \[
    \underbrace{u+(t-r)\frac{du}{dt}}_{\text{곱의 미분}}
    =
    \underbrace{v(z_t,t)}_{\text{미적분학의 기본정리}}.
    \]
  - **③ \(u\)에 대해 정리 · Eq. 6**
    \[
    \boxed{u=v-(t-r)\frac{du}{dt}}.
    \]
  - **충분성 · App. B.3** — \(S=(t-r)u\), \(dS/dt=v\), 유한한 \(u\)에서 \(S|_{t=r}=0\) → 적분 상수 0 → Eq. 4 복원
  - 설명용 검산은 6장의 예시 재사용 — \(u=t+r\), \(\partial_z u=0,\ \partial_tu=1\), \(1.6-0.6\times1=1\)
- source: §4.1 The MeanFlow Identity, p. 4, Eq. 4–6, 각주 2, App. B.3, pp. 15–16, Eq. 23–24. 검산은 발표용 계산.
- block: `split(72:28)` — 좌 `equation` 3단 유도, 우 `process` 곱하기 → 미분 → 정리. 하단 `callout` 충분성 한 줄. 숫자 검산은 발표자 구두 설명.
- assets: Eq. 4–6, Eq. 23–24 축약식. 적분 상한 \(t\), 구간 길이 \(t-r\), 전미분 항에 대응색 적용.
- interaction: none

### 9. 전미분과 JVP

- section: s2
- time: 70초
- message: 경로를 따라 평균 속도가 변하는 비율은 세 입력의 변화 방향 \((v,0,1)\)에 대한 JVP 한 번으로 구할 수 있습니다.
- on-slide facts:
  - JVP(Jacobian-vector product) — 지정한 입력 방향에 대한 출력 변화율
  - **전미분 전개 · Eq. 7**
    \[
    \frac{du}{dt}
    =(\partial_z u)\frac{dz_t}{dt}
    +(\partial_r u)\frac{dr}{dt}
    +(\partial_t u)\frac{dt}{dt}.
    \]
  - ODE와 고정된 하한에서 얻는 tangent
    \[
    (\dot z_t,\dot r,\dot t)=(v(z_t,t),0,1).
    \]
  - **JVP · Eq. 8**
    \[
    \begin{bmatrix}\partial_z u&\partial_r u&\partial_t u\end{bmatrix}
    \begin{bmatrix}v\\0\\1\end{bmatrix}
    =(\partial_z u)v+\partial_tu.
    \]
  - ImageNet latent \(32\times32\times4=4096\) · Jacobian 크기 \(4096\times4098\) · 전체 행렬 생성 없이 곱만 계산
  - 입력에 대한 forward-mode 자동미분과 파라미터 \(\theta\)에 대한 학습 gradient 구분
  - JVP 학습 비용 — FM 0.045 → MeanFlow 0.052 sec/iter · 약 16% wall-clock 증가 · ImageNet B/4 · JAX · TPU v4-8
- source: §4.1, pp. 4–5, Eq. 7–8, §5.1 JVP Computation, p. 7, App. B.4, p. 16. forward-mode 표기는 research_verified R4.
- block: `split(56:44)` — 좌 `equation` 전미분과 대입, 우 `diagram` Jacobian 세 열 묶음 × tangent. 하단 `compare` 실측 학습 시간.
- assets: Eq. 7–8, 개념적 Jacobian SVG. \(z,r,t\)와 \(v,0,1\)을 색으로 대응하고 실제 행렬 미생성 표기.
- interaction: none

### 10. 회귀 목표와 stop-gradient

- section: s2
- time: 80초
- message: 비가중 제곱오차에서는 sample velocity를 사용해도 조건부 평균을 취한 학습 gradient가 marginal velocity를 사용한 경우와 일치합니다.
- on-slide facts:
  - 평균 속도 네트워크 \(u_\theta(z_t,r,t)\)
  - **회귀 손실 · Eq. 9**
    \[
    \mathcal L(\theta)=
    \mathbb E\left\|u_\theta-\operatorname{sg}(u_{\rm tgt})\right\|_2^2.
    \]
  - **marginal velocity를 사용한 목표 · Eq. 10**
    \[
    u_{\rm tgt}=v-(t-r)
    \left[(\partial_z u_\theta)v+\partial_tu_\theta\right].
    \]
  - **sample-conditional velocity로 대체 · Eq. 11**
    \[
    u_{\rm tgt}=v_t-(t-r)
    \left[(\partial_z u_\theta)v_t+\partial_tu_\theta\right].
    \]
  - \(v_t=\epsilon-x\) · target 안의 두 \(v\)를 함께 대체
  - **보충 유도**
    - \((r,t)\)와 \((x,\epsilon)\)의 독립 추출
    - \(\mathbb E[v_t\mid z_t,r,t]=v(z_t,t)\)
    - 고정된 \((z_t,r,t),\theta\)에서 Eq. 11은 \(v_t\)의 affine 함수
    - Eq. 11의 조건부 평균 = Eq. 10
  - `sg` 적용 범위 — target 전체. JVP를 거치는 고차 gradient 계산 생략
  - 적용 범위 — Eq. 9의 비가중 squared L2. adaptive weighting은 14·21장에서 별도 검토
- source: §3, p. 3, Eq. 1과 conditional Flow Matching, §4.1, p. 5, Eq. 9–11, §4.3, p. 7. 조건부 평균과 gradient 일치는 식에서 도출한 발표용 보충 유도.
- block: `split(63:37)` — 좌 `equation` 세 식, 우 `groups` 조건부 평균의 근거 / stop-gradient의 역할.
- assets: Eq. 9–11 LaTeX. \(v\to v_t\) 두 위치에 같은 강조색, `sg` 범위에 외곽선.
- interaction: none

### 11. 학습과 1-step 생성 코드

- section: s2
- time: 65초
- message: 학습 중에는 JVP로 회귀 목표를 구성하고 생성할 때는 평균 속도 네트워크의 출력만 사용합니다.
- on-slide facts:
  - Algorithm 1 — Training
    ```python
    t, r = sample_t_r()
    e = randn_like(x)
    z = (1 - t) * x + t * e
    v = e - x
    u, dudt = jvp(fn, (z, r, t), (v, 0, 1))
    u_tgt = v - (t - r) * dudt
    error = u - stopgrad(u_tgt)
    loss = metric(error)
    ```
  - `fn(z,r,t)`의 출력 \(u_\theta\), 코드의 `v`는 \(v_t\)
  - Eq. 12 — 일반적인 구간 이동
    \[
    z_r=z_t-(t-r)u(z_t,r,t).
    \]
  - Algorithm 2 — 1-step sampling
    ```python
    e = randn(x_shape)
    x = e - fn(e, r=0, t=1)
    ```
  - \(\hat x=\epsilon-u_\theta(\epsilon,0,1)\) · 1-NFE · 생성 시 JVP 없음
- source: §4.1, p. 5, Algorithm 1–2, Eq. 8–12.
- block: `split(58:42)` — 좌 `stepper` 코드, 우 `equation` 현재 코드에 대응하는 수식. 마지막 상태에서 sampling 코드 강조.
- assets: Algorithm 1–2 재조판, Eq. 8–12의 단계별 수식.
- interaction: stepper — reveals: Eq. 6의 각 항이 학습 코드에서 계산되는 위치와 생성 단계에서 사라지는 연산. states:
  0. 시간 쌍 추출과 보간, \(v_t=\epsilon-x\). 근거 §3, Algorithm 1 첫 네 줄.
  1. `jvp`의 입력·tangent·두 반환값 강조. 근거 Eq. 7–8.
  2. `u_tgt`, `stopgrad`, `metric` 강조. 근거 Eq. 9–11.
  3. 학습 코드의 JVP와 target 줄을 회색 처리하고 Algorithm 2의 단일 호출 강조. 근거 Eq. 12, Algorithm 2.

### 12. \(r\ne t\) 표본 비율 ablation

- section: s3
- time: 50초
- message: 서로 다른 두 시점을 학습에 포함하면 한 단계 생성 FID가 크게 낮아지며 비교한 네 비율 중 25%에서 가장 낮았습니다.
- on-slide facts:
  - ImageNet 256×256 · 사전 학습 VAE latent \(32\times32\times4\)
  - ViT-B/4 · 131M · 80 epochs / 400K iterations · batch 256 · CFG 없음 · 1-NFE · FID-50K ↓
  - \(r=t\)일 때
    \[
    (t-r)\frac{du_\theta}{dt}=0
    \quad\Rightarrow\quad u_{\rm tgt}=v_t.
    \]
  - \(r\ne t\) 표본 비율별 FID
    - 0% · Flow Matching — 328.91
    - 25% — **61.06**
    - 50% — 63.14
    - 100% — 67.32
  - 기본 설정 — \(r\ne t\) 25%, \(r=t\) 75%
  - 참고값 · 동일 B/4 크기, 250-NFE — DiT 68.4, SiT 58.9. SiT는 저자 재현값이며 해당 문단에 학습 기간·CFG 조건 미기재.
- source: §4.1 Eq. 11, p. 5, §§5–5.1, p. 7, Table 1(a), p. 8, App. A Table 4, p. 14.
- block: `tone: wash` · `split(32:68)` — 좌 `equation` FM 경계와 설정, 우 `bars` 가로 막대 4개. 하단에 250-NFE 참고값을 별도 캡션으로 배치.
- assets: Table 1(a) 전체 수치. FID 축 0–350, 25%만 강조. 13장과 동일한 축 사용.
- interaction: none

### 13. JVP tangent ablation

- section: s3
- time: 50초
- message: 동일한 학습 설정에서 JVP의 시간 방향 두 성분만 바꿔도 MeanFlow Identity가 지정한 방향보다 FID가 크게 높아집니다.
- on-slide facts:
  - ImageNet 256×256 · ViT-B/4 131M · 80 epochs · \(r\ne t\) 25% · CFG 없음 · 1-NFE · FID-50K ↓
  - Jacobian 성분 순서 \((\partial_z u,\partial_r u,\partial_t u)\)
  - 동일한 설정에서 tangent만 달리해 각각 학습
  - tangent별 FID
    - \((v,0,1)\) — **61.06** · \(r\) 고정, \(t\) 변화
    - \((v,0,0)\) — 268.06 · 시간 변화 모두 누락
    - \((v,1,0)\) — 329.22 · \(r\)만 변화
    - \((v,1,1)\) — 137.96 · \(r,t\) 동시 변화
  - 공간 방향 4096차원 · 시간 방향 각 1차원
  - 표의 \(v\)는 Algorithm 1에서 사용하는 sample velocity
- source: §4.1 Eq. 7–8, pp. 4–5, §5.1 JVP Computation, p. 7, Table 1(b), p. 8, Table 4, p. 14.
- block: `tone: wash` · `split(34:66)` — 좌 `diagram` 세 입력의 변화 방향, 우 `bars` 4개. 각 막대 옆에 시간 성분의 의미 표기.
- assets: Table 1(b) 전체 수치, 9장의 Jacobian SVG 재사용. FID 축 0–350.
- interaction: none

### 14. 학습 설정별 FID

- section: s3
- time: 45초
- message: B/4 실험에서는 현재 시점과 구간 길이를 함께 입력하고 logit-normal sampling과 \(p=1\) 가중치를 쓴 설정이 각 비교군에서 가장 낮은 FID를 기록했습니다.
- on-slide facts:
  - ImageNet 256×256 · ViT-B/4 131M · 80 epochs · \(r\ne t\) 25% · CFG 없음 · 1-NFE · FID-50K ↓
  - 시간 쌍 — 독립 추출 → 큰 값 \(t\), 작은 값 \(r\) → 일부 표본 \(r=t\)
  - lognorm\((\mu,\sigma)\) — 정규분포 표본에 sigmoid 적용
  - Table 1(c–e) 설정과 대조값

    | 변경 항목 | 선택 설정 | 선택 FID ↓ | 대조 설정과 FID ↓ |
    |---|---|---:|---|
    | Embedding | \((t,t-r)\) | 61.06 | \((t,r)\) 61.75 · \((t,r,t-r)\) 63.98 · \(t-r\) only 63.13 |
    | Sampler | lognorm\((-0.4,1.0)\) | 61.06 | uniform 65.90 · lognorm\((-0.2,1.0)\) 63.83 · \((-0.2,1.2)\) 64.72 · \((-0.4,1.2)\) 61.79 |
    | Loss weight | \(p=1\) | 61.06 | \(p=0\) 79.75 · \(0.5\) 63.98 · \(1.5\) 66.57 · \(2\) 69.19 |

  - \(\Delta=u_\theta-u_{\rm tgt}\)
    \[
    w=(\|\Delta\|_2^2+c)^{-p},\qquad
    \mathcal L_{\rm adaptive}=\operatorname{sg}(w)\|\Delta\|_2^2.
    \]
  - \(c>0\), 논문 예시 \(10^{-3}\). \(p=0\)은 비가중 squared L2.
  - 시간별 positional embedding → 각각 2-layer MLP → 합산. JVP 입력 변수는 \((z,r,t)\) 유지.
- source: §§4.3, 5.1, pp. 7–8, Table 1(c–e), App. A Table 4, p. 14, App. B.2 Eq. 22, p. 15.
- block: `tone: wash` · 상단 `process` 시간 쌍 구성, 중앙 `groups` 3열로 embedding / sampler / loss의 선택값과 대조값 정렬, 하단 `equation` 가중치. 각 그룹 내부는 단일 지표 `bars`로 구성.
- assets: Table 1(c–e) 전체 수치. 위 대조표는 개요용 데이터이며 실제 화면에서는 세 그룹의 FID 막대그래프로 재구성. Eq. 22.
- interaction: none

### 15. CFG를 포함한 속도장

- section: s4
- time: 80초
- message: CFG를 적용한 순간 속도장의 평균 속도를 학습하면 생성 시 조건부 네트워크 한 번의 호출로 guidance를 반영할 수 있습니다.
- on-slide facts:
  - CFG(Classifier-Free Guidance) · \(\mathbf c\) 클래스 조건 · \(\omega\) guidance 계수
  - **순간 속도장 · Eq. 13**
    \[
    v^{\rm cfg}(z_t,t\mid\mathbf c)
    =\omega v(z_t,t\mid\mathbf c)+(1-\omega)v(z_t,t).
    \]
  - Eq. 14 및 각주 3 — 클래스 조건에 대한 평균과 \(r=t\) 경계
    \[
    \mathbb E_{\mathbf c}[v^{\rm cfg}(z_t,t\mid\mathbf c)]
    =v^{\rm cfg}(z_t,t)=v(z_t,t)=u^{\rm cfg}(z_t,t,t).
    \]
  - **비조건부 항 대체 · Eq. 16**
    \[
    v^{\rm cfg}(z_t,t\mid\mathbf c)
    =\omega v(z_t,t\mid\mathbf c)+(1-\omega)u^{\rm cfg}(z_t,t,t).
    \]
  - Eq. 15 — \(v^{\rm cfg},u^{\rm cfg}\)에도 MeanFlow Identity 적용
  - **학습용 속도와 target · Eq. 19, 18**
    \[
    \tilde v_t=\omega v_t+(1-\omega)u_\theta^{\rm cfg}(z_t,t,t),
    \]
    \[
    u_{\rm tgt}=\tilde v_t-(t-r)
    \left[(\partial_z u_\theta^{\rm cfg})\tilde v_t+
    \partial_tu_\theta^{\rm cfg}\right].
    \]
  - Eq. 17 — 조건부 \(u_\theta^{\rm cfg}(z_t,r,t\mid\mathbf c)\)에 동일한 stop-gradient 회귀
  - class drop 10% · Eq. 19에서 \(\omega=1\)은 CFG 없는 조건부 MeanFlow
  - 생성 시 일반적인 CFG 2-NFE / MeanFlow CFG 1-NFE
- source: §4.2, p. 6, Eq. 13–19, 각주 3, Algorithm 2, p. 5.
- block: `split(72:28)` — 좌 `equation` 2묶음으로 field 정의와 학습 target 연결, 우 `compare` 조건부·비조건부 sampling 호출 경로. 각주 3은 Eq. 13과 16 사이 연결식으로 배치.
- assets: Eq. 13, 16, 19, 18 중심의 축약 조판. Eq. 14–15, 17은 연결 기호 및 짧은 라벨. 두 방식의 NFE SVG.
- interaction: none

### 16. CFG scale과 \(\kappa\)

- section: s4
- time: 50초
- message: 유효 guidance 세기를 고정해도 학습 목표에 조건부 예측을 섞는 비율에 따라 FID가 달라집니다.
- on-slide facts:
  - \(\kappa\) — target에 포함하는 class-conditional 대각선 출력의 계수
  - Eq. 21
    \[
    \begin{aligned}
    \tilde v_t={}&\omega(\epsilon-x)
    +\kappa u_\theta^{\rm cfg}(z_t,t,t\mid\mathbf c)\\
    &+(1-\omega-\kappa)u_\theta^{\rm cfg}(z_t,t,t).
    \end{aligned}
    \]
  - Eq. 20에서 \(u^{\rm cfg}(z_t,t,t\mid\mathbf c)=v^{\rm cfg}(z_t,t\mid\mathbf c)\) 대입 후 이항
    \[
    (1-\kappa)v^{\rm cfg}(z_t,t\mid\mathbf c)
    =\omega v(z_t,t\mid\mathbf c)+(1-\omega-\kappa)v(z_t,t)
    \Rightarrow \omega'=\frac{\omega}{1-\kappa}.
    \]
  - **Table 1(f)** — ImageNet 256×256 · B/4 131M · 80 epochs · 1-NFE · \(\kappa=0\) · FID-50K ↓
    - \(\omega=1.0\) — 61.06 · CFG 없음
    - \(1.5\) — 33.33
    - \(2.0\) — 20.15
    - \(3.0\) — **15.53**
    - \(5.0\) — 20.75
  - **Table 5** — 유효 scale \(\omega'=2.0\) 고정 · 1-NFE

    | \(\kappa\) | 대응 \(\omega\) | FID ↓ |
    |---:|---:|---:|
    | 0 | 2.0 | 20.15 |
    | 0.5 | 1.0 | 19.15 |
    | 0.8 | 0.4 | 19.10 |
    | 0.9 | 0.2 | **18.63** |
    | 0.95 | 0.1 | 19.17 |

  - 대응 \(\omega\)는 \((1-\kappa)\omega'\)로 계산. Table 5의 backbone·epoch 별도 명시 없음.
  - 최종 XL/2 — \(\omega'=2.5,\ \omega=0.2,\ \kappa=0.92\), 적용 구간 \([0,0.75]\)
- source: Table 1(f), p. 8, App. A Table 4, p. 14, App. B.1 Eq. 20–21 및 Table 5, p. 15.
- block: `tone: wash` · 상단 `equation` 혼합식과 유효 scale 유도, 하단 `split(57:43)` — 좌 `bars` Table 1(f), 우 `table` Table 5의 두 계수와 FID. XL/2 설정은 하단 캡션.
- assets: Table 1(f) 전체 막대, Table 5 재조판, Eq. 20–21 축약식, Table 4 XL/2 열.
- interaction: none

### 17. ImageNet의 1-step 비교

- section: s5
- time: 55초
- message: ImageNet에서 MeanFlow의 1-NFE FID는 모델 규모에 따라 낮아졌으며 XL/2는 비교 대상인 one-step diffusion·flow 모델 중 가장 낮은 값을 기록했습니다.
- on-slide facts:
  - ImageNet 256×256 · class-conditional · FID-50K ↓ · 적용 가능한 모델에 CFG 사용
  - MeanFlow 생성 백본 — teacher·사전 학습·distillation 없이 학습. 사전 학습 VAE latent \(32\times32\times4\) 사용.
  - **1-step / 1-NFE**
    - iCT-XL/2† · 675M — 34.24
    - Shortcut-XL/2 · 675M — 10.60
    - MeanFlow-B/2 · 131M — 6.17
    - MeanFlow-M/2 · 308M — 5.01
    - MeanFlow-L/2 · 459M — 3.84
    - MeanFlow-XL/2 · 676M — **3.43**
  - **1-step / 2-NFE**
    - IMM-XL/2 · 675M — 7.77 · CFG \(1\times2\)
  - MeanFlow 4종 240 epochs · 비교 모델별 epoch은 Table 2 미기재
  - Fig. 4 — 40–240 epochs의 모델별 학습 추이, 1-NFE CFG
  - † iCT는 논문 [52]에서 보고한 결과
  - 출판본 대조 — v1 Table 4의 M/2 497.8M → 308M, L/2 119.0G → 80.9G. Fig. 1·Table 2의 M/2는 308M.
- source: Fig. 1, p. 1, §5 및 §5.2, pp. 7–9, Fig. 4, Table 2 왼쪽, App. A Table 4, p. 14. 출판본 Table 4 정정은 research_verified R2.
- block: `tone: wash` · `split(55:45)` — 좌 `bars` 1-NFE 6개와 구분선 아래 IMM 2-NFE 1개, 우 `figure` Fig. 4. 출판본 정정은 발표자 구두 설명.
- assets: Table 2 기반 막대그래프, Fig. 4 축·범례·최종 수치 포함 크롭. Fig. 1 산점도는 화면에서 제외.
- interaction: none

### 18. 2-NFE와 다단계 모델 비교

- section: s5
- time: 50초
- message: MeanFlow-XL/2+는 두 번의 호출로 DiT와 SiT의 FID에 근접하지만 기본 XL/2와 학습 기간 및 CFG 설정이 함께 달라집니다.
- on-slide facts:
  - ImageNet 256×256 · class-conditional · FID-50K ↓ · 적용 가능한 모델에 CFG 사용

    | 모델 | Params | Epochs | NFE | FID ↓ |
    |---|---:|---:|---:|---:|
    | StyleGAN-XL | 166M | 미기재 | 1 | 2.30 |
    | MeanFlow-XL/2 | 676M | 240 | 1 | 3.43 |
    | MeanFlow-XL/2 | 676M | 240 | 2 | 2.93 |
    | MeanFlow-XL/2+ | 676M | 1,000 | 2 | **2.20** |
    | DiT-XL/2 | 675M | 미기재 | \(250\times2\) | 2.27 |
    | SiT-XL/2 | 675M | 미기재 | \(250\times2\) | 2.06 |
    | SiT-XL/2 + REPA | 675M | 미기재 | \(250\times2\) | 1.42 |

  - \(\times2\) — sampling step마다 CFG를 위해 모델 두 번 평가
  - **XL/2 → XL/2+ 변경 조건**
    - epochs — 240 → 1,000
    - \(\omega'\) — 2.5 → 2.0
    - \(\omega\) — 0.2 → 1.0
    - \(\kappa\) — 0.92 → 0.50
    - CFG 적용 구간 — \([0,0.75]\to[0.3,0.8]\)
  - SiT 수치 대조 — MeanFlow §5.2 2.15 / Table 2 2.06. SiT 원 논문 Table 7에서 각각 ODE / SDE sampler 결과.
- source: §5.2, pp. 8–9, Table 2 양쪽, App. A Table 4, p. 14. SiT sampler 구분은 research_verified R3.
- block: `tone: wash` · `split(68:32)` — 좌 `table` 모델별 비교, 우 `compare` XL/2와 XL/2+ 설정. SiT 수치 차이는 표 하단 캡션.
- assets: Table 2·4 결합 비교표. \(\kappa\)는 Table 4 관계식으로 계산. SiT는 Table 2 값 채택.
- interaction: none

### 19. 1-NFE 생성 예시

- section: s5
- time: 25초
- message: 저자가 선별한 생성 이미지를 통해 1-NFE 모델의 시각적 결과를 확인할 수 있습니다.
- on-slide facts:
  - ImageNet 256×256 · class-conditional
  - MeanFlow-XL/2 · 676M · 240 epochs · CFG · 1-NFE
  - 해당 모델의 FID-50K 3.43
  - 저자 선별 예시(curated examples)
- source: App. C 및 Fig. 5, p. 16, Table 2, p. 9, Table 4, p. 14.
- block: `figure` 화면 대부분을 차지하는 이미지 그리드 + 하단 모델 조건과 선별 여부 캡션.
- assets: Fig. 5의 생성 이미지 그리드. 원본 비율 유지, 논문 본문·캡션은 제외하고 선별 사실은 별도 표기.
- interaction: none

### 20. CIFAR-10 비교와 적용 범위

- section: s5
- time: 40초
- message: CIFAR-10에서는 iCT가 MeanFlow보다 낮은 FID를 기록해 ImageNet에서 관찰한 순위가 데이터셋에 따라 달라집니다.
- on-slide facts:
  - CIFAR-10 32×32 · unconditional · pixel space · U-Net 약 55M · CFG 없음 · 1-NFE · FID-50K ↓
  - iCT — **2.83**
  - MeanFlow — 2.92
  - sCT — 2.97
  - IMM — 3.20
  - ECT — 3.60
  - **Preconditioning** — 비교 모델 4종 EDM 사용, MeanFlow 미사용
  - **MeanFlow 학습 조건**
    - 800K iterations · 10K warm-up · batch 1,024
    - \(r\ne t\) 75% · lognorm\((-2.0,2.0)\) · \(p=0.75\)
    - \(32\times32\times3\) pixel 입력
  - 비교 모델별 학습 기간·반복 seed 분산은 Table 3 미기재
- source: §5.2 CIFAR-10 Comparisons, p. 9, Table 3, App. A CIFAR-10, p. 14.
- block: `tone: wash` · `split(57:43)` — 좌 `bars` 5개, 우 `groups` 학습 조건 / 비교 범위. EDM 여부는 막대 옆 기호로 표시.
- assets: Table 3 전체 수치, App. A CIFAR-10 설정 발췌.
- interaction: none

### 21. MeanFlow의 정리와 토론

- section: s6
- time: 95초
- message: 평균 속도를 규정하는 항등식의 수학적 타당성과 실제 학습 목표의 수렴 및 성능을 뒷받침하는 실험 근거를 구분해 볼 필요가 있습니다.
- on-slide facts:
  - **Takeaways**
    - 구간 평균 속도의 정의 → MeanFlow Identity
    - \((v,0,1)\) 방향 JVP → 적분 없는 회귀 목표
    - CFG를 포함한 1-NFE 생성과 데이터셋별 성능 차이
  - **토론 ① · 근거 — 네트워크에 의존하는 target**
    - §1의 네트워크와 독립적인 이상적 평균 속도장
    - Eq. 10–11의 \(\partial_z u_\theta,\partial_tu_\theta\)와 stop-gradient
    - 항등식 만족 여부와 평균 속도 근사 오차의 직접 측정 부재
    - 독립적으로 정의된 정답과 학습 중 변하는 target 사이의 수렴 문제
  - **토론 ② · 근거 — FID 개선 원인의 분리**
    - ImageNet XL/2 → XL/2+ · 2-NFE FID 2.93 → 2.20
    - 240 → 1,000 epochs와 \(\omega',\omega,\kappa\), CFG 적용 구간 동시 변경
    - 학습 기간과 CFG 효과를 분리한 ablation 부재
    - 설정 비교와 최종 평가에 공통으로 사용한 FID
  - **토론 ③ · 대가, 해석 — adaptive weighting**
    - Table 1(e) 최저 FID 설정 \(p=1\)
    - \(w=(\|\Delta\|_2^2+c)^{-1}\), 표본 \(v_t\)에 의존하는 가중치
    - 일반적으로 \(\mathbb E[w\Delta\mid z_t,r,t]\ne\mathbb E[w\mid z_t,r,t]\mathbb E[\Delta\mid z_t,r,t]\)
    - 비가중 L2에서의 조건부 평균 논리를 그대로 적용하기 어려운 학습 목표
  - **토론 ④ · 대가, 해석 — CFG 조절의 유연성**
    - Eq. 19·21의 학습 target에 포함된 guidance 계수
    - Table 4에서 모델별로 지정한 scale과 적용 구간
    - 1-NFE 유지와 학습 후 guidance 강도 조절 사이의 선택
- source: §1, p. 2, §4.1–4.3, pp. 4–7, Eq. 6, 9–11, 17–22, Table 1(e), Table 2, Table 4, App. B.1–B.3, pp. 14–16. ③은 발표자 수학적 해석. ①·④ 관련 후속 논의는 research_verified R7의 *Improved Mean Flows*.
- block: 어두운 statement · 상단 `lead` 압축 정리 + 하단 `groups` 3열 — 핵심 결과 / 근거에 관한 토론 2개 / 설계의 대가 2개. 해석 열에 `note` 1개. 화면에는 각 논점의 핵심 대조값과 식만 배치.
- assets: Eq. 6 축약식, Eq. 11의 네트워크 미분 항, Eq. 22의 가중치, Table 2·4의 XL/2 비교값. 토론 ③의 기댓값 관계는 발표자 설명용.
- interaction: none

### 22. 감사합니다 · Q&A

- section: none
- time: 10초
- message: 평균 속도의 정의와 학습 방법, 실험 결과에 관한 질문을 받겠습니다.
- on-slide facts:
  - 감사합니다 / Q&A
  - 발표자 [이름] · VILAB
  - Zhengyang Geng et al., *Mean Flows for One-step Generative Modeling*
  - [arXiv:2505.13447v1](https://arxiv.org/abs/2505.13447v1)
- source: p. 1, 제목·저자·arXiv 식별자.
- block: 밝은 배경 · 중앙 `lead` 감사 인사와 Q&A, 하단 발표자·논문 링크.
- assets: 논문 링크. 발표자 이름은 미제공으로 자리표시자 유지.
- interaction: none