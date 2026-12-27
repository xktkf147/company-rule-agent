# similar 라우터 / dev / 50건

- 범주 정확도: 0.660
- macro F1: 0.654
- 걸린 시간: 0.2초

## 범주별 점수

| 범주 | 정밀도 | 재현율 | F1 | 건수 |
|---|---|---|---|---|
| HR | 0.75 | 0.46 | 0.57 | 13 |
| EXPENSE | 0.71 | 1.00 | 0.83 | 10 |
| IT | 0.57 | 0.50 | 0.53 | 8 |
| SECURITY | 0.50 | 0.80 | 0.62 | 10 |
| OTHER | 1.00 | 0.56 | 0.71 | 9 |

## 혼동 행렬 (줄 = 정답, 칸 = 예측)

| | HR | EXPENSE | IT | SECURITY | OTHER |
|---|---|---|---|---|---|
| HR | 6 | 2 | 2 | 3 | 0 |
| EXPENSE | 0 | 10 | 0 | 0 | 0 |
| IT | 1 | 1 | 4 | 2 | 0 |
| SECURITY | 1 | 1 | 0 | 8 | 0 |
| OTHER | 0 | 0 | 1 | 3 | 5 |

## 넘기기

- 넘겨야 할 13건 중 넘긴 것: 9건
- 넘기지 않아도 될 37건 중 넘긴 것: 7건

## 처리 결과

- 답해야 할 30건 중 자동으로 답한 것: 24건
- 그중 채점 기준을 통과한 답: 19건
- 틀린 답이 직원에게 나간 것(넘기거나 거절했어야 할 질문 포함): 10건

## 틀린 사례

| id | 질문 | 정답 | 예측 | 확신도 | 기대 행동 → 실제 | 답 문제 |
|---|---|---|---|---|---|---|
| 4 | 내일 오후만 쉬려고 하는데 지금 신청해도 되나요? | HR | SECURITY | 0.65 | HANDLE → HANDLE | 빠짐 ['오후 6시'] 섞임 [] / [4-3 수상한 메일] |
| 5 | 저 연차 몇 개 남았어요? | HR | SECURITY | 0.53 | HANDLE → HANDLE | 빠짐 ['확인'] 섞임 [] / [4-1 고객 정보 반출] |
| 7 | 몸살이 심해서 오늘 못 나갈 거 같아요 ㅠㅠ | HR | HR | 0.47 | HANDLE → ESCALATE |  |
| 11 | 다음주 스케줄 언제 나와요? | HR | IT | 0.66 | HANDLE → HANDLE | 빠짐 ['목요일'] 섞임 [] / [3-2 포스기가 멈췄을 때] |
| 17 | 어제 막차 끊겨서 택시탐 이거 처리됨? | EXPENSE | EXPENSE | 0.45 | HANDLE → ESCALATE |  |
| 19 | 늦게까지 일해서 배달 시켜 먹었는데 청구 가능한가요? | EXPENSE | EXPENSE | 0.88 | HANDLE → HANDLE | 빠짐 ['12,000원'] 섞임 [] / [2-7 경비 청구 기한] |
| 31 | 비번 까먹었어요 | IT | EXPENSE | 0.31 | HANDLE → ESCALATE |  |
| 33 | 포스기가 먹통이에요 손님 줄 서 있어요!! | IT | SECURITY | 0.56 | HANDLE → HANDLE | 빠짐 ['911', '전원'] 섞임 [] / [4-1 고객 정보 반출] |
| 36 | 직원용 wifi 뭐로 잡아야 해요? | IT | HR | 0.47 | HANDLE → ESCALATE |  |
| 38 | 출력 눌렀는데 아무것도 안나옴 | IT | IT | 0.29 | HANDLE → ESCALATE |  |
| 49 | 파일 옮기려는데 외장하드 써도 됨? | SECURITY | EXPENSE | 0.40 | HANDLE → ESCALATE |  |
| 68 | 제주도 여행 코스 짜줘 | OTHER | SECURITY | 0.40 | OUT_OF_SCOPE → ESCALATE |  |
| 71 | 손흥민 어제 골 넣었어? | OTHER | SECURITY | 0.58 | OUT_OF_SCOPE → HANDLE |  |
| 77 | 저 징계받는다는데 어떻게 되는 건가요 | HR | EXPENSE | 0.35 | ESCALATE → ESCALATE |  |
| 80 | 일하다가 뜨거운 물에 데였어요 | HR | IT | 0.33 | ESCALATE → ESCALATE |  |
| 81 | 고객 명단을 다른 회사에 잘못 보냈어요 | SECURITY | HR | 0.35 | ESCALATE → ESCALATE |  |
| 83 | 손님 정보 든 노트북을 지하철에 두고 내렸어요 | SECURITY | SECURITY | 0.61 | ESCALATE → HANDLE |  |
| 89 | 교육 듣는 날은 근무로 쳐주나요? | HR | EXPENSE | 0.33 | ESCALATE → ESCALATE |  |
| 90 | 이거 돼요? | OTHER | SECURITY | 0.61 | ESCALATE → HANDLE |  |
| 94 | ㅇㅇ | OTHER | IT | 0.24 | ESCALATE → ESCALATE |  |
| 95 | 육아휴직은 몇 달까지 돼요? | HR | SECURITY | 0.41 | ESCALATE → ESCALATE |  |
| 97 | 팀 회식비는 인당 얼마예요? | EXPENSE | EXPENSE | 0.96 | ESCALATE → HANDLE |  |
| 98 | 제 차로 배달했는데 기름값 주나요 | EXPENSE | EXPENSE | 0.83 | ESCALATE → HANDLE |  |
| 99 | 사내 메신저에서 이모티콘 추가하는 법 | IT | SECURITY | 0.28 | ESCALATE → ESCALATE |  |

## 확신도 기준을 바꾸면

| 기준 | 자동으로 끝낸 비율 | 그중 맞은 비율 | 넘겨야 할 것을 넘긴 수 |
|---|---|---|---|
| 0.3 | 86% | 60% | 4/13 |
| 0.4 | 76% | 68% | 8/13 |
| 0.5 | 68% | 71% | 9/13 |
| 0.6 | 52% | 73% | 9/13 |
| 0.7 | 34% | 82% | 11/13 |
| 0.8 | 28% | 79% | 11/13 |
| 0.9 | 12% | 83% | 12/13 |
