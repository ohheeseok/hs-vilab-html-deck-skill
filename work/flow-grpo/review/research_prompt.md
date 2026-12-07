너는 자료조사자다. 웹을 검색해 아래 질문에 답하고, 답마다 출처 URL을 붙여라. 확인하지 못한 것은 "확인 못 함"이라고 써라. 추측하지 마라. 파일은 만들지 말고 결과만 출력하라. 한국어, 1000단어 이내. 여섯 질문에 모두 답하라(앞 질문이 길어지면 줄여서라도 끝까지).

대상 논문: Jie Liu, Gongye Liu, Jiajun Liang, Yangguang Li, Jiaheng Liu, Xintao Wang, Pengfei Wan, Di Zhang, Wanli Ouyang, "Flow-GRPO: Training Flow Matching Models via Online RL", arXiv 2505.05470 (v5, 2025년 10월 27일), NeurIPS 2025. 코드 https://github.com/yifan123/flow_grpo.

1. arXiv 페이지(https://arxiv.org/abs/2505.05470)의 comments 필드, 코드 저장소의 라이선스(LICENSE 파일).
2. DDPO(Black, Janner, Du, Kostrikov, Levine, "Training Diffusion Models with Reinforcement Learning", arXiv 2305.13301): 디노이징 한 스텝의 log-likelihood를 어떻게 계산하는지(어떤 샘플러, 왜 가우시안인지), score function 변형과 importance sampling(PPO식 clipping) 변형이 무엇인지. 논문 본문 기준.
3. Stochastic interpolants(Albergo, Boffi, Vanden-Eijnden, arXiv 2303.08797)와 Adjoint matching(Domingo-Enrich et al., arXiv 2409.08861): flow/ODE와 같은 marginal을 갖는 SDE 계열을 어떻게 정의하는지 한 줄씩. Adjoint matching의 "memoryless" 노이즈 일정이 무엇이고, 왜 보상 fine-tuning에 그것이 필요하다고 하는지(초록 또는 본문).
4. Flow-GRPO를 직접 인용하고 SDE 샘플러, 노이즈 일정, 스텝 수(효율), 또는 advantage/보상 처리를 바꾼 2025년 후속 연구 3–5편(예: DanceGRPO, MixGRPO, TempFlow-GRPO, BranchGRPO, Pref-GRPO, DiffusionNFT, "Coefficients-Preserving Sampling" 등): 제목, arXiv 번호, 초록에서 확인한 주장 한 줄. 초록에서 Flow-GRPO와의 관계가 확인되는 것만.
5. GenEval(Ghosh, Hajishirzi, Schmidt, NeurIPS 2023 D&B, arXiv 2310.11513): 평가 프롬프트 수와 여섯 과제 이름, 프롬프트를 템플릿으로 만드는지, 공식 저장소에 프롬프트 생성 스크립트가 있는지(저장소 README 기준).
6. GPT-ImgEval(Yan et al., arXiv 2504.02782): GPT-4o의 GenEval overall 점수(대상 논문 Table 1은 0.84라고 쓴다)와 그 수치를 어떻게 얻었는지(평가 방법·샘플 수), 초록이나 본문 기준.

형식: 질문 번호별로 `- 사실 · 출처 URL · 확인 수준(초록/본문/README에서 직접 확인 | 2차 자료)`.
