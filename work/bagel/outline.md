## Ledger

- Fig. 1 — use: 1. 표지에 free-form manipulation과 navigation 예시 크롭.
- Fig. 2 — use: 5, 6. 토큰 경로를 animation으로 다시 그리고, 두 encoder와 두 expert의 연결을 정적 도식으로 한 번 더 표시.
- Fig. 3 — use: 8. Dense·MoE·MoT의 CE와 MSE loss 비교.
- Fig. 4 — use: 9. 비디오와 웹의 실제 데이터 예시 크롭.
- Fig. 5 — use: 12. 생성·이해 샘플링 비율에 따른 loss 비교.
- Fig. 6 — use: 12. 학습률에 따른 CE와 MSE의 변화 비교.
- Fig. 7 — use: 14. 원본 네 패널과 본문 수치로 만든 공통 토큰 축.
- Fig. 8 — use: 15. 동일 프롬프트의 생성·일반 편집 checkpoint 비교.
- Fig. 9 — use: 16. 동일 프롬프트의 지능형 편집 checkpoint 비교.
- Fig. 10 — cut: 생성 결과 비교는 GenEval로 요약. 중국어 번역과 종횡비 제어 방식이 모델마다 다른 정성 비교는 생략.
- Fig. 11 — cut: 일반 편집의 모델 간 비교는 Table 7, 편집 전후의 구체적 사례는 Fig. 8·9·12·17에 배정.
- Fig. 12 — use: 18. 차량 실내를 요청하는 IntelligentBench 예시. BAGEL의 thinking 사용 조건 표시.
- Fig. 13 — use: 19. 작은 자동차들로 만든 자동차와 서랍장 열기 예시.
- Fig. 14 — cut: §7.5의 비디오·navigation 비중을 높인 별도 fine-tuning 결과. 표지에서 과제 유형만 소개.
- Table 1 — use: 9. 데이터 여섯 종류의 샘플 수와 토큰 규모.
- Table 2 — use: 9. 웹 문서 필터의 수치 조건 발췌.
- Table 3 — use: 11, 12, 14, 21. 네 학습 단계, 본 학습의 샘플링 비율, PT·CT 축 표시, CT 변경 조건.
- Table 4 — use: 17. 이해 벤치마크의 모델별 결과 발췌.
- Table 5 — use: 17. GenEval Overall과 LLM rewriter 사용 조건.
- Table 6 — use: 19. WISE의 thinking 전후 결과와 MetaQuery-XL 비교.
- Table 7 — use: 18. GEdit-Bench EN·CN 결과 발췌.
- Table 8 — use: 18, 19, 21. IntelligentBench 모델 비교, thinking 전후 차이, 응답 집합 차이.
- Fig. 15 — use: 5, 7. 두 attention mask를 구분해 다시 그림.
- Fig. 16 — cut: 1.5B와 7B의 정성 비교는 모델 크기 비교이며, 이 발표의 checkpoint 비교는 학습 토큰 수에 초점을 둠.
- Fig. 17 — use: 20. 특정 IP·복잡한 글자·반사실 장면·물체 교환 사례.
- Table 9 — use: 19. RISEBench Logical의 thinking 전후 결과.
- Table 10 — use: 19. KRIS-Bench Logical Reasoning의 thinking 전후 결과.
- Table 11 — use: 10, 21. 편집 데이터용 reasoning trace 지시와 분량.
- Table 12 — use: 10, 21. 비디오 interleaved 데이터용 reasoning trace 지시와 분량.
- Table 13 — use: 10, 21. Conceptual Edits용 reasoning trace 입력과 분량.
- Table 14 — use: 13, 21. IntelligentBench의 실제 채점 지시와 참조 이미지 정의.

## Sections

- `summary` · 요약 (2번, 1번 표지 포함 1분 15초)
- `background` · 배경 (3–4번, 1분 35초)
- `method` · 방법 (5–12번, 7분 5초)
- `analysis` · 분석 (13–16번, 5분 15초)
- `results` · 결과 (17–19번, 3분 10초)
- `discussion` · 정리와 토론 (20–22번, 1분 40초)

1920×1080 HTML 기준. 제목 위 구간명과 구간 구분 장표 없이 하단 진행 표시줄로 구간을 표시한다. 5번이 유일한 인터랙티브 슬라이드이자 대표 인터랙션이다. 20분은 22번까지의 발표 시간이며 Q&A는 이후에 진행한다.

## Slides

### 1. BAGEL의 통합 멀티모달 사전학습

