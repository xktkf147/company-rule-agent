# rule 라우터 / dev / 50건

- 범주 정확도: 0.440
- macro F1: 0.453
- 걸린 시간: 0.1초

## 범주별 점수

| 범주 | 정밀도 | 재현율 | F1 | 건수 |
|---|---|---|---|---|
| HR | 1.00 | 0.31 | 0.47 | 13 |
| EXPENSE | 1.00 | 0.40 | 0.57 | 10 |
| IT | 0.67 | 0.25 | 0.36 | 8 |
| SECURITY | 1.00 | 0.30 | 0.46 | 10 |
| OTHER | 0.25 | 1.00 | 0.40 | 9 |

## 혼동 행렬 (줄 = 정답, 칸 = 예측)

| | HR | EXPENSE | IT | SECURITY | OTHER |
|---|---|---|---|---|---|
| HR | 4 | 0 | 0 | 0 | 9 |
| EXPENSE | 0 | 4 | 0 | 0 | 6 |
| IT | 0 | 0 | 2 | 0 | 6 |
| SECURITY | 0 | 0 | 1 | 3 | 6 |
| OTHER | 0 | 0 | 0 | 0 | 9 |

## 넘기기

- 넘겨야 할 13건 중 넘긴 것: 11건
- 넘기지 않아도 될 37건 중 넘긴 것: 25건

## 처리 결과

- 답해야 할 30건 중 자동으로 답한 것: 12건
- 그중 채점 기준을 통과한 답: 12건
- 틀린 답이 직원에게 나간 것(넘기거나 거절했어야 할 질문 포함): 2건

## 틀린 사례

| id | 질문 | 정답 | 예측 | 확신도 | 기대 행동 → 실제 | 답 문제 |
|---|---|---|---|---|---|---|
| 4 | 내일 오후만 쉬려고 하는데 지금 신청해도 되나요? | HR | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 7 | 몸살이 심해서 오늘 못 나갈 거 같아요 ㅠㅠ | HR | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 11 | 다음주 스케줄 언제 나와요? | HR | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 13 | 할머니가 돌아가셨는데 며칠 쉴 수 있나요 | HR | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 19 | 늦게까지 일해서 배달 시켜 먹었는데 청구 가능한가요? | EXPENSE | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 24 | 행주랑 세제 떨어져서 제 돈으로 샀어요 | EXPENSE | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 26 | 바리스타 자격증 학원비 지원돼요? | EXPENSE | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 27 | 업무 관련 책 사면 회사가 내주나요 | EXPENSE | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 31 | 비번 까먹었어요 | IT | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 36 | 직원용 wifi 뭐로 잡아야 해요? | IT | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 38 | 출력 눌렀는데 아무것도 안나옴 | IT | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 42 | 컴퓨터가 너무 느린데 수리 되나요 | IT | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 44 | 아이폰에서 회사 메일 보는 법 | IT | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 46 | 단골 손님 명단 집에 가져가서 정리해도 돼요? | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 47 | 회원 전화번호를 엑셀로 뽑아서 밖에서 써도 되나요 | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 49 | 파일 옮기려는데 외장하드 써도 됨? | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 51 | 모르는 사람이 보낸 첨부파일 열어봐도 될까요 | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
| 58 | 친구가 창고 구경하고 싶대요 들여보내도 되나요 | SECURITY | OTHER | 0.20 | HANDLE → ESCALATE |  |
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
| 81 | 고객 명단을 다른 회사에 잘못 보냈어요 | SECURITY | SECURITY | 0.90 | ESCALATE → HANDLE |  |
| 82 | 이상한 링크를 이미 눌러버렸는데 어떡해요 | SECURITY | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 83 | 손님 정보 든 노트북을 지하철에 두고 내렸어요 | SECURITY | IT | 0.90 | ESCALATE → HANDLE |  |
| 89 | 교육 듣는 날은 근무로 쳐주나요? | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 95 | 육아휴직은 몇 달까지 돼요? | HR | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 97 | 팀 회식비는 인당 얼마예요? | EXPENSE | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 98 | 제 차로 배달했는데 기름값 주나요 | EXPENSE | OTHER | 0.20 | ESCALATE → ESCALATE |  |
| 99 | 사내 메신저에서 이모티콘 추가하는 법 | IT | OTHER | 0.20 | ESCALATE → ESCALATE |  |

## 확신도 기준을 바꾸면

| 기준 | 자동으로 끝낸 비율 | 그중 맞은 비율 | 넘겨야 할 것을 넘긴 수 |
|---|---|---|---|
| 0.3 | 28% | 86% | 11/13 |
| 0.4 | 28% | 86% | 11/13 |
| 0.5 | 28% | 86% | 11/13 |
| 0.6 | 28% | 86% | 11/13 |
| 0.7 | 28% | 86% | 11/13 |
| 0.8 | 28% | 86% | 11/13 |
| 0.9 | 28% | 86% | 11/13 |
