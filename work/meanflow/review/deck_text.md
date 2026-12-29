# Deck text — Mean Flows for One-step Generative Modeling

## Slide 1 — Mean Flows for One-step Generative Modeling
[1.subtitle] 평균 속도를 학습해 네트워크를 한 번 호출하는 이미지 생성
[1.figure.alt] MeanFlow가 1-NFE로 생성한 이미지 다섯 장: 민들레 모양 꽃, 흰 여우, 고인돌, 산호와 새우, 소라 껍데기
[1.figure.caption] **Fig. 1** MeanFlow가 네트워크 호출 한 번으로 생성한 ImageNet 256×256 이미지
[1.notes.0] 오늘은 NeurIPS 2025에 실린 Mean Flows를 소개합니다. 화면의 이미지는 모두 네트워크를 한 번만 호출해 만든 것입니다.

## Slide 2 — MeanFlow 요약
[2.title] MeanFlow 요약
[2.message] MeanFlow는 순간 속도와 평균 속도의 관계식을 회귀 목표로 써서, teacher 없이 one-step 생성 모델을 학습한다.
[2.body.0.text] 순간 속도와 평균 속도를 잇는 항등식을 회귀 목표로 써서, 네트워크를 한 번 호출하는 생성 모델을 처음부터 학습한다.
[2.body.1.items.0.title] 평균 속도장
[2.body.1.items.0.text] 두 시점 사이의 변위를 시간 간격으로 나눈 값. 네트워크와 무관하게 정해지는 정답
[2.body.1.items.1.text] 정의를 미분해 적분을 없앤 식. distillation이나 curriculum 없이 학습
[2.body.1.items.2.title] CFG를 포함한 1-NFE
[2.body.1.items.2.text] ImageNet 256×256에서 FID 3.43 (XL/2, 240 epochs). NFE는 네트워크 호출 횟수
[2.notes.0] 한 문장으로 요약하면, 순간 속도와 평균 속도의 관계식을 학습 목표로 삼아 한 번에 이미지를 만드는 모델을 처음부터 학습한 논문입니다.
[2.notes.1] 기여는 세 가지입니다. 평균 속도라는 정답을 정의했고, 그 정의에서 적분이 없는 항등식을 유도했습니다. 그리고 classifier-free guidance를 학습에 넣어 생성할 때도 호출이 한 번입니다. 오늘은 두 번째 항등식을 중심으로 보겠습니다.

## Slide 3 — One-step 생성의 연구 흐름
[3.title] One-step 생성의 연구 흐름
[3.message] 기존 one-step 모델은 teacher를 쓰거나 네트워크 출력에 일관성 제약을 둔다.
[3.body.0.groups.0.items.1] 사전 학습한 다단계 모델을 few-step 모델로 옮긴다
[3.body.0.groups.1.items.1] 같은 경로의 점들이 같은 끝점을 내도록 출력을 제약한다
[3.body.0.groups.1.items.2] 학습이 불안정할 수 있어 시간 간격을 조절하는 curriculum을 쓴다
[3.body.0.groups.2.heading] 두 시점을 쓰는 모델
[3.body.0.groups.2.items.0] Flow Map Matching: 두 시점 사이의 변위
[3.body.0.groups.2.items.1] Shortcut, IMM: 두 시점 사이의 self-consistency 제약을 추가
[3.body.1.text] 출력에 제약을 더하는 대신, 네트워크가 맞힐 정답을 먼저 정의할 수 있을까?
[3.notes.0] 생성 단계를 줄이는 연구는 크게 세 갈래입니다. 첫째는 이미 학습된 다단계 모델을 distillation하는 방법입니다.
[3.notes.1] 둘째는 consistency model입니다. 같은 경로 위의 점들이 같은 끝점을 내도록 네트워크 출력에 제약을 둡니다. 저자들은 이 제약이 네트워크의 행동에 대한 것일 뿐, 학습을 이끌 정답이 무엇인지는 알려 주지 않는다고 지적합니다. 그래서 학습이 불안정할 수 있고 curriculum이 필요합니다.
[3.notes.2] 셋째는 두 시점을 함께 받는 모델입니다. Shortcut과 IMM도 self-consistency 제약을 추가합니다. MeanFlow는 정답이 되는 field를 먼저 정의합니다.

