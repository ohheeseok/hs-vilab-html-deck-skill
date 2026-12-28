[V1] must · 슬라이드 14 · "PT 2.5T 소모 후 CT 진입 · CT 약 2.6T 추가. 아래 공통 축에 Table 3 기준 경계를 표시" · Table 3(p. 10)은 PT 2.5T·CT 약 2.6T지만, Fig. 7의 짙은 음영(CT 구간)과 §6 본문(p. 13 "resolution increase at 3T tokens", p. 14 "after 3.0T")은 CT 전환을 약 3.0T에 둠. 2.5T 경계를 그리면 Fig. 7(c)의 밝은 PT 영역에 있는 2.64T가 CT 안으로 뒤바뀜 · "Table 3은 PT 2.5T·CT 약 2.6T이나 Fig. 7 음영과 §6 본문은 고해상도 CT 전환을 약 3T로 표기하므로 두 기준을 함께 표시"

[V2] must · 슬라이드 14 · "85% 도달 · VLM 6개 평균 0.18T · GenEval 0.68T · GEdit 2.64T · IntelligentBench 3.61T" · Fig. 7(b)(p. 13)의 0.68T는 `+ Rewritter` 곡선 기준이며 `Original` 곡선은 0.3T–2.9T 동안 42–44에 머물다 약 3T(CT) 이후 63–67로 상승. Fig. 7(c,d)의 2.64T·3.61T는 `VAE+ViT` 곡선 기준 · "GenEval 0.68T(+ Rewriter; Original은 3T 이후 상승), GEdit 2.64T·IntelligentBench 3.61T(모두 VAE+ViT 기준)로 곡선 조건을 명시"

[V3] must · 슬라이드 14 · "후반 15 → 45 · 16%의 상대 하락률·절대 차이 구분 및 VAE-only 비교의 학습·제거 절차는 §6과 캡션만으로 확인 필요" · §6(p. 13)에 절대·상대 구분과 ViT 제거 절차(추론 시 마스킹 vs 재학습)는 미명시. 다만 Fig. 7(d) 곡선상 4.5–5T에서 `VAE+ViT`(약 44)와 `VAE`(약 26–27) 차이는 약 17점으로 100점 척도 절대 차이에 가까우며, `15 → 45`도 약 15.5(2.5T)→11.5(2.8T)→44(4.5–5T)의 반올림 서술임 · "'확인 필요'를 지우고 '논문에 16%의 절대·상대 구분과 ViT 제거 절차 미명시(Fig. 7(d) 곡선 격차는 4.5–5T 기준 약 17점); 15→45는 곡선상 약 15→44의 저자 요약'"

[V4] must · 슬라이드 8 · message의 "생성 expert 전체를 복제한 MoT" · §2.4(p. 6)는 Qwen2.5 LLM의 모든 학습 가능 파라미터를 복제해 생성 expert를 구성한다고 서술(`on-slide facts`는 정확) · "Qwen2.5의 학습 가능 파라미터 전체를 복제해 생성 expert를 만든 MoT가 최종 생성 MSE를 가장 낮게 기록했습니다"

[V5] must · 슬라이드 15 · "Fig. 8 캡션의 thinking·rewriter 조건은 확인 필요" · Fig. 8 캡션 및 §6(p. 14)에 thinking·rewriter 사용 여부 없음 · "논문(Fig. 8 캡션·§6)에 thinking·rewriter 사용 여부 미명시"

[V6] must · 슬라이드 16 · "Fig. 9 캡션의 thinking·rewriter 조건은 확인 필요" · Fig. 9 캡션 및 §6(pp. 14–15)에 thinking·rewriter 사용 여부 없음 · "논문(Fig. 9 캡션·§6)에 thinking·rewriter 사용 여부 미명시"

[V7] must · 슬라이드 22 · "[코드](https://github.com/ByteDance-Seed/Bagel)" · 논문 본문·p. 1·참고문헌 전체에서 해당 GitHub URL 없음(p. 1에는 arXiv ID와 `https://bagel-ai.org/`만 기재) · 코드 링크를 제거하거나 논문 외 외부 확인 링크임을 명시

[V8] should · 슬라이드 2 · "이해와 생성이 먼저 정체 구간에 접어들고", "기여 3개 — ① 두 expert와 층별 공유 self-attention을 갖춘 MoT" · §6(p. 13)은 85% 도달로 "saturate relatively early"라 해석하지만, Fig. 7(a)는 y축이 45부터 시작해 0.18T 이후에도 45→약 53으로 계속 상승하고 Fig. 7(b) `Original`은 3T에서 급등. 또한 §2.4(p. 6)는 MoT 구조가 기존 연구 [40, 66]에서 채택된 방식임을 명시 · "저자 기준 최고치의 85%에 이해와 생성(+Rewriter)이 먼저 도달하고 지능형 편집은 더 늦게 크게 개선됩니다"; 기여 ①은 "기존 MoT [40, 66] 구조를 채택한 2-expert·층별 공유 attention 설계"