- section: none
- message: 오늘은 BAGEL의 이미지 편집 능력이 사전학습 중 어느 시점부터 달라지는지 살펴보겠습니다.
- on-slide facts: *Emerging Properties in Unified Multimodal Pretraining* · Chaorui Deng et al. · arXiv:2505.14683v3 · VILAB 논문 세미나 · 발표자 `[이름]` · Fig. 1의 free-form manipulation과 navigation 예시.
- source: p. 1, Fig. 1 p. 2.
- block: `split` 45:55. 왼쪽 `lead`와 서지 정보, 오른쪽 `figure`.
- assets: Fig. 1의 free-form manipulation·navigation 크롭.
- interaction: none

### 2. TL;DR

- section: summary
- message: BAGEL의 중간 checkpoint를 비교하면 이해와 생성이 먼저 정체 구간에 접어들고 지능형 편집은 더 늦게 크게 개선됩니다.
- on-slide facts: 논문이 하는 일 한 줄에 담을 요소 — BAGEL의 통합 사전학습과 네 과제의 checkpoint 평가. 기여 3개 — ① 두 expert와 층별 공유 self-attention을 갖춘 MoT ② 비디오·웹 interleaved data와 reasoning-augmented data 구축 ③ IntelligentBench 제안과 과제별 학습 속도 비교.
- source: 초록 p. 1, §§1–3 pp. 3–9, §§5–6 pp. 12–15.
- block: 어두운 statement. `split` 48:52. 왼쪽 `lead`, 오른쪽 `bullets` 3개.
- assets: none
- interaction: none

### 3. Unified model의 세 설계

- section: background
- message: 세 설계는 이미지를 어떻게 생성하고 이해 쪽 문맥을 생성 쪽에 어떻게 전달하는지에서 갈립니다.
- on-slide facts:
  - **Quantized AR** · 이산 시각 토큰, 텍스트와 이미지 모두 next-token prediction · Chameleon [70], Janus-Pro [11].
  - **External Diffuser** · LLM/VLM과 외부 diffusion 모듈, 소수의 semantic conditioning 토큰을 전달하는 adapter · DreamLLM [18], MetaQuery [57].
  - **Integrated Transformer** · 단일 Transformer 안의 텍스트 AR과 이미지 diffusion, 층 전체에서 이어지는 문맥 · LlamaFusion [66], Transfusion [104], BAGEL.
  - §1의 출발점 · 학계 unified model과 GPT-4o·Gemini 2.0 사이의 격차 · 인용 [10].
  - 화면 마지막 줄 · **통합 사전학습에서 학습 토큰이 늘면 어떤 능력이 언제 나타나는가?**
- source: §1 p. 1, §2.1 p. 4, 참고문헌 [10, 11, 18, 57, 66, 70, 104] pp. 25–30.
- block: `groups` 3열. 하단 `callout`에 발표 질문.
- assets: none
- interaction: none

### 4. 사전학습에서 볼 능력

- section: background
- message: 표준 이해와 생성 점수만으로는 여러 이미지와 텍스트를 함께 해석해야 하는 편집 능력이 언제 생기는지 알기 어렵습니다.
- on-slide facts: 기존 대규모 unified model의 주요 학습 데이터 · 이미지–텍스트 쌍. 표준 평가 범위 · 이해, 단일 이미지 생성, 일반 편집. 논문이 추가로 보는 과제 · 입력을 바탕으로 새 시점이나 결과 상태를 그리는 free-form manipulation. 앞선 세미나 연결 한 줄 · d1·Flow-GRPO의 RL 후학습 → BAGEL의 사전학습 checkpoint.
- source: §1 pp. 1, 3, §§5–6 pp. 12–14. 세미나 연결은 발표 맥락.
- block: `split` 48:52. 왼쪽 `groups`에 기존 데이터와 평가 범위, 오른쪽 `callout`에 free-form manipulation의 과제 범위. 하단에 세미나 연결 한 줄.
- assets: none
- interaction: none

### 5. BAGEL의 한 토큰 시퀀스