## Slide 4 — Flow Matching의 순간 속도
[4.title] Flow Matching의 순간 속도
[4.message] Flow Matching은 순간 속도를 학습하고, 조건부 경로가 직선이어도 marginal 경로는 휠 수 있다.
[4.body.0.left.0.alt] Fig. 2. 왼쪽은 conditional flow: 노이즈 점과 데이터 점을 잇는 직선들이 엇갈리고, 한 점 z_t에서 여러 방향의 v_t가 나온다. 오른쪽은 marginal flow: 엇갈리지 않고 완만하게 휜 경로들과 한 점에서의 속도 v(z_t, t).
[4.body.0.left.0.caption] **Fig. 2** 조건부 속도 $v_t$(왼쪽)와 marginal 속도 $v(z_t,t)$(오른쪽). 회색 점은 노이즈, 빨간 점은 데이터. 화살표는 생성 방향
[4.body.0.right.0.symbols.0.1] 데이터($t=0$), 노이즈($t=1$)
[4.body.0.right.0.symbols.1.1] 한 쌍 $(x,\epsilon)$의 조건부 속도
[4.body.0.right.0.symbols.2.1] $z_t$를 지나는 모든 쌍의 평균
[4.body.0.right.1.text] 큰 step 하나로 휘어진 경로를 적분하면 오차가 생긴다
[4.notes.0] 기호를 맞추겠습니다. t가 1이면 노이즈, 0이면 데이터입니다. 속도 v_t는 엡실론 빼기 x라서 노이즈 쪽을 향합니다. 생성은 반대로 1에서 0으로 갑니다.
[4.notes.1] 왼쪽처럼 같은 점 z_t를 여러 데이터와 노이즈 쌍이 지나갈 수 있습니다. 네트워크가 배우는 것은 그 평균인 오른쪽의 marginal 속도입니다.
[4.notes.2] 조건부 경로가 직선이어도 marginal 경로는 보통 휘어집니다. 저자들은 이것이 네트워크 오차 때문이 아니라 정답 field 자체의 성질이라고 강조합니다. 그래서 큰 step으로 적분하면 오차가 생깁니다.

## Slide 5 — 곡선 경로의 순간 속도와 평균 속도
[5.title] 곡선 경로의 순간 속도와 평균 속도
[5.message] 순간 속도로 한 번에 가면 경로를 벗어나고, 평균 속도로 가면 경로 위의 점에 도착한다.
[5.body.0.reveals] 도착 시점 $r$이 1에서 0으로 움직이면 접선이던 화살표가 현으로 바뀌고 경로의 끝점에 도착하는 과정이 보인다.
[5.body.0.beats.0.title] 작은 step 여러 번
[5.body.0.beats.0.text] step마다 순간 속도 $v$를 계산해 경로를 따라간다
[5.body.0.beats.1.title] 큰 step 한 번
[5.body.0.beats.1.text] $t=1$의 순간 속도로 끝까지 가면 경로를 벗어난다
[5.body.0.beats.2.title] 평균 속도
[5.body.0.beats.2.text] $r$을 1에서 0으로 옮긴다. 접선에서 시작한 화살표가 $z_0$에 닿는다
[5.body.0.beats.3.title] 두 도착점의 차이
[5.body.0.beats.3.text] 차이는 $(t-r)^2\frac{du}{dt}$. 다음 장들에서 이 항을 구한다
[5.body.0.caption] **Fig. 3** 왼쪽 그림을 바탕으로 다시 그렸다. 경로의 모양은 설명용이고, 화살표는 생성 방향($-v$, $-u$)이다
[5.notes.0] 이 논문의 생각을 그림 하나로 보겠습니다. 왼쪽이 노이즈, 오른쪽이 데이터입니다. Flow Matching은 휘어진 경로를 작은 step으로 나누고, step마다 순간 속도를 계산해 따라갑니다.
[5.notes.1] [1] step을 한 번으로 줄이면 출발점의 접선 방향으로 끝까지 갑니다. 경로가 휘어 있어서 데이터가 아닌 곳에 도착합니다.
[5.notes.2] [2] 이제 도착 시점 r을 1에서 0으로 옮겨 보겠습니다. 출발점과 경로 위의 점을 잇는 화살표가 평균 속도 방향입니다. r이 t와 같을 때는 접선과 같고, r이 0이 되면 정확히 데이터에 닿습니다. 이 화살표를 네트워크가 바로 맞히면 한 번에 생성할 수 있습니다.
[5.notes.3] [3] 두 도착점의 차이는 구간 길이의 제곱에 평균 속도의 시간 미분을 곱한 값입니다. 이 미분을 계산할 수 있으면 순간 속도에서 평균 속도를 얻습니다. 지금부터 이 식을 유도하겠습니다.

