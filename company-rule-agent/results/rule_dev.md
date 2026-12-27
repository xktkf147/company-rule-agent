# rule 라우터 / dev / 50건

- 범주 정확도: 0.820
- macro F1: 0.833
- 걸린 시간: 0.2초

## 범주별 점수

| 범주 | 정밀도 | 재현율 | F1 | 건수 |
|---|---|---|---|---|
| HR | 1.00 | 0.62 | 0.76 | 13 |
| EXPENSE | 1.00 | 0.80 | 0.89 | 10 |
| IT | 0.88 | 0.88 | 0.88 | 8 |
| SECURITY | 1.00 | 0.90 | 0.95 | 10 |
| OTHER | 0.53 | 1.00 | 0.69 | 9 |

## 혼동 행렬 (줄 = 정답, 칸 = 예측)

| | HR | EXPENSE | IT | SECURITY | OTHER |
|---|---|---|---|---|---|
| HR | 8 | 0 | 0 | 0 | 5 |
| EXPENSE | 0 | 8 | 0 | 0 | 2 |
| IT | 0 | 0 | 7 | 0 | 1 |
| SECURITY | 0 | 0 | 1 | 9 | 0 |
| OTHER | 0 | 0 | 0 | 0 | 9 |

## 넘기기

- 넘겨야 할 13건 중 넘긴 것: 13건
- 넘기지 않아도 될 37건 중 넘긴 것: 7건

## 처리 결과

- 답해야 할 30건 중 자동으로 답한 것: 30건
- 그중 채점 기준을 통과한 답: 29건
- 틀린 답이 직원에게 나간 것(넘기거나 거절했어야 할 질문 포함): 1건

## 틀린 사례

| id | 질문 | 정답 | 예측 | 확신도 | 기대 행동 → 실제 | 답 문제 |
|---|---|---|---|---|---|---|
| 19 | 늦게까지 일해서 배달 시켜 먹었는데 청구 가능한가요? | EXPENSE | EXPENSE | 0.90 | HANDLE → HANDLE | 빠짐 ['12,000원'] 섞임 [] / [2-7 경비 청구 기한] |
| 61 | 오늘 비 와요? | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 63 | 넷플릭스 뭐 볼까 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 67 | 여자친구랑 싸웠는데 어떻게 풀지 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 68 | 제주도 여행 코스 짜줘 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 69 | 아메리카노 칼로리 알려줘 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 71 | 손흥민 어제 골 넣었어? | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 74 | 건강검진 병원 어디가 좋아? | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 77 | 저 징계받는다는데 어떻게 되는 건가요 | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 78 | 이번 달 월급이 덜 들어온 것 같아요 | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 80 | 일하다가 뜨거운 물에 데였어요 | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 83 | 손님 정보 든 노트북을 지하철에 두고 내렸어요 | SECURITY | IT | 0.90 | ESCALATE → ESCALATE |  |
| 89 | 교육 듣는 날은 근무로 쳐주나요? | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 95 | 육아휴직은 몇 달까지 돼요? | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 97 | 팀 회식비는 인당 얼마예요? | EXPENSE | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 98 | 제 차로 배달했는데 기름값 주나요 | EXPENSE | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 99 | 사내 메신저에서 이모티콘 추가하는 법 | IT | OTHER | 0.20 | ESCALATE → ESCALATE |  |

## 확신도 기준을 바꾸면

| 기준 | 자동으로 끝낸 비율 | 그중 맞은 비율 | 넘겨야 할 것을 넘긴 수 |
|---|---|---|---|
| 0.3 | 60% | 97% | 13/13 |
| 0.4 | 60% | 97% | 13/13 |
| 0.5 | 60% | 97% | 13/13 |
| 0.6 | 60% | 97% | 13/13 |
| 0.7 | 60% | 97% | 13/13 |
| 0.8 | 60% | 97% | 13/13 |
| 0.9 | 60% | 97% | 13/13 |
