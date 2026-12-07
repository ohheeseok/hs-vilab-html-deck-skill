1. **Flow-GRPO arXiv Comments 및 코드 라이선스**
- arXiv 페이지의 Comments 필드는 `Code available at https://github.com/yifan123/flow_grpo`이다. · https://arxiv.org/abs/2505.05470 · 초록(arXiv 메타데이터)에서 직접 확인
- 공식 코드 저장소(`yifan123/flow_grpo`)의 `LICENSE` 파일(`main` 브랜치)은 MIT License이다. · https://github.com/yifan123/flow_grpo/blob/main/LICENSE · 2차 자료(GitHub 검색 요약)

2. **DDPO (arXiv:2305.13301)**
- 디노이징 한 스텝의 역전이 $p_\theta(x_{t-1}\mid x_t, c)=\mathcal{N}(x_{t-1};\mu_\theta(x_t,c,t),\sigma_t^2 I)$를 고정 분산 등방성 가우시안(isotropic Gaussian)으로 두고 DDIM 샘플러($\eta=1$로 DDPM과 동일한 확률적 전이, 주로 50스텝)를 사용하므로, 각 스텝의 정확한 log-likelihood와 그래디언트를 닫힌 형태로 계산할 수 있다($\eta=0$ 결정론적 샘플러에서는 분포가 퇴화해 계산 불가). · https://arxiv.org/abs/2305.13301 · 본문에서 직접 확인(검색 발췌) 및 2차 자료
- Score function 변형($\text{DDPO}_{\text{SF}}$)은 최종 보상으로 가중한 REINFORCE식 on-policy 정책 그래디언트 추정량을 쓰며, importance sampling 변형($\text{DDPO}_{\text{IS}}$)은 이전 정책과의 확률비에 PPO식 clipping을 적용해 한 라운드 샘플로 여러 번(off-policy) 안정적 업데이트를 수행한다. · https://arxiv.org/abs/2305.13301 · 2차 자료(논문 요약·검색 발췌)

3. **Stochastic Interpolants (arXiv:2303.08797) & Adjoint Matching (arXiv:2409.08861)**
- Stochastic interpolants는 속도장 $b(t,x)$와 주변분포 스코어 $s(t,x)=\nabla_x\log\rho(t,x)$, 조절 가능한 확산계수 $\epsilon(t)\ge 0$를 사용해 $dX_t=(b(t,X_t)+\epsilon(t)s(t,X_t))\,dt+\sqrt{2\epsilon(t)}\,dW_t$ 형태의 SDE 계열을 정의하며, 모든 $\epsilon(t)$에서 확률 흐름 ODE와 동일한 주변분포 $\rho(t,x)$를 유지한다. · https://arxiv.org/abs/2303.08797 · 본문에서 직접 확인(검색 발췌)
- Adjoint Matching 역시 확산계수 $\sigma(t)$에 맞춰 스코어 기반 드리프트를 보정함으로써 기준 flow/ODE와 같은 주변분포 $p_t$를 갖는 SDE 계열을 구성한다(단, $\alpha_t,\beta_t$로 쓴 정확한 닫힌 식 원문은 확인 못 함). · https://arxiv.org/abs/2409.08861 · 2차 자료(논문 요약)
- Adjoint Matching의 "memoryless" 노이즈 일정(논문 표기 $\sigma(t)=\sqrt{2\eta_t}$)은 기준 SDE에서 초기 노이즈 $X_0$와 최종 생성 샘플 $X_1$이 통계적으로 독립($p_{\text{base}}(X_0,X_1)=p_{\text{base}}(X_0)p_{\text{base}}(X_1)$)이 되도록 정한 일정이다. · https://arxiv.org/abs/2409.08861 · 2차 자료(ICLR/논문 요약)
- 보상 fine-tuning에 이것이 필요한 이유는, memoryless 조건이 없으면 초기 노이즈와 생성 샘플 간 경로 의존성(결합) 때문에 확률적 최적 제어(SOC)로 미세조정해도 원하는 보상-기울임 목표 주변분포 $p^*(X_1)\propto p_{\text{base}}(X_1)\exp(r(X_1))$를 정확히 얻지 못하기 때문이다. · https://arxiv.org/abs/2409.08861 · 초록에서 직접 확인 및 2차 자료

