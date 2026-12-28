구체적 수치(Qwen2.5·SigLIP2·FLUX VAE·drop 확률·Table 1·3)와 논문 예시(Fig. 4·8·9·12·13) 반영, 2번 TL;DR 배치, Table 4 발췌 및 막대/표 구분은 잘 잡혀 있다. 그러나 서사 순서, 사전 지식 축적, 인터랙션 설계, 시간 배분과 토론 초점에 치명적 결함이 있다.

[C1] must · 슬라이드 5–16 · 중심 줄기가 역전되어 방법 8장(7분 5초)이 기술 보고서 요약으로 흩어짐. 청중은 무엇이 언제 나타났는지(Fig. 7)를 발표 절반이 지난 14번에서야 처음 봄 · 브리프의 줄기대로 `배경(3–4) → emerging 정의·측정·발견(13–16) → 이를 낳은 구조·데이터·학습 장치(5–12 압축) → 최종 성능·thinking(17–19) → 한계·토론(20–22)` 순으로 재배치하고, 각 방법 장표를 Fig. 7의 관측(예: ViT 제거 16% 하락, CT 전환)에 직접 연결 · 브리프 중심 줄기; `narrative-rules.md` §1

[C2] must · 슬라이드 5–8, 11, 14 · 사전 지식 순서가 거꾸로고 핵심 용어가 첫 등장 시 미정의됨. 5번이 `Und./Gen. expert`, `hard routing`, `Dense·MoE·MoT`, `clean/noised VAE`, `velocity 예측`을 먼저 쓰는데, ViT vs VAE는 6번, clean/noised VAE는 7번, MoE vs MoT는 8번에야 설명됨. `Rectified Flow` 한 줄 정의, `hard routing` 의미, `PT/CT` 풀어쓰기, `CFG`(7번), `LLM rewriter`(14번 첫 등장) 정의도 누락 · 방법 첫머리에 `ViT(의미) vs VAE(픽셀 latent)`·`Rectified Flow(직선 경로 velocity MSE)`·`MoE vs MoT(hard routing)`를 먼저 쌓고, `PT(Pre-training)·CT(Continued Training)·rewriter·CFG`는 첫 등장 장표에 한 줄 정의(3번 unified 세 갈래와 13번 IntelligentBench 정의는 유지) · §§2.2–2.4, §4, §7.2; `narrative-rules.md` §3

[C3] must · 슬라이드 5–7 · 5번 animation은 빈 단계에 경로를 하나씩 추가하는 "animation 옷을 입힌 stepper"이며 Beat 0이 반박 대상 설계가 아님. 또한 6번이 Fig. 2를 정적으로 중복 재생산하고, 7번이 5번 Beat 5의 Fig. 15(a)를 다시 그림 · 5번을 **Beat 0: 기존 설계(External Diffuser 병목 또는 Dense 단일 경로) → Beat 1: MoT 두 expert 분리(hard routing) → Beat 2: 층별 공유 self-attention 연결 → Beat 3: 인터리빙 시퀀스의 clean VAE·ViT 조건화**(4 beat, 결과 수치 없음)로 고치고, 6번의 encoder 스펙을 5번 하단·측면으로 통합해 중복 제거 · `animation.md` §When·§Writing one; `interaction-rules.md`(Integral·REPA 사례); §§2.1–2.4, Fig. 2·15

[C4] must · 슬라이드 14, 7, 15–16 · 인터랙션 예산(≤4장) 중 1장만 써 정적 한계를 방치함. 14번은 Fig. 7 원본 2×2 패널과 하단 공통 축을 한 화면에 얹어 1024×768에서 축·범례(`VAE+ViT` vs `VAE`)가 깨지며, 14–16번은 전폭 figure 계열이 3장 연속됨 · 14번을 **고정 공통 토큰 축(0T–5T, 85% 도달점 4개·PT/CT 경계) + 4상태 `toggle`(`[1] 이해 0.18T` … `[4] 지능형 편집 3.61T`)**으로 바꿔 각 곡선을 프로젝터 크기로 표시(대표 인터랙션 후보). 7번은 Fig. 15(a/b) **2상태 `toggle`**로 mask 변화를 제자리 대비, 15–16번은 Fig. 8/9 **2상태 이미지 `toggle`** 통합 권장(총 3장 ≤ 4장) · `interaction-rules.md` §Budget·§toggle; Fig. 7–9, 15

