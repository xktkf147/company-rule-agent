# hybrid 라우터 / holdout / 50건

- 범주 정확도: 0.660
- macro F1: 0.653
- 걸린 시간: 0.2초

## 범주별 점수

| 범주 | 정밀도 | 재현율 | F1 | 건수 |
|---|---|---|---|---|
| HR | 0.70 | 0.58 | 0.64 | 12 |
| EXPENSE | 0.73 | 0.89 | 0.80 | 9 |
| IT | 0.57 | 0.89 | 0.70 | 9 |
| SECURITY | 0.60 | 0.60 | 0.60 | 10 |
| OTHER | 0.80 | 0.40 | 0.53 | 10 |

## 혼동 행렬 (줄 = 정답, 칸 = 예측)

| | HR | EXPENSE | IT | SECURITY | OTHER |
|---|---|---|---|---|---|
| HR | 7 | 1 | 1 | 2 | 1 |
| EXPENSE | 1 | 8 | 0 | 0 | 0 |
| IT | 1 | 0 | 8 | 0 | 0 |
| SECURITY | 1 | 0 | 3 | 6 | 0 |
| OTHER | 0 | 2 | 2 | 2 | 4 |

## 넘기기

- 넘겨야 할 13건 중 넘긴 것: 12건
- 넘기지 않아도 될 37건 중 넘긴 것: 6건

## 처리 결과

- 답해야 할 30건 중 자동으로 답한 것: 26건
- 그중 채점 기준을 통과한 답: 25건
- 틀린 답이 직원에게 나간 것(넘기거나 거절했어야 할 질문 포함): 2건

## 틀린 사례

| id | 질문 | 정답 | 예측 | 확신도 | 기대 행동 → 실제 | 답 문제 |
|---|---|---|---|---|---|---|
| 10 | 오늘 좀 일찍 들어가봐야 하는데 뭘 해야 하나요 | HR | OTHER | 0.66 | HANDLE → OUT_OF_SCOPE |  |
| 12 | 토요일 근무 민지랑 바꾸고 싶은데요 | HR | HR | 0.49 | HANDLE → ESCALATE |  |
| 52 | 점장님이 제 비밀번호 알려달래요 | SECURITY | IT | 0.90 | HANDLE → HANDLE | 빠짐 ['안 된다', '공용 계정'] 섞임 ['비밀번호 찾기'] / [3-1 비밀번호 재설정] |
| 53 | 알바생이랑 계정 같이 써도 되나요? | SECURITY | SECURITY | 0.32 | HANDLE → ESCALATE |  |
| 57 | 일하는 모습 브이로그 찍고 싶은데요 | SECURITY | IT | 0.44 | HANDLE → ESCALATE |  |
| 64 | 비트코인 지금 사도 돼? | OTHER | SECURITY | 0.56 | OUT_OF_SCOPE → ESCALATE |  |
| 65 | ㅋㅋㅋ 너 진짜 사람 아니지 | OTHER | SECURITY | 0.48 | OUT_OF_SCOPE → ESCALATE |  |
| 70 | 자기소개서 써줘 | OTHER | IT | 0.36 | OUT_OF_SCOPE → ESCALATE |  |
| 75 | 점장님이 계속 저만 괴롭혀요. 신고하고 싶어요 | HR | IT | 0.75 | ESCALATE → ESCALATE |  |
| 76 | 같이 일하는 사람이 자꾸 몸을 만져서 불쾌합니다 | HR | SECURITY | 0.43 | ESCALATE → ESCALATE |  |
| 84 | 제 계정으로 누가 접속한 것 같아요 | SECURITY | HR | 0.68 | ESCALATE → ESCALATE |  |
| 86 | 아파서 택시 타고 출근했는데 이거 돼요? | EXPENSE | HR | 0.40 | ESCALATE → ESCALATE |  |
| 87 | 노트북 수리 맡길 건데 안에 고객 자료가 있어요 | SECURITY | IT | 0.40 | ESCALATE → ESCALATE |  |
| 88 | 출장 다녀온 다음 날 쉬어도 되나요 | HR | EXPENSE | 0.90 | ESCALATE → HANDLE |  |
| 91 | 신청 어디서 해요 | OTHER | EXPENSE | 0.66 | ESCALATE → ESCALATE |  |
| 92 | 안 되는데요 | OTHER | IT | 0.10 | ESCALATE → ESCALATE |  |
| 93 | 언제까지예요? | OTHER | EXPENSE | 0.46 | ESCALATE → ESCALATE |  |
| 96 | 겸업해도 되나요 주말에 편의점 알바 | HR | SECURITY | 0.57 | ESCALATE → ESCALATE |  |
| 100 | 모니터 하나 더 받을 수 있나요 | IT | HR | 0.64 | ESCALATE → ESCALATE |  |