- section: method
- message: BAGEL은 한 시퀀스에서 토큰 종류에 따라 expert를 나누고 매 층에서 self-attention을 공유합니다.
- on-slide facts: Qwen2.5 초기화 · text·ViT → Und. expert · 모든 VAE 토큰 → Gen. expert · hard routing · 매 층 공유 self-attention · Dense·MoE·MoT 비교에서 학습·추론 FLOPs 동일 · 이미지–텍스트 interleaving에서 후속 토큰이 참조하는 앞 이미지의 clean VAE·ViT.
- source: §2, Fig. 2 pp. 3–4, §§2.2–2.4 pp. 4–6, Appendix A Fig. 15(a) p. 31.
- block: 전체 폭 `animation` + `diagram`. 토큰 순서와 위치를 고정하고 경로와 mask만 바꿈.
- assets: Fig. 2와 Fig. 15(a)를 단순화해 다시 그리는 SVG 도식.
- interaction: animation — reveals: 같은 시퀀스 안에서 토큰별 expert 경로가 갈라지고, 한 층의 공유 attention 안에서 후속 토큰이 볼 수 있는 연결이 정해지는 과정. 정적 그림에서는 한꺼번에 보이는 routing과 mask를 차례로 확인. ; beats:
  1. **텍스트 경로** · 진입 시 text 토큰이 Qwen2.5에서 초기화한 Und. expert로 들어감 (§2.2, Fig. 2).
  2. **ViT 경로 추가** · 이해할 이미지의 SigLIP2 ViT 토큰이 같은 Und. expert로 들어감 (§2.2, Fig. 2).
  3. **VAE 경로 추가** · FLUX VAE에서 온 토큰이 Gen. expert로 들어감. noised VAE에 velocity 예측 위치 표시 (§§2.2–2.4, Fig. 2).
  4. **공유 attention 표시** · 두 expert에서 나온 QKV를 한 self-attention에 연결 (§2, Fig. 2).
  5. **참조 범위 표시** · 후속 이미지·텍스트에서 앞 이미지의 clean VAE·ViT로 가는 연결만 강조하고 noised VAE 쪽은 차단 (§2.3, Fig. 15(a)). 진입 이후 클리커 네 번으로 전개, 다음 입력으로 6번 이동.

### 6. 두 encoder와 두 expert

- section: method
- message: BAGEL은 이미지의 의미 정보와 생성에 필요한 latent를 별도 encoder로 만들고 텍스트와 이미지에 서로 다른 학습 목표를 적용합니다.
- on-slide facts:
  - 공통 backbone · Qwen2.5 decoder-only 초기화 · 각 attention block에 QK-Norm.
  - 이해 · SigLIP2-so400m/14 초기화 · 최대 입력 980×980 · NaViT로 원래 종횡비 처리 · 2층 MLP connector · text·ViT를 Und. expert로 routing · 텍스트 next-token prediction에 CE.
  - 생성 · frozen FLUX VAE · 8배 downsample · latent 16채널 · 2×2 patch embedding · VAE 토큰을 Gen. expert로 routing · Rectified Flow velocity prediction에 MSE.
  - ViT·VAE 모두 2D 위치 인코딩 · timestep embedding은 VAE 토큰의 첫 hidden state에 더함.
- source: §2, Fig. 2 pp. 3–4, §§2.2–2.4 pp. 4–6.
- block: `split` 50:50. `compare`로 ViT·VAE 경로를 병렬 배치하고 하단 `diagram`에 공통 backbone과 예측 목표 표시.
- assets: Fig. 2 기반 정적 SVG 도식.
- interaction: none

### 7. Generalized causal attention

- section: method
- message: BAGEL은 이미지–텍스트 생성과 연속 프레임 생성에서 앞 이미지의 latent를 참조하는 방식을 달리합니다.
- on-slide facts:
  - 이미지마다 세 벌 · **noised VAE**는 flow 학습과 MSE, **clean VAE**는 후속 생성의 조건, **ViT**는 의미 정보.
  - 이미지–텍스트 생성 · 앞선 split 참조, 같은 text split 안은 causal, 시각 split 안은 bidirectional · 후속 이미지·텍스트에 앞 이미지의 clean VAE·ViT 허용.
  - Multi-image·video · diffusion forcing으로 이미지별 noise level 부여, 앞 이미지의 noisy representation 참조 · 무작위로 묶은 연속 이미지 그룹 안은 같은 noise level과 full attention.
  - 추론 시 시각 KV cache에는 clean VAE·ViT 저장 · interleaved inference용 CFG drop 확률은 text 0.1 / ViT 0.5 / clean VAE 0.1 · FlexAttention은 논문의 naive scaled-dot-product attention 대비 약 2배.
- source: §§2.2–2.3 p. 5, Appendix A Fig. 15(a,b) p. 31.
- block: `split` 50:50. 두 mask를 `compare`와 `diagram`으로 병렬 배치. 하단에 토큰 범례와 구현 수치.
- assets: Fig. 15(a,b) 기반 mask 도식.
- interaction: none

### 8. Dense·MoE·MoT 비교

