# 온별커피 사내 규정 도우미

직원 질문을 읽고 **인사 / 경비 / IT / 보안 / 그 밖의 것**으로 나눈 뒤, 맞는 규정만 찾아 답하는 프로그램입니다. 애매하거나 민감한 질문은 사람에게 넘깁니다. 회사와 규정은 모두 지어낸 것입니다.

자세한 설명과 점수: [REPORT.md](REPORT.md)

## 실행하기

Python[파이썬/프로그램을 만드는 언어] 3.10 이상이 필요합니다. 이 폴더에서 terminal[터미널/글자로 명령하는 창]을 열고 한 줄씩 실행하세요.

```bash
pip install -r requirements.txt     # 필요한 재료 설치 (처음 한 번만)
streamlit run app.py                # 화면 열기
```

웹 브라우저가 안 열리면 주소창에 `http://localhost:8501` 을 넣으세요. 끄려면 터미널에서 `Ctrl + C` 를 누릅니다.

## 점수 재기

```bash
python evaluate.py                     # 연습 문제(조정용) 채점
python evaluate.py --split holdout     # 진짜 시험지(holdout) 채점
python evaluate.py --check-grader      # 채점 기준 확인
```

## LLM도 써 보기 (선택, 요금이 듭니다)

OpenAI API 키가 있으면 아래처럼 켭니다. **키는 코드나 GitHub에 절대 적지 마세요.**

```bash
export OPENAI_API_KEY="내 키"          # 윈도우 PowerShell: $env:OPENAI_API_KEY="내 키"
python evaluate.py --router llm
python evaluate.py --router decisions
streamlit run app.py
```

모델은 `OPENAI_MODEL` 로 바꿀 수 있고, 정하지 않으면 `gpt-6-luna` 를 씁니다.

## 파일 설명

| 파일 | 하는 일 |
|---|---|
| `agent.py` | 종류 고르기, 넘기기, 답하기 전체 |
| `app.py` | 데모 화면 |
| `evaluate.py` | 점수 재기 |
| `data/policy.md` | 규정집 |
| `data/examples.csv` | 예문 비교에 쓰는 50문장 |
| `data/evalset.csv` | 시험 문제 100개 |
| `data/grader_check.csv` | 채점 기준을 확인하는 답 20개 |
| `results/` | 채점 결과 (`v1/`은 고치기 전 점수) |
