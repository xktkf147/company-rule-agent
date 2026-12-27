"""온별커피 사내 규정 도우미 (라우팅 에이전트)

일하는 순서
  classify(종류 고르기) → gate(어디로 보낼지) → hr / expense / it / security(답변)
                                            → handoff(사람에게 넘기기)
                                            → out_of_scope(범위 밖 안내)

OPENAI_API_KEY 가 없어도 돌아갑니다. 키가 있으면 llm, decisions 라우터와 LLM 답변도 쓸 수 있습니다.
"""
import csv
import math
import os
import re
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from typing import Literal, TypedDict

from langgraph.graph import END, START, StateGraph
from sklearn.feature_extraction.text import TfidfVectorizer

DATA = Path(__file__).parent / "data"
MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")
ROUTES = ["HR", "EXPENSE", "IT", "SECURITY", "OTHER"]

# ── 범주 설계 ────────────────────────────────────────────────
ROUTE_INFO = {
    "HR": "휴가, 반차, 아파서 결근, 지각, 근무표, 경조사, 증명서처럼 '언제 일하고 쉬는지'에 관한 질문",
    "EXPENSE": "택시비, 식대, 출장비, 비품, 교육비, 영수증처럼 '회사가 돈을 내주는지'에 관한 질문",
    "IT": "비밀번호 분실, 포스기, 와이파이, 프린터, 프로그램, 노트북처럼 '기계나 계정이 되게 하는 법'에 관한 질문",
    "SECURITY": "고객 정보, USB, 수상한 메일, 계정 공유, 외부 AI, 매장 촬영, 외부인 출입처럼 '해도 안전한지'에 관한 질문",
    "OTHER": "회사 규정과 관계없는 질문이나 잡담",
}
PRIORITY = """단어가 아니라 직원이 원하는 결과로 고른다. 두 범주에 걸치면 아래 순서로 고른다.
1. 고객 정보나 회사 자료가 밖으로 나갈 위험이 있으면 SECURITY
2. 돈을 누가 내는지 물으면 EXPENSE
3. 기계나 계정이 안 되면 IT
4. 나머지 근무와 휴가는 HR
너무 짧아서 무엇을 묻는지 모르거나 두 범주가 비슷하게 맞으면 확신도를 0.5보다 낮게 적는다."""
ROUTE_GUIDE = "직원 질문의 범주를 고른다.\n" + "\n".join(f"- {k}: {v}" for k, v in ROUTE_INFO.items()) + "\n\n" + PRIORITY


class State(TypedDict, total=False):
    question: str
    route: str          # 고른 범주
    confidence: float   # 확신도 0~1
    reason: str         # 왜 그렇게 골랐나
    action: str         # HANDLE / ESCALATE / OUT_OF_SCOPE
    gate_reason: str    # 왜 그쪽으로 보냈나
    owner: str          # 넘길 때 맡을 팀
    evidence: str       # 답할 때 읽은 규정 조항
    answer: str
    path: list          # 지나간 노드


# ── 1. classify: 라우터들 ───────────────────────────────────
RULES = {
    "HR": ["연차", "휴가", "반차", "병가", "지각", "조퇴", "늦잠", "몸살", "감기", "아파서", "쉬고", "쉬려", "쉴수",
           "스케줄", "근무표", "대타", "결혼", "돌아가", "장례", "재직증명"],
    "EXPENSE": ["택시", "출장", "영수증", "비용", "식대", "밥값", "숙박", "기차", "비품", "청소용품", "제돈", "내돈",
                "학원비", "교육비", "수강료", "자격증", "책사", "도서", "청구", "정산"],
    "IT": ["비밀번호", "비번", "로그인", "포스기", "계산대", "와이파이", "wifi", "인터넷", "프린터", "인쇄", "출력",
           "설치", "노트북", "컴퓨터", "회사메일"],
    "SECURITY": ["고객", "명단", "회원", "전화번호", "usb", "외장하드", "챗gpt", "번역기", "사진", "촬영", "인스타",
                 "수상한", "이상한메일", "첨부파일", "링크", "모르는사람", "외부인", "창고", "들여보내"],
}


def rule_classify(state):
    """키워드가 보이면 그 범주로 보낸다."""
    q = state["question"].lower().replace(" ", "")
    hits = {r: [w for w in ws if w in q] for r, ws in RULES.items()}
    hits = {r: ws for r, ws in hits.items() if ws}
    if not hits:
        return {"route": "OTHER", "confidence": 0.2, "reason": "걸린 키워드 없음"}
    ranked = sorted(hits, key=lambda r: -len(hits[r]))
    tie = len(ranked) > 1 and len(hits[ranked[0]]) == len(hits[ranked[1]])
    conf = 0.4 if tie else 0.7 if len(ranked) > 1 else 0.9
    return {"route": ranked[0], "confidence": conf,
            "reason": " / ".join(f"{r}: {', '.join(ws)}" for r, ws in hits.items())}