- section: method
- message: 동일한 1.5B 실험 설정에서 생성 expert 전체를 복제한 MoT가 최종 생성 MSE를 가장 낮게 기록했습니다.
- on-slide facts: Dense는 단일 경로 · MoE는 FFN만 복제 · MoT는 Qwen2.5의 학습 가능 파라미터를 복제해 생성 expert 구성 · MoE·MoT는 hard routing. 비교 조건 · Qwen2.5 1.5B, 동일 데이터·하이퍼파라미터, 생성:이해 샘플링 4:1, 세 설계의 학습·추론 FLOPs 동일. Fig. 3 곡선 근거 · MoT의 MSE 수렴이 가장 빠르고 최종 loss가 가장 낮음, CE는 변동이 크지만 대체로 낮음. 본 모델 · 7B active / 14B total.
- source: §1 p. 3, §2.4, Fig. 3 pp. 5–6.
- block: `split` 32:68. 왼쪽 `groups` 3개, 오른쪽 `figure`에 CE와 MSE 패널 및 확대 구간.
- assets: Fig. 3 축·범례 포함 크롭.
- interaction: none

### 9. 비디오와 웹의 interleaved data

- section: method
- message: 비디오에서는 프레임 사이의 변화를 문장으로 만들고, 웹에서는 각 이미지 앞에 그 이미지를 설명하는 문장을 삽입합니다.
- on-slide facts:
  - **데이터 규모** · 샘플 수 / 데이터셋 토큰. Text 400M / 0.4T · 이미지–텍스트 이해 500M / 0.5T · 이미지–텍스트 생성 1,600M / 2.6T · interleaved 이해 100M / 0.5T · interleaved 생성 비디오 45M / 0.7T · interleaved 생성 웹 20M / 0.4T. 실제 학습에서 본 토큰 수는 Table 3 기준.
  - **비디오** · 클립당 평균 4프레임 · 프레임 쌍의 변화 캡션 최대 30토큰 · Fig. 4(a)의 검은 차 전면으로 접근한 뒤 분홍색 차로 초점이 옮겨가는 예.
  - **웹** · OmniCorpus → 주제 선별 → 품질 필터 → caption-first · 이미지 사이 본문이 300토큰을 넘으면 LLM으로 요약 · Fig. 4(b)의 자동차 정비 글, 엔진 점검 이미지 앞에 배치한 캡션.
  - **웹 필터 예** · 문서당 이미지 3–8장 · 이미지 가로·세로 각각 150–20,000px · OCR 검출 텍스트 100토큰 초과 문서형 이미지 제외.
- source: §§3.1–3.3.3, Tables 1–2, Fig. 4 pp. 7–9.
- block: `split` 43:57. 왼쪽 `table`에 샘플 수와 토큰 수, 오른쪽 `figureNumbered`에 두 데이터 예시와 처리 조건.
- assets: Table 1 재구성, Table 2 조건 발췌, Fig. 4(a,b) 데이터 예시 크롭.
- interaction: none

### 10. Reasoning-augmented data

- section: method
- message: 저자들은 이미지 생성 전에 작업 계획을 텍스트로 설명하는 예시를 만들어 학습에 포함했습니다.
- on-slide facts: 전체 500k 예시. 본문에서 이름을 붙인 작업 3개 — ① **Text-to-Image generation** · 짧은 질의 → Qwen2.5-72B의 가이드와 상세 프롬프트 → FLUX.1-dev 목표 이미지 ② **Free-form image manipulation** · 편집 데이터·비디오의 입력/목표 이미지와 R1 예시를 VLM에 제공 · 변경할 내용과 보존할 내용을 약 60토큰 이내로 설명 ③ **Conceptual Edits** · 웹 이미지 쌍 선택 → 질문 생성 → 정합성 필터링 · 목표 이미지 설명을 포함한 약 200토큰 이내의 trace. 부록 예시 · 분홍 유니콘의 구조를 보존하며 배경을 눈 오는 장면으로 바꾸는 편집.
- source: §3.3.4 p. 9, Appendix Tables 11–13 pp. 34–36.
- block: `split` 27:73. 왼쪽 `lead`에 500k 한 지표와 편집 예시, 오른쪽 `groups` 3개.
- assets: Tables 11–13의 입력 조건·분량 및 Table 11 예시 발췌.
- interaction: none

### 11. 네 단계 학습 설정

