## Ledger

- Fig. 1 — use: 1. Free-form manipulation과 navigation을 보여 주는 대표 이미지 크롭.
- Fig. 2 — use: 5. 두 expert와 층별 공유 self-attention을 animation으로 다시 그림.
- Fig. 3 — use: 7. Dense·MoE·MoT의 CE·MSE 곡선과 말단 확대 구간.
- Fig. 4 — use: 8. 비디오의 프레임 사이 캡션과 웹의 이미지 앞 캡션 예시.
- Fig. 5 — cut: 곡선은 생략하고 1.5B 샘플링 비교의 관찰 한 줄을 10번에 반영.
- Fig. 6 — cut: 곡선은 생략하고 1.5B 학습률 비교의 관찰 한 줄을 10번에 반영.
- Fig. 7 — use: 12, 13. 12번은 네 패널 전환, 13번은 편집 두 패널의 ViT 조건 비교.
- Fig. 8 — cut: 생성·일반 편집의 후반 화질 개선은 저자 서술상 작으며, 같은 입력을 고정한 checkpoint 비교는 지능형 편집 사례인 Fig. 9에 집중.
- Fig. 9 — use: 14. 뜨개 작품·가운·스무디의 입력을 고정하고 네 checkpoint 출력 전환.
- Fig. 10 — cut: 최종 생성 성능은 GenEval로 요약. 정성 비교에서 중국어 번역과 종횡비 제어 조건이 모델별로 다름.
- Fig. 11 — cut: 일반 편집 결과는 Table 7로 요약. §7.3의 원본 보존 관찰은 19번에서 조건을 붙여 인용.
- Fig. 12 — use: 4. 자동차 외관에서 실내를 생성하는 과제 예시. BAGEL thinking 사용 표시.
- Fig. 13 — use: 17. 서랍장 열기 한 사례의 입력·기본 출력·thinking 출력.
- Fig. 14 — use: 18. 별도 fine-tuning 이후의 navigation·rotation 사례.
- Table 1 — use: 8. 여섯 데이터 종류의 샘플 수와 토큰 수.
- Table 2 — cut: 표 크롭은 생략하고 웹 문서당 이미지 3–8장 조건만 8번에 표시.
- Table 3 — use: 10. 네 학습 단계의 핵심 7행을 재구성. 12번은 PT 토큰 수를 공통 축에서 인용.
- Table 4 — use: 15. 이해 벤치마크 세 지표 발췌.
- Table 5 — use: 15. GenEval Overall 막대그래프.
- Table 6 — use: 17. WISE Overall의 thinking 전후 차이와 MetaQuery-XL 기준점.
- Table 7 — use: 16. GEdit-Bench EN·CN의 두 지표 발췌.
- Table 8 — use: 16, 17. 모델별 IntelligentBench 점수와 응답 집합, BAGEL의 thinking 전후 차이.
- Fig. 15 — use: 5, 6. 5번은 후속 토큰의 참조 규칙을 animation으로, 6번은 (a)의 학습용 mask를 정적 도식으로 다시 그림.
- Fig. 16 — cut: 1.5B와 7B의 모델 크기 비교이며, 본 발표의 checkpoint 비교는 한 모델의 학습 토큰 수에 초점을 둠.
- Fig. 17 — use: 19. 실패 유형 네 가지와 비교 모델 네 개의 출력.
- Table 9 — use: 17. RISEBench Overall·Logical 발췌.
- Table 10 — use: 17. KRIS-Bench Overall·Logical Reasoning 발췌.
- Table 11 — use: 9. 편집 데이터의 reasoning trace 지시와 분홍 유니콘 예시 발췌.
- Table 12 — use: 9. 비디오 interleaved data의 reasoning trace 지시 발췌.
- Table 13 — use: 9. Conceptual Edits의 reasoning trace 입력과 분량 지시 발췌.
- Table 14 — use: 11. IntelligentBench의 0–2점 rubric과 GT 참조 이미지 정의 발췌.

## Sections

- `summary`: 요약 (2번, 35초)
- `background`: 배경 (3–4번, 90초)
- `method`: 방법 (5–10번, 325초)
- `analysis`: 분석 (11–14번, 290초)
- `results`: 결과 (15–18번, 195초)
- `closing`: 정리와 토론 (19–21번, 240초)
- 1번 표지와 22번 ending은 구간 없음 (25초).

1920×1080 HTML 기준. 구간은 하단 진행 표시줄에 표시. 구간 구분 장표와 별도 `panel` 블록 없음. 인터랙션은 5·12·14번의 3장, 대표 인터랙션은 12번. 클리커 입력으로 상태를 순서대로 전환한 뒤 다음 슬라이드로 이동. 총 **1,200초**, 22번 이후 Q&A.

## Slides

### 1. BAGEL의 통합 멀티모달 사전학습

- section: none
- message: BAGEL이 같은 모델을 계속 학습하는 동안 어떤 능력을 언제 얻는지 살펴보겠습니다.
- on-slide facts: *Emerging Properties in Unified Multimodal Pretraining* · Chaorui Deng et al. · arXiv:2505.14683v3 · VILAB 논문 세미나 · 발표자 `[이름]` · free-form manipulation과 navigation 예시.
- source: p. 1, Fig. 1 p. 2.
- block: `split` 42:58 · 왼쪽 `lead`와 서지 정보, 오른쪽 `figure`.
- assets: Fig. 1의 free-form manipulation·navigation 크롭.
- interaction: none
- time: 15초

### 2. TL;DR

