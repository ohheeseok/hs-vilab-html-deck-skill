논문 "Mean Flows for One-step Generative Modeling"(MeanFlow, Geng et al., arXiv 2505.13447, 2025-05-19) 세미나 발표를 준비한다. 웹에서 1차 출처(arXiv, OpenReview/NeurIPS 공식 페이지, 저자 GitHub, 원 논문)를 직접 열어 답하라. 답마다 URL과 그 페이지에 실제로 적힌 문장의 요지를 적고, 확인하지 못했으면 "확인 못 함"이라고 적어라. 추측하지 마라.

1. 이 논문의 학회 채택 여부(NeurIPS 2025 등, oral 여부)와 최신 arXiv 버전. v1 이후 바뀐 표 수치(특히 M/2 파라미터 수, L/2 FLOPs, SiT-XL/2 FID)가 있는가?
2. 저자 공식 코드 저장소(JAX, PyTorch)의 URL, 공개된 checkpoint와 README에 적힌 재현 FID.
3. 저자들이 낸 후속 논문(예: "Improved Mean Flows" 계열)이 원 MeanFlow의 학습 목표에 대해 무엇을 문제로 지적하고 어떻게 고쳤는가? ImageNet 256×256 1-NFE FID는?
4. 다른 저자의 후속 연구(예: AlphaFlow, 기타 MeanFlow 분석)가 MeanFlow 목적함수의 학습 동역학이나 r = t 비율에 대해 보고한 것 2–3개.
5. SiT 논문(arXiv 2401.08740)의 SiT-XL/2 cfg=1.5 FID가 ODE와 SDE sampler에서 각각 얼마인가(2.15와 2.06의 출처)? 학습 epoch은?
6. JVP(Jacobian-vector product)는 forward-mode 자동미분인가 backward인가? `jax.jvp` 공식 문서의 설명과 비용에 대한 서술.