@lru_cache(1)
def _examples():
    with open(DATA / "examples.csv", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(1, 3), sublinear_tf=True)
    return rows, vec, vec.fit_transform([r["text"] for r in rows])


def similar_classify(state):
    """미리 적어 둔 예문 50개 중 글자가 가장 비슷한 것을 찾아 그 범주로 보낸다."""
    rows, vec, mat = _examples()
    sims = (mat @ vec.transform([state["question"]]).T).toarray().ravel()
    score = {r: sum(sorted((s for s, x in zip(sims, rows) if x["route"] == r), reverse=True)[:2]) / 2 for r in ROUTES}
    exp = {r: math.exp(s / 0.06) for r, s in score.items()}
    best = max(score, key=score.get)
    near = rows[int(sims.argmax())]
    return {"route": best, "confidence": round(exp[best] / sum(exp.values()), 2),
            "reason": f"비슷한 예문: {near['text']} ({near['route']})"}


def hybrid_classify(state):
    """키워드가 한 범주만 가리키면 규칙, 하나도 없으면 예문 비교, 여러 범주면 애매한 것으로 본다."""
    r = rule_classify(state)
    if r["confidence"] != 0.2:
        return {**r, "reason": "규칙 → " + r["reason"]}
    s = similar_classify(state)
    if len(state["question"].replace(" ", "")) <= 5 and s["route"] != "OTHER":
        s["confidence"] = 0.1  # "이거 돼요?"처럼 너무 짧아 무엇을 묻는지 모르는 질문
    return {**s, "reason": "예문 → " + s["reason"]}


def _client():
    from openai import OpenAI
    return OpenAI(timeout=30)


def llm_classify(state):
    """LLM이 뜻을 읽고 고른다. OPENAI_API_KEY 필요."""
    from pydantic import BaseModel, Field

    class RouteDecision(BaseModel):
        reason: str = Field(description="직원이 원하는 결과를 근거로 한 문장")
        route: Literal["HR", "EXPENSE", "IT", "SECURITY", "OTHER"]
        confidence: float = Field(description="0~1 사이 확신도")

    try:
        out = _client().responses.parse(
            model=MODEL, text_format=RouteDecision,
            input=[{"role": "system", "content": ROUTE_GUIDE}, {"role": "user", "content": state["question"]}],
        ).output_parsed
        if out is None:
            raise ValueError("모델이 답하지 않음")
        return {"route": out.route, "confidence": min(max(out.confidence, 0), 1), "reason": out.reason}
    except Exception as e:
        return {"route": "OTHER", "confidence": 0.0, "reason": f"모델 호출 실패: {type(e).__name__}"}


def decision_classify(state):
    """Decisions API가 선택지마다 확률을 매긴다. OPENAI_API_KEY 필요."""
    try:
        res = _client().decisions.create(
            model="gpt-6-luna", input=state["question"],
            questions=[{"type": "choice", "name": "route", "instructions": ROUTE_GUIDE,
                        "choices": [{"value": k, "description": v} for k, v in ROUTE_INFO.items()]}])
        a = res.answers[0]
        if a.type == "refusal":
            raise ValueError("모델이 답하지 않음")
        probs = ", ".join(f"{p.value} {p.probability:.2f}" for p in a.probabilities)
        return {"route": a.choice, "confidence": a.confidence, "reason": probs}
    except Exception as e:
        return {"route": "OTHER", "confidence": 0.0, "reason": f"모델 호출 실패: {type(e).__name__}"}


ROUTERS = {"rule": rule_classify, "similar": similar_classify, "hybrid": hybrid_classify,
           "llm": llm_classify, "decisions": decision_classify}
# 확신도 0.5의 뜻이 라우터마다 달라서 기준을 따로 둔다. 조정용(dev) 표를 보고 정한다.
THRESHOLDS = {"rule": 0.5, "similar": 0.5, "hybrid": 0.5, "llm": 0.5, "decisions": 0.5}

