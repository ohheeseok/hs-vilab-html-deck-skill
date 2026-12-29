웹의 1차 출처를 직접 열어 확인한 결과를 항목별로 정리합니다. (파일 생성·수정 없음)

---

### 1. 학회 채택 여부, 최신 arXiv 버전, v1 이후 표 수치 변경 여부

* **학회 채택 및 Oral 여부**: **NeurIPS 2025 (39th / Advances in Neural Information Processing Systems 38) Main Conference Track 채택, Oral (Oral Poster) 발표**.
  * 출처: [NeurIPS 2025 공식 가상 학회 페이지](https://neurips.cc/virtual/2025/loc/san-diego/poster/115487) — `"Oral Poster"`, `"Mean Flows for One-step Generative Modeling"`, `"2025 Oral Poster"`로 명시됨.
  * 출처: [NeurIPS 2025 공식 Proceedings 초록 페이지](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6d13e085b79d454da5910e4ca82a3d9d-Abstract-Conference.html) — `"Advances in Neural Information Processing Systems 38 Main Conference (NeurIPS 2025)"`, `"Main Conference Track"`, `"DOI: 10.52202/085713-2534"` 기재.
  * 참고: OpenReview 포럼(`https://openreview.net/forum?id=uWj4s7rMnR`)은 직접 요청 시 HTTP 403 Forbidden이 반환되어 본문은 직접 확인 못 함.
* **최신 arXiv 버전**: **`v1`만 존재** (v2 이상 없음).
  * 출처: [arXiv:2505.13447](https://arxiv.org/abs/2505.13447) — Submission history에 `[v1] Mon, 19 May 2025 17:59:42 UTC (4,051 KB)` 단일 버전만 기록되어 있으며, Comments는 `"Tech report"`.
* **v1 이후 바뀐 표 수치 (arXiv v1 vs. NeurIPS 2025 공식 Proceedings PDF 대조)**:
  * arXiv 자체는 v1에서 갱신되지 않았으나, **NeurIPS 2025 Proceedings 카메라레디 PDF**의 Appendix A **Table 4**에서 arXiv v1의 오기가 수정됨.
  * 출처: [arXiv:2505.13447v1 HTML](https://arxiv.org/html/2505.13447v1) / [NeurIPS 2025 Proceedings PDF](https://proceedings.neurips.cc/paper_files/paper/2025/file/6d13e085b79d454da5910e4ca82a3d9d-Paper-Conference.pdf)
    1. **M/2 파라미터 수**: arXiv v1의 Table 4에는 `497.8`M으로 오기되어 있었으나(같은 v1의 Table 2에는 `308M`으로 표기되어 불일치), NeurIPS 2025 Proceedings PDF Table 4에서는 **`308`M으로 수정**됨.
    2. **L/2 FLOPs**: arXiv v1의 Table 4에는 `119.0`G(XL/2와 동일값)로 오기되어 있었으나, NeurIPS 2025 Proceedings PDF Table 4에서는 **`80.9`G로 수정**됨. (저자 후속 논문 iMF [arXiv:2512.02012 HTML](https://arxiv.org/html/2512.02012) Table 2에도 `MF-M/2: 308M / 54.0G`, `MF-L/2: 459M / 80.9G`로 반영됨.)
    3. **SiT-XL/2 FID**: arXiv v1 Table 2와 NeurIPS 2025 Proceedings PDF Table 2 **모두 `2.06` (`675M`, `250×2`)으로 동일**하며 변경 없음.

---

### 2. 저자 공식 코드 저장소(JAX, PyTorch), 공개 checkpoint 및 README 재현 FID

* **공식 JAX 저장소 (ImageNet, TPU)**: [https://github.com/Gsunshine/meanflow](https://github.com/Gsunshine/meanflow) ([README 원문](https://raw.githubusercontent.com/Gsunshine/meanflow/main/README.md))
  * 페이지 요지: `"This is the official JAX implementation for the paper Mean Flows for One-step Generative Modeling. This code is written and tested on TPUs."`
  * **공개된 checkpoint**: **MF-B/4 checkpoint** 1종(Google Drive 링크) 및 ADM 기반 ImageNet FID stats 파일(Google Drive 링크). (B/2, M/2, L/2, XL/2 checkpoint는 해당 README에 미공개.)
  * **README 기재 재현 FID (MF-B/4, ImageNet 256×256)**:
    * Sanity Check (공개 MF-B/4 checkpoint): `"The expected FID is 11.4 for this checkpoint."`
    * Performance 표 (`FID@80ep`는 `"reported in paper / this repo"` 형식):
      * `guidance_eq='none'`: FID@80ep `61.09 / 60.75`, FID@240ep `48.16`
      * `guidance_eq='cfg', ω=2.0, κ=0.0`: FID@80ep `20.15 / 20.24`, FID@240ep `13.74`
      * `guidance_eq='cfg', ω=1.0, κ=0.5`: FID@80ep `19.15 / 18.70`, FID@240ep `11.35`
* **공식 PyTorch 저장소 (CIFAR-10, GPU)**: [https://github.com/Gsunshine/py-meanflow](https://github.com/Gsunshine/py-meanflow) ([README 원문](https://raw.githubusercontent.com/Gsunshine/py-meanflow/main/README.md), [meanflow/demo.ipynb](https://raw.githubusercontent.com/Gsunshine/py-meanflow/main/meanflow/demo.ipynb))
  * 페이지 요지: `"This is a PyTorch+GPU re-implementation for the CIFAR-10 experiments in Mean Flows for One-step Generative Modeling."`
  * **공개된 checkpoint**: `meanflow/demo.ipynb` 내부에 CIFAR-10 1-step 모델 checkpoint(`tmp/model.pth`) 다운로드용 Google Drive 링크(`https://drive.google.com/uc?id=1Ev9aZdt7hNVkOfaTQ7rrLAqs3jA_vnvj`)가 포함됨.
  * **README 및 노트북 기재 재현 FID (CIFAR-10 1-NFE)**:
    * README: `demo.ipynb` 실행 시 `<2.9 FID`가 나와야 하며, 개선 설정(`cifar10_v1.sh`, 16,000 epochs / 800k iters, batch 128×8)이 `~2.9 FID`에 근접하고 `demo.ipynb`의 checkpoint는 `~2.80 FID`라고 기술.
    * `meanflow/demo.ipynb` 실제 출력 셀: `FID_ema0.99995: 2.796400308609009`.

---

### 3. 저자 후속 논문("Improved Mean Flows", iMF)의 문제 지적, 수정 방법 및 ImageNet 256×256 1-NFE FID

* 출처: **Improved Mean Flows: On the Challenges of Fastforward Generative Models** (Geng, Lu, Wu, Shechtman, Kolter, He) — [arXiv:2512.02012 초록](https://arxiv.org/abs/2512.02012) (v1: 2025-12-01, v2: 2026-05-09) 및 [arXiv:2512.02012 HTML 본문](https://arxiv.org/html/2512.02012)
* **원 MeanFlow 학습 목표에 대해 지적한 문제 (Abstract, Sec. 4.1)**:
  1. 원 MeanFlow는 평균 속도 $u$의 손실($u$-loss)을 쓰려 하지만 정답 $u$를 알 수 없어 타깃 $u_{\mathrm{tgt}}$가 $\mathrm{JVP}_{\mathrm{sg}}(u_\theta; e-x)$를 포함하게 되며, 그 결과 **학습 타깃이 ground-truth 장뿐 아니라 네트워크 자체($u_\theta$)에 의존(network-dependent)**해 표준 회귀 문제가 되지 않고 학습 안정성이 저하됨.
  2. MeanFlow 항등식 $v(z_t) = u(z_t) + (t-r)\frac{d}{dt}u(z_t)$으로 원 목적함수를 순간 속도 $v$-loss 형태로 등가 변환하면 $\mathbb{E}\|V_\theta - (e-x)\|^2$ (여기서 $V_\theta \triangleq u_\theta(z_t) + (t-r)\,\mathrm{JVP}_{\mathrm{sg}}(u_\theta; e-x)$)가 되는데, 이 표현에서 **예측 함수 $V_\theta(z_t, e-x)$가 입력 $z_t$뿐 아니라 미지의 조건부 속도 $e-x$까지 입력으로 받는** 비정상적 회귀 구조임이 드러남.
  3. (병행 지적) 원 MeanFlow는 학습 시 CFG 스케일을 고정해 추론 시 guidance 조절 유연성을 상실함.
* **수정 방법 (Abstract, Sec. 4.1–4.3)**:
  1. **$v$-loss 재매개변수화 및 JVP tangent 교체**: JVP의 tangent로 조건부 속도 $e-x$를 넣는 대신 $z_t$만을 입력으로 하는 **네트워크의 순간 속도 예측 $v_\theta(z_t, t)$**를 넣어 $V_\theta(z_t) \triangleq u_\theta(z_t) + (t-r)\,\mathrm{JVP}_{\mathrm{sg}}(u_\theta; v_\theta)$로 재정의하고, 순수한 ground-truth 조건부 속도 $(e-x)$에 회귀($\mathbb{E}\|V_\theta(z_t) - (e-x)\|^2$)함. 이로써 타깃은 네트워크 독립적이고 $V_\theta$는 $z_t$만의 정당한 예측 함수가 됨. $v_\theta$는 경계 조건 $u_\theta(z_t, t, t)$ 또는 공유 백본의 auxiliary head로 구현함.
  2. **유연한 CFG & In-context conditioning**: guidance를 명시적 조건 변수로 두고 in-context conditioning으로 처리하여 추론 시 CFG 유연성을 회복하고 adaLN-zero 제거 등으로 파라미터 수도 줄임.
* **ImageNet 256×256 1-NFE FID (from scratch, distillation 없음, Table 2)**:
  * **iMF-XL/2 (610M): `1.72`**
  * (참고: iMF-B/2 89M `3.39`, iMF-M/2 174M `2.27`, iMF-L/2 409M `1.86`.)

---

### 4. 타 저자 후속 연구가 보고한 MeanFlow 학습 동역학 및 $r = t$ 비율 분석 (3편)

1. **AlphaFlow: Understanding and Improving MeanFlow Models** (Zhang et al., Snap Inc. / UMich)
   * 출처: [arXiv:2510.20771 초록](https://arxiv.org/abs/2510.20771), [arXiv:2510.20771 HTML 본문](https://arxiv.org/html/2510.20771)
   * 요지:
     * MeanFlow 손실 $\mathcal{L}_{\mathrm{MF}}$가 대수적으로 **Trajectory Flow Matching** ($\mathcal{L}_{\mathrm{TFM}} = \mathbb{E}[\|u_\theta(z_t,r,t)-v_t\|_2^2]$)과 **Trajectory Consistency** ($\mathcal{L}_{\mathrm{TC}_c} = \mathbb{E}[2(t-r)u_\theta^\top \frac{du_{\theta^-}}{dt}]$) 두 항으로 분해됨을 보이고(Sec. 3.1, Eq. 6), 학습 중 두 항의 기울기가 **강하게 음의 상관(strongly negatively correlated)**을 가져 최적화 충돌과 수렴 지연을 유발한다고 보고.
     * 원 MeanFlow가 샘플의 75%에 $r=t$($r \neq t$는 25%)를 배정해야 잘 되는 이유를 이 충돌 관점에서 해석하고, $\alpha$-Flow로 두 목표를 통합해 초기에 trajectory flow matching에 집중한 뒤 MeanFlow로 점진 어닐링(curriculum)할 때 충돌이 해소되며 수렴·성능이 크게 개선됨을 보임(Sec. 5.2, Table 2에서 $r=t$ 비율 0%/25%/50%/75% ablation 보고; $\alpha$-Flow-XL/2+ 1-NFE FID `2.58`).
2. **Understanding, Accelerating, and Improving MeanFlow Training** (Kim et al., Yonsei / ETH Zurich / Google)
   * 출처: [arXiv:2511.19065 초록](https://arxiv.org/abs/2511.19065), [arXiv:2511.19065 HTML 본문](https://arxiv.org/html/2511.19065)
   * 요지:
     * 순간 속도 $v$($r=t$) 학습과 평균 속도 $u$($r \neq t$) 학습의 상호작용을 분석해 다음 3가지를 보고(Abstract, Sec. 4):
       1. 잘 형성된 순간 속도 $v$ 학습이 평균 속도 $u$ 학습의 **필수 전제 조건(prerequisite)**임(동일 80-epoch 예산에서도 초기 $v$-pretraining이 1-NFE FID를 개선하며, $v$-타깃에 작은 노이즈 $k=0.03$만 넣어도 $u$-학습이 심하게 붕괴).
       2. 평균 속도 $u$-학습이 순간 속도 $v$-학습에 미치는 영향은 시간 간격 $\Delta t = t-r$이 작을 때는 유익하나, $\Delta t$가 커질수록 $v$ 학습을 악화시킴.
       3. 1-NFE에 필요한 큰 간격의 평균 속도 학습은 정확한 순간 속도 및 작은 간격 평균 속도가 선행 형성된 뒤에야 원활히 진행됨(task-affinity 분석).
     * 이를 바탕으로 $v$ 형성을 가속 후 짧은→긴 간격으로 전환하는 학습 기법으로 DiT-XL ImageNet 256×256 1-NFE FID `2.87`(기존 `3.43`) 달성 또는 `2.5×` 짧은 학습으로 baseline 성능에 도달.
3. **Duality Models: An Embarrassingly Simple One-step Generation Paradigm** (DuMo)
   * 출처: [arXiv:2602.17682 초록](https://arxiv.org/abs/2602.17682)
   * 요지: MeanFlow처럼 단일 출력으로 $r=t$(국소 multi-step 미분)와 $r=0$(전역 few-step 적분)을 모두 처리하는 `"one input, one output"` 패러다임은 학습 안정성을 위해 **학습 예산의 큰 비중(MeanFlow에서 75%)을 $r=t$ multi-step 목적함수에만 할당**하도록 강제하며, 이 예산 분할이 few-step 생성의 과소학습(undertraining)을 초래해 수렴과 확장성을 제한한다고 지적.

---

### 5. SiT 논문(arXiv:2401.08740)의 SiT-XL/2 (`cfg=1.5`) ODE/SDE FID와 학습 epoch

* 출처: **SiT: Exploring Flow and Diffusion-based Generative Models with Scalable Interpolant Transformers** (Ma et al.) — [arXiv:2401.08740 초록](https://arxiv.org/abs/2401.08740) (v2: 2024-09-23), [arXiv:2401.08740 HTML 본문](https://arxiv.org/html/2401.08740)
* **SiT-XL/2 (`cfg = 1.5`, Class-Conditional ImageNet 256×256) FID 출처**:
  * **ODE sampler**: **`2.15`** — **Table 7** (`SiT-XL(cfg = 1.5, ODE)` 행: FID `2.15`, sFID `4.60`, IS `258.09`, Precision `0.81`, Recall `0.60`).
  * **SDE sampler**: **`2.06`** — **Abstract, Introduction, Table 1, Table 7** (`SiT-XL(cfg = 1.5, SDE)` 행: FID `2.06`, sFID `4.49`, IS `277.50`, Precision `0.83`, Recall `0.59`; Table 1에도 `SiT-XL (cfg=1.5)`, Params `675M`, Training Steps `7M`, FID `2.06`으로 기재).
  * (참고: Appendix 0.E Table 10 및 Figure 2 캡션 기준, deterministic ODE sampler는 Heun, stochastic SDE sampler는 Euler-Maruyama 250 steps를 사용.)
* **학습 epoch**:
  * 원 논문(`arXiv:2401.08740`) 본문에는 **`epoch` 수치 자체가 직접 기재되어 있지 않음** (`epoch` 단어 미출현).
  * 대신 Table 1 및 Section 3(Table 7 직전)에 `"For SiT-XL 256×256, we follow identical settings in DiT and train the model for 7M steps."`로 **7M steps (7,000,000 steps)**를, Appendix 0.E(`Training configurations`)에 **`batch size of 256`**을 명시함. (ImageNet-1K 1,281,167장 기준으로 계산하면 약 1,400 epochs에 해당하나, 이 환산값은 원 논문에 직접 적힌 수치가 아님.)

---

### 6. JVP의 자동미분 모드와 `jax.jvp` 공식 문서의 설명 및 비용 서술

* **자동미분 모드**: **Forward-mode 자동미분(forward-mode automatic differentiation)**임.
* **`jax.jvp` API 공식 문서 설명**:
  * 출처: [JAX API Reference — `jax.jvp`](https://docs.jax.dev/en/latest/_autosummary/jax.jvp.html)
  * 요지: `jax.jvp(fun, primals, tangents, has_aux=False)`는 `"Computes a (forward-mode) Jacobian-vector product of fun."`으로 정의됨. 야코비안을 평가할 원시값 `primals`와 동일한 트리 구조·형상의 접벡터 `tangents`를 입력받아 `(primals_out, tangents_out)` 쌍(`fun(*primals)`와 해당 점에서의 JVP 결과)을 반환함(`has_aux=True`일 때는 보조 출력 `aux` 포함 3-튜플 반환).
* **비용(메모리·FLOP·스케일링)에 대한 공식 문서 서술**:
  * 출처: [JAX 301 — The autodiff cookbook: JVPs and VJPs](https://docs.jax.dev/en/latest/301/cookbook.html) (이전 참고 페이지 [notebooks/autodiff_cookbook.html](https://docs.jax.dev/en/latest/notebooks/autodiff_cookbook.html)에도 동일 내용 기재)
  * 요지:
    * **메모리 비용**: 전방으로 계산을 진행하면서 JVP를 동시에 평가(`evaluate JVPs as we go`)하므로 나중에 쓰기 위해 중간 값을 저장할 필요가 없으며, 따라서 **메모리 비용이 계산 깊이(depth of the computation)와 무관(independent)**함.
    * **FLOP 비용**: `jvp`로 변환된 함수의 FLOP 비용은 원래 함수 평가 비용의 **약 3배(`about 3x`)**임 — (1) 원래 함수 평가 1단위(예: `sin(x)`), (2) 선형화 1단위(예: `cos(x)`), (3) 선형화된 함수를 벡터에 적용하는 1단위(예: `cos_x * v`). 고정된 primal 점 $x$에서는 $v \mapsto \partial f(x)\cdot v$를 평가하는 한계 비용(marginal cost)이 $f$ 평가와 대략 같음.
    * **효율 조건**: one-hot tangent 벡터로 JVP를 적용하면 야코비안의 **열(column) 1개**를 함수 평가 1회 수준 비용으로 얻으므로, 출력 차원이 입력 차원보다 큰 **"tall" 야코비안(more outputs than inputs)**에서 forward-mode(`jvp`/`jacfwd`)가 유리하고, 반대로 입력이 훨씬 많은 **"wide" 야코비안**(예: 대규모 파라미터 → 스칼라 손실)에서는 reverse-mode(`vjp`/`jacrev`/`grad`)가 유리함.