[C5] must · 슬라이드 14–16, 21 · 논문 내부 불일치(**Table 3의 PT 종료 2.5T vs §6 본문의 "3T 해상도 상향"**)를 놓친 채 14번에 2.5T 경계만 표시함. 14·15·16번에 "확인 필요" 미완성 메모가 잔존(실제 논문에서 ViT 제거 절차·16% 기준과 Fig. 8–9의 thinking/rewriter 조건은 미기재) · "확인 필요"를 모두 "논문 미기재"로 정리하고, 14번 공통 축과 21번 토론에 2.5T vs 3T 불일치를 명시 · Table 3(p. 10), §6(p. 13), Fig. 8–9(pp. 14–15); `narrative-rules.md` §2

[C6] must · 슬라이드 18, 19 · 18번은 왼쪽 46%에 GEdit 표와 5장짜리 Fig. 12를 같이 넣어 1024×768에서 판독 불가이며, 막대는 BAGEL 기본(44.9, thinking OFF)인데 옆 Fig. 12는 **thinking ON**이라 19번 전에 조건이 섞임. 19번은 표 4개와 Fig. 13 두 사례로 과밀하고, RISEBench·KRIS-Bench의 **Overall 상승(`6.1→11.9`, `56.21→60.18`)을 빼고** Logical만 발췌해 결과를 왜곡함 · 18번에서 Fig. 12를 빼 표+막대만 남기고, 19번은 RISEBench·KRIS-Bench의 Overall과 Logical을 병기하며 WISE에서 `기본 BAGEL(0.52) < MetaQuery-XL(0.55) < Self-CoT(0.70)` 조건 차이를 명시(Fig. 13은 1사례로 압축) · §§7.2–7.4, Tables 6–10, Fig. 12 캡션(p. 21); `narrative-rules.md` §2

[C7] must · 슬라이드 5–12, 20–22 · 20분 시간 배분이 극단적으로 치우침. 방법 8장(1.5B loss ablation 2장 포함)에 7분 5초(35%)를 쓰면서 세미나 핵심인 정리·토론 3장(20–22)에 1분 40초(장당 33초)만 배정해 실패 사례 4건과 토론 카드 4개를 다룰 수 없음 · 5–6번 통합, 15–16번 toggle 통합, 12번을 11번 보조로 축소해 19–20장으로 줄이고 20–21번에 최소 2분 40초–3분 확보 · `outline.md` Sections; `narrative-rules.md` §0

[C8] must · 슬라이드 21 · 제시된 4개 카드의 사실 전제는 논문과 맞으나, 근거 ③(§3.3.4의 "네 범주" 오기)은 사소한 오타 지적으로 토론 슬롯 낭비임. 반면 논문의 핵심 결함—**paired-only vs interleaved 대규모 ablation 부재**, **500k reasoning 데이터 투입 단계 미공개**, **GPT-4o의 자기 채점(judge bias)과 CoT/rewriter 통제 불균형**, **학습 GPU-hour·추론 지연 미측정**, **이미지당 3벌 토큰과 추론 시 ViT·clean VAE 재인코딩 비용(대가)**—이 빠짐 · ③을 paired-only ablation 부재·reasoning 투입 단계 미공개로 교체하고, ①에 2.5T/3T 불일치, ②에 GPT-4o 자기 채점, ④(대가·해석)에 3벌 토큰·재인코딩 비용과 직전 세미나(d1·Flow-GRPO) RL 후학습 연결(§2.1·§7.6)을 추가 · §1, §2.1, §2.3, §3.3.4, Table 3, §6, Tables 5–8, §7.6; `narrative-rules.md` §1

