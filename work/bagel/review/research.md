**1. arXiv 메타데이터 · 공식 저장소/라이선스 · 공개 체크포인트**
- arXiv `Comments` 필드는 `37 pages, 17 figures`이며, 학회 채택 여부는 기재되어 있지 않음 · https://arxiv.org/abs/2505.14683 · 초록/메타데이터에서 직접 확인
- 공식 코드 저장소는 `ByteDance-Seed/Bagel`이며 `LICENSE` 파일 기준 라이선스는 **Apache License 2.0**임 · https://github.com/ByteDance-Seed/Bagel/blob/main/LICENSE · 저장소 LICENSE에서 직접 확인
- 공개 체크포인트는 `ByteDance-Seed/BAGEL-7B-MoT`이며, 모델 카드 기준 **7B active / 14B total 파라미터**(MoT 구조)임 · https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT · 모델 카드에서 직접 확인

**2. IntelligentBench(350개 예제) 공개 여부**
- BAGEL 논문이 제안한 IntelligentBench(350개 예제)의 공식 공개는 **확인 못 함**. 공식 저장소 `EVAL.md`에서 IntelligentBench 항목이 `TBD`로 남아 있고, 이슈(#24, #152)에서도 공개 요청만 확인되며 공식 데이터셋 파일은 확인되지 않음 · https://github.com/ByteDance-Seed/Bagel/blob/main/EVAL.md , https://github.com/ByteDance-Seed/Bagel/issues/24 , https://github.com/ByteDance-Seed/Bagel/issues/152 · 저장소 문서·이슈에서 직접 확인
- Hugging Face의 `ByteDance-Seed` 조직에서도 해당 데이터셋은 확인 못 함. 동명의 `VQVA/IntelligentBench`(360개 샘플)는 별도 연구(*VQ-VA World / Bagel-World*) 측이 공개한 데이터셋이며, BAGEL의 350개 원본 벤치마크와 동일 여부는 확인 못 함 · https://huggingface.co/datasets/VQVA/IntelligentBench · 데이터셋 카드에서 직접 확인

**3. Emergent Abilities 정의 및 반론**
- Wei et al. (2022): 작은 모델에는 존재하지 않지만 큰 모델에는 나타나며, 작은 모델의 성능을 단순 외삽해 예측할 수 없는 능력을 창발 능력(emergent ability)으로 정의함. 판단 축은 학습 계산량(training compute/FLOPs), 모델 파라미터 수, 데이터셋 크기 등 규모(scale)임 · https://arxiv.org/abs/2206.07682 · 초록/본문에서 직접 확인
- Schaeffer, Miranda, Koyejo (2023): 고정된 모델 출력을 분석할 때 창발 능력은 규모에 따른 근본적 행동 변화가 아니라 연구자의 지표 선택에서 비롯되며, 비선형·불연속 지표는 창발처럼 보이게 만들지만 선형·연속 지표에서는 매끄럽고 예측 가능한 성능 변화가 나타난다고 주장함 · https://arxiv.org/abs/2304.15004 · 초록에서 직접 확인

**4. MoT · LlamaFusion(LMFusion) · Transfusion의 분리/공유 구조 (초록 기준)**
- **Mixture-of-Transformers** (Liang et al., arXiv:2411.04996): 비임베딩 파라미터(FFN, 어텐션 행렬, 레이어 정규화)를 모달리티별로 분리(decouple)하고, 전체 입력 시퀀스에 대한 전역 셀프어텐션(global self-attention)을 공유함 · https://arxiv.org/abs/2411.04996 · 초록에서 직접 확인
- **LMFusion**(구 LlamaFusion, Shi et al., arXiv:2412.15188): 텍스트(Llama-3 기반 자기회귀)와 이미지(병렬 트랜스포머·확산)에 대해 모달리티별 FFN·QKV 투영·정규화 레이어를 분리하고, 텍스트-이미지 특징 상호작용을 위한 셀프어텐션 레이어를 공유함 · https://arxiv.org/abs/2412.15188 · 초록에서 직접 확인
- **Transfusion** (Zhou et al., arXiv:2408.11039): 이산 텍스트(다음 토큰 예측)와 연속 이미지(확산)를 처리하는 단일 트랜스포머 본체를 공유하고, 각 모달리티의 입출력 변환을 위한 모달리티별 인코딩·디코딩 레이어를 분리(추가)함 · https://arxiv.org/abs/2408.11039 · 초록에서 직접 확인

**5. BAGEL을 직접 인용·활용한 2025년 후속 연구 (4편)**
- **NoHumansRequired: Autonomous High-Quality Image Editing Triplet Mining** (`arXiv:2507.14119`): 자동화된 모듈식 파이프라인으로 고품질 이미지 편집 트리플렛 데이터를 마이닝하고, BAGEL을 파인튜닝한 `Bagel-NHR-Edit`을 공개해 편집 지표에서 SOTA를 달성했다고 주장함 · https://arxiv.org/abs/2507.14119 · 초록에서 직접 확인
- **Zebra-CoT: A Dataset for Interleaved Vision Language Reasoning** (`arXiv:2507.16746`): 182,384개 텍스트-이미지 교차 추론 트레이스 데이터셋을 구축하고, `Bagel-7B`를 파인튜닝해 고품질 교차 시각 추론 체인(Visual CoT)을 생성할 수 있음을 보였다고 주장함 · https://arxiv.org/abs/2507.16746 · 초록에서 직접 확인
- **Hyper-Bagel: A Unified Acceleration Framework for Multimodal Understanding and Generation** (`arXiv:2509.18824`): BAGEL 기반 통합 모델의 이해·생성을 동시에 가속하기 위해 추측 디코딩(이해 2× 이상)과 다단계 확산 증류(6-NFE 기준 T2I 16.67×·편집 22× 무손실 가속 및 1-NFE 실시간 모델)를 결합했다고 주장함 · https://arxiv.org/abs/2509.18824 · 초록/본문에서 직접 확인
- **SRUM: Fine-Grained Self-Rewarding for Unified Multimodal Models** (`arXiv:2510.12784`): 외부 라벨 없이 모델 자체의 이해 모듈이 전역(의미·배치)·지역(객체 수준) 이중 보상을 제공해 생성 모듈을 개선하는 자기보상 후학습을 제안하며, BAGEL에 적용해 T2I-CompBench(82.18→88.37)와 T2I-ReasonBench(43.82→46.75) 성능을 높임 · https://arxiv.org/abs/2510.12784 · 초록/본문에서 직접 확인

**6. [10] "An empirical study of GPT-4o image generation capabilities" (arXiv:2504.05979)**
- 초록에서 "학계 모델과 GPT-4o의 격차"를 직접 명시하거나 수치화한 주장은 **확인 못 함**. 대신 초록은 GPT-4o가 고충실도 멀티모달 생성 가능성을 보였으나 아키텍처가 비공개임을 지적하며, 주요 오픈소스·상용 모델과 4개 범주 20여 개 과제로 비교 평가해 GPT-4o의 강점과 한계를 분석하고 향후 통합 생성 모델에서 아키텍처 설계와 데이터 스케일링의 중요성을 강조함 · https://arxiv.org/abs/2504.05979 · 초록에서 직접 확인