- section: method
- message: PT에서 CT로 넘어갈 때 학습 토큰 수에 더해 이미지 해상도, interleaved data 비율, 문맥 길이도 달라집니다.
- on-slide facts:
  - 열 순서 **Alignment / PT / CT / SFT** · 단계별 seen tokens **4.9B / 2.5T / 약 2.6T / 72.7B**.
  - 단계별로 학습하는 부분과 데이터 · Alignment는 MLP connector만, 이미지–텍스트 캡셔닝 · PT부터 VAE를 제외한 모델 학습 · CT에서 해상도·interleaved 비율 상향 · SFT에서 고품질 생성 및 instruction 데이터 사용.
  - 해상도 `(짧은 변 최솟값, 긴 변 최댓값)` · 생성 `— / (256,512) / (512,1024) / (512,1024)` · 이해 `(378,378) / (224,980) / (378,980) / (378,980)`.
  - 샘플링 비율 `%` · Text `0/5/5/5` · T2I 쌍 `0/60/40/30` · I2T 쌍 `100/10/10/5` · interleaved 이해 `0/10/15/20` · 비디오 생성 `0/10/15/20` · 웹 생성 `0/5/15/20`. Interleaved 합계 PT **25%** → CT **45%**.
  - 최대 문맥 `16K / 16K / 40K / 40K` · diffusion timestep shift `— / 1.0 / 4.0 / 4.0` · PT·CT·SFT의 **CE : MSE = 0.25 : 1**.
- source: §4, Table 3 p. 10, 학습 설정 설명 p. 11.
- block: `split` 76:24. 왼쪽 `table`에 단계별 설정, 오른쪽 `deltas`에 interleaved 비율 **+20%p**와 `equation`에 loss 가중치.
- assets: Table 3의 네 단계 및 관련 행 재구성, CE·MSE 가중치 수식.
- interaction: none

### 12. 샘플링 비율과 학습률

- section: method
- message: 1.5B 실험에서 생성 샘플을 늘리면 MSE가 낮아졌고, 학습률을 바꿨을 때는 CE와 MSE가 서로 다른 방향으로 반응했습니다.
- on-slide facts: Fig. 5 · 생성:이해 1:1에서 4:1까지 비교, 생성 비중 50%→80%에서 MSE 감소, CE는 일관된 순서 없음. Fig. 6 · 생성:이해 1:1로 고정, 큰 학습률에서 MSE가 빠르게 수렴하고 작은 학습률에서 CE가 유리. 두 비교 모두 Qwen2.5 1.5B. 본 학습은 text 제외 시 생성:이해 샘플링이 PT 75:20, CT 70:25 · PT·CT 학습률 \(1.0\times10^{-4}\), SFT \(2.5\times10^{-5}\).
- source: §§4.1–4.2, Figs. 5–6 pp. 11–12, Table 3 p. 10.
- block: `split` 50:50. 왼쪽 `figure`에 Fig. 5, 오른쪽 `figure`에 Fig. 6. 각 그림 아래 실험 조건과 본 학습 설정.
- assets: Figs. 5–6의 CE·MSE 축과 범례, Table 3 비율·학습률 발췌.
- interaction: none

### 13. Checkpoint 평가와 IntelligentBench

- section: analysis
- message: 저자들은 앞 학습 단계에 없고 뒤 사전학습에 나타나는 능력을 emerging property로 정의하고, 중간 checkpoint를 네 과제로 나눠 평가합니다.
- on-slide facts:
  - 이해 · MME-S, MMBench, MMMU, MM-Vet, MathVista, MMVP 평균. 생성 · GenEval. 일반 편집 · GEdit-Bench, **GPT-4.1** 채점.
  - 지능형 편집 · **IntelligentBench 350문항**, 입력 이미지·질문·참조 이미지·생성 이미지를 **GPT-4o `gpt-4o-2024-11-20`**에 제공 · 문항당 0–2점, 합계를 100점 척도로 환산.
  - Table 14의 차량 실내 예 · 요청 충족·완결성·시각 오류·합리적 창작 허용 · 참조 이미지는 유일한 정답 형상이 아니며, 2점은 요청을 충족하면서 참조와 비슷하거나 더 좋은 품질.
  - Sec. 6의 평가 동기 · 학습 loss로 능력의 등장이 드러나지 않는다는 저자 주장 → checkpoint별 과제 성능 확인.
- source: §§5–6 p. 12, Fig. 7 캡션 p. 13, Appendix Table 14 p. 37.
- block: `split` 44:56. 왼쪽 `groups`에 네 과제와 지표, 오른쪽 `process`에 IntelligentBench의 입력 → 판정 → 점수 환산.
- assets: Table 14의 차량 실내 예시와 rubric 발췌.
- interaction: none

### 14. 네 과제의 성능 곡선