## Slide 6 — 평균 속도의 정의
[6.title] 평균 속도의 정의
[6.message] 평균 속도는 두 시점 사이의 변위를 시간 간격으로 나눈 값이고, 직접 계산하려면 경로 적분이 필요하다.
[6.body.0.left.0.symbols.0.1] 현재 시점
[6.body.0.left.0.symbols.1.1] 도착 시점, $r\le t$
[6.body.0.left.0.symbols.2.1] 두 시점 사이의 변위
[6.body.0.left.1.items.0] $v$가 정해지면 $u$도 정해진다. 네트워크와 무관한 정답
[6.body.0.left.1.items.1] 직접 쓰기 어려운 이유: 학습 중 매번 경로 적분이 필요하다
[6.body.0.right.0.caption] 설명용 1차원 예. 회색 넓이(변위)와 파란 직사각형의 넓이가 0.6으로 같다
[6.notes.0] 평균 속도 u는 두 시점 사이의 변위를 시간 간격으로 나눈 값입니다. t는 지금 시점이고 r은 도착할 시점입니다. 입력은 현재 위치와 두 시점, 세 가지입니다.
[6.notes.1] 오른쪽은 설명용 1차원 예입니다. 순간 속도가 2타우이면 0.2에서 0.8까지의 넓이, 곧 변위가 0.6입니다. 같은 폭의 직사각형으로 바꾸면 높이가 1이고, 이것이 평균 속도입니다. 구간 끝의 순간 속도는 1.6이라 서로 다릅니다.
[6.notes.2] u는 네트워크와 무관하게 정해지는 정답입니다. 다만 학습할 때마다 적분을 풀 수는 없으니, 적분을 없애야 합니다.

## Slide 7 — 평균 속도장의 성질
[7.title] 평균 속도장의 성질
[7.message] 정답 평균 속도장은 경계 조건과 일관성을 정의만으로 만족한다.
[7.body.0.alt] Fig. 3의 오른쪽 세 그림. 같은 곡선에서 t = 0.5, 0.7, 1.0일 때, 곡선 위의 여러 점에서 t 시점의 빨간 점을 향하는 주황색 평균 속도 화살표. t가 바뀌면 같은 점의 화살표 방향도 바뀐다.
[7.body.0.caption] **Fig. 3** 평균 속도장 $u(z,r,t)$. 빨간 점이 시점 $t$이고, 화살표는 $r$에서 $t$로 향하는 $u$의 방향
[7.body.2.items.0] 간격이 0이면 순간 속도와 같다
[7.body.2.items.1] 한 번에 간 변위와 나누어 간 변위가 같다. 적분의 성질이라 loss에 제약을 더하지 않는다
[7.notes.0] 그림 3은 같은 경로에서 t만 바꿔 평균 속도장을 그린 것입니다. 화살표는 각 점에서 빨간 점, 곧 시점 t를 향합니다. 같은 위치라도 t가 바뀌면 방향이 달라져서 두 시점을 모두 입력으로 받아야 합니다.
[7.notes.1] 성질이 두 가지 있습니다. r이 t에 가까워지면 순간 속도와 같아집니다. 그리고 한 번에 간 변위는 중간 시점 s에서 나누어 간 변위의 합과 같습니다.
[7.notes.2] consistency model이 제약으로 넣던 성질을 이 field는 적분의 성질만으로 만족합니다. 그래서 정답을 잘 근사하면 따로 제약을 줄 필요가 없다는 것이 저자들의 설명입니다.

## Slide 8 — MeanFlow Identity의 유도
[8.title] MeanFlow Identity의 유도
[8.message] 정의에 구간 길이를 곱해 t로 미분하면 적분이 사라지고 u와 v의 관계식이 남는다.
[8.body.1.steps.0.title] 구간 길이를 곱한다
[8.body.1.steps.0.text] Eq. 3의 분모를 왼쪽으로 옮긴다
[8.body.1.steps.1.title] $t$로 미분한다
[8.body.1.steps.1.text] $r$은 고정. 왼쪽은 곱의 미분, 오른쪽은 미적분학의 기본정리
[8.body.1.steps.2.title] $u$로 정리한다
[8.body.1.steps.2.text] 평균 속도 = 순간 속도 − 간격 × 시간 미분
[8.body.2.text] 반대 방향도 성립한다. $t=r$에서 Eq. 4의 양변이 모두 0이라 적분 상수가 남지 않는다 (App. B.3)
[8.notes.0] 유도는 세 단계입니다. 먼저 정의에 구간 길이를 곱해 분모를 없앱니다.
[8.notes.1] 다음으로 양변을 t로 미분합니다. r은 t와 무관하게 고정한 값입니다. 왼쪽은 두 함수의 곱이라 곱의 미분을 씁니다. 오른쪽은 적분의 위끝이 t이므로 피적분 함수의 t에서의 값, 곧 순간 속도만 남습니다. 여기서 적분이 사라집니다.
[8.notes.2] 마지막으로 u에 대해 정리하면 식 6, MeanFlow Identity입니다. 앞의 1차원 예로 확인하면 순간 속도 1.6에서 간격 0.6 곱하기 미분값 1을 빼서 평균 속도 1이 나옵니다.
[8.notes.3] 거꾸로 식 6을 만족하면 원래 정의도 만족합니다. 미분이 같으면 적분은 상수만큼 다를 수 있지만, t와 r이 같을 때 양쪽이 모두 0이라 그 상수가 0입니다.

