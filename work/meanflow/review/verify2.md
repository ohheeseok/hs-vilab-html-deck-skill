[W1] must · 슬라이드 5(`body.beats[3]`, `notes[3]`) · "두 도착점의 차이: 차이는 $(t-r)^2\frac{du}{dt}$다." · p. 4 Eq. 6에 $(t-r)$을 곱하면 $(t-r)(v-u)=(t-r)^2\frac{du}{dt}$이고, 생성 방향(p. 5 Eq. 12)에서 평균 속도 도착점 $z_r=z_t-(t-r)u$와 순간 속도 도착점 $\hat z_r=z_t-(t-r)v$의 차이는 $z_r-\hat z_r=+(t-r)^2\frac{du}{dt}$다. 반대로 $\hat z_r-z_r$이나 순방향 변위차 $(t-r)u-(t-r)v$는 부호가 음수이므로 뺄셈 순서·화살표 방향이 빠지면 부호가 모호하다. · "순간 속도 도착점에서 평균 속도 도착점 $z_r$로의 벡터는 $z_r-(z_t-(t-r)v)=(t-r)^2\frac{du}{dt}$다. 뒤에서 이 항을 구한다."

[W2] must · 슬라이드 5(`body.beats[2]`, `notes[2]`) · "출발점과 경로 위의 점을 잇는 화살표가 평균 속도로 이동한 변위입니다. r이 t와 같을 때는 접선과 같고, r이 0이 되면 정확히 데이터에 닿습니다." · p. 3 Eq. 3·극한 및 p. 5 Eq. 12에서 $r\to t$일 때 접선($-v$)과 같아지는 것은 속도 $-u(z_t,r,t)$이지 변위 $-(t-r)u(z_t,r,t)$가 아니다($r=t$에서 변위는 $0$ 벡터). 변위 화살표와 속도 화살표가 섞였다. · "출발점과 $z_r$을 잇는 화살표는 평균 속도로 이동한 변위 $-(t-r)u$입니다. $r\to t$일 때 그 방향(속도 $-u$)은 접선 $-v$와 같고, $r=0$이 되면 변위가 정확히 $z_0$에 닿습니다."

[W3] must · 슬라이드 17(`message`, `body` 막대 제목·`caption`), 슬라이드 21(`notes[0]`) · 슬라이드 17 화면에 `앞선 one-step diffusion·flow 모델보다 낮다`, `1-step 생성 FID ↓`로 쓰고 `from scratch` 조건이 빠졌다. 슬라이드 21 대본도 "ImageNet에서는 앞선 one-step 모델보다 크게 좋았고"라고 일반화했다. · p. 1 Abstract, p. 9 Table 2의 비교군은 **처음부터 학습한(`from scratch`, distillation 제외) one-step diffusion/flow 모델**이다. 같은 Table 2 오른쪽의 StyleGAN-XL(1-NFE, FID 2.30)도 one-step 모델이고 distillation 모델은 비교 대상 밖이다. · 슬라이드 17 `message`·`caption`에 `처음부터 학습한(from scratch, distillation 제외) one-step diffusion·flow 모델`, `240 epochs`를 넣고, 슬라이드 21 대본을 "ImageNet에서는 처음부터 학습한 앞선 one-step diffusion·flow 모델보다 크게 좋았고"로 한정.

[W4] must · 슬라이드 21(`notes[4]`, 토론 4) · "후속 논문은 scale을 네트워크 입력으로 넣는 방법을 씁니다."(`provenance`: `external: arXiv 2512.02012`) · `research_verified.md` R7은 Improved Mean Flows(arXiv 2512.02012)가 학습 시 CFG scale 고정의 유연성 저하를 지적하고 예측 $v$를 JVP에 넣는 $v$-loss로 재구성했다는 사실만 확인한다. `scale을 네트워크 입력으로 넣는다`는 서술은 `research_verified.md`에 근거가 없다. · "후속 논문(Improved Mean Flows)도 학습 시 CFG scale이 고정돼 유연성이 떨어진다는 점을 지적합니다."

[W5] should · 슬라이드 3(`message`) · "기존 one-step 모델은 teacher를 쓰거나 네트워크 출력에 일관성 제약을 둔다." · p. 1 Sec. 1·p. 5–6 Relation to Prior Work·p. 9 Table 2에서 이 구분은 one-step **diffusion·flow** 모델에 한정된다(GAN 등 비-flow one-step 모델 제외). · "기존 one-step diffusion·flow 모델은 teacher를 쓰거나 네트워크 출력에 일관성 제약을 둔다."

[W6] should · 슬라이드 4(`notes[2]`) · "저자들은 경로가 휘는 것이 네트워크 오차 때문이 아니라 정답 속도장 자체의 성질이라고 강조합니다." · p. 3 Sec. 3 마지막 문단: `not only a result of neural network approximation, but rather arises from the underlying ground-truth marginal velocity field.` 한국어 편집에서 `not only`가 "때문이 아니라"로 바뀌어 네트워크 근사 오차의 영향을 부정하는 뜻이 됐다. · "저자들은 경로가 휘는 것이 네트워크 근사 오차 때문일 뿐 아니라 정답 marginal 속도장 자체의 성질이라고 강조합니다."