[C9] should · 슬라이드 9, 11, 17 · 11번 왼쪽 76%의 Table 3(12–13행×5열)과 9번(Table 1+Fig. 4 두 사례+Table 2 필터)은 1024×768에서 과밀함. 17번 메시지는 이해(Table 4)와 생성(Table 5) 두 주장을 연결해 단일 메시지 원칙 위반 · 11번 표를 핵심 6–7행(토큰·해상도·paired/interleaved 합·문맥·shift)으로 압축, 9번은 Table 1 핵심만 축약, 17번 메시지는 "최종 모델의 이해·생성 성능은 7B 통합 모델 상위권이나 backbone 고정·rewriter 조건을 함께 봐야 함"으로 단일화 · Tables 1–5; `narrative-rules.md` §1

[C10] should · 슬라이드 4, 7, 10, 13, 14 · 제목이 결론을 선언하지 않고 문법이 일정하나, 제목 목차만으로 핵심 주제(emerging·학습량)가 안 보임(4·13·14번). 7·10번만 영문 단독이고 13번(31자)은 한 줄 초과 위험 · `4. 기존 평가의 한계와 질문`, `13. Emerging 정의와 IntelligentBench`, `14. 학습량별 네 과제 성능 곡선` 등으로 수정, 7·10번도 `ko+en` 통일, 13번은 26자 이내로 축소 · `narrative-rules.md` §1(Titles)

[C11] should · 슬라이드 10, 11, 13, 19 · 논문에 없는 축약 라벨과 용어 혼용: 11번의 `비디오 생성`/`웹 생성`(원문 `Interleaved generation: video/web`—§7.5 비디오 생성과 혼동), 10번 `R1 예시`, 19번 `기본`/`thinking`/`Self-CoT` 혼용, 13번 `free-form manipulation`과 `IntelligentBench`(proxy task) 연결 누락 · `비디오 인터리빙`, `웹 인터리빙`, `DeepSeek-R1 trace 예시`로 수정하고, 첫 등장 시 `Self-CoT(thinking 모드)`로 통일 · §3.3.4, Table 3, §5, Tables 6·8; `narrative-rules.md` §3

[C12] should · 슬라이드 2, 6–13, 17–22 · 2번 TL;DR 기여 3개에 `cards` 대신 `bullets`를 썼고, 6–13번(8장)·17–22번(6장) 연속 `split`으로 리듬이 단조로움 · 2번 기여는 `cards` 3열로 변경하고, toggle·전폭 도식을 섞어 `split` 연속을 끊음 · `narrative-rules.md` §1

### 가장 먼저 고칠 3가지
1. **서사 순서와 시간 배분 재편 (`[C1]·[C7]`)**: `emerging 정의·측정·Fig. 7(현 13–16)`을 방법 앞으로 당기고 방법 8장을 5–6장으로 압축해 `정리와 토론(20–21)`에 최소 2분 40초 이상 배정한다.
2. **인터랙션 전면 재설계 및 중복 제거 (`[C3]·[C4]·[C2]`)**: 5번을 기준선→MoT 변화형 overview animation으로 고쳐 6번 중복을 없애고, 14번 Fig. 7을 고정 공통 축 + 4상태 `toggle`로 전환하며 사전 지식(ViT/VAE·MoT·PT/CT·rewriter)을 첫 등장 전에 정의한다.
3. **논문 사실 정합성과 토론 초점 강화 (`[C5]·[C6]·[C8]`)**: 18–19번의 thinking 조건 혼재와 RISE/KRIS Overall 누락을 바로잡고, 21번 토론에 `Table 3(2.5T) vs §6(3T)` 불일치·paired-only ablation 부재·GPT-4o 자기 채점·3벌 토큰/재인코딩 대가를 넣는다.