## Slide 9 — 시간 미분과 JVP
[9.title] 시간 미분과 JVP
[9.message] 평균 속도의 전미분은 Jacobian과 tangent (v, 0, 1)의 곱이라 jvp 한 번으로 계산된다.
[9.body.0.left.1.items.1] jvp는 Jacobian 행렬을 만들지 않고 곱만 계산한다
[9.body.0.left.1.items.2] B/4 학습 시간 0.045 → 0.052 sec/iter, 약 16% 증가 (JAX, v4-8 TPU)
[9.body.0.right.0.caption] JVP(Jacobian-vector product): 입력이 tangent 방향으로 움직일 때 출력의 변화율
[9.notes.0] 남은 것은 u의 시간 미분입니다. t가 바뀌면 위치 z도 함께 움직이므로 전미분으로 전개합니다. z의 미분은 순간 속도 v이고, r은 고정이라 0, t는 1입니다.
[9.notes.1] 이것은 u의 Jacobian에 벡터 v, 0, 1을 곱한 것과 같습니다. 이런 곱을 Jacobian-vector product, JVP라고 합니다. PyTorch나 JAX의 jvp 함수는 행렬을 직접 만들지 않고 함수값과 이 곱을 함께 돌려줍니다.
[9.notes.2] 추가 비용은 작습니다. B/4 모델에서 한 iteration이 0.045초에서 0.052초로 약 16% 늘었습니다. 논문은 이 계산을 backward pass라고 부르는데, 정확히는 forward-mode 자동미분입니다. NeurIPS판에는 그 설명이 추가됐습니다.

## Slide 10 — 회귀 목표와 stop-gradient
[10.title] 회귀 목표와 stop-gradient
[10.message] 항등식의 우변에서 u를 네트워크로, v를 조건부 속도로 바꾸면 계산할 수 있는 회귀 목표가 된다.
[10.body.1.items.0.title] 정답 신호는 $v_t$
[10.body.1.items.0.text] 데이터와 노이즈에서 바로 계산한다. 적분은 없다
[10.body.1.items.1.title] $v$ 대신 $v_t$
[10.body.1.items.1.text] 목표가 $v_t$에 선형이라 $z_t$에서 평균을 취하면 Eq. 10이 된다 (보충 유도)
[10.body.1.items.2.text] 목표를 상수로 취급한다. JVP를 다시 미분하지 않는다
[10.body.1.items.3.title] $r=t$일 때
[10.body.1.items.3.text] 둘째 항이 0. Flow Matching과 같은 loss
[10.notes.0] 식 6의 우변을 학습 목표로 씁니다. 정답 u의 미분은 모르므로 네트워크 u세타의 미분으로 대신합니다. 순간 속도도 marginal 값은 모르므로, Flow Matching처럼 조건부 속도인 엡실론 빼기 x를 넣습니다.
[10.notes.1] 이렇게 바꿔도 되는 이유를 보충하면, 위치와 두 시점이 정해졌을 때 이 목표는 v_t에 대해 선형입니다. 그래서 v_t의 평균을 취하면 marginal 속도를 넣은 식 10과 같습니다. 논문에는 이 전개가 없고 Flow Matching을 따른다고만 적혀 있습니다. 제곱 오차일 때 성립하는 이야기라 토론에서 다시 보겠습니다.
[10.notes.2] sg는 stop-gradient입니다. 목표를 상수로 취급해서 JVP를 한 번 더 미분하지 않습니다.
[10.notes.3] r과 t가 같으면 둘째 항이 사라져 Flow Matching이 됩니다. MeanFlow는 Flow Matching의 목표에 보정항을 하나 더한 방법입니다.

## Slide 11 — 학습과 1-step 생성 코드
[11.title] 학습과 1-step 생성 코드
[11.message] 학습 코드는 Flow Matching에 jvp 한 줄과 목표의 보정항을 더한 것이고, 생성은 네트워크 호출 한 번이다.
[11.body.0.reveals] 학습 코드의 각 줄이 앞에서 유도한 어느 식인지, 생성할 때는 jvp와 목표 계산이 필요 없다는 점이 보인다.
[11.body.0.steps.0.title] 두 시점과 보간
[11.body.0.steps.0.text] Flow Matching과 같다. 시점만 $t$, $r$ 두 개를 뽑는다
[11.body.0.steps.1.title] jvp 한 줄
[11.body.0.steps.1.text] tangent $(v,0,1)$로 $u_\theta$와 $\frac{du}{dt}$를 함께 얻는다
[11.body.0.steps.2.title] 목표와 loss
[11.body.0.steps.2.text] Eq. 11의 목표에 stop-gradient를 걸고 회귀한다
[11.body.0.steps.3.title] 생성
[11.body.0.steps.3.text] 네트워크 호출 한 번. few-step은 $z_r=z_t-(t-r)\,u_\theta$ (Eq. 12)를 반복
[11.body.0.caption] **Algorithm 1·2** 코드를 옮기고 대응하는 식을 붙였다
[11.notes.0] 지금까지의 식이 코드로는 몇 줄입니다. 먼저 두 시점을 뽑고, 데이터와 노이즈를 섞어 z와 속도 v를 만듭니다. 여기까지는 Flow Matching과 같습니다.
[11.notes.1] [1] 다음이 핵심인 jvp 한 줄입니다. 함수와 입력, tangent를 넣으면 평균 속도 예측과 시간 미분이 함께 나옵니다.
[11.notes.2] [2] 식 11대로 목표를 만들고 stop-gradient를 건 뒤 loss를 계산합니다.
[11.notes.3] [3] 생성할 때는 노이즈에서 네트워크 출력을 한 번 빼면 끝입니다. jvp도 목표도 필요 없습니다. 여러 step으로 나누고 싶으면 식 12를 반복하면 됩니다.

