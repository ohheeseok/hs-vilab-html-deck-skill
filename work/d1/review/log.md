# 검토 기록 — outline.md (codex 초안) → 수정 지시

비평가 `critic.md`(C1–C12), 검증자 `verify.md`(V1–V16), 자료조사 `research_verified.md`(원문 확인본만).

## 판정

| ID | 판정 | 처리 |
|---|---|---|
| C1 | 채택 | 8·9장을 한 장으로: mean-field 식 + one-step 식. completion을 전부 마스킹하므로 각 $o^k$의 확률이 다른 completion 토큰에 조건화되지 않는다는 점(식에서 바로 읽힘, provenance derived), 실제 생성은 App. D의 semi-AR(N/2 스텝)이라 256토큰이면 $f_\theta$ 128회, 추정은 정책당 1회. LLaDA MC 128샘플과 대비 |
| C2 | 채택 | Fig. 5·6을 방법 바로 뒤(12–13장)로 당긴다. 11장(Algorithm 1)에 §3.2의 딜레마(μ가 크면 배치 내 과적합, 작으면 느림, 매 외부 반복이 비싼 생성)와 "무작위 마스킹 = 같은 쌍의 다른 view → μ를 키움"을 명시 |
| C3 | 채택 | GRPO를 두 장으로: (5) 그룹 보상 → advantage(Eq. 2, PPO의 value 함수 대신 그룹 평균, std를 뺀 이유: Liu et al. [24], 편향), 가상 수치 G = 4; (6) ratio·clip·reverse KL(Eq. 3). Eq. 3 기대값의 $\pi_\theta$는 인쇄본 그대로 두되, rollout은 $\pi_{\theta_{old}}$에서(§2.2 본문, Alg. 1 줄 5)라고 슬라이드에 적는다 |
| C4 | 채택 | 기호 충돌 정리: forward 분포는 $q_{t|0}$로 쓰고 대본에서 "프롬프트 q와 다른 기호"라고 말한다. Algorithm 2의 $r_0, r_t$는 응답(response)이고 보상 $r_i$와 다르다고 표시. animation의 길이는 $|o|$. Eq. 4는 인쇄본 위첨자 $\phi^{\pi_\theta}$ |
| C5 | 일부 | Fig. 1은 결과 첫 장에서 전폭(4패널 띠)으로. Table 1은 따로 한 장, 모델 4행 × 과제 4열, 칸마다 128 / 256 / 512 세 숫자(전체 48칸). Fig. 5는 μ 세 상태 toggle(왼쪽 세 패널, 각 패널 원본 크롭) + wall-clock 패널은 옆에 고정. Fig. 4는 2×2로 재배열(캡션에 명시) |
| C6 | 채택 | 표지에 note 쓰지 않음. tone은 deck.json 단계에서 결정(개요에는 불필요) |
| C7 | 채택 | "확인 필요" 삭제. Fig. 3 외부 모델의 길이·체크포인트는 "논문에 없음", puppies 상자에는 모델명·길이가 없다(E.4 절에 있음) |
| C8 | 일부 | (a) Table 3 원점수 병기(SFT가 HumanEval을 세 길이 모두 낮춤, SFT+RL 512 = base 37.8). (b) Table 2와 §4.2 "without sacrificing accuracy"의 차이를 같은 장에. (c) 토론에 넣을 것: 평가 절차, p_mask·μ 설정, App. E 채점 표기, 추정기 편향. Sudoku 3,800 step(App. D.1) 대 Fig. 7 가로축 약 17,000은 Fig. 7을 쓰지 않으므로 토론 후보로만(넣을 자리가 있으면 평가·설정 항목에 한 줄). 본 학습의 G·μ·β·ε가 논문에 없음(App. D.1 확인: 없음, 코드베이스로 미룸) — 설정 항목에 한 줄 |
| C9 | 일부 | 인터랙티브 3장: 8장 animation(대표), 12장 Fig. 5 μ toggle, 11장 Algorithm 1 stepper(rollout → 고정 → 내부 루프 μ회). Table 1 toggle은 엔진의 toggle이 그림 상태만 받으므로 하지 않음(정적 표). animation은 생성이 끝난 상태에서 시작하지 않고 빈 completion에서 시작(생성이 여러 번이라는 대비가 줄기) — 다만 beat 1을 짧게 |
| C10 | 채택 | 12장(SFT·설정)은 핵심만. 고정 길이 한계(App. A)는 길이 슬라이드(19)로 옮기고 20장은 사례만. 사례에는 App. E의 실제 문장을 짧게 인용(영어 원문 한 줄) |
| C11 | 채택 | 용어 통일: ablation(번역하지 않음), random prompt masking, "모델". 7장(animation) 제목 구체화 |
| C12 | 채택 | 대본 수치 예: Eq. 1의 1/t 가중(t = 0.25면 4배, 0.75면 1.33배), clipping(ρ = 1.5, ε = 0.2, A = +1 → 1.2), μ와 생성 횟수(같은 gradient step 240회에 μ = 2면 외부 반복 120회, μ = 12면 20회). 모두 설명용 가상 수치로 표시 |
| V1 | 채택 | 장부 정리: Table 1 use 15·16, Table 3 use 17, App. E use 20 |
| V2 | 채택 | Eq. 1 인쇄본대로 $q_{t|0}(x_t|x_0)$, $U[0,1)$. App. C의 "transitions to the masked state is α_t" 문장은 §2.1·Eq. 5와 반대 — 덱은 §2.1을 따르고 대본에서 짚지 않는다(작은 오기) |
| V3 | 채택 | Eq. 3 외곽 괄호 복원, std 제거 이유 |
| V4 | 채택 | animation beat 2: App. D의 디코딩(블록 32, 스텝당 confidence 상위 2토큰) — 그림은 이것을 따라 그리되 캡션에 "App. D의 추론 설정, RL rollout에 같은 설정을 쓰는지는 논문에 없음" |
| V5 | 채택 | one-step 식은 인쇄본 $q' \oplus \texttt{mask} \oplus \dots \oplus \texttt{mask}$, "미리 정한 길이까지" |
| V6 | 채택 | 위첨자 |
| V7 | 채택 | Countdown "주어진 수를 정확히 쓰고 목표에 닿으면 1.0". Alg. 1 줄 8의 prompt $p$는 $q$로 쓰되 장부에 오타 메모. 줄 10 "gradient descent"는 손실로 읽으면 맞으니 그대로 |
| V8 | 채택 | SFT 설정 보강(20 epochs = 2460 steps, LoRA α = 256, lr 1e-5, A6000 2장, 모델 최대 길이 4096까지 padding) — 화면에는 핵심만, 나머지는 대본 |
| V9 | 채택 | Table 2: 128·256 두 길이의 Δ, 16칸 중 하락 수를 다시 세어 적는다(codex가 직접 계산하고 검증자가 다시 본다) |
| V10 | 채택 | "논문에 없음" |
| V11 | 채택 | C8(a)와 같음 |
| V12 | 채택 | μ = 24가 wall-clock 중반에 μ = 12 아래로 내려가는 구간, 왼쪽 세 패널에서 random이 fixed를 앞선다는 것(fixed는 μ = 12·24에서 정체·하락) — 곡선 근거로 표시 |
| V13 | 채택 | Fig. 6: 캡션은 "0.1, 0.3이 0.0보다 안정성과 성능 개선", 본문 §4.4는 "0.0은 변동을 피하지만 조금 낮다". 화면은 본문 쪽으로: 0.1·0.3이 최종 보상에서 0.0보다 조금 높고, 0.5·0.7은 후반 불안정, 0.7은 3000 step 뒤 급락 |
| V14 | 채택 | Fig. 4 GSM8K 512에서는 diffu-GRPO의 유효 토큰이 base보다 많다(곡선 근거). "CoT 길이가 늘지 않았다"는 §4.3 저자 서술이며 별도 측정치 없음 |
| V15 | 채택 | bakery 사례를 바로잡는다. GSM8K test 정답 10(research_verified). SFT는 5에서 10으로 바꿨고 GSM8K 기준 정답. d1-LLaDA 예시는 5(오답)인데 초록 상자. diffu-GRPO의 10은 정답인데 빨간 상자. puppies 상자에는 모델명·길이가 없음 |
| V16 | 채택 | 토론 근거: (a) App. E 채점 표기 불일치, (b) 최고 체크포인트를 고른 split이 논문에 없음 — GSM8K는 "evaluate on the test split"(App. D.1.1), 별도 validation 언급 없음 |

