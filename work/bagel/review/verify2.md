[W1] must · 슬라이드 2(message, body.lead, notes[2]) 및 20(notes[1]) · 이해와 생성이 모두 일찍 최고 점수의 85%에 닿는다고 조건 없이 서술 · Sec. 6·Fig. 7(b)(13쪽): 0.68T에 85%에 닿는 것은 `+ Rewriter` 조건뿐이며, `Original`은 ~3T까지 42–44에 머물다 CT 이후 63–67로 상승 · “이해와 생성(+rewriter)은 일찍 최고 점수의 85%에 닿고”로 조건 명시.

[W2] must · 슬라이드 7(body.right Fig. 3 alt) · 8,000–10,000 확대 구간의 MSE를 “Dense 약 0.59, MoE 약 0.56, MoT 약 0.555”로 기재 · Fig. 3(6쪽) 확대 패널: Dense는 ~0.606에서 시작해 10,000 step에서도 ~0.597로 0.59에 닿지 않으며(약 0.60), MoE는 ~0.563→0.556, MoT는 ~0.557→0.551 · “MSE는 Dense 약 0.60(10K 기준 ~0.597), MoE 약 0.56(~0.556), MoT 약 0.55(~0.551)”.

[W3] must · 슬라이드 12(toggle und text, notes[1]) · “세로축이 45부터라 상승 폭이 커 보인다” · Fig. 7(a)(13쪽): 가장 낮은 눈금 라벨이 45일 뿐 축 바닥과 0T 부근 첫 점은 45 아래(약 43.3)로, 같은 슬라이드 `alt`(“0T에서 약 43”)와도 모순 · “세로축이 0이 아니라 약 43(눈금 45–54)부터 시작해 상승 폭이 커 보인다”.

[W4] must · 슬라이드 12(toggle edit alt·notes[3], intel alt) 및 13(left alt·notes[1]) · GEdit에서 VAE+ViT와 VAE가 “거의 겹치며 / 처음부터 끝까지 거의 겹친다”, 85% 지점 “약 5.8”, IntelligentBench “3T 전 15 아래에 머물다” · Fig. 7(c)(13쪽): 1–2.5T에 약 0.4–0.5, 4–5T에 약 0.3 간격이 있고 2.6–3.5T 부근만 근접하며 85% 지점은 ~5.6–5.7. Fig. 7(d)(13쪽): VAE+ViT는 ~2.4T에 ~16으로 15를 소폭 넘음 · “두 곡선 차이가 작다(중·후반 소폭 격차)”, “85% 지점(약 5.7)”, “3T 전 15 안팎에 머물다”.

[W5] must · 슬라이드 13(notes[1]) · “지능형 편집은 3조 토큰 뒤 VAE+ViT만 오르고 VAE는 26 근처에 머뭅니다” · Fig. 7(d)(13쪽): VAE 점선도 3T 직후 ~12(2.7T)에서 ~27(3.4T)로 함께 상승한 뒤 26 부근에 정체되고, VAE+ViT만 44 부근까지 계속 상승 · “3조 토큰 뒤 두 조건 모두 오르지만 VAE는 26 근처에서 멈추고 VAE+ViT만 약 44까지 계속 오릅니다”.

[W6] must · 슬라이드 21(cards[2].text) · “지표가 급변을 만들 수 있다는 반론(Schaeffer et al.)을 저자도 p. 14에서 언급” · Sec. 6(14쪽)·참고문헌(25–30쪽): 저자는 Schaeffer et al.을 인용하지 않았고, 비선형 지표가 “spurious signs of emergence”를 만들 가능성을 “albeit unlikely”라 덧붙여 언급했을 뿐 · “지표가 급변처럼 보이게 만들 수 있다는 반론(Schaeffer et al.)이 있으며, 저자도 p. 14에서 유사한 가능성을 언급(직접 인용은 없음)”.

[W7] should · 슬라이드 5(beats[3].text) · “층마다 두 expert의 QKV를 함께 계산” · Sec. 2.4·Fig. 2(4–6쪽): 두 expert가 별도 가중치로 각자의 Q·K·V를 만들고 self-attention 연산만 공유(대본 [3]은 정확; 화면 문구는 QKV 가중치 공유로 오독 가능) · “층마다 두 expert가 만든 QKV로 self-attention을 공유”.

[W8] should · 슬라이드 6(body.left VAE 둘째 항목) · “timestep embedding을 VAE 토큰의 첫 hidden state에 더함” · Sec. 2.2(5쪽): “initial hidden states of VAE tokens”(모든 VAE 토큰의 초기 입력 hidden state; “첫”은 첫 번째 토큰으로 오독 가능) · “timestep embedding을 VAE 토큰의 초기 hidden state에 더함”.