- section: analysis
- message: 각 과제의 최고 관측 점수 대비 85%에 도달하는 학습량은 이해, 생성, 일반 편집, 지능형 편집 순으로 늦어집니다.
- on-slide facts:
  - **85% 도달** · VLM 6개 평균 **0.18T** · GenEval **0.68T** · GEdit **2.64T** · IntelligentBench **3.61T**. 각 지표의 peak 대비 기준.
  - **단계 표시** · PT **2.5T** 소모 후 CT 진입 · CT **약 2.6T 추가**. 아래 공통 축에 Table 3 기준 경계를 표시.
  - **IntelligentBench** · 3T 이후 개선, 후반 **15 → 45** · ViT 토큰 제거 시 저자 보고 **16% 하락**, GEdit 영향은 작음. 16%의 상대 하락률·절대 차이 구분 및 VAE-only 비교의 학습·제거 절차는 §6과 캡션만으로 확인 필요.
  - **평가 조건** · BAGEL 7B active, Fig. 7 전 패널 thinking OFF · GenEval `Original`과 rewriter 곡선은 원본 범례 유지 · 편집 두 패널은 `VAE+ViT`와 `VAE` 범례 유지 · GEdit GPT-4.1, IntelligentBench GPT-4o 채점.
- source: §§5–6, Fig. 7 pp. 12–13, Table 3 p. 10.
- block: 전체 폭 `figure` 2×2로 네 원본 패널 동시 표시. 축·범례 보존. 하단 `diagram`에 네 도달점과 PT·CT 경계만 표시. 패널 전환 없이 곡선의 형태와 도달 순서를 같은 화면에서 비교.
- assets: Fig. 7(a–d) 원본 크롭, 본문 85% 도달점과 Table 3 경계로 만든 공통 토큰 축. 원본 곡선은 재수치화하지 않음.
- interaction: none

### 15. 생성과 일반 편집 checkpoint

- section: analysis
- message: Fig. 8의 예시에서는 초반 checkpoint도 이미지를 생성하지만, 지정한 글자를 정확히 그리는 능력은 이후 checkpoint에서 개선됩니다.
- on-slide facts: 동일 프롬프트에 **1.5T / 2.5T / 3.5T / 4.5T** BAGEL 출력. 선택 예시 · 창살 그림자가 드리운 인물 사진에서 초기 생성 품질과 후반 디테일 비교 · 칠판의 `Hello BAGEL`에서 철자와 가독성 비교 · 도넛을 알루미늄 포일 재질로 바꾸는 편집에서 대상의 형태와 지정 재질 비교. Fig. 8 캡션의 thinking·rewriter 조건은 확인 필요.
- source: §6, Fig. 8 p. 14.
- block: 전체 폭 `figureNumbered`. 선택한 세 예시를 행으로 배치하고 checkpoint 열을 고정. 도넛 행에는 입력 이미지 포함.
- assets: Fig. 8의 인물·칠판·도넛 크롭과 원본 프롬프트에서 발췌한 짧은 라벨.
- interaction: none

### 16. 지능형 편집 checkpoint

- section: analysis
- message: Fig. 9의 후반 checkpoint에서는 입력과 비슷한 출력을 반복하던 사례가 질문이 요구하는 새 상태나 시점을 그리기 시작합니다.
- on-slide facts: 동일 입력과 질문에 **1.5T / 2.5T / 3.5T / 4.5T** BAGEL 출력 · 완성된 뜨개 작품은 중간 상태에서 완성 형태를 추론하는 요청 · 가운 뒷면은 입력에서 보이지 않는 시점을 그리는 요청 · 스무디는 블렌딩 뒤 결과 상태를 그리는 요청. §6의 관찰 · 3.5T 전에는 입력과 유사한 출력이 잦고 후기에는 질문에 맞는 변환이 나타남. Fig. 9 캡션의 thinking·rewriter 조건은 확인 필요.
- source: §6 pp. 13–14, Fig. 9 p. 15.
- block: 전체 폭 `figureNumbered`. 선택한 세 행의 입력과 네 checkpoint를 동시에 표시하고, 번호로 각 행의 관찰 대상 지정.
- assets: Fig. 9의 뜨개 작품·가운·스무디 행 크롭.
- interaction: none

### 17. 최종 모델의 이해와 생성

- section: results
- message: 최종 BAGEL은 이해에서 기존 7B unified model과 경쟁하고, 생성에서는 rewriter 사용 조건에 따라 GenEval 점수가 달라집니다.
- on-slide facts:
  - **이해 · MMMU / MM-Vet / MathVista** · BAGEL unified 7B active **55.3 / 67.2 / 73.1** · Janus-Pro unified 7B **41.0 / 50.0 / —** · MetaQuery-XL unified 7B, frozen Qwen2.5-VL backbone **58.6 / 66.6 / —** · Qwen2.5-VL 이해 전용 7B **58.6 / 67.1 / 68.2**. BAGEL의 Janus-Pro 대비 차이는 MMMU **+14.3점**, MM-Vet **+17.2점**으로 Table 4 표시값 기준. §7.1의 MM-Vet 서술값은 +17.1점.
  - **GenEval Overall** · SD3-Medium 생성 전용 **0.74** · Janus-Pro-7B unified **0.80** · MetaQuery-XL unified, LLM rewriter **0.80** · FLUX.1-dev 생성 전용, LLM rewriter **0.82** · BAGEL unified 7B active **0.82**, LLM rewriter 사용 **0.88**. Rewriter 조건은 Table 5의 † 기준, thinking은 별도 표기 없음.