## Slide 12 — $r\neq t$ 표본 비율 ablation
[12.title] $r\neq t$ 표본 비율 ablation
[12.message] 두 시점이 다른 표본을 넣어야 1-NFE 생성이 되고, 비교한 비율 중 25%가 가장 좋았다.
[12.body.0.left.0.title] $r\neq t$인 표본의 비율별 1-NFE FID ↓
[12.body.0.left.0.items.0.sub] 기본 설정
[12.body.0.left.1.text] **Table 1a** ImageNet 256×256, B/4, 80 epochs, CFG 없음. 참고: 250-NFE에서 SiT-B/4 58.9, DiT-B/4 68.4 (Sec. 5)
[12.body.0.right.0.items.0] 0%는 Eq. 11의 보정항이 항상 0인 경우다. 한 번의 호출로는 생성되지 않는다
[12.body.0.right.0.items.1] 100%에서도 생성된다. 다만 25%가 더 낮다
[12.body.0.right.0.items.2] 저자 해석: 순간 속도를 배우는 표본($r=t$)과 이를 넓은 간격으로 전파하는 표본의 균형
[12.notes.0] 이제 유도한 식이 실제로 필요한지 확인합니다. 작은 B/4 모델을 80 epoch 학습한 ablation이고 CFG는 쓰지 않았습니다.
[12.notes.1] 두 시점이 다른 표본이 0%이면 보정항이 항상 0이라 그냥 Flow Matching입니다. FID가 329로, 한 번의 호출로는 생성되지 않습니다. 25%만 섞어도 61로 내려갑니다. 같은 크기의 SiT가 250번 호출해 얻은 58.9와 비슷한 수준입니다.
[12.notes.2] 흥미로운 점은 나머지 75%를 순간 속도 학습에 쓰는 것이 가장 좋았다는 것입니다. 저자들은 두 학습의 균형으로 설명합니다.

## Slide 13 — JVP tangent ablation
[13.message] tangent를 Eq. 8과 다르게 넣고 학습하면 FID가 크게 나빠진다.
[13.body.0.columns.1.label] 목표에 들어가는 시간 미분
[13.body.0.columns.2.label] Eq. 8과 다른 점
[13.body.0.groups.0.rows.0.cells.2] 같음
[13.body.0.groups.0.rows.1.cells.2] $\partial_r u$가 더해짐
[13.body.0.groups.0.rows.2.cells.2] $\partial_t u$가 빠짐
[13.body.0.groups.0.rows.3.cells.2] $\partial_t u$ 대신 $\partial_r u$
[13.body.1.text] **Table 1b** 같은 설정(ImageNet 256×256, B/4, 80 epochs, CFG 없음, 1-NFE)에서 tangent만 바꿔 각각 학습
[13.body.2.text] $z$ 방향은 4,096차원, 바꾼 $r$과 $t$ 방향은 각각 1차원이다
[13.notes.0] 두 번째 확인은 일부러 틀린 JVP로 학습해 보는 실험입니다. z 방향의 v는 그대로 두고, r과 t에 해당하는 숫자만 바꿨습니다.
[13.notes.1] 식 8대로 0과 1을 넣었을 때만 61입니다. t 방향을 빠뜨리면 268, r과 t를 바꿔 넣으면 329로 앞의 Flow Matching 결과와 비슷합니다.
[13.notes.2] z는 4096차원이고 r과 t는 한 차원씩인데도 결과가 이렇게 달라집니다. 유도한 항등식이 맞아야 학습이 된다는 근거로 저자들이 제시한 실험입니다.

