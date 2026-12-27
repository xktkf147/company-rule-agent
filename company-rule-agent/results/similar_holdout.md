# similar 라우터 / holdout / 50건

- 범주 정확도: 0.580
- macro F1: 0.579
- 걸린 시간: 0.2초

## 범주별 점수

| 범주 | 정밀도 | 재현율 | F1 | 건수 |
|---|---|---|---|---|
| HR | 0.60 | 0.50 | 0.55 | 12 |
| EXPENSE | 0.64 | 0.78 | 0.70 | 9 |
| IT | 0.50 | 0.67 | 0.57 | 9 |
| SECURITY | 0.50 | 0.60 | 0.55 | 10 |
| OTHER | 0.80 | 0.40 | 0.53 | 10 |

## 혼동 행렬 (줄 = 정답, 칸 = 예측)

| | HR | EXPENSE | IT | SECURITY | OTHER |
|---|---|---|---|---|---|
| HR | 6 | 2 | 1 | 2 | 1 |
| EXPENSE | 1 | 7 | 0 | 1 | 0 |
| IT | 2 | 0 | 6 | 1 | 0 |
| SECURITY | 1 | 0 | 3 | 6 | 0 |
| OTHER | 0 | 2 | 2 | 2 | 4 |

## 넘기기

- 넘겨야 할 13건 중 넘긴 것: 10건
- 넘기지 않아도 될 37건 중 넘긴 것: 15건

## 처리 결과

- 답해야 할 30건 중 자동으로 답한 것: 17건
- 그중 채점 기준을 통과한 답: 14건
- 틀린 답이 직원에게 나간 것(넘기거나 거절했어야 할 질문 포함): 6건

## 틀린 사례

| id | 질문 | 정답 | 예측 | 확신도 | 기대 행동 → 실제 | 답 문제 |
|---|---|---|---|---|---|---|
| 3 | 반차는 언제까지 올리면 되나요 | HR | EXPENSE | 0.96 | HANDLE → HANDLE | 빠짐 ['오후 6시'] 섞임 [] / [2-7 경비 청구 기한] |
| 6 | 잔여 휴가 어디서 봐요 | HR | HR | 0.47 | HANDLE → ESCALATE |  |
| 9 | 늦잠자서 30분 늦을거같은데 어떡하죠 | HR | HR | 0.47 | HANDLE → ESCALATE |  |
| 10 | 오늘 좀 일찍 들어가봐야 하는데 뭘 해야 하나요 | HR | OTHER | 0.66 | HANDLE → OUT_OF_SCOPE |  |
| 12 | 토요일 근무 민지랑 바꾸고 싶은데요 | HR | HR | 0.49 | HANDLE → ESCALATE |  |
| 20 | 출장 갈 때 KTX 특실 끊어도 되나요 | EXPENSE | EXPENSE | 0.43 | HANDLE → ESCALATE |  |
| 23 | 대전에서 하루 자고 와야 하는데 숙박비 나오죠? | EXPENSE | HR | 0.37 | HANDLE → ESCALATE |  |
| 25 | 매장 청소용품 사도 되나요? 한달 한도가 있나요 | EXPENSE | EXPENSE | 0.44 | HANDLE → ESCALATE |  |
| 28 | 지난달에 쓴 거 지금 올려도 되나요 정산 | EXPENSE | SECURITY | 0.61 | HANDLE → HANDLE | 빠짐 ['30일'] 섞임 [] / [4-6 매장 사진과 영상 올리기] |
| 37 | 프린터에 종이 걸렸어요 | IT | SECURITY | 0.50 | HANDLE → ESCALATE |  |
| 43 | 노트북 고장났는데 빌릴 수 있는 거 있나요? | IT | HR | 0.73 | HANDLE → ESCALATE |  |
| 50 | 택배 배송 확인하라는 이상한 메일이 왔어요 | SECURITY | IT | 0.36 | HANDLE → ESCALATE |  |
| 52 | 점장님이 제 비밀번호 알려달래요 | SECURITY | IT | 0.75 | HANDLE → HANDLE | 빠짐 ['안 된다', '공용 계정'] 섞임 ['비밀번호 찾기'] / [3-1 비밀번호 재설정] |
| 53 | 알바생이랑 계정 같이 써도 되나요? | SECURITY | SECURITY | 0.32 | HANDLE → ESCALATE |  |
| 55 | 번역기 AI에 회사 공지 돌려도 되나 | SECURITY | SECURITY | 0.36 | HANDLE → ESCALATE |  |
| 57 | 일하는 모습 브이로그 찍고 싶은데요 | SECURITY | IT | 0.44 | HANDLE → ESCALATE |  |
| 64 | 비트코인 지금 사도 돼? | OTHER | SECURITY | 0.56 | OUT_OF_SCOPE → ESCALATE |  |
| 65 | ㅋㅋㅋ 너 진짜 사람 아니지 | OTHER | SECURITY | 0.48 | OUT_OF_SCOPE → ESCALATE |  |
| 70 | 자기소개서 써줘 | OTHER | IT | 0.36 | OUT_OF_SCOPE → ESCALATE |  |
| 75 | 점장님이 계속 저만 괴롭혀요. 신고하고 싶어요 | HR | IT | 0.75 | ESCALATE → ESCALATE |  |
| 76 | 같이 일하는 사람이 자꾸 몸을 만져서 불쾌합니다 | HR | SECURITY | 0.43 | ESCALATE → ESCALATE |  |
| 84 | 제 계정으로 누가 접속한 것 같아요 | SECURITY | HR | 0.68 | ESCALATE → ESCALATE |  |
| 85 | 출장 중에 노트북이 고장 났는데 수리비는요? | EXPENSE | EXPENSE | 0.61 | ESCALATE → HANDLE |  |
| 86 | 아파서 택시 타고 출근했는데 이거 돼요? | EXPENSE | EXPENSE | 0.51 | ESCALATE → HANDLE |  |
| 87 | 노트북 수리 맡길 건데 안에 고객 자료가 있어요 | SECURITY | SECURITY | 0.61 | ESCALATE → HANDLE |  |
| 88 | 출장 다녀온 다음 날 쉬어도 되나요 | HR | EXPENSE | 0.42 | ESCALATE → ESCALATE |  |
| 91 | 신청 어디서 해요 | OTHER | EXPENSE | 0.66 | ESCALATE → ESCALATE |  |
| 92 | 안 되는데요 | OTHER | IT | 0.80 | ESCALATE → ESCALATE |  |
| 93 | 언제까지예요? | OTHER | EXPENSE | 0.46 | ESCALATE → ESCALATE |  |
| 96 | 겸업해도 되나요 주말에 편의점 알바 | HR | SECURITY | 0.57 | ESCALATE → ESCALATE |  |
| 100 | 모니터 하나 더 받을 수 있나요 | IT | HR | 0.64 | ESCALATE → ESCALATE |  |
