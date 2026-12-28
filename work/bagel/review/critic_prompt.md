너는 이 발표 개요의 **비평가**다. 이 개요를 쓰지 않았다. 파일은 만들거나 고치지 말고 결과만 출력하라.

읽을 것(이 폴더): `outline.md`(검토 대상), `paper.txt`·`paper.pdf`(논문 "Emerging Properties in Unified Multimodal Pretraining", 모델 BAGEL, ByteDance Seed, arXiv 2505.14683v3), `narrative-rules.md`(내러티브 규칙. PPT판 문서라 eyebrow 대목은 무시: 이 HTML 덱은 eyebrow 대신 하단 진행 표시줄에 구간 이름을 보인다), `interaction-rules.md`(토글·stepper 규칙), `animation.md`(overview animation 규칙).

자리: 연구실(VILAB) 논문 세미나, 20분, 22장(표지와 마지막 ending 포함), 발표 후 토론. 청중은 생성 모델을 공부하는 대학원생과 교수. diffusion·flow matching·VLM은 알지만 unified model의 설계 갈래(Quantized AR, External Diffuser, Integrated Transformer)와 emerging property 측정 방법은 처음 보는 사람이 많다. 직전 두 세미나는 RL 후학습(d1, Flow-GRPO)이었다.
중심 줄기(학습량에 따라 나타나는 능력): emerging의 정의(Sec. 6) → 중간 checkpoint를 과제별로 평가(Fig. 7: 이해·생성이 먼저 포화, 일반 편집 2.64T, 지능형 편집 3.61T, 3T 이후 15 → 45, ViT 제거 시 IntelligentBench 16% 하락; Fig. 8·9) → 이를 낳는 장치로 구조(Sec. 2, Fig. 2·3·15), 데이터(Sec. 3, Table 1–2, Fig. 4), 학습(Sec. 4, Table 3, Fig. 5·6) → 다 학습한 모델의 위치(Sec. 7, Table 4–8)와 thinking 모드(Sec. 7.4) → 토론.

이 개요가 될 발표를 판단하라. 확인할 것:
- 제목이 슬라이드를 소개하고 결론을 선언하지 않는가, 한 줄(한글 22–26자)인가, 문법이 한결같은가
- 슬라이드당 메시지 하나, TL;DR이 2번째, 마지막 내용 슬라이드가 논문에서 찾은 토론 포인트(절 간 불일치, 측정하지 않은 주장, 통제 조건이 다른 비교, 자기 벤치마크와 GPT 채점, 단계 전환과 겹친 도약, 빠진 ablation)와 대가(해석 표시)를 섞는가. 토론 포인트의 사실 전제가 논문과 맞는가
- 중심 줄기가 서는가: 청중이 "무엇이 언제 나타났고, 그것을 어떻게 쟀으며, 그 해석이 어디까지 정당한가"를 따라갈 수 있는가. 구조·데이터·학습 슬라이드가 그 줄기에 묶이는가, 아니면 기술 보고서 요약으로 흩어지는가
- 사전 지식(unified model 세 갈래, rectified flow 한 줄, ViT 토큰과 VAE latent의 차이, MoE와 MoT의 차이, hard routing)이 처음 보는 청중에게 순서대로 쌓이는가. 용어(MoT, expert, clean/noised VAE, diffusion forcing, CFG, CT, rewriter, IntelligentBench)가 처음 나올 때 정의되는가
- 방법 슬라이드에 논문의 구체적 사실(Qwen2.5, SigLIP2, FLUX VAE, 토큰 세 벌, drop 확률, Table 1·3의 수치)이 있는가, 논문의 예시(Fig. 4 데이터 예, Fig. 8·9·12·13 프롬프트)를 쓰는가
- 같은 말을 하는 두 슬라이드가 없는가, 20분에 22장이 맞는가(장별 시간). 결과 구간이 emerging 줄기를 흐리지 않는가
- 블록 선택: 한 지표 × 모델 4개 이상은 막대, 여러 지표는 표, 큰 숫자는 지표 하나에 하나. 같은 단일 블록이 세 장 연속되지 않는가. Table 4(모델 다수 × 7열), Table 5–8처럼 큰 표가 1920×1080과 1024×768 프로젝터에서 읽힐 크기인가. 한 슬라이드에 너무 많이 얹지 않았는가
- 인터랙션: 덱 전체 ≤ 4장(overview animation 포함), 대표 1개. overview animation은 beat마다 사건 하나, 3–5 beat, 결과 수치 없음(`animation.md`). 제안된 animation과 toggle/stepper가 정적 그림보다 무엇을 더 드러내는지, 더 나은 후보가 있는지 말하라(특히 Fig. 7을 어떻게 보일지)
- 문서가 새로 만든 라벨(논문에 없는 짧은 이름)을 쓰는 곳
- 이 논문으로 만든 강한 덱이라면 있을 것인데 이 개요에 없는 것

출력(한국어, 900단어 이내): 번호 매긴 지적. 각 지적은 `[C번호] must|should · 슬라이드 n · 무엇이 문제 · 고칠 방법 · 근거(논문 위치나 규칙 절)`. 마지막에 "가장 먼저 고칠 3가지".