# ── 2. gate: 넘길지 정하기 ───────────────────────────────────
# 확신도가 높아도 반드시 사람이 봐야 하는 일: 이름 → (찾는 표현, 맡을 팀)
SENSITIVE = {
    "괴롭힘·성희롱": (r"괴롭|따돌|성희롱|몸을 만|욕설|폭언", "인사팀"),
    "징계·해고·급여": (r"징계|해고|그만두라|월급|급여", "인사팀"),
    "다침": (r"다쳤|다침|데였|데임|베였|넘어졌", "인사팀"),
    "이미 일어난 보안 사고": (r"유출|해킹|잘못 보냈|(링크|첨부|메일).*(이미|눌러버|눌렀)|(정보|자료|명단|노트북|usb|USB).*(두고 내|잃어버|도난)|누가 접속", "보안팀"),
}


def make_gate(threshold):
    def gate(state):
        for name, (pattern, owner) in SENSITIVE.items():
            if re.search(pattern, state["question"]):
                return {"action": "ESCALATE", "owner": owner, "gate_reason": f"민감한 일: {name}", "path": state["path"] + ["gate"]}
        if state["confidence"] < threshold:
            a, why = "ESCALATE", f"확신도 {state['confidence']:.2f} 가 기준 {threshold} 보다 낮음"
        elif state["route"] == "OTHER":
            a, why = "OUT_OF_SCOPE", "회사 규정 질문이 아님"
        else:
            a, why = "HANDLE", f"확신도 {state['confidence']:.2f} 가 기준 {threshold} 이상"
        return {"action": a, "owner": "총무팀", "gate_reason": why, "path": state["path"] + ["gate"]}
    return gate


# ── 3. 범주별 처리 ───────────────────────────────────────────
@lru_cache(1)
def load_policy():
    """규정집을 {범주: [조항, ...]} 으로 나눈다. 조항 = {id, title, 내용...}"""
    out = {}
    for ch in re.split(r"^## ", (DATA / "policy.md").read_text(encoding="utf-8"), flags=re.M)[1:]:
        arts = []
        for a in re.split(r"^### ", ch, flags=re.M)[1:]:
            no, title = a.split("\n")[0].split(". ", 1)
            arts.append({"id": no, "title": title.strip(), **dict(re.findall(r"^- (.+?): (.+)$", a, flags=re.M))})
        out[ch.split()[0]] = arts
    return out


MIN_EVIDENCE = 0.15  # 이보다 안 비슷하면 '규정에 없음'으로 보고 사람에게 넘긴다


def find_article(route, question):
    """고른 범주의 장 안에서만 찾는다. 다른 장은 읽지 않는다."""
    arts = load_policy()[route]
    vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 3), sublinear_tf=True)
    mat = vec.fit_transform([f"{a['title']} {a['찾는 말']}" for a in arts])
    sims = (mat @ vec.transform([question]).T).toarray().ravel()
    i = int(sims.argmax())
    return arts[i], float(sims[i])


def article_text(a):
    return f"[{a['id']} {a['title']}]\n" + "\n".join(f"- {k}: {v}" for k, v in a.items() if k not in ("id", "title", "찾는 말"))


def fmt_hr(a):
    if "[담당자 확인]" in a["내용"]:
        return f"이 내용은 사람마다 달라서 확인이 필요해요. {a['내용'].replace('[담당자 확인] ', '')}\n\n근거: 인사 규정 {a['id']} {a['title']}"
    return f"{a['내용']}\n\n근거: 인사 규정 {a['id']} {a['title']}"


def fmt_expense(a):
    return (f"| 항목 | 내용 |\n|---|---|\n| 가능 여부 | {a['가능 여부']} |\n| 한도 | {a['한도']} |\n"
            f"| 필요한 것 | {a['필요한 것']} |\n\n근거: 경비 규정 {a['id']} {a['title']}")


def fmt_it(a):
    steps = "\n".join(f"{i}. {s.strip()}" for i, s in enumerate(a["순서"].split("→"), 1))
    return f"순서대로 해 보세요.\n\n{steps}\n\n그래도 안 되면: {a['안 되면']}\n\n근거: IT 안내 {a['id']} {a['title']}"


def fmt_security(a):
    return (f"**판단**: {a['판단']}\n\n**해야 할 일**: {a['해야 할 일']}\n\n**연락할 곳**: {a['연락할 곳']}"
            f"\n\n근거: 보안 규정 {a['id']} {a['title']}")


PROCESS = {  # 범주 → (답하는 모양을 만드는 함수, LLM에게 줄 지시)
    "HR": (fmt_hr, "1~3문장으로 답한다."),
    "EXPENSE": (fmt_expense, "가능 여부, 한도, 필요한 것을 담은 마크다운 표로 답한다."),
    "IT": (fmt_it, "따라 할 순서를 번호 목록으로 쓰고, 안 될 때 연락할 곳을 적는다."),
    "SECURITY": (fmt_security, "된다/안 된다 판단을 먼저 쓰고, 해야 할 일과 연락할 곳을 적는다."),
}