- source: §7.1, Table 4 p. 16, §7.2, Table 5 p. 17.
- block: `split` 47:53. 왼쪽 `table`에 이해 3지표, 오른쪽 `bars`에 GenEval Overall. 가로 막대의 모델명·축 글자 24px 이상.
- assets: Tables 4–5 발췌 수치로 만든 표와 막대그래프.
- interaction: none

### 18. 최종 모델의 이미지 편집

- section: results
- message: BAGEL과 Step1X-Edit의 순위는 GEdit Overall과 IntelligentBench에서 서로 바뀝니다.
- on-slide facts:
  - **GEdit-Bench Full, EN / CN** · GPT-4.1 채점 · `G_SC`와 `G_O` 표시. BAGEL 7B active unified의 `G_SC` **7.36 / 7.34**, `G_O` **6.52 / 6.50** · Step1X-Edit 12B 편집 전용의 `G_SC` **7.09 / 7.20**, `G_O` **6.70 / 6.86** · `G_O` 차이 **−0.18 / −0.36**. Table 7에 thinking·rewriter 별도 표기 없음.
  - **IntelligentBench** · GPT-4o 채점 · Step1X-Edit **14.9**, BAGEL 기본 모드 **44.9** (**+30.0점**), Gemini 2.0 **57.6** (응답한 349/350건), GPT-4o **78.9** (응답한 318/350건). 두 비공개 모델의 막대에 응답 집합 표시.
  - **Fig. 12 예시** · 자동차 외관을 보고 해당 차의 실내를 보여 달라는 요청 · 보이지 않는 부분 생성 · 그림의 BAGEL 출력은 **thinking ON**.
- source: §§5, 7.3, Tables 7–8 pp. 12, 19, Fig. 12 p. 21, §7.6 p. 23.
- block: `split` 46:54. 왼쪽 `table`과 Fig. 12 `figure`, 오른쪽 `bars`와 응답 집합 라벨.
- assets: Tables 7–8 발췌, Fig. 12 차량 실내 열 크롭.
- interaction: none

### 19. Thinking을 넣은 생성과 편집

- section: results
- message: BAGEL이 이미지 전에 편집 계획이나 생성 조건을 텍스트로 쓰면 IntelligentBench와 WISE의 전체 점수가 상승합니다.
- on-slide facts:
  - **IntelligentBench** · BAGEL 7B active, 기본 **44.9** → Self-CoT **55.3**, **+10.4점**, GPT-4o 채점.
  - **WISE Overall** · BAGEL 기본 **0.52** → Self-CoT **0.70**, **+0.18** · MetaQuery-XL **0.55** · Table 6상 기본 BAGEL은 MetaQuery-XL보다 낮고 Self-CoT는 높음. 외부 rewriter는 Table 6에 별도 표기 없음.
  - **Fig. 13** · 작은 자동차들을 모아 큰 자동차 만들기에서는 구성 계획을, 서랍장 열기에서는 세 서랍을 열면서 원래 위치와 조명을 보존하는 계획을 표시. 두 예시 모두 기본 출력과 thinking 출력 병치.
  - **하위 지표 사례** · RISEBench Logical **1.2 → 1.2** (GPT-4.1) · KRIS-Bench Logical Reasoning **52.54 → 48.12**, **−4.42점** (GPT-4o). 두 표 모두 BAGEL 기본 → Self-CoT 비교.
- source: §§7.2, 7.4, Table 6 p. 17, Table 8 p. 19, Fig. 13(a,b) p. 22, Appendix Tables 9–10 pp. 31, 34.
- block: `split` 38:62. 왼쪽 `deltas`에 IntelligentBench와 WISE 차이, 하단 소형 `table`에 두 하위 지표. 오른쪽 `figureNumbered`에 두 사례.
- assets: Fig. 13의 작은 자동차·서랍장 크롭, Tables 6·8–10 발췌.
- interaction: none

### 20. 생성과 편집의 실패 사례