- section: summary
- message: BAGEL의 중간 checkpoint에서 이해와 생성은 각 곡선 최고치의 85%에 먼저 도달하고, 지능형 편집은 더 늦게 큰 폭으로 개선됩니다.
- on-slide facts: 논문이 하는 일 한 줄의 요소 · BAGEL 통합 사전학습과 네 과제의 checkpoint 평가 · 생성은 GenEval `+ Rewriter` 조건으로, LLM이 입력 프롬프트를 다시 쓰는 설정. 기여 카드 3개 · ① 기존 MoT [40, 66]를 적용한 두 expert와 층별 공유 attention ② 비디오·웹 interleaved data 및 reasoning-augmented data 구축 ③ IntelligentBench 제안과 과제별 학습 시점 비교.
- source: 초록 p. 1, §§2–3 pp. 3–9, §§5–6 pp. 12–14, §7.2 및 Table 5 p. 17.
- block: 어두운 statement · 상단 `lead`, 하단 `cards` 3열.
- assets: none
- interaction: none
- time: 35초

### 3. Unified model의 세 설계

- section: background
- message: 세 설계는 이미지 생성 방식과 이해 쪽 문맥이 생성 쪽에 전달되는 경로에서 갈립니다.
- on-slide facts:
  - **Quantized AR** · 이산 시각 토큰 · 텍스트와 이미지 모두 next-token prediction · Chameleon [70], Janus-Pro [11].
  - **External Diffuser** · LLM/VLM의 문맥 → 소수의 조건 토큰 → 별도 diffusion 모델 · DreamLLM [18], MetaQuery [57].
  - **Integrated Transformer** · 한 Transformer 안에서 텍스트 AR과 이미지 diffusion · 층 전체에서 문맥 참조 · LlamaFusion [66], Transfusion [104], BAGEL. MoT [40] · 모달리티별 파라미터와 전체 시퀀스의 공유 attention.
  - 하단 · §1이 제기한 학계 unified model과 GPT-4o·Gemini 2.0 사이의 격차, 논문 인용 [10].
  - 마지막 줄 · **통합 사전학습에서 학습 토큰이 늘면 어떤 능력이 언제 나타나는가?**
