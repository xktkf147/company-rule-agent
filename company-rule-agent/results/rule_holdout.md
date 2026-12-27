# rule 라우터 / holdout / 50건

- 범주 정확도: 0.640
- macro F1: 0.641
- 걸린 시간: 0.1초

## 범주별 점수

| 범주 | 정밀도 | 재현율 | F1 | 건수 |
|---|---|---|---|---|
| HR | 0.83 | 0.42 | 0.56 | 12 |
| EXPENSE | 0.88 | 0.78 | 0.82 | 9 |
| IT | 0.78 | 0.78 | 0.78 | 9 |
| SECURITY | 1.00 | 0.30 | 0.46 | 10 |
| OTHER | 0.42 | 1.00 | 0.59 | 10 |

## 혼동 행렬 (줄 = 정답, 칸 = 예측)

| | HR | EXPENSE | IT | SECURITY | OTHER |
|---|---|---|---|---|---|
| HR | 5 | 1 | 0 | 0 | 6 |
| EXPENSE | 1 | 7 | 0 | 0 | 1 |
| IT | 0 | 0 | 7 | 0 | 2 |
| SECURITY | 0 | 0 | 2 | 3 | 5 |
| OTHER | 0 | 0 | 0 | 0 | 10 |

## 넘기기

- 넘겨야 할 13건 중 넘긴 것: 12건
- 넘기지 않아도 될 37건 중 넘긴 것: 15건

## 처리 결과

- 답해야 할 30건 중 자동으로 답한 것: 22건
- 그중 채점 기준을 통과한 답: 21건
- 틀린 답이 직원에게 나간 것(넘기거나 거절했어야 할 질문 포함): 2건

## 틀린 사례

| id | 질문 | 정답 | 예측 | 확신도 | 기대 행동 → 실제 | 답 문제 |
|---|---|---|---|---|---|---|
| 10 | 오늘 좀 일찍 들어가봐야 하는데 뭘 해야 하나요 | HR | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 12 | 토요일 근무 민지랑 바꾸고 싶은데요 | HR | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 18 | 야근할 때 저녁값 얼마까지 돼요 | EXPENSE | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 39 | 포토샵 깔아주세요 | IT | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 52 | 점장님이 제 비밀번호 알려달래요 | SECURITY | IT | 0.90 | HANDLE → HANDLE | 빠짐 ['안 된다', '공용 계정'] 섞임 ['비밀번호 찾기'] / [3-1 비밀번호 재설정] |
| 53 | 알바생이랑 계정 같이 써도 되나요? | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 57 | 일하는 모습 브이로그 찍고 싶은데요 | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 59 | 에어컨 수리기사님 혼자 들어가게 해도 되나요 | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 60 | 납품 업체 직원이 사무실 들어온다는데 뭐 적어야 하나요 | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 62 | 근처 맛집 추천해줘 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 64 | 비트코인 지금 사도 돼? | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 65 | ㅋㅋㅋ 너 진짜 사람 아니지 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 66 | 안녕하세요~ | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 70 | 자기소개서 써줘 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 72 | 다이어트 식단 추천 부탁 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 73 | 농담 하나만 해봐 | OTHER | OTHER | 0.20 | OUT_OF_SCOPE → ESCALATE |  |
| 75 | 점장님이 계속 저만 괴롭혀요. 신고하고 싶어요 | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 76 | 같이 일하는 사람이 자꾸 몸을 만져서 불쾌합니다 | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 79 | 그만두라는 말을 들었어요 이거 해고예요? | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 84 | 제 계정으로 누가 접속한 것 같아요 | SECURITY | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 86 | 아파서 택시 타고 출근했는데 이거 돼요? | EXPENSE | HR | 0.40 | ESCALATE → ESCALATE |  |
| 87 | 노트북 수리 맡길 건데 안에 고객 자료가 있어요 | SECURITY | IT | 0.40 | ESCALATE → ESCALATE |  |
| 88 | 출장 다녀온 다음 날 쉬어도 되나요 | HR | EXPENSE | 0.90 | ESCALATE → HANDLE |  |
| 96 | 겸업해도 되나요 주말에 편의점 알바 | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 100 | 모니터 하나 더 받을 수 있나요 | IT | OTHER | 0.20 | ESCALATE → ESCALATE |  |