## Slide 14 — Loss·embedding·sampler 비교
[14.title] Loss·embedding·sampler 비교
[14.message] 모든 설정에서 1-NFE 생성이 되지만, loss 가중치 p의 영향이 가장 컸다.
[14.body.0.left.0.title] Loss 가중치의 지수 $p$별 FID ↓
[14.body.0.left.0.items.0.sub] 기본 설정
[14.body.0.left.0.items.1.sub] Pseudo-Huber와 유사
[14.body.0.left.0.items.4.sub] 제곱 L2
[14.body.0.right.0.columns.0.label] 설정
[14.body.0.right.0.groups.0.label] 시간 embedding
[14.body.0.right.0.groups.0.rows.2.cells.0] $t-r$만
[14.body.0.right.0.groups.1.label] 시점 sampler
[14.body.1.text] **Table 1c–e** 일부 행. ImageNet 256×256, B/4, 80 epochs, CFG 없음, 1-NFE. $\Delta=u_\theta-u_{\mathrm{tgt}}$
[14.notes.0] 나머지 설정입니다. 왼쪽이 loss 가중치입니다. 오차가 큰 표본의 가중치를 낮추는데, 지수 p가 0이면 보통의 제곱 오차이고 1이면 오차의 제곱으로 나눈 것과 같습니다. 제곱 오차는 79.75, p가 1일 때 61.06으로 여기서는 이 선택의 차이가 가장 컸습니다.
[14.notes.1] 시간은 t와 간격 t 빼기 r을 embedding하는 쪽이 가장 좋았지만 t와 r을 그대로 넣어도 비슷합니다. 시점은 logit-normal 분포에서 뽑습니다. 이 가중치는 토론에서 다시 나옵니다.

## Slide 15 — CFG를 포함한 속도장
[15.title] CFG를 포함한 속도장
[15.message] CFG를 적용한 순간 속도장을 정답으로 정의하고 그 평균 속도를 학습하면 생성할 때 호출이 한 번이다.
[15.body.1.items.0.heading] 생성할 때 CFG 적용
[15.body.1.items.0.items.0] 조건부와 무조건부 출력을 각각 계산해 섞는다
[15.body.1.items.0.items.1] step마다 2 NFE
[15.body.1.items.1.items.0] $u_\theta^{\mathrm{cfg}}$가 CFG를 적용한 평균 속도를 바로 예측한다
[15.body.1.items.1.items.1] 1 NFE. 학습 중 class 조건을 10% 확률로 제거
[15.notes.0] classifier-free guidance, CFG는 조건부 속도와 무조건부 속도를 오메가로 섞어 조건을 강조하는 방법입니다. 보통은 생성할 때 두 출력을 각각 계산하므로 호출이 두 배입니다.
[15.notes.1] 이 논문은 섞은 속도장 자체를 새로운 정답으로 정의합니다. 식 13입니다. 여기에 똑같이 평균 속도와 항등식을 적용합니다.
[15.notes.2] 무조건부 속도는 따로 구하지 않습니다. 조건 c에 대해 평균을 내면 CFG를 적용한 속도장도 원래의 무조건부 속도와 같습니다. 또 두 시점이 같으면 평균 속도가 순간 속도이므로 네트워크 자신의 출력으로 대신할 수 있습니다.
[15.notes.3] 그래서 v_t를 식 19의 v틸데로 바꾸면 나머지는 같습니다. 오메가가 1이면 CFG가 없는 경우입니다. 생성할 때는 섞을 필요가 없어 호출이 한 번입니다.