[V9] should · 슬라이드 5 · Beat 2 "이해할 이미지의 SigLIP2 ViT 토큰", Beat 5 "앞 이미지의 clean VAE·ViT로 가는 연결만 강조" · §2.3(p. 5)·Fig. 15(a)(p. 31)에서 ViT 토큰은 interleaved 생성의 앞 이미지에도 준비되며, 후속 토큰은 앞선 텍스트 토큰과 자기 split 내부(텍스트 causal·시각 bidirectional)도 참조하고 앞 이미지의 clean VAE·ViT 자체도 같은 이미지의 noised VAE를 차단 · Beat 2를 "앞 이미지의 의미 정보를 담는 SigLIP2 ViT 토큰"으로, Beat 5를 "앞 이미지 토큰 중 clean VAE·ViT(및 앞선 텍스트) 참조를 허용하고 noised VAE는 차단"으로 수정

[V10] should · 슬라이드 6 · "공통 backbone · Qwen2.5 decoder-only 초기화" · §2.4(p. 6)의 MoT는 Qwen2.5 가중치를 복제해 별도 생성 expert를 두므로 backbone 가중치를 공유하지 않고 초기화 구조와 층별 self-attention 연산만 공유 · "초기화 구조 · Qwen2.5 decoder-only 기반 두 expert(가중치 분리, 층별 self-attention 공유)"

[V11] should · 슬라이드 7 · "이미지마다 세 벌", "interleaved inference용 CFG drop 확률은 text 0.1 / ViT 0.5 / clean VAE 0.1" · 세 벌 구성은 §2.3(p. 5)·Fig. 15(a)(p. 31)의 학습 시 interleaved 이미지–텍스트 생성 기준이며, Fig. 15(b)의 multi-image·video는 noisy VAE만 사용. CFG용 무작위 drop도 추론 시가 아니라 학습 중 적용 · "학습 시 interleaved 이미지–텍스트 생성의 각 이미지마다 세 벌", "interleaved inference CFG를 위해 학습 중 text 0.1 / ViT 0.5 / clean VAE 0.1 확률로 drop"

[V12] should · 슬라이드 16 · "가운 뒷면은 입력에서 보이지 않는 시점을 그리는 요청… 3.5T 전에는 입력과 유사한 출력이 잦고" · Fig. 9(p. 15) 5번째 행(가운)은 뜨개·스무디 행과 달리 1.5T·2.5T에서도 이미 뒷모습을 시도하되 원 의상의 긴 소매·줄무늬를 유지하지 못하며, 3.5T 이후 원 의상과 일치 · "뜨개·스무디는 3.5T 전 입력 복사가 두드러지고, 가운 행은 1.5T–2.5T에서도 뒷모습을 시도하나 3.5T 이후 원 의상 일관성이 맞음"

[V13] should · 슬라이드 19 · "하위 지표 사례 · RISEBench Logical 1.2 → 1.2 · KRIS-Bench Logical Reasoning 52.54 → 48.12, −4.42점" · §7.4(p. 19)·Table 9(p. 31)·Table 10(p. 34)에서 두 벤치마크 전체(Overall) 점수는 각각 `6.1 → 11.9(+5.8)`, `56.21 → 60.18(+3.97)`로 상승. 하위 지표 예외만 제시하면 전체 경향이 왜곡됨 · "전체 점수는 상승(RISEBench Overall 6.1→11.9, KRIS-Bench Overall 56.21→60.18)했으나 논리 하위 지표는 정체·하락(Logical 1.2→1.2, LP 52.54→48.12)"

[V14] should · 슬라이드 20 · message의 "BAGEL과 Gemini 2.0이 복잡한 요청에서 어려움을 보이고" vs `block`의 "BAGEL·GPT-4o 결과와 편집 입력" · Fig. 17(p. 33)은 GPT-4o·Gemini 2.0·Doubao·BAGEL 4모델 비교이며, Gemini 2.0을 크롭에서 빼면 시각 근거와 메시지가 어긋남 · 크롭에 Gemini 2.0을 포함하거나 message를 "화면의 BAGEL·GPT-4o 비교(§7.6은 Gemini 2.0도 유사한 한계를 보고)"로 수정

[V15] should · 슬라이드 21 · 정리의 "이해·생성 → 일반 편집 → 지능형 편집 순으로 85% 도달", 근거 ①의 CT 변경 목록, 장부의 `Table 3·8·11–14 — use: 21` · GenEval 0.68T는 `+ Rewriter` 조건(Fig. 7(b), p. 13), Table 3(p. 10)의 PT→CT에는 `diffusion timestep shift 1.0→4.0` 변경도 포함, 슬라이드 21은 `assets: none`이라 장부 `use: 21`과 불일치 · 정리에 `생성(+Rewriter)` 조건을 넣고, 근거 ①에 timestep shift와 2.5T/3T 경계 차이를 추가하며 장부에서 `21`을 인용 표시로 구분

확인됨: 1, 3, 4, 9, 10, 11, 12, 13, 17, 18
