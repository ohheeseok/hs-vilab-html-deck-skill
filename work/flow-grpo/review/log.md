# 검토 기록 — outline.md (codex 초안) → 수정 지시

비평가 `critic.md`(C1–C10), 검증자 `verify.md`(V1–V13), 자료조사 `research_verified.md`(원문 확인본만).

## 판정

| ID | 판정 | 처리 |
|---|---|---|
| C1 / V1 | 채택 | TL;DR은 `lead` + 기여 `cards` 3개, 그림 없음. Fig. 1은 (a) 학습 곡선, (b)–(c) 막대(GenEval w/ KL 모델의 DrawBench 값, Table 2와 같음) — 결과 구간 GenEval 슬라이드의 보조 근거로만 쓰거나 cut |
| C2 | 채택 | 순서: Rectified flow·MDP → GRPO(advantage, 목적함수와 확률비) → ODE의 한계 → overview animation → SDE 유도. 3번 질문은 "연속 flow에서 스텝별 정책 확률과 탐색을 어떻게 얻는가"로. 3번 갈래에 논문이 드는 이름(DDPO, ReFL, Diffusion-DPO/Flow-DPO, ORW 등 §2와 App. C가 실제로 인용하는 것만) |
| C3 / V2 | 채택 | animation은 "Fig. 2와 Sec. 4를 바탕으로 한 개념도"라고 캡션에 쓴다(Fig. 2는 G개 병렬 SDE rollout만 그림). beat 0: 한 초기 노이즈에서 ODE 경로 한 줄(기준선) → 1: 같은 시작점에서 SDE 경로가 스텝마다 갈라짐(탐색) → 2: 한 스텝 확대, 다음 상태가 가우시안(정책 밀도) → 3: 서로 다른 초기 노이즈의 G개 rollout(App. C.3)과 보상, 그룹 정규화 advantage. marginal 일치는 다음 장으로. 기호는 $\hat A$, $G$만, $\mu_\theta$·$\sigma_t\sqrt h$는 "평균"·"표준편차" 말로 |
| C4 | 채택 | SDE 유도를 두 장: (가) score $\nabla\log p_t$ 정의, Fokker–Planck 두 식과 일치 조건 → forward drift(Eq. 12, 13, 16, 식 3개 이하) (나) 역시간으로 뒤집으면 score 항 부호가 바뀜(Eq. 19→21) → Gaussian $x_1$이라 score와 velocity가 모두 $\mathbb E[x_1\mid x_t]$의 선형식(Eq. 23–24 요지) → Eq. 27 → Eq. 8. 6번(ODE 한계)의 "Dirac" 설명은 발표자 보충으로 표시(V4), 논문 문장은 divergence 추정 비용 |
| C5 / V3 | 채택 | Fig. 19는 toggle(숫자키·버튼; 클리커 아님). 상태 4개: ODE 40 / SDE 40 / SDE 10 / SDE 5, 같은 타일 몇 장만 크게. Fig. 19는 SD3.5-M이 만든 학습 rollout 샘플(라벨은 그림에 인쇄된 "ODE/SDE Sampling (Step = …)"). 왼쪽은 Fig. 7(a) 하나, Fig. 9는 캡션·대본 |
| C6 | 채택 | 정렬 방법 비교(Fig. 4 + App. C.1 DDPO·ReFL Fig. 8)와 일반화(Table 3·4)를 두 장으로. KL과 reward hacking은 3상태 toggle(GenEval / OCR / PickScore): 상태마다 Fig. 6의 해당 부분 + Table 2의 그 과제 숫자 |
| C7 | 채택 | 토론 90초 이상. 21번 장부 use에서 Fig. 5 제거. 카드 머리말에 "근거"·"대가" 라벨 쓰지 않음(해석 항목만 note 표시). 토론 네 개는 아래 "토론"대로 |
| C8 | 채택 | clipping은 $\epsilon$, 가우시안 노이즈는 $z\sim\mathcal N(0,I)$로 구분. 가상 예의 스텝 길이는 학습 T = 10에 맞춰 $h=0.1$. $\sigma_t$가 큰 $t$(노이즈 쪽)에서 크고 $t\to0$에서 0으로 가는 직관. KL에서 $x_t$가 소거되는 중간 단계 한 줄. 9번(목적함수)에 clipping 가상 수치($r=1.5,\epsilon=0.2,\hat A=+1$) |
| C9 | 채택 | 수식 장 사이에 animation과 도식 배치로 끊음(재배치로 해결). 결과 15–17번 `wash`는 deck.json 단계에서. GenEval 결과는 Table 1에서 계열별 대표(Diffusion·AR·Flow) 6–8개 행 표. Fig. 3은 SD3.5-M의 실패 내용을 그림에서 읽어 명시(곡선 근거처럼 "그림 판독") |
| C10 | 채택 | 용어 통일: 노이즈, advantage, marginal. "[곡선 근거]" 같은 내부 표기는 화면에 쓰지 않고 provenance로. Denoising Reduction 원리(App. D: 낮은 품질 샘플로도 그룹 안 상대 비교가 유지된다는 저자 설명)를 그 슬라이드에. DDPO·ReFL(App. C.1)은 정렬 비교 장, FLUX.1-Dev(Table 7)는 OCR·PickScore 장 또는 일반화 장, 초기 노이즈(Fig. 10)는 노이즈·그룹 크기 장에 한 줄 |
| V5 | 채택 | Eq. 5는 인쇄본 $\frac1T\sum_{t=0}^{T-1}$와 $r_t^i$의 $x_{t-1}\mid x_t$가 $t=0$에서 맞지 않음 — 화면은 인쇄본대로 두고 대본에서 짚는다(토론 후보 아님, 표기 메모). 기대값 $(\cdot\mid c)$ 복원 |
| V6 | 채택 | Wiener 항은 인쇄본대로 $\mathrm dw$ |
| V7 / V8 | 채택 | Eq. 9와 KL은 인쇄본대로 $\Delta t$로 두고, 기호 설명에 "샘플링은 $t$를 줄이는 방향, 분산은 $\sigma_t^2|\Delta t|$"를 적는다. 발표 화면에서 $h$로 바꿔 적지 않는다(인쇄본과 다른 식을 만드는 것보다 짚는 편이 낫다) |
| V9 | 채택 | Fig. 4: online DPO > offline DPO는 β = 100에서. 범례의 offline DPO는 β = 1로 인쇄됨. 비교군마다 학습 프롬프트 구간이 다름 |
| V10 | 채택 | Fig. 7(a) GenEval Step = 40은 4,000 GPU-h에서 약 0.89로 끝나 최종 보상이 같은지는 이 그림만으로 확인 안 됨. "4배 넘는 가속"은 같은 점수 도달 시간 기준(그림 판독) |
| V11 | 채택 | "KL ≠ early stopping"은 저자 주장이고, KL 없이 일찍 멈춘 체크포인트의 품질은 재지 않았다 — 토론 3에 |
| V12 | 채택 | 다양성 정량값은 App. C.1 Table 6(ORW 비교, DrawBench 50 프롬프트 × 64장)에만 있고 KL 없는 모델과의 비교는 없다 |
| V13 | 채택 | 장부에 부록 그림·표 cut 사유. Fig. 5는 노이즈·그룹 크기 장에만 |

