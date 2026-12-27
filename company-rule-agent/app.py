"""데모 화면:  streamlit run app.py"""
import csv
import os
from pathlib import Path

import streamlit as st

from agent import build

QUEUE = Path(__file__).parent / "handoff_queue.csv"
NAMES = {"HR": "인사", "EXPENSE": "경비", "IT": "IT", "SECURITY": "보안", "OTHER": "그 밖의 것"}
EXAMPLES = ["반차는 언제까지 신청해요?", "야근하고 택시 탔는데 돈 돌려받을 수 있어요?", "포스기가 멈췄어요",
            "고객 명단 집에 가져가도 돼요?", "점장님이 저만 괴롭혀요", "근처 맛집 추천해 줘"]
PATH = {"classify": "종류 고르기", "gate": "보낼 곳 정하기", "hr": "인사 답변", "expense": "경비 답변", "it": "IT 답변",
        "security": "보안 답변", "handoff": "사람에게 넘기기", "out_of_scope": "범위 밖 안내"}

st.set_page_config(page_title="온별커피 사내 규정 도우미", page_icon="📘")
st.title("온별커피 사내 규정 도우미")
st.caption("휴가·근무, 경비, IT, 보안 규정을 물어보세요. 연습용으로 지어낸 가상 회사입니다.")

has_key = bool(os.getenv("OPENAI_API_KEY"))
with st.sidebar:
    st.header("설정")
    labels = {"hybrid": "규칙 + 예문 비교 (기본)", "rule": "규칙만", "similar": "예문 비교만"}
    if has_key:
        labels |= {"llm": "LLM", "decisions": "Decisions API"}
    router = st.radio("길 안내원(라우터)", list(labels), format_func=labels.get)
    use_llm = st.toggle("답변을 LLM이 쓰기", disabled=not has_key)
    if not has_key:
        st.caption("OPENAI_API_KEY가 없어 LLM 기능은 꺼져 있어요. 없어도 모두 동작합니다.")

st.write("**예시 질문**")
cols = st.columns(2)
for i, ex in enumerate(EXAMPLES):
    if cols[i % 2].button(ex, use_container_width=True):
        st.session_state.q = ex
        st.session_state.go = True

with st.form("ask"):
    st.text_input("질문", key="q", placeholder="예: 연차 쓰려면 며칠 전에 말해야 돼요?")
    sent = st.form_submit_button("물어보기", type="primary")

if sent or st.session_state.pop("go", False):
    q = st.session_state.q.strip()
    if q:
        st.session_state.result = build(router, use_llm=use_llm, queue=QUEUE).invoke({"question": q})
    else:
        st.session_state.pop("result", None)
        st.warning("질문을 적어 주세요.")

r = st.session_state.get("result")
if r:
    st.divider()
    st.write(f"**질문**: {r['question']}")
    # 가장 먼저 볼 것: 답이 나왔는지, 사람에게 넘어갔는지
    if r["action"] == "HANDLE":
        st.success("자동으로 답했어요")
    elif r["action"] == "ESCALATE":
        st.warning(f"사람에게 넘겼어요 → {r['owner']}")
    else:
        st.info("규정 질문이 아니에요")
    st.markdown(r["answer"])

    a, b, c = st.columns(3)
    a.metric("고른 범주", NAMES[r["route"]])
    b.metric("확신도", f"{r['confidence']:.2f}")
    c.metric("사람에게 넘김", "예" if r["action"] == "ESCALATE" else "아니요")
    with st.expander("왜 이렇게 답했나요?", expanded=True):
        st.write(f"**지나간 길**: {' → '.join(PATH[p] for p in r['path'])}")
        st.write(f"**범주를 고른 이유**: {r['reason']}")
        st.write(f"**보낼 곳을 정한 이유**: {r['gate_reason']}")
        if r["evidence"]:
            st.write("**읽은 규정**")
            st.code(r["evidence"], language=None, wrap_lines=True)

if QUEUE.exists():
    with open(QUEUE, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    with st.expander(f"사람이 확인할 목록 ({len(rows)}건)"):
        st.dataframe(rows[::-1], hide_index=True)