4. **Flow-GRPO를 초록에서 직접 언급한 2025년 후속 연구 (3편)**
*(참고: TempFlow-GRPO `2508.04324`, BranchGRPO `2509.06040`, Pref-GRPO `2508.20751`은 초록에 Flow-GRPO가 직접 명시되지 않아 제외함.)*
- **MixGRPO: Unlocking Flow-based GRPO Efficiency with Mixed ODE-SDE** (`arXiv:2507.21802`): Flow-GRPO가 모든 디노이징 스텝을 샘플링·최적화해 비효율적임을 지적하고, 슬라이딩 윈도우 내부에만 SDE·GRPO를 적용하고 외부에는 고차 ODE 솔버를 쓰는 혼합 전략(MixGRPO-Flash 포함)으로 학습 시간을 크게 단축한다고 주장한다. · https://arxiv.org/abs/2507.21802 · 초록에서 직접 확인
- **Coefficients-Preserving Sampling for Reinforcement Learning with Flow Matching** (`arXiv:2509.05952`): Flow-GRPO·Dance-GRPO 같은 SDE 기반 온라인 RL의 과도한 노이즈 아티팩트를 제거하기 위해 DDIM에서 착안한 Coefficients-Preserving Sampling(CPS)을 제안하며, 기존 SDE가 CPS의 1차 테일러 근사임을 보이고 보상 정확도와 수렴 안정성·속도를 개선한다고 주장한다. · https://arxiv.org/abs/2509.05952 · 초록에서 직접 확인
- **DiffusionNFT: Online Diffusion Reinforcement with Forward Process** (`arXiv:2509.16117`): 역방향 SDE 샘플링·likelihood 추정을 없애고 순방향 flow matching 과정에서 긍정/부정 샘플을 대비해 정책을 갱신함으로써, CFG 없이 FlowGRPO 대비 최대 25배 높은 효율(1k 스텝 내 GenEval 0.98 달성 vs FlowGRPO 5k+ 스텝·CFG 사용 0.95)을 주장한다. · https://arxiv.org/abs/2509.16117 · 초록에서 직접 확인

5. **GenEval (arXiv:2310.11513) 및 공식 저장소**
- 평가 프롬프트 수는 총 553개이며, 여섯 과제는 `Single object`, `Two object`, `Counting`, `Colors`, `Position`, `Color attribution`이다. · https://arxiv.org/abs/2310.11513 · 본문에서 직접 확인(검색 발췌)
- 프롬프트는 MS COCO 객체 클래스와 수량·색상·공간 전치사 등을 조합한 자동 템플릿(예: `"a photo of a/an {object}"`)으로 생성한다. · https://arxiv.org/abs/2310.11513 · 본문에서 직접 확인(검색 발췌)
- 공식 저장소(`djghosh13/geneval`) README에 따르면 `prompts/create_prompts.py` 스크립트(`python prompts/create_prompts.py --seed <SEED> -n <NUM_PROMPTS> -o "<PROMPT_FOLDER>/"`)로 새 시드의 프롬프트를 생성할 수 있다. · https://github.com/djghosh13/geneval · README에서 직접 확인

6. **GPT-ImgEval (arXiv:2504.02782)**
- Table 1 기준 GPT-4o의 GenEval overall 점수는 0.84로 확인된다. · https://arxiv.org/abs/2504.02782 · 2차 자료(논문 검색 요약)
- 평가 방법은 당시 GPT-4o의 공식 이미지 생성 API가 없어, ChatGPT 웹 인터페이스에 자동화 스크립트로 프롬프트를 입력하고 매번 새 창을 열어 문맥 간섭을 차단한 뒤 생성 이미지를 수집해 GenEval로 평가했다. · https://arxiv.org/abs/2504.02782 · https://github.com/PicoTrex/GPT-ImgEval · README/2차 자료에서 확인
- GPT-4o 평가에 실제로 사용한 프롬프트 수(553개 전체인지 부분집합인지)와 프롬프트당 생성 이미지 수(예: 1장 vs 4장)의 정확한 수치는 논문 본문에서 확인 못 함. · https://arxiv.org/abs/2504.02782 · 확인 못 함
