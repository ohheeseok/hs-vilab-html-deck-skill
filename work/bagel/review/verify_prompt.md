너는 이 발표 개요의 **검증자**다. 이 개요를 쓰지 않았다. 파일은 만들거나 고치지 말고 결과만 출력하라.

읽을 것(이 폴더): `outline.md`(검토 대상), `pageNN.jpg`(논문 원본 "Emerging Properties in Unified Multimodal Pretraining", BAGEL, arXiv 2505.14683v3의 표와 그림이 있는 쪽의 이미지, NN = 쪽 번호(6, 7, 10, 11, 13–19, 31, 34쪽); 나머지 쪽은 paper.txt로 확인; 표 수치는 반드시 이 쪽 이미지에서 확인), `paper.txt`(텍스트 추출본, 표의 행이 한 칸씩 줄로 끊겨 있다).

할 일:
- 개요의 모든 주장·수치·비교·인과관계를 논문에서 찾아 쪽과 위치(§, Fig., Table, App., 각주)를 대라. 찾지 못한 것은 "없음"으로 표시하라.
- 수치는 하나씩 표와 대조하라(행·열, 모델, 파라미터 수, 과제, thinking 모드와 rewriter 여부, 채점자, 다른 논문에서 가져온 수치인지). Δ는 직접 다시 계산하라.
- 조건이 빠진 수치, 논문보다 일반화해서 말한 결과, 저자의 해석을 사실처럼 쓴 곳, 개요 작성자의 추론을 논문 주장처럼 쓴 곳을 표시하라.
- 그래프를 읽어서 쓴 서술은 그림을 확대해서 확인하라. 곡선만 근거인 서술은 그렇다고 표시하라.
- 그림 장부가 본문 Fig. 1–14, Table 1–8을 빠짐없이 담는지, 각 `use` 슬라이드가 그 그림을 정말 필요로 하는지, cut 이유가 타당한지 보라.
- 특히 확인:
  - Sec. 2: 세 설계 갈래의 서술, MoE와 MoT의 초기화(무엇을 복제하는지), hard routing(어떤 토큰이 어느 expert로), "FLOPs 같음", 7B active / 14B total, Fig. 3의 실험 조건(1.5B, 4:1)과 곡선 서술
  - Sec. 2.2–2.3: SigLIP2·NaViT·980, FLUX VAE(8배, 16채널, 2×2, frozen), timestep embedding, 토큰 세 벌과 누가 무엇을 보는지, diffusion forcing과 그룹 full attention, drop 확률 0.1/0.5/0.1, FlexAttention 약 2배, KV cache에 무엇을 저장하는지, Fig. 15
  - Sec. 3: Table 1의 모든 셀, Table 2 필터 기준, 비디오 4프레임·30토큰·45M, 웹 20M·300토큰, reasoning-augmented 500k와 "four categories"의 실제 열거 개수
  - Sec. 4: Table 3의 모든 셀(학습률, 토큰 수, 해상도, timestep shift, 샘플링 비율, CE : MSE), Fig. 5의 "0.4% absolute"와 "0.07 at step 14,000", Fig. 6 서술
  - Sec. 5–6: IntelligentBench(350개, GPT-4o 버전, 0–2점, 100점 환산), emerging 정의 문장, Fig. 7의 0.18T·0.68T·2.64T·3.61T, 15 → 45, "16% drop"(상대/절대를 논문이 밝히는지), 3T 지점과 PT/CT 경계(Table 3의 PT 2.5T), Fig. 7의 축과 음영 구간을 확대해서 확인, Fig. 8·9의 checkpoint(1.5T–4.5T)
  - Sec. 7: Table 4–8 모든 셀과 BAGEL의 순위 서술("outperforms", "competitive"), thinking 모드 수치(WISE, IntelligentBench), Fig. 10–14 서술, 한계 서술(Sec. 7.3 끝, Fig. 17)
  - overview animation의 beat가 Fig. 2·15와 Sec. 2.3이 실제로 말하는 것과 맞는지
  - 토론 포인트의 사실 전제

출력(한국어, 1100단어 이내): 번호 매긴 지적. 각 지적은 `[V번호] must|should · 슬라이드 n · 개요의 서술 · 논문의 실제(쪽·위치) · 고칠 문구`. 문제 없는 슬라이드는 묶어서 한 줄로 "확인됨: n, m, …".