## 추가 결정 (조정자)

- 자료조사에서 덱에 쓸 것(external): GSM8K 정답과 split, 코드 Apache-2.0, 후속 연구 초록의 한 줄(GDPO: one-step 추정이 "severely biased", wd1: 세 정책 우도 근사가 ratio에서 분산·오차, AGRPO: 시퀀스 수준 근사 대신 디노이징 스텝 단위). 학회 채택·Dream 수치의 base/instruct 여부는 쓰지 않는다.
- 토론 네 가지: ① 평가 절차(base·SFT 최종 vs RL 600 step 이후 100 step마다 최고, test split에서 고름) ② 설정과 ablation의 거리(본 학습 p_mask = 0.15는 Fig. 6에 없음, Fig. 6은 μ = 12, 본 학습의 μ·G·β는 논문에 없음) ③ App. E 채점 표기 ④ 대가·해석: 추정기는 completion 토큰끼리의 의존을 버리고 생성 절차와 다른 입력에서 확률을 읽는다 — 그 오차를 논문은 재지 않았고, 후속 연구(external)가 바로 이 지점을 고쳤다.
- 인터랙티브 ≤ ⌊22 × 0.2⌋ = 4 중 3장 사용.

## 목표 슬라이드 (22장, 20분)

1 표지 · 2 TL;DR(statement) · 3 연구 갈래와 질문 · 4 masked dLLM의 학습과 생성(Eq. 1) · 5 GRPO의 그룹 advantage(Eq. 2) · 6 GRPO 목적함수(Eq. 3) · 7 AR과 dLLM의 log-probability · 8 생성과 추정 overview animation(대표) · 9 mean-field + one-step 추정 · 10 diffu-GRPO 목적함수(Eq. 4) · 11 Algorithm 1과 μ의 딜레마(stepper) · 12 Fig. 5 random vs fixed, μ toggle · 13 Fig. 6 p_mask ablation · 14 SFT와 실험 설정·평가 규칙 · 15 Fig. 1과 본문 향상 폭 · 16 Table 1 전체 · 17 통합 모델과 코딩(Table 2·3) · 18 Fig. 3 다른 모델과 비교(bars) · 19 생성 길이·유효 토큰·고정 길이 한계(Fig. 4) · 20 App. E 사례 · 21 정리와 토론(statement) · 22 ending