## Slide 16 — CFG scale과 혼합 비율 $\kappa$
[16.title] CFG scale과 혼합 비율 $\kappa$
[16.message] CFG는 1-NFE에서도 FID를 크게 낮추고, 조건부 출력을 목표에 섞으면 조금 더 낮아진다.
[16.body.0.left.0.title] CFG scale $\omega$별 1-NFE FID ↓
[16.body.0.left.0.items.4.sub] CFG 없음
[16.body.0.right.1.columns.0.label] $\kappa$ ($\omega'=2.0$ 고정)
[16.body.1.text] **Table 1f·5** ImageNet 256×256, 1-NFE. Table 1f는 B/4, 80 epochs, $\kappa=0$. 유효 scale $\omega'=\omega/(1-\kappa)$. $u_\theta^{\mathrm{cfg}}$의 입력은 $(z_t,t,t)$
[16.notes.0] CFG를 넣으면 같은 B/4 모델의 1-NFE FID가 61에서 오메가 3일 때 15.5까지 내려갑니다. 5로 더 키우면 다시 올라갑니다.
[16.notes.1] 부록에는 개선된 방식이 있습니다. 목표에 무조건부 출력만 쓰지 않고 조건부 출력도 카파만큼 섞습니다. 실제로 적용되는 scale, 오메가 프라임을 2로 고정하고 카파만 바꾸면 20.15에서 18.63으로 내려갑니다. 뒤에 나올 큰 모델들은 이 방식을 씁니다.

## Slide 17 — ImageNet 1-step 비교
[17.title] ImageNet 1-step 비교
[17.message] MeanFlow-XL/2의 1-NFE FID는 3.43으로, 앞선 one-step diffusion·flow 모델보다 낮다.
[17.body.0.left.0.title] 1-step 생성 FID ↓
[17.body.0.right.0.alt] Fig. 4. 가로축은 학습 epoch 40–240, 세로축은 1-NFE FID. 네 모델 모두 epoch이 늘수록 낮아지고, 240 epochs에서 B/2 6.17, M/2 5.01, L/2 3.84, XL/2 3.43이다.
[17.body.0.right.0.caption] **Fig. 4** 모델 크기와 학습 epoch별 1-NFE FID
[17.body.1.text] **Table 2** ImageNet 256×256, CFG 사용, 사전 학습된 VAE의 latent에서 학습. IMM은 1-step이지만 CFG 때문에 2-NFE. †: iCT 수치는 IMM 논문의 보고값
[17.notes.0] ImageNet 256 비교입니다. XL 모델이 한 번의 호출로 3.43입니다. 같은 1-NFE인 Shortcut의 10.60보다 약 68%, one-step이지만 두 번 호출하는 IMM의 7.77보다 약 56% 낮습니다. 131M짜리 B 모델도 이 두 모델보다 낮습니다.
[17.notes.1] 오른쪽은 모델이 크고 오래 학습할수록 FID가 내려간다는 그림입니다. 참고로 arXiv판 부록 표 4의 M/2 파라미터 수와 L/2 연산량은 잘못 적혀 있고 NeurIPS판에서 고쳐졌습니다.
[17.notes.2] 처음부터 학습했다는 말은 생성 모델에 대한 것이고, 이미지를 latent로 바꾸는 VAE는 사전 학습된 것을 씁니다.

## Slide 18 — 2-NFE와 다단계 모델
[18.title] 2-NFE와 다단계 모델
[18.message] 두 번 호출하고 1,000 epochs 학습한 XL/2+의 FID는 2.20으로 다단계 DiT·SiT와 비슷하다.
[18.body.0.left.0.columns.0.label] 모델
[18.body.0.left.0.groups.1.label] 다단계 diffusion·flow
[18.body.0.right.0.columns.0.label] MeanFlow 설정
[18.body.0.right.0.groups.0.rows.1.cells.0] 유효 CFG scale $\omega'$
[18.body.0.right.0.groups.0.rows.2.cells.0] 혼합 비율 $\kappa$
[18.body.0.right.0.groups.0.rows.3.cells.0] CFG 적용 $t$ 구간
[18.body.0.right.1.items.0] XL/2+는 학습 기간과 CFG 설정이 함께 다르다
[18.body.0.right.1.items.1] SiT는 본문에 2.15로 적혀 있다. SiT 논문에서 ODE sampler 2.15, SDE sampler 2.06
[18.body.1.text] **Table 2·4** ImageNet 256×256, CFG 사용(StyleGAN-XL 제외), FID-50K
[18.notes.0] 두 번 호출하면 XL/2가 2.93입니다. 1,000 epochs 학습한 XL/2+는 2.20으로, 250 step에 CFG까지 500번 호출하는 DiT의 2.27, SiT의 2.06과 비슷합니다. REPA를 더한 SiT의 1.42와는 아직 차이가 있습니다.
[18.notes.1] 오른쪽 표를 보시면 XL/2+는 epoch만 늘린 것이 아니라 CFG 설정도 모두 다릅니다. 2.93에서 2.20으로 내려간 것이 어느 쪽 덕분인지는 이 표로 알 수 없습니다.
[18.notes.2] SiT 수치가 본문에는 2.15, 표에는 2.06입니다. SiT 논문을 보면 각각 ODE와 SDE sampler의 값입니다.

## Slide 19 — 1-NFE 생성 예시
[19.title] 1-NFE 생성 예시
[19.message] MeanFlow-XL/2가 한 번의 호출로 만든 이미지로, 저자가 고른 예시다.
[19.body.0.alt] Fig. 5. MeanFlow-XL/2가 1-NFE로 생성한 ImageNet 256×256 이미지 24장: 유채꽃, 앵무새, 엉겅퀴, 설산, 카멜레온, 강아지, 다람쥐, 계곡 등
[19.body.0.caption] **Fig. 5** MeanFlow-XL/2, 1-NFE, FID 3.43 모델의 class 조건부 생성. 저자가 고른 예시(curated)
[19.notes.0] 실제 생성 결과입니다. 모두 네트워크를 한 번 호출해 만들었습니다. 저자들이 고른 예시라서 평균적인 품질은 앞의 FID로 판단해야 합니다.

## Slide 20 — CIFAR-10 비교
[20.title] CIFAR-10 비교
[20.message] CIFAR-10에서는 iCT가 더 낮고, MeanFlow는 preconditioner 없이 비슷한 수준이다.
[20.body.0.left.0.title] 무조건부 생성 1-NFE FID ↓
[20.body.0.left.0.items.1.sub] preconditioner 없음
[20.body.0.left.1.text] **Table 3** 32×32, FID-50K. EDM은 입출력 크기를 노이즈 수준에 맞춰 조정하는 preconditioner
[20.body.0.right.0.columns.0.label] MeanFlow 설정
[20.body.0.right.0.groups.0.rows.0.cells.0] 입력
[20.body.0.right.0.groups.0.rows.1.cells.0] 네트워크
[20.body.0.right.0.groups.0.rows.1.cells.2] U-Net, 약 55M
[20.body.0.right.0.groups.0.rows.2.cells.0] $r\neq t$ 비율
[20.body.0.right.0.groups.0.rows.4.cells.0] 가중치 지수 $p$
[20.notes.0] CIFAR-10에서는 결과가 다릅니다. iCT가 2.83으로 가장 낮고 MeanFlow는 2.92입니다. 다른 방법은 모두 EDM preconditioner를 쓰고 MeanFlow만 쓰지 않았습니다.
[20.notes.1] 오른쪽을 보시면 설정도 ImageNet과 많이 다릅니다. 두 시점이 다른 표본의 비율이 25%가 아니라 75%입니다. 앞에서 본 최적 비율이 다른 데이터에서도 그대로 통하는 값은 아니라는 뜻입니다.

## Slide 21 — 정리와 토론
[21.title] 정리와 토론
[21.message] 평균 속도의 정의와 항등식은 네트워크와 무관하지만, 실제 학습 목표와 설정에는 확인할 점이 남아 있다.
[21.body.0.groups.0.heading] 정리
[21.body.0.groups.0.items.0] 평균 속도의 정의를 미분하면 적분이 없는 관계식이 나온다
[21.body.0.groups.0.items.1] 시간 미분은 jvp 한 번. tangent를 다르게 넣으면 FID가 크게 나빠진다
[21.body.0.groups.0.items.2] ImageNet 256×256에서 1-NFE FID 3.43, CIFAR-10에서는 iCT보다 0.09 높다
[21.body.0.groups.1.heading] 토론
[21.body.0.groups.1.items.0] 정답 $u$는 네트워크와 무관하지만 Eq. 11의 목표에는 $u_\theta$의 미분이 들어 있다. 이것이 학습 안정성에 영향을 줄까?
[21.body.0.groups.1.items.1] XL/2+는 epoch과 CFG 설정을 함께 바꿨고, 설정 선택과 최종 평가에 모두 FID를 썼다. 무엇이 성능을 높였을까?
[21.body.0.groups.1.items.2.text] $p=1$이면 가중치가 $v_t$에 따라 달라진다. 이때도 $v$를 $v_t$로 바꿔도 될까?
[21.body.0.groups.1.items.3.text] CFG scale을 학습할 때 정한다. 생성할 때 scale을 바꾸려면 어떻게 해야 할까?
[21.notes.0] 정리하겠습니다. 평균 속도의 정의를 미분해 적분을 없앴고, 필요한 시간 미분은 jvp 한 번으로 구합니다. ImageNet에서는 앞선 one-step 모델보다 크게 좋았고 CIFAR-10에서는 iCT보다 조금 높았습니다.
[21.notes.1] 토론할 점은 네 가지입니다. 첫째, 저자들은 정답이 네트워크와 무관해서 학습이 안정적일 수 있다고 설명합니다. 하지만 실제 목표에는 네트워크 자신의 미분이 들어갑니다. 저자 일부가 참여한 후속 논문 Improved Mean Flows는 이 점을 문제로 들고 목표를 순간 속도에 대한 loss로 바꿨습니다.
[21.notes.2] 둘째, XL/2+는 epoch과 CFG 설정이 함께 바뀌어서 어느 쪽 효과인지 분리되지 않습니다. 설정을 고를 때와 최종 비교에 같은 FID를 쓴 점도 있습니다.
[21.notes.3] 셋째는 제 해석입니다. v를 v_t로 바꿔도 된다는 설명은 보통의 제곱 오차에서 성립합니다. 가중치가 표본의 오차에 따라 달라지면 최적해가 조건부 평균과 달라질 수 있습니다. 그런데 실험에서는 p가 1일 때 가장 좋았습니다.
[21.notes.4] 넷째, CFG scale이 학습할 때 고정됩니다. 생성할 때 조절하려면 다시 학습해야 합니다. 후속 논문은 scale을 네트워크 입력으로 넣는 방법을 씁니다.

## Slide 22 — 감사합니다
[22.title] 감사합니다
[22.links.1] 코드 · github.com/Gsunshine/meanflow (JAX)
[22.links.2] 후속 · Improved Mean Flows, arXiv:2512.02012
[22.notes.0] 들어 주셔서 감사합니다. 학습 목표에 네트워크의 미분이 들어가는 점에 대해 의견을 듣고 싶습니다.