## 토론 (21번)

1. 근거 — ablation 설정과 실제 학습: Denoising Reduction(Fig. 7a, 9)과 노이즈 a(Fig. 7b)는 KL 없이, G(Fig. 5)는 PickScore 하나, a는 OCR 하나에서만 돌렸다. 실제 학습(KL 있음, 세 과제)에 그 결론이 그대로 옮겨지는가.
2. 근거 — 이론의 보장과 실제 rollout: marginal 일치는 연속 시간·참 velocity의 결과인데 학습은 10스텝 Euler–Maruyama(App. D: 10·5스텝 SDE에 색 변화·흐림)이고 평가 그림은 40스텝 ODE(C.7). $\sigma_t=a\sqrt{t/(1-t)}$는 $t\to1$에서 발산 — 첫 스텝을 어떻게 다루는지 논문에 없다.
3. 근거 — 보상과 평가: PickScore로 학습해 PickScore로 평가(Table 2), GenEval 학습 프롬프트는 공식 템플릿(테스트와 중복 제거), Table 1의 외부 모델은 과제별 학습이 아닌 인용치. "KL ≠ early stopping"과 다양성 붕괴는 정량 비교가 없다(Table 6은 ORW 대비).
4. 해석(note) — SDE를 학습에만 쓰는 대가: 학습은 SDE·T = 10, 배포는 ODE·T = 40이라 최적화한 정책과 쓰는 샘플러가 다르다. 후속 연구가 이 지점을 다룬다(external, research_verified): MixGRPO(모든 스텝 SDE의 비용), CPS(SDE 노이즈 아티팩트), DiffusionNFT(역방향 이산화 없이 forward process).

Fig. 2의 $D_{KL}(\pi_\theta\|\pi_{\theta_{old}})$ 표기와 Eq. 5의 $\pi_{ref}$ 차이, Eq. 5 합 범위는 대본에서만 짧게(지엽).

## 목표 슬라이드 (22장, 1200초)

1 표지 · 2 TL;DR(statement) · 3 연구 갈래와 질문 · 4 Rectified flow와 디노이징 MDP(Eq. 1–2, Sec. 3) · 5 GRPO의 그룹 advantage(Eq. 3 요지, Eq. 4) · 6 GRPO 목적함수와 확률비(Eq. 5) · 7 ODE 샘플링의 한계(Eq. 6) · 8 overview animation(대표) · 9 Fokker–Planck와 marginal 조건 · 10 역시간 SDE와 score→velocity(Eq. 21, 27, 8) · 11 Euler–Maruyama와 가우시안 정책(Eq. 9, σ_t) · 12 확률비와 KL 닫힌 꼴 · 13 보상과 학습 설정 · 14 GenEval 결과(Table 1 발췌 + Fig. 3) · 15 OCR·PickScore와 FLUX.1-Dev(Table 2 과제 열, Table 7) · 16 다른 정렬 방법과 비교(Fig. 4, Fig. 8) · 17 다른 벤치마크와 미학습 조건(Table 3, 4) · 18 Denoising Reduction(Fig. 7a + Fig. 19 toggle) · 19 KL과 reward hacking(3상태 toggle) · 20 노이즈·그룹 크기와 한계(Fig. 7b, Fig. 5, Fig. 10 한 줄, Sec. 6) · 21 정리와 토론(statement, 90초 이상) · 22 ending