[W7] should · 슬라이드 9(`body` 셋째 불릿, `notes[2]`) · "B/4 학습 시간 0.045 → 0.052 sec/iter, 약 16% 증가 (JAX, v4-8 TPU)" · p. 16 App. B.4에서 `0.045`는 Flow Matching(B/4), `0.052`는 MeanFlow(B/4)의 iteration 시간이다. 계산($0.007/0.045\approx 15.6\%$)은 맞으나 비교 기준이 빠졌다. · "B/4 학습 시간: Flow Matching 0.045 → MeanFlow 0.052 sec/iter, 약 16% 증가 (JAX, v4-8 TPU)"

[W8] should · 슬라이드 10(`body` 카드 2, `notes[1]`) · "목표가 $v_t$의 일차식이라 $z_t$에서 평균을 취하면 Eq. 10이 된다 (보충 유도)" / 대본 "제곱 오차일 때 성립하는 이야기라" · p. 5 Eq. 9–11: $(r,t)\perp(x,\epsilon)$일 때 $\mathbb{E}[u_{\mathrm{tgt}}^{\text{Eq.11}}\mid z_t,r,t]=u_{\mathrm{tgt}}^{\text{Eq.10}}$는 옳다. 다만 $\mathrm{Var}(u_{\mathrm{tgt}}^{\text{Eq.11}}\mid z_t,r,t)$가 $\partial_z u_\theta$를 통해 $\theta$에 의존하므로, Eq. 9에서 Eq. 11과 Eq. 10의 **기울기**가 일치하려면 비가중 제곱 오차뿐 아니라 `stop-gradient(sg)`도 필수다. 또한 슬라이드에 Eq. 10 자체가 표시되지 않아 카드의 지시가 불친절하다. · 카드 2: "목표가 $v_t$의 일차식이라 $(z_t,r,t)$에서 평균을 취하면 $v$를 쓴 Eq. 10이 된다 (보충 유도)", 대본에 "비가중 제곱 오차와 stop-gradient 아래에서 기울기가 같습니다" 보완.

[W9] should · 슬라이드 14(`notes[0]`) · "1이면 작은 상수를 빼면 오차의 제곱으로 나눈 것과 같습니다." · p. 7 Sec. 4.3, p. 15 Eq. 22는 $w=1/(\|\Delta\|_2^2+c)^p$로 $c>0$을 더한다. "빼면"은 `-c`로 오독될 수 있다. · "1이면 작은 상수 $c$를 제외하고 볼 때 오차의 제곱으로 나눈 것과 같습니다."

[W10] should · 슬라이드 16(`body.caption`) · `**Table 1f·5** ImageNet 256×256, 1-NFE. Table 1f는 B/4, 80 epochs, κ=0.` · p. 8 Table 1f·p. 15 Table 5 모두 B/4, 80 epochs 설정이며($\kappa=0$만 Table 1f 조건), Table 5의 $\kappa=0.8$(FID `19.10`) 행이 생략됐는데 캡션에 `일부 행` 표기가 없다. · `**Table 1f·5(일부 행)** ImageNet 256×256, B/4, 80 epochs, 1-NFE(Table 1f는 $\kappa=0$). 유효 scale $\omega'=\omega/(1-\kappa)$. 네트워크 입력은 $(z_t,t,t)$`

[W11] should · 슬라이드 20(`body.caption`) · `**Table 3·4** 32×32, FID-50K. ... 오른쪽 CIFAR-10 설정은 App. A` · p. 9 Table 3(CIFAR-10)이 `32×32, FID-50K`이고, p. 14 Table 4는 ImageNet 256×256 설정이다. 캡션에서 두 표의 조건이 섞여 보인다. · `**Table 3** CIFAR-10 32×32, FID-50K. EDM은 입출력 크기를 노이즈 수준에 맞춰 조정하는 preconditioner. 오른쪽 설정은 ImageNet(Table 4)·CIFAR-10(App. A)`

[W12] should · `meta.figures`(장부) · `Fig. 3`(`use: 7`), `Table 2`(`use: 17`), `Table 4`(`use: 18`)를 단일 슬라이드로만 기록. · 기록된 슬라이드 번호 자체는 모두 정확하나, `Fig. 3`은 5번(왼쪽 패널 재작도), `Table 2`는 18번, `Table 4`는 20번에서도 직접 사용된다. · 대표 슬라이드 외 중복 사용(`Fig. 3`: 5·7, `Table 2`: 17·18, `Table 4`: 18·20)을 병기하거나 단일 대표 번호 기준을 명시.

**검산·유도 확인 요약**: Table 1–5·Fig. 4·App. A의 모든 수치, Eq. 1–12·13·각주 3·18·19·21·22·가법성·13번 표 tangent별 식, 재계산 값($67.6\%\approx 68\%$, $55.9\%\approx 56\%$, $15.6\%\approx 16\%$, $2.92-2.83=0.09$, 1차원 예 변위 $0.6$·$u=1$·$1.6-0.6\times 1=1$, $32\times 32\times 4=4{,}096$) 모두 원문과 일치. 21번 토론 3의 논리도 $w=(\|\Delta\|_2^2+c)^{-p}$가 $v_t$에 의존해 정류점 $\mathbb{E}[w\,u_{\mathrm{tgt}}\mid z_t,r,t]/\mathbb{E}[w\mid z_t,r,t]$가 비대칭 $p(v_t\mid z_t)$에서 조건부 평균과 달라질 수 있으므로 타당.

확인됨: 1, 2, 6, 7, 8, 11, 12, 13, 15, 18, 19, 22