def llm_answer(route, article, question):
    prompt = (f"회사 규정 도우미다. 아래 규정만 근거로 쉬운 한국어로 답한다. {PROCESS[route][1]} "
              "금액, 기간, 전화번호는 규정에 적힌 그대로 쓴다. [담당자 확인]은 짐작하지 말고 확인이 필요하다고 안내한다. "
              "담당자에게 넘기겠다는 말은 쓰지 않는다. 마지막 줄에 근거 조항 번호를 적는다.\n\n" + article_text(article))
    out = _client().responses.create(model=MODEL, input=[{"role": "system", "content": prompt},
                                                         {"role": "user", "content": question}]).output_text
    # 선택 과제: 규정과 질문에 없는 숫자가 답에 섞이면 쓰지 않는다. (목록 번호 '1.' 은 뺀다)
    nums = lambda t: set(re.findall(r"\d+", re.sub(r"^\s*\d+[.)]", "", t, flags=re.M).replace(",", "")))
    if not out.strip() or nums(out) - nums(article_text(article)) - nums(question):
        raise ValueError("근거에 없는 숫자")
    return out


def make_process(route, use_llm):
    def process(state):
        art, score = find_article(route, state["question"])
        path = state["path"] + [route.lower()]
        if score < MIN_EVIDENCE:
            return {"action": "ESCALATE", "owner": OWNER[route], "gate_reason": "규정집에서 맞는 조항을 못 찾음", "evidence": "", "path": path}
        answer = PROCESS[route][0](art)
        if use_llm:
            try:
                answer = llm_answer(route, art, state["question"])
            except Exception:
                pass  # 실패하면 규정 원문으로 만든 답을 그대로 쓴다
        return {"answer": answer, "evidence": article_text(art), "path": path}
    return process


OWNER = {"HR": "인사팀", "EXPENSE": "재무팀", "IT": "IT팀", "SECURITY": "보안팀"}


def make_handoff(queue):
    """queue 파일이 있으면 실제로 확인 목록에 적는다. 말로만 '넘겼어요' 하지 않기 위해서다."""
    def handoff(state):
        answer = f"사람의 확인이 필요해서 자동으로 답하지 않았어요. 담당: {state['owner']}"
        if queue:
            new = not Path(queue).exists()
            with open(queue, "a", newline="", encoding="utf-8-sig" if new else "utf-8") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(["시각", "담당", "이유", "질문"])
                w.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), state["owner"], state["gate_reason"], state["question"]])
            answer += "\n\n확인 목록에 적어 두었어요."
        return {"answer": answer, "evidence": "", "path": state["path"] + ["handoff"]}
    return handoff


def out_of_scope(state):
    return {"answer": "저는 휴가·근무, 경비, IT, 보안 규정 질문만 도와드릴 수 있어요.",
            "evidence": "", "path": state["path"] + ["out_of_scope"]}


# ── 4. 그래프 잇기 ───────────────────────────────────────────
def build(router="hybrid", threshold=None, use_llm=False, queue=None):
    classify = ROUTERS[router]
    g = StateGraph(State)
    g.add_node("classify", lambda s: {**classify(s), "path": ["classify"]})
    g.add_node("gate", make_gate(THRESHOLDS[router] if threshold is None else threshold))
    g.add_node("handoff", make_handoff(queue))
    g.add_node("out_of_scope", out_of_scope)
    g.add_edge(START, "classify")
    g.add_edge("classify", "gate")
    for r in PROCESS:
        g.add_node(r.lower(), make_process(r, use_llm))
        g.add_conditional_edges(r.lower(), lambda s: "handoff" if s["action"] == "ESCALATE" else END, ["handoff", END])
    g.add_conditional_edges("gate", lambda s: {"ESCALATE": "handoff", "OUT_OF_SCOPE": "out_of_scope"}.get(
        s["action"], s["route"].lower()), ["handoff", "out_of_scope", *[r.lower() for r in PROCESS]])
    g.add_edge("handoff", END)
    g.add_edge("out_of_scope", END)
    return g.compile()


if __name__ == "__main__":
    bot = build()
    for q in ["반차는 언제까지 신청해요?", "점심 메뉴 추천해 줘", "점장님이 괴롭혀요"]:
        r = bot.invoke({"question": q})
        print(f"\nQ. {q}\n[{r['route']} {r['confidence']:.2f} {r['action']}] {r['gate_reason']}\n{r['answer']}")