- section: discussion
- message: 논문이 제시한 실패 사례에서는 BAGEL과 Gemini 2.0이 복잡한 요청에서 어려움을 보이고 GPT-4o가 가장 일관되게 성공합니다.
- on-slide facts: Fig. 17에서 확인할 네 요구 사항 · **특정 IP** — 루피의 외형과 선상 장면 · **복잡한 글자** — 펠트 컵 7개에 지정된 서로 다른 단어 · **반사실 장면** — 실제 개와 물웅덩이에 비친 늑대 · **물체 교환** — 파란 병과 빨간 병의 위치 교환. §7.3의 별도 정성 비교에서 저자가 지적한 GPT-4o의 원본 의도 밖 수정도 함께 표시. 두 절의 판단은 각각 제시된 예시에 한정.
- source: §7.3 후반 p. 19, §7.6 p. 23, Appendix Fig. 17 p. 33.
- block: `split` 72:28. 왼쪽 `figureNumbered` 2×2에 BAGEL·GPT-4o 결과와 편집 입력, 오른쪽 `bullets`에 예시별 확인 조건.
- assets: Fig. 17의 루피·펠트 컵·개와 늑대 반사·병 교환 크롭.
- interaction: none

### 21. 정리와 토론

- section: discussion
- message: 지능형 편집이 더 늦게 개선됐다는 관측을 바탕으로, 학습량의 효과를 추가로 확인하려면 어떤 비교가 필요한지 토론하겠습니다.
- on-slide facts:
  - **정리** · 매 층 공유 attention에서 이해·생성 문맥 연결 · checkpoint에서 이해·생성 → 일반 편집 → 지능형 편집 순으로 85% 도달 · thinking 사용 시 최종 IntelligentBench 점수 상승.
  - **근거 ① loss와 CT** · §6의 loss 예측 불가 주장, Fig. 7의 과제별 점수, Figs. 3·5·6의 1.5B loss 비교 · Table 3에서 PT→CT의 해상도·interleaved 비율·문맥 길이 동시 변경 · 동일 설정에서 토큰만 늘린 run과 동일 run의 loss·과제 점수를 함께 보면 무엇을 구분할 수 있을까?
  - **근거 ② 평가 조건** · 저자가 제안한 IntelligentBench에서 자체 모델을 평가하고 GPT-4o가 채점 · Table 14의 점수는 요청 충족과 참조 대비 품질에 좌우되며, `Human answered image`는 GT 참조를 뜻하는 라벨 · Table 8에서 GPT-4o 생성 결과는 응답한 318건 기준 · 같은 문항 집합과 사람 채점으로 비교하면 순위가 유지될까?
  - **근거 ③ 데이터 범주** · §3.3.4는 네 범주라고 쓰고 세 범주를 이름 붙임 · Tables 11–13은 free-form의 편집/비디오 출처 두 가지와 conceptual editing의 채점용이 아닌 **학습 trace 생성 지시**를 제공 · 500k의 범주별 구성과 네 번째 범주는 무엇인가?
  - **대가 ④ 파라미터와 계산량 — 해석** · BAGEL 7B active / 14B total · §2.4의 hard routing 비교에서 FLOPs 동일 · §2.1은 Integrated Transformer의 학습 계산량이 External Diffuser보다 크다고 설명 · 전체 가중치를 상주시킬 때의 메모리와 학습 계산 비용을 감수할 만큼 긴 문맥에서 얻는 이득은 어느 정도인가?
- source: §§1, 2.1, 2.4 pp. 3–6, §3.3.4 p. 9, Table 3 p. 10, §6 및 Fig. 7 pp. 12–14, Table 8 p. 19, Appendix Tables 11–14 pp. 34–37.
- block: 어두운 statement. `split` 31:69. 왼쪽 `lead`와 정리 `bullets` 3개, 오른쪽 토론 `cards` 4개. 비용 항목에만 `note`로 해석 표시.
- assets: none
- interaction: none

### 22. 감사합니다 · Q&A

- section: discussion
- message: 학습 단계와 평가 조건이 지능형 편집 결과에 어떤 영향을 미쳤는지 함께 이야기해 보겠습니다.
- on-slide facts: 발표자 `[이름]` · VILAB 논문 세미나 · [논문](https://arxiv.org/abs/2505.14683v3) · [코드](https://github.com/ByteDance-Seed/Bagel) · [프로젝트 페이지](https://bagel-ai.org/).
- source: p. 1의 arXiv ID와 프로젝트 페이지, BAGEL 공개 코드 저장소. 발표자 이름은 제공되지 않아 자리표시자 사용.
- block: 밝은 바탕의 `split` 58:42. 왼쪽 `lead`에 감사 인사와 Q&A, 오른쪽에 발표자와 링크 3줄.
- assets: none
- interaction: none