- source: §§1, 2.1 pp. 1, 4, 참고문헌 [10, 11, 18, 40, 57, 66, 70, 104] · external R7. [Liang et al., MoT](https://arxiv.org/abs/2411.04996)
- block: 전폭 `groups` 3열 · 하단 격차 한 줄과 질문 `callout`.
- assets: none
- interaction: none
- time: 50초

### 4. 표준 벤치마크 밖의 능력

- section: background
- message: 입력 사진에 보이지 않는 자동차 실내를 그리는 과제는 이해·생성·일반 편집 점수에 더해 저자들이 따로 추적하려는 능력을 보여 줍니다.
- on-slide facts: 기존 대규모 unified model의 주된 학습 형식 · 이미지–텍스트 쌍. 기존 평가 범위 · 이해, 텍스트→이미지 생성, 일반 편집. Fig. 12 예시 · 자동차 외관 사진과 실내를 보여 달라는 요청 → 보이지 않는 부분을 생성한 BAGEL 출력, **thinking(Self-CoT)** 사용 · 이미지 전에 모델이 계획을 텍스트로 생성하는 모드. Emerging 정의 예고 · 앞 학습 단계에 없던 능력이 뒤 사전학습에서 관찰되는 경우. 세미나 연결 한 줄 · d1·Flow-GRPO의 RL 후학습 → BAGEL의 사전학습 checkpoint.
- source: §1 pp. 1, 3, §§5–6 p. 12, Fig. 12 p. 21, §7.4 p. 19 · 앞선 두 발표는 세미나 맥락.
- block: `split` 42:58 · 왼쪽 `groups`와 정의 예고, 오른쪽 `figureNumbered`에 입력·출력 및 조건 라벨.
- assets: Fig. 12의 자동차 실내 사례에서 질문·입력·BAGEL 출력 크롭.
- interaction: none
- time: 40초

### 5. BAGEL 한 장 요약

- section: method
- message: BAGEL은 텍스트와 이미지 토큰을 한 시퀀스에 놓고 토큰 종류별로 expert를 정한 뒤 매 층에서 self-attention을 함께 계산합니다.
- on-slide facts: 도식의 고정 범례 · 텍스트 · SigLIP2 **ViT 토큰**(이미지의 의미 정보) · FLUX **VAE latent**(픽셀 정보를 압축한 표현, clean과 noised). 두 expert의 Qwen2.5 초기화와 별도 가중치 · 층별 공유 self-attention · 후속 토큰의 참조 범위.
- source: §§2.1–2.4 pp. 4–6, Fig. 2 p. 4, Appendix Fig. 15(a) p. 31.
- block: 전폭 `animation` + `diagram` · 같은 입력을 유지하면서 문맥 전달 경로를 바꾸고, BAGEL 시퀀스가 나타난 뒤에는 토큰 위치를 고정.
- assets: Fig. 2와 Fig. 15(a)를 단순화해 다시 그리는 SVG 도식. External Diffuser 시작 화면은 §2.1 기반.
- interaction: animation — reveals: 소수의 조건 토큰을 넘기는 설계에서 한 시퀀스를 처리하는 설계로 바뀔 때, expert 경로와 attention 참조 범위가 각각 어떻게 정해지는지 표시.
  - **Beat 0 · External Diffuser** — 진입 화면에 LLM 문맥이 소수의 latent 조건 토큰을 거쳐 별도 diffusion 모델로 전달되는 경로 표시. 근거 §2.1 p. 4.
  - **Beat 1 · 한 시퀀스** — 두 모듈 사이의 전달 경로를 텍스트와 이미지 토큰이 섞인 한 시퀀스로 바꿈. 근거 §§2.1–2.2 pp. 4–5, Fig. 2 p. 4.
  - **Beat 2 · MoT routing** — 텍스트와 앞 이미지의 의미를 담은 ViT는 Und. expert로, clean·noised VAE는 Gen. expert로 보냄. Hard routing은 토큰 종류가 expert를 정하는 방식. 도식 옆에 MoE의 FFN 복제와 MoT의 Qwen2.5 학습 가능 파라미터 전체 복제를 짧게 병기. 근거 §2.4 p. 6, Fig. 2 p. 4.
  - **Beat 3 · 공유 attention** — 두 expert에서 나온 Q·K·V를 한 self-attention 연산에 연결. expert의 가중치는 분리된 상태 유지. 근거 §2 p. 3, Fig. 2 p. 4.
  - **Beat 4 · 앞 이미지 참조** — 후속 이미지·텍스트에서 앞선 텍스트와 앞 이미지의 clean VAE·ViT로 향하는 연결을 표시하고, 앞 이미지의 noised VAE 연결은 차단. 근거 §2.3 p. 5, Fig. 15(a) p. 31.
- time: 70초

### 6. 이미지 한 장의 토큰 세 벌

- section: method
- message: 이미지와 텍스트를 섞어 생성하도록 학습할 때 BAGEL은 같은 이미지에서 복원할 표현과 후속 토큰이 참조할 표현을 따로 준비합니다.
- on-slide facts:
  - **ViT** · SigLIP2-so400m/14 · 입력 최대 980×980 · NaViT로 원래 종횡비 처리 · 2층 MLP connector. **VAE** · frozen FLUX VAE · 8배 downsample · latent 16채널 · 2×2 patch embedding.
  - **학습 시 이미지–텍스트 interleaving** · noised VAE는 velocity MSE 대상 · clean VAE는 후속 생성 조건 · ViT는 의미 조건. 두 시각 표현에 2D 위치 인코딩 · VAE 토큰의 초기 hidden state에 timestep embedding 추가.
  - **학습 목표** · 텍스트 next-token prediction에 CE · Rectified Flow는 노이즈와 이미지 latent를 잇는 직선 경로의 velocity를 MSE로 학습.
  - **Generalized causal attention** · 앞선 split 참조 · text split 내부 causal, 시각 split 내부 bidirectional · 앞 이미지 참조는 clean VAE·ViT. Multi-image·video에서는 diffusion forcing으로 앞 이미지의 noisy VAE를 참조하고, 함께 묶은 프레임은 noise level과 full attention을 공유.
  - **구현** · 각 attention block에 QK-Norm · 추론 시 시각 KV cache에 clean VAE·ViT 저장 · FlexAttention은 논문의 naive scaled-dot-product attention 대비 약 2배.
- source: §§2.2–2.3 pp. 4–5, Appendix Fig. 15(a,b) p. 31.
- block: 전폭 `compare`에 두 encoder 사양 · 아래 `diagram`에 토큰 세 벌과 Fig. 15(a)의 정적 mask · multi-image·video 규칙은 그림 아래 한 줄.
- assets: Fig. 15(a) 기반 정적 SVG. Fig. 15(b)는 diffusion forcing 설명의 근거.
- interaction: none
- time: 55초

### 7. Dense·MoE·MoT 비교

- section: method
- message: 동일한 1.5B 비교에서 Qwen2.5의 학습 가능 파라미터 전체를 복제해 생성 expert를 둔 MoT가 가장 낮은 최종 생성 MSE를 기록했습니다.
- on-slide facts: Dense는 단일 경로 · MoE는 FFN 복제 · MoT는 Qwen2.5 LLM의 학습 가능 파라미터 전체 복제. MoE·MoT는 hard routing. 비교 조건 · Qwen2.5 1.5B, 데이터와 하이퍼파라미터 동일, 생성:이해 샘플링 4:1, 세 방식의 학습·추론 FLOPs 동일. Fig. 3 **곡선 읽기** · MoT의 MSE가 가장 빨리 수렴하고 최종값도 가장 낮음 · CE는 변동이 크며 MoT가 대체로 낮음. 본 모델은 **7B active / 14B total**.
- source: §1 p. 3, §2.4 및 Fig. 3 pp. 5–6 · external R3 공개 checkpoint. [BAGEL-7B-MoT 모델 카드](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT)
- block: `split` 32:68 · 왼쪽 `groups`에 변형별 복제 범위와 통제 조건, 오른쪽 `figure`에 CE·MSE.
- assets: Fig. 3 두 패널과 말단 확대 구간, 축·범례 포함.
- interaction: none
- time: 40초

### 8. 비디오·웹 interleaved data

- section: method
- message: 비디오에서는 프레임 사이의 변화를 캡션으로 만들고, 웹에서는 각 이미지 직전에 그 이미지를 설명하는 캡션을 넣습니다.
- on-slide facts:
  - **Table 1 데이터 규모, 샘플 수 / 데이터셋 토큰** · 텍스트 400M / 0.4T · 이미지–텍스트 쌍 이해 500M / 0.5T · 이미지–텍스트 쌍 생성 1,600M / 2.6T · interleaved 이해 100M / 0.5T · interleaved 생성(비디오) 45M / 0.7T · interleaved 생성(웹) 20M / 0.4T. 실제 학습 중 본 토큰 수는 10번의 Table 3 기준.
  - **비디오** · 클립당 평균 4프레임 · 프레임 쌍의 변화 캡션 최대 30토큰 · Fig. 4(a)에서 검은 차 전면으로 접근한 뒤 분홍색 차로 초점 이동.
  - **웹** · OmniCorpus 주제 선별과 품질 필터 · 문서당 이미지 3–8장 · caption-first · 이미지 사이 본문이 300토큰을 넘으면 LLM으로 요약 · Fig. 4(b)의 자동차 정비 글에서 엔진 점검 이미지 바로 앞에 해당 캡션 배치.
- source: §§3.1–3.3.3, Tables 1–2, Fig. 4 pp. 7–9.
- block: `split` 40:60 · 왼쪽 `table` 6행, 오른쪽 `figureNumbered`에 비디오·웹 예시와 짧은 처리 조건.
- assets: Table 1 재구성, Fig. 4(a,b) 예시 크롭.
- interaction: none
- time: 45초

### 9. 학습용 reasoning 데이터

- section: method
- message: 저자들은 이미지를 만들기 전에 목표와 변환 계획을 텍스트로 설명하는 학습 예시를 50만 건 만들었습니다.
- on-slide facts: **500k reasoning-augmented examples** · 본문에 이름이 나온 세 범주.
  - **Text-to-Image generation** · 짧은 질의 → Qwen2.5-72B의 가이드와 상세 프롬프트 → FLUX.1-dev 목표 이미지.
  - **Free-form image manipulation** · 편집 데이터 또는 interleaved 비디오의 입력·목표 이미지, 요청, DeepSeek-R1 trace 예시를 VLM에 제공 · 변경·보존 내용 약 60토큰 이내 지시 · Table 11의 분홍 유니콘 구조 보존과 눈 오는 배경 변경.
  - **Conceptual Edits** · 웹 이미지 쌍 선택 → 질문 생성 → 정합성 필터링 · Table 13은 정답 텍스트·이미지를 조건으로 목표 이미지 설명을 포함한 약 200토큰 이내 trace 지시.
  - 하단 주석 · §3.3.4는 네 범주로 집계하고 세 범주를 열거 · 범주별 수량과 500k의 투입 단계는 논문에 없음.
- source: §3.3.4 p. 9, Appendix Tables 11–13 pp. 34–36, Table 3 p. 10.
- block: 전폭 `lead`에 500k, `cards` 3열에 범주별 입력과 목표, 하단 주석 한 줄.
- assets: Tables 11–13의 지시와 분량 발췌, Table 11의 유니콘 예시 요약.
- interaction: none
- time: 45초

### 10. 네 단계 학습과 PT→CT 변화

- section: method
- message: PT에서 CT로 넘어갈 때 해상도와 interleaved data 비중이 함께 오르고 문맥 길이와 diffusion 설정도 바뀝니다.
- on-slide facts:
  - 열 순서 **Alignment / Pre-training(PT) / Continued Training(CT) / Supervised Fine-tuning(SFT)**. Alignment는 이미지 캡셔닝으로 MLP connector만 학습 · PT부터 VAE를 제외한 모델 학습 및 QK-Norm 추가 · SFT는 고품질 생성·instruction 데이터 사용.
  - **Table 3 발췌 7행** · 단계별 seen tokens `4.9B / 2.5T / 약 2.6T / 72.7B` · 생성 해상도 `— / (256,512) / (512,1024) / (512,1024)` · 이해 해상도 `(378,378) / (224,980) / (378,980) / (378,980)` · 해상도 쌍은 `(짧은 변 최솟값, 긴 변 최댓값)` px.
  - 같은 표의 샘플링 두 행, 단위 `%` · `텍스트·T2I 쌍·I2T 쌍`은 `(0,0,100) / (5,60,10) / (5,40,10) / (5,30,5)` · `interleaved 이해·생성(비디오)·생성(웹)`은 `(0,0,0) / (10,10,5) / (15,15,15) / (20,20,20)`. 마지막 두 행 · 최대 문맥 `16K / 16K / 40K / 40K` · diffusion timestep shift `— / 1.0 / 4.0 / 4.0`.
  - 강조 수치 · 전체 interleaved 샘플링 **25% → 45%, +20%p** · PT·CT·SFT의 **CE : MSE = 0.25 : 1**.
  - 1.5B 실험 요약 두 줄 · Fig. 5 생성:이해 `1:1 → 4:1` 비교에서 생성 비중 증가에 따라 MSE 감소 · Fig. 6 생성:이해 `1:1` 고정에서 큰 학습률은 MSE 수렴, 작은 학습률은 CE에 유리. 두 줄 모두 **곡선 읽기**.
- source: §4 및 Table 3 p. 10, §§4.1–4.2 및 Figs. 5–6 pp. 11–12.
- block: 전폭 `table` 7행 · 상단에 단계별 역할 · 하단 `deltas` 한 개와 loss 가중치, 1.5B 비교 두 줄.
- assets: Table 3 재구성. CE·MSE 가중치 인라인 표기.
- interaction: none
- time: 70초

### 11. Emerging 정의와 측정

- section: analysis
- message: 저자들은 앞 학습 단계에 없고 뒤 사전학습에서 나타나는 능력을 emerging property로 정의하고, 중간 checkpoint를 네 과제로 평가합니다.
- on-slide facts:
  - §6의 평가 동기 · 학습 loss의 외삽으로 새 능력의 등장을 예측할 수 없다는 저자 주장 → 과제별 checkpoint 평가.
  - **이해** · MME-S·MMBench·MMMU·MM-Vet·MathVista·MMVP 평균. **생성** · GenEval. **일반 편집** · GEdit-Bench, GPT-4.1 채점. **지능형 편집** · free-form manipulation의 대리 과제로 IntelligentBench 사용.
  - **IntelligentBench 350문항** · 질문 이미지·질문 텍스트·GT 참조 이미지·모델 출력을 GPT-4o `gpt-4o-2024-11-20`에 제공 · 문항당 0–2점, 합계를 100점 척도로 환산.
  - **Table 14 rubric** · 요청 충족, 완결성, 주요 시각 오류, 합리적 창작 허용 · 요청을 충족하고 참조와 비슷하거나 더 좋은 품질이면 2점 · `Human answered image`는 GT 참조 이미지에 붙인 라벨.
- source: §§5–6 p. 12, Fig. 7 캡션 p. 13, Appendix Table 14 p. 37.
- block: `split` 44:56 · 왼쪽 `groups`에 네 과제와 지표, 오른쪽 `process`에 입력 → GPT-4o 판정 → 100점 환산.
- assets: Table 14의 판정 기준과 참조 이미지 정의 발췌.
- interaction: none
- time: 55초

### 12. 학습량별 네 과제 성능 곡선

- section: analysis
- message: 각 곡선 최고치의 85%에 도달하는 시점은 이해, 생성에 rewriter를 쓴 조건, 일반 편집, 지능형 편집 순으로 늦어집니다.
- on-slide facts: BAGEL **7B active**, Fig. 7 전 패널 thinking OFF. 하단 공통 학습 토큰 축 `0T–5T`에 **0.18T / 0.68T / 2.64T / 3.61T**를 각 곡선 이름과 함께 표시. 단계 표식 두 개 · **2.5T**는 Table 3의 PT 소모량, CT는 약 2.6T 추가 · **약 3T**는 Fig. 7 CT 음영 경계의 **곡선 읽기**와 §6의 해상도 상향 서술. 두 위치를 별도 표식으로 유지.
- source: §6 및 Fig. 7 pp. 12–13, Table 3 p. 10, §7.2 p. 17.
- block: 전폭 `toggle` + `figure` · 한 번에 한 원본 패널을 크게 표시하고 축·범례·음영 유지 · 하단 `diagram`의 공통 축과 네 표식은 고정하고 현재 과제 표식만 강조.
- assets: Fig. 7(a–d) 개별 크롭. 논문에 제시된 85% 도달점과 두 단계 표식만으로 만든 공통 축.
- interaction: toggle — **대표 인터랙션**. reveals: 세로 척도가 다른 네 원본 패널을 읽으면서 도달 시점은 같은 토큰 축에서 비교하고, GenEval의 프롬프트 조건과 서로 다른 PT·CT 표기를 함께 확인.
  - **상태 1 · 이해** — Fig. 7(a), VLM 6개 평균 `Original`, **0.18T** 강조. 붙는 문장 · “VLM 6개 평균은 0.18T에 최고치의 85%에 도달합니다.”
  - **상태 2 · 생성** — Fig. 7(b), `+ Rewriter`와 `Original` 모두 표시, **0.68T** 강조. 붙는 문장 · “0.68T는 LLM이 프롬프트를 다시 쓴 조건이며, Original은 약 3T까지 42–44 부근에 머물다 상승합니다.” Original 수치는 **곡선 읽기**.
  - **상태 3 · 일반 편집** — Fig. 7(c), `VAE+ViT`와 `VAE` 두 곡선, GPT-4.1 채점, **2.64T** 강조. 붙는 문장 · “GEdit Overall의 VAE+ViT는 2.64T에 도달하며, 이 지점은 원본 그림의 밝은 PT 음영 안에 있습니다.” 음영 위치는 **곡선 읽기**.
  - **상태 4 · 지능형 편집** — Fig. 7(d), 두 시각 토큰 조건, GPT-4o 채점, **3.61T** 강조. 붙는 문장 · “IntelligentBench의 VAE+ViT는 3.61T에 도달하며, 저자는 3T 이후 개선을 15에서 45로 요약합니다.” **15 → 45**는 저자의 반올림 요약.
- time: 100초

### 13. ViT 토큰과 지능형 편집

- section: analysis
- message: Fig. 7에서 VAE 단독 조건과 VAE+ViT 조건의 차이는 일반 편집보다 지능형 편집에서 크게 나타납니다.
- on-slide facts: BAGEL 7B active, thinking OFF. **GEdit Overall** · GPT-4.1 채점 · 두 조건 차이가 작다는 저자 관찰. **IntelligentBench** · GPT-4o 채점 · ViT 토큰 제거 시 **16% 하락**으로 저자 보고 · 4.5–5T에서 두 곡선 차이 **약 17점**, 100점 척도의 **곡선 읽기**. 16%가 상대 하락률인지 절대 차이인지, VAE 단독 조건이 추론 시 제거인지 별도 학습인지 논문에 없음.
- source: §6 및 Fig. 7(c,d) p. 13. ViT 의미 토큰의 역할은 §2.2 p. 5.
- block: `split` 50:50 · 편집 두 패널의 같은 학습량 구간을 나란히 배치 · 원본의 서로 다른 세로 척도와 범례 유지 · IntelligentBench 쪽 `callout`에 저자 보고 16%.
- assets: Fig. 7(c,d) 크롭, 축·범례 포함.
- interaction: none
- time: 50초

### 14. Checkpoint별 지능형 편집

- section: analysis
- message: 같은 요청을 반복해 보면 뜨개와 스무디는 입력 복사가 줄고, 가운은 일찍 시도한 뒷모습에서 원래 의상의 특징을 더 잘 보존하게 됩니다.
- on-slide facts: Fig. 9의 BAGEL checkpoint `1.5T / 2.5T / 3.5T / 4.5T` · 뜨개 프로젝트의 완성 형태, 줄무늬 가운의 뒷모습, 블렌딩을 마친 스무디 · thinking·rewriter 사용 여부는 논문에 없음.
- source: §6 p. 14, Fig. 9 p. 15.
- block: 전폭 `toggle` + `figureNumbered` · 왼쪽 질문·입력 3행 고정, 오른쪽 같은 위치의 출력 3행만 교체 · 하단에 현재 checkpoint의 관찰 한 문장.
- assets: Fig. 9의 뜨개·가운·스무디 행에서 질문·입력 및 네 checkpoint 출력 크롭.
- interaction: toggle — reveals: 입력과 질문을 고정하면 입력 복사에서 벗어나는 변화와, 이미 시도한 변환에서 원본을 더 잘 보존하는 변화를 행별로 볼 수 있음.
  - **상태 1 · 1.5T** — 세 입력 옆에 1.5T 출력 표시. 붙는 문장 · “뜨개와 스무디는 입력을 닮았고, 가운은 뒷모습을 시도하지만 줄무늬와 긴소매를 유지하지 못합니다.”
  - **상태 2 · 2.5T** — 세 입력 옆에 2.5T 출력 표시. 붙는 문장 · “뜨개와 스무디는 여전히 입력과 비슷하고, 가운은 뒤로 돌렸지만 원래 의상과 차이가 남습니다.”
  - **상태 3 · 3.5T** — 세 입력 옆에 3.5T 출력 표시. 붙는 문장 · “뜨개와 스무디에서 요청한 상태 변화가 나타나고, 가운 뒷모습에 원래 줄무늬와 소매가 더 잘 남습니다.”
  - **상태 4 · 4.5T** — 세 입력 옆에 4.5T 출력 표시. 붙는 문장 · “완성된 뜨개 작품과 블렌딩된 스무디가 보이고, 가운 뒷모습은 입력 의상의 특징을 유지합니다.”
- time: 85초

### 15. 최종 모델의 이해와 생성

- section: results
- message: 최종 BAGEL은 공개 7B급 unified model과 경쟁하며, 생성 점수를 비교할 때는 프롬프트 재작성 조건을 함께 봐야 합니다.
- on-slide facts:
  - **이해 · MMMU / MM-Vet / MathVista** · BAGEL unified 7B active `55.3 / 67.2 / 73.1` · Janus-Pro unified 7B `41.0 / 50.0 / —` · MetaQuery-XL unified 7B, frozen Qwen2.5-VL backbone `58.6 / 66.6 / —` · Qwen2.5-VL 이해 전용 7B `58.6 / 67.1 / 68.2`. Janus-Pro 대비 MM-Vet **+17.2점**은 Table 4 표시값 기준, §7.1 본문은 **+17.1점**.
  - **GenEval Overall** · 생성 전용 SD3-Medium `0.74`, FLUX.1-dev `0.82†` · unified Janus-Pro-7B `0.80`, MetaQuery-XL `0.80†`, BAGEL 7B active `0.82 / 0.88†`. `†`는 LLM이 입력 프롬프트를 재작성하는 조건 · BAGEL의 차이 **+0.06** · Table 5에 thinking 별도 표기 없음.
- source: §7.1 및 Table 4 p. 16, §7.2 및 Table 5 p. 17.
- block: `split` 43:57 · 이해 `table`과 GenEval 가로 `bars` · BAGEL 두 조건을 인접 배치 · 모델명과 축 글자 24px 이상.
- assets: Table 4 발췌 표, Table 5 발췌 막대그래프.
- interaction: none
- time: 50초

### 16. 일반 편집과 IntelligentBench

- section: results
- message: BAGEL과 Step1X-Edit의 순위는 GEdit Overall과 IntelligentBench에서 서로 바뀝니다.
- on-slide facts:
  - **GEdit-Bench Full, EN / CN** · GPT-4.1 채점 · BAGEL unified 7B active `G_SC 7.36 / 7.34`, `G_O 6.52 / 6.50` · Step1X-Edit 편집 전용 12B `G_SC 7.09 / 7.20`, `G_O 6.70 / 6.86` · BAGEL의 `G_O` 차이 **−0.18 / −0.36**. Table 7에 thinking·rewriter 별도 표기 없음.
  - **IntelligentBench, 100점 척도** · GPT-4o 채점 · Step1X-Edit `14.9`, BAGEL thinking OFF `44.9` (**+30.0점**), Gemini 2.0 `57.6` (**349/350 응답 건**), GPT-4o `78.9` (**318/350 응답 건**). 두 비공개 모델은 응답한 문항만 집계.
- source: §5 p. 12, §7.3 및 Tables 7–8 p. 19, Step1X-Edit 규모는 §7.6 p. 23.
- block: `split` 44:56 · 왼쪽 `table`에 EN·CN의 두 지표, 오른쪽 `bars`에 IntelligentBench 모델 네 개와 응답 집합 라벨.
- assets: Table 7 발췌 표, Table 8 발췌 막대그래프.
- interaction: none
- time: 50초

### 17. Thinking을 넣은 생성과 편집

- section: results
- message: BAGEL이 이미지 전에 계획을 텍스트로 생성하면 전체 점수가 개선되지만 일부 논리 하위 점수는 그대로거나 낮아집니다.
- on-slide facts:
  - **IntelligentBench** · BAGEL 7B active, thinking OFF `44.9` → ON `55.3`, **+10.4점**, GPT-4o 채점.
  - **WISE Overall** · BAGEL OFF `0.52`, MetaQuery-XL `0.55`, BAGEL ON `0.70` · BAGEL 전후 **+0.18** · Table 6에 외부 rewriter 별도 표기 없음.
  - **RISEBench, GPT-4.1** · Overall `6.1 → 11.9` (**+5.8**), Logical `1.2 → 1.2`. **KRIS-Bench, GPT-4o** · Overall `56.21 → 60.18` (**+3.97**), Logical Reasoning(`LP`) `52.54 → 48.12` (**−4.42**). 두 벤치 모두 BAGEL thinking OFF → ON.
  - **Fig. 13(b)** · 닫힌 서랍장 입력과 내부를 보여 달라는 요청 · thinking 계획에서 세 서랍을 열고 위치·조명은 보존 · 같은 입력의 OFF·ON 출력 비교.
- source: §7.2 및 Table 6 p. 17, §7.4 및 Table 8 p. 19, Fig. 13(b) p. 22, Appendix Tables 9–10 pp. 31, 34.
- block: `split` 49:51 · 왼쪽 `deltas` 두 개와 Overall·Logical을 병기한 소형 `table`, 오른쪽 `figureNumbered`에 서랍장 한 사례.
- assets: Tables 6·8의 변화량, Tables 9–10 발췌 표, Fig. 13(b)의 서랍장 크롭.
- interaction: none
- time: 65초

### 18. World modeling 예시

- section: results
- message: 비디오와 navigation 데이터 비중을 높여 별도로 fine-tuning한 BAGEL의 출력에서 이동 지시와 시점 변화가 어떻게 이어지는지 볼 수 있습니다.
- on-slide facts: §7.5의 별도 fine-tuning · 비디오·navigation 샘플 비중 증가 · ParticleSfM으로 카메라 궤적 주석. Fig. 14의 **navigation** · 전진·좌우 보기 지시에 따른 연속 출력. **Rotation** · 카메라 좌우 9° 회전 요청에 따른 시점 변화. 관찰 대상 · 장면 요소가 이어지는지와 지시 방향에 맞게 시점이 바뀌는지.
- source: §7.5 p. 23, Fig. 14 p. 24.
- block: 전폭 `figureNumbered` · navigation과 rotation 크롭을 두 줄로 배치 · 상단에 별도 fine-tuning 조건.
- assets: Fig. 14의 World Navigation·Rotation 크롭.
- interaction: none
- time: 30초

### 19. 생성과 편집의 실패 사례

- section: closing
- message: Fig. 17의 사례에서는 BAGEL과 Gemini 2.0이 일부 복잡한 요청을 정확히 따르지 못했고, 저자들은 GPT-4o가 가장 일관되게 성공했다고 보고합니다.
- on-slide facts: 원본 요청과 모델 네 열 **GPT-4o / Gemini 2.0 / Doubao / BAGEL** 유지 · ① 특정 IP, 루피의 외형과 선상 장면 ② 복잡한 글자, 펠트 컵 7개와 각각의 지정 단어 ③ 반사실 장면, 실제 개와 물웅덩이에 비친 늑대 ④ 물체 교환, 파란 병과 빨간 병의 위치 교환 및 편집 입력. 별도 관찰 · §7.3의 편집 비교에서는 GPT-4o가 요청 밖 수정도 하는 경향을 저자들이 지적. 각 관찰은 해당 사례 범위.
- source: §7.3 후반 p. 19, §7.6 p. 23, Appendix Fig. 17 p. 33.
- block: 전폭 `figureNumbered` · 선택한 요청 네 행과 모델 네 열 · 병 교환 행에 입력 포함 · 하단에 §7.3의 원본 보존 관찰.
- assets: Fig. 17의 루피·펠트 컵·개와 늑대 반사·병 교환 크롭, 모델 열 제목 포함.
- interaction: none
- time: 60초

### 20. 정리

- section: closing
- message: BAGEL에서 가장 늦게 개선된 능력은 지능형 편집이며, 최종 checkpoint의 thinking 평가에서도 개선이 이어집니다.
- on-slide facts: ① 한 시퀀스에서 토큰별 expert와 층별 공유 attention ② 최고치의 85% 도달 순서 · 이해 → 생성(+Rewriter) → 일반 편집 → 지능형 편집 ③ 최종 BAGEL IntelligentBench · thinking OFF `44.9` → ON `55.3`, GPT-4o 채점.
- source: §2 및 Fig. 2 pp. 3–4, §6 및 Fig. 7 p. 13, §7.4 및 Table 8 p. 19.
- block: 어두운 statement · `lead`와 `bullets` 3개.
- assets: none
- interaction: none
- time: 45초

### 21. 토론

- section: closing
- message: 지능형 편집의 후반 개선을 학습량, 학습 설정, 채점 방식 중 어디까지로 설명할 수 있는지 토론하겠습니다.
- on-slide facts:
  1. **학습 토큰과 CT** · Table 3 PT **2.5T**, Fig. 7 음영·§6 **약 3T** · 이 부근에서 GenEval Original도 상승(**곡선 읽기**). 해상도·interleaved 비중·문맥 길이·timestep shift `1.0 → 4.0` 동시 변경. 같은 규모의 paired-only 대조 실험과 500k reasoning 예시의 투입 단계는 논문에 없음. §3.3.4의 네 범주 표기와 세 범주 열거는 Tables 11–13과 대조. **토론** · 동일한 토큰 예산에서 어떤 조건을 고정해야 interleaved data와 CT 변경의 효과를 구분할 수 있을까?
  2. **채점자와 재현성** · 저자 제안 벤치마크에 저자 모델 포함 · GPT-4o가 채점자이자 비교 모델이며 자체 출력 점수 **78.9**는 **318/350 응답 건** 기준 · Table 14는 참조 대비 품질과 요청 충족을 함께 평가 · Fig. 12는 thinking ON, Table 8의 BAGEL 기본 행은 OFF, Table 5는 rewriter 조건 혼재. 공개 `EVAL.md`의 IntelligentBench 항목은 `TBD`(external R4). **토론** · 같은 응답 집합과 블라인드 사람 채점에서 순위가 유지될까?
  3. **Emerging의 축과 지표** · Wei et al.은 모델 크기, BAGEL은 한 모델의 누적 학습 토큰 · Schaeffer et al.은 점수 척도가 급변을 만들 수 있음을 지적 · BAGEL도 p. 14에서 이를 언급하고 Fig. 9의 정성 결과를 추가. §6은 loss로 예측할 수 없다고 주장하며 Fig. 7은 과제별 점수를, Figs. 3·5·6은 별도 1.5B 실험의 loss를 제시. **토론** · 동일 run의 loss와 과제 점수를 함께 놓고 채점 척도를 바꿔도 같은 전환이 보일까?
  4. **메모리와 계산량 · 해석** · **7B active / 14B total**, §2.4의 1.5B 비교는 동일 FLOPs · 학습 중 interleaved 이미지–텍스트 생성은 이미지당 토큰 세 벌 · 추론에서 생성 이미지를 조건으로 이어 쓸 때 ViT와 clean VAE 문맥 구성 및 KV 저장 · §2.1은 Integrated Transformer의 학습 계산량이 External Diffuser보다 크다고 설명. **토론** · 두 expert 가중치의 상주 메모리, 이미지 재인코딩, 학습 GPU-hours, 추론 지연을 같은 문맥 길이에서 비교하면 어떤 차이가 날까?
- source: §§2.1–2.4 pp. 4–6, §3.3.4 p. 9, Table 3 p. 10, Figs. 3·5–7 pp. 6, 11, 13, §6 pp. 12–14, Tables 5·8 pp. 17, 19, Fig. 12 p. 21, Appendix Tables 11–14 pp. 34–37 · external R4·R5·R6. [BAGEL 평가 안내](https://github.com/ByteDance-Seed/Bagel/blob/main/EVAL.md), [Wei et al.](https://arxiv.org/abs/2206.07682), [Schaeffer et al.](https://arxiv.org/abs/2304.15004)
- block: 어두운 statement · `cards` 2×2 · 카드마다 화면에 근거 두 줄과 토론 질문 한 줄 · 세부 근거 위치는 발표자 참조 · 비용 카드에만 `note`로 해석 표시.
- assets: none
- interaction: none
- time: 135초

### 22. 감사합니다 · Q&A

- section: none
- message: 학습 단계와 평가 조건을 짚으면서 함께 토론하겠습니다.
- on-slide facts: 발표자 `[이름]` · VILAB 논문 세미나 · 논문, 코드(Apache License 2.0), 프로젝트 페이지.
- source: 논문 p. 1 · external R2 코드 저장소와 라이선스. [논문](https://arxiv.org/abs/2505.14683v3), [코드](https://github.com/ByteDance-Seed/Bagel), [프로젝트 페이지](https://bagel-ai.org/)
- block: 밝은 바탕 `split` 58:42 · 왼쪽 `lead`에 감사 인사와 Q&A, 오른쪽에 발표자와 링크 3줄.
- assets: none
- interaction: none
- time: 10초

## Not applied

- **C1·C7의 원안** · 분석을 방법보다 앞에 두는 순서와 19–20장으로 줄이는 안은 목표 구성표에 따라 적용하지 않았다. 방법을 6장으로 압축해 Fig. 7에 필요한 토큰과 학습 단계 조건을 먼저 소개하고, 19–21번에 240초를 배정했다.
- **C4의 원안과 toggle 상태 수** · 목표 구성표에 따라 Fig. 15는 정적 도식, Fig. 8은 생략, Fig. 9는 checkpoint별 전환으로 구성했다. 12번과 14번의 네 상태는 수정 요청의 목표 구성표를 적용했다.
- **C2와 V11의 화면 범위** · CFG 수치는 채택 기록에 따라 화면에서 제외했다. 발표자 근거는 §2.3 p. 5. 추론의 classifier-free guidance를 위해 **학습 중** text·ViT·clean VAE를 각각 `0.1 / 0.5 / 0.1` 확률로 drop한다.
- **V5의 Fig. 8 캡션** · Fig. 8을 생략해 캡션도 제외했다. Fig. 8·9의 thinking·rewriter 사용 여부는 논문에 없으며, 실제로 쓰는 Fig. 9에는 이를 표기했다.
- **C8의 RL 연결 위치와 후속 연구** · d1·Flow-GRPO 연결은 4번 한 줄에 배치했다. R8–R10은 선택 사항이며, 21번 토론과 22번 링크에 별도 후속 연구 항목을 추가하지 않았다.