[W9] should · 슬라이드 10(body.left caption) · “loss는 CE : MSE = 0.25 : 1” · Table 3(10쪽): Alignment는 `-`(이미지 캡셔닝 CE만)이고 `0.25 : 1`은 PT·CT·SFT만 해당 · “PT·CT·SFT의 loss는 CE : MSE = 0.25 : 1”.

[W10] should · 슬라이드 11(body.right process, cite) · Table 14를 인용하면서 Sec. 5 요약 기준만 적고, GPT-4o 버전과 Table 14의 0–2점 핵심 기준 누락 · Sec. 5(12쪽)·Table 14(37쪽): 채점 모델은 `gpt-4o-2024-11-20`이며, 완결성·주요 시각 오류 없음 및 참조 GT 이미지 대비 품질 비교로 1점(열세)과 2점(유사·우세)을 구분 · “GPT-4o(`gpt-4o-2024-11-20`)가 요청 충족·완결성·오류 여부와 참조 이미지 대비 품질로 0–2점 채점”.

[W11] should · 슬라이드 12(toggle gen text) 및 21(cards[0].text) · GenEval Original 수치(“42–44 → 63–67”)와 상승 서술에 화면상 곡선 읽기 표시 누락(12번은 0T→0.4T 초기 상승 생략) · Fig. 7(b)(13쪽): 본문에 수치 미기재(곡선 판독), 0T 0 부근에서 ~0.4T에 42로 오른 뒤 ~3T까지 42–44 유지 · 12번 “Original은 0.4–3T에 42–44에 머물다 63–67로 상승(곡선 읽기)”, 21번 “GenEval Original도 오른다(곡선 읽기)”.

[W12] should · 슬라이드 14(toggle c25.alt, reveals, c35.text) · (1) 2.5T 가운 alt가 “원래 옷과 다른 무늬”라 서술 (2) mediaCaption·c15.alt·notes[0]은 3열 배치(위 입력·아래 출력)인데 reveals·c35.text는 “행마다 / 세 행 모두”로 표기 불일치 · Fig. 9(15쪽): 2.5T 가운은 이미 유사한 세로 줄무늬가 나타나며 입력과 다른 점은 민소매·핏(무늬까지 다른 것은 1.5T) · c25.alt “뒷모습, 세로 줄무늬는 닮았으나 민소매 원피스 형태”, reveals·c35.text의 “행”을 “사례(열)”로 통일.

[W13] should · 슬라이드 19(message, bullets[0]) · (1) bullets[0]이 “반사실 장면”의 출처를 `(Sec. 7.6)`으로 표기 (2) message가 실패 주체를 BAGEL만으로 축소 · Sec. 7.6(23쪽)·Fig. 17 캡션(33쪽): `counterfactual scenes`는 Fig. 17 캡션에만 있으며, Sec. 7.6은 BAGEL·Gemini 2.0 등 대부분 모델의 공통 한계로 서술 · 출처를 `(Sec. 7.6, Fig. 17)`로 고치고 message를 “BAGEL과 비교 모델(Gemini 2.0 등)은 …”으로 수정.

[W14] should · 슬라이드 21(cards[3].text, notes[3]) · “학습 중 이미지마다 토큰 세 벌” · Sec. 2.3(5쪽): interleaved 생성 학습에 한정된 구성(쌍 데이터 이해·생성 전체에 일반화 불가) · “interleaved 생성 학습에서 이미지마다 토큰 세 벌”.

[W15] should · meta.figures(장부) · 9·11번에 인용된 Table 11–14가 누락되었고, 두 슬라이드에 쓰인 Fig. 7(12·13)·Table 8(16·17)·Fig. 15(5·6)에 한 번호만 기재(Fig. 5·6·8·10·11·16 및 Table 2의 cut 사유는 원문과 일치) · deck.json 5·6·9·11·12·13·16·17번 · Table 11–14 추가 및 복수 사용 슬라이드 병기.

확인됨: 1, 3, 4, 8, 9, 15, 16, 17, 18, 22
(검산·대조 완료: 10번 Table 3 interleaved 합 0%/25%/45%/60%·+20%p, 12번 85% 도달점 0.18T/0.68T/2.64T/3.61T·음영 경계 약 3T(실제 ~2.9T)·VAE 약 26, 13번 16%·약 17점, 15번 Table 4·5 수치·굵게 및 Janus-Pro 대비 +14.3/+17.2(본문 17.1), 16번 Table 7·8 수치·굵게 및 GEdit 0.18/0.36·IntelligentBench 30점·응답 수, 17번 +10.4/+0.18·KRIS LP −4.42·Fig. 13(b) 서랍 2칸 열림 판독, 18번 Fig. 14 `$x$도`·6장, 19번 Fig. 17 열 순서 및 병 교환 GPT-4o 단독 성공, 21번 Table 3 2.5T vs Fig. 7 약 3T·CT 동시 변경·GPT-4o 채점자 겸 비교 모델 전제.)
