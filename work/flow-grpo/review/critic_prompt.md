너는 이 발표 개요의 **비평가**다. 이 개요를 쓰지 않았다. 파일은 만들거나 고치지 말고 결과만 출력하라.

읽을 것(이 폴더): `outline.md`(검토 대상), `paper.txt`·`paper.pdf`(논문 "Flow-GRPO: Training Flow Matching Models via Online RL", arXiv 2505.05470, NeurIPS 2025), `narrative-rules.md`(내러티브 규칙. PPT판 문서라 eyebrow 대목은 무시: 이 HTML 덱은 eyebrow 대신 하단 진행 표시줄에 구간 이름을 보인다), `interaction-rules.md`(토글·stepper 규칙), `animation.md`(overview animation 규칙).

자리: 연구실(VILAB) 논문 세미나, 20분, 22장(표지와 마지막 ending 포함), 발표 후 토론. 청중은 생성 모델을 공부하는 대학원생과 교수. diffusion·flow matching은 알지만 GRPO·DDPO와 SDE의 Fokker–Planck 유도는 처음 보는 사람이 많다. 직전 세미나에서 d1(masked dLLM에 GRPO)을 다뤘다.
중심 줄기(ODE→SDE와 정책 확률): GRPO 목적(Eq. 4–5)은 스텝마다 정책 확률비와 KL이 필요 → rectified flow 샘플링은 결정론적 ODE(Eq. 6)라 확률도 탐색도 없음 → Fokker–Planck로 같은 marginal의 SDE(Eq. 7–8, App. A) → Euler–Maruyama(Eq. 9)로 한 스텝이 가우시안, 확률비·KL 닫힌 꼴 → 노이즈 a(Fig. 7b)와 Denoising Reduction(Fig. 7a, 9, 19) → 결과(Table 1–4)와 보상 해킹·KL(Table 2, Fig. 6, 12).

이 개요가 될 발표를 판단하라. 확인할 것:
- 제목이 슬라이드를 소개하고 결론을 선언하지 않는가, 한 줄(한글 22–26자)인가, 문법이 한결같은가
- 슬라이드당 메시지 하나, TL;DR이 2번째, 마지막 내용 슬라이드가 논문에서 찾은 토론 포인트(절 간 불일치, 측정하지 않은 주장, 평가 절차의 비대칭, 빠진 ablation, 실제 학습 설정과 ablation 설정의 차이, 가져온 수치와 직접 잰 수치의 조건 차이)와 대가(해석 표시)를 섞는가. 토론 포인트의 사실 전제가 논문과 맞는가
- 사전 지식(rectified flow Eq. 1–2, 디노이징 MDP Sec. 3, GRPO Eq. 3–5)이 처음 보는 청중에게 순서대로 쌓이는가: 기호(x_0/x_1의 방향, t, v_θ, s_t, a_t, π, c, G, Â, r_t, ε, β, π_ref, σ_t, a, Δt, ε~N(0,I), ∇log p_t)가 처음 나올 때 정의되는가, 한 슬라이드에 식이 너무 많지 않은가
- 방법의 핵심이 설명 가능한가: 왜 ODE에서는 확률비를 못 구하는가(divergence 추정)와 탐색이 없는가, Fokker–Planck 조건이 왜 marginal을 맞추는가(Eq. 12–16), score를 velocity로 바꾸는 식(Eq. 27)이 어디서 오는가, Eq. 9가 왜 가우시안 정책이고 KL이 왜 velocity 차이의 제곱이 되는가, 노이즈 a와 스텝 수가 탐색·비용과 어떻게 연결되는가. 대본에 작은 수치 예가 있으면 좋은 곳
- 방법 슬라이드에 논문의 구체적 사실(식, 학습 T = 10·평가 T = 40, G = 24, a = 0.7, β, LoRA, 보상 정의, 품질 지표)이 있는가, 논문의 예시(Fig. 2, 3, 6, 19)를 쓰는가
- 같은 말을 하는 두 슬라이드가 없는가, 20분에 22장이 맞는가(장별 시간). 결과 구간이 ODE→SDE 줄기를 흐리지 않는가
- 블록 선택: 한 지표 × 모델 4개 이상은 막대, 여러 지표는 표, 큰 숫자는 지표 하나에 하나. 같은 단일 블록이 세 장 연속되지 않는가. Table 1(15모델 × 7열)과 Table 2(7행 × 8열)처럼 큰 표가 1920×1080과 1024×768 프로젝터에서 읽힐 크기인가. 한 슬라이드에 너무 많이 얹지 않았는가. 수식 슬라이드가 여러 장 이어질 때 시각적 변화가 있는가
- 인터랙션: 덱 전체 ≤ 4장(overview animation 포함), 대표 1개. overview animation은 beat마다 사건 하나, 3–5 beat, 결과 수치 없음(`animation.md`). 제안된 animation과 toggle/stepper가 정적 그림보다 무엇을 더 드러내는지, 더 나은 후보가 있는지 말하라. 설명용 가상 수치는 그렇게 표시되는가
- 문서가 새로 만든 라벨(논문에 없는 짧은 이름)을 쓰는 곳
- 이 논문으로 만든 강한 덱이라면 있을 것인데 이 개요에 없는 것

출력(한국어, 900단어 이내): 번호 매긴 지적. 각 지적은 `[C번호] must|should · 슬라이드 n · 무엇이 문제 · 고칠 방법 · 근거(논문 위치나 규칙 절)`. 마지막에 "가장 먼저 고칠 3가지".
