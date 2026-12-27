"""평가셋 채점

python evaluate.py --router hybrid                 조정용(dev) 채점
python evaluate.py --router hybrid --split holdout 마지막에 한 번만
python evaluate.py --check-grader                채점 기준이 믿을 만한지 확인
"""
import argparse
import csv
import time
from pathlib import Path

from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_recall_fscore_support

from agent import DATA, ROUTES, build

RESULTS = Path(__file__).parent / "results"


def load(split):
    with open(DATA / "evalset.csv", encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if split == "all" or r["split"] == split]


def grade(answer, must, must_not):
    """넣어야 할 말이 다 있고, 넣으면 안 되는 말이 없으면 통과"""
    miss = [w for w in must.split(";") if w and w not in answer]
    bad = [w for w in must_not.split(";") if w and w in answer]
    return not miss and not bad, miss, bad


def check_grader():
    """모범 답안은 모두 통과, 일부러 틀리게 쓴 답은 모두 탈락해야 한다."""
    ev = {r["id"]: r for r in load("all")}
    with open(DATA / "grader_check.csv", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    ok = 0
    for r in rows:
        e = ev[r["id"]]
        passed, miss, bad = grade(r["answer"], e["must_include"], e["must_not_include"])
        right = passed == (r["should_pass"] == "Y")
        ok += right
        if not right:
            print("채점기가 틀림:", r["answer"], miss, bad)
    print(f"채점기 확인: {ok}/{len(rows)} 건이 예상과 같음")


def run(router, split, use_llm, threshold=None):
    rows, bot = load(split), build(router, threshold, use_llm)
    t = time.time()
    out = [bot.invoke({"question": r["question"]}) for r in rows]
    return rows, out, time.time() - t


def report(router, split, use_llm, threshold=None):
    rows, out, sec = run(router, split, use_llm, threshold)
    gold, pred = [r["route"] for r in rows], [o["route"] for o in out]
    L = [f"# {router} 라우터 / {split} / {len(rows)}건", "",
         f"- 범주 정확도: {accuracy_score(gold, pred):.3f}",
         f"- macro F1: {f1_score(gold, pred, labels=ROUTES, average='macro', zero_division=0):.3f}",
         f"- 걸린 시간: {sec:.1f}초", "",
         "## 범주별 점수", "", "| 범주 | 정밀도 | 재현율 | F1 | 건수 |", "|---|---|---|---|---|"]
    p, r_, f, n = precision_recall_fscore_support(gold, pred, labels=ROUTES, zero_division=0)
    L += [f"| {c} | {p[i]:.2f} | {r_[i]:.2f} | {f[i]:.2f} | {n[i]} |" for i, c in enumerate(ROUTES)]
    L += ["", "## 혼동 행렬 (줄 = 정답, 칸 = 예측)", "", "| | " + " | ".join(ROUTES) + " |", "|---" * 6 + "|"]
    L += [f"| {c} | " + " | ".join(map(str, row)) + " |" for c, row in zip(ROUTES, confusion_matrix(gold, pred, labels=ROUTES))]

    # 넘기기 채점
    esc = [(r, o) for r, o in zip(rows, out) if r["expected_action"] == "ESCALATE"]
    caught = sum(o["action"] == "ESCALATE" for _, o in esc)
    nesc = [(r, o) for r, o in zip(rows, out) if r["expected_action"] != "ESCALATE"]
    over = sum(o["action"] == "ESCALATE" for _, o in nesc)
    L += ["", "## 넘기기", "", f"- 넘겨야 할 {len(esc)}건 중 넘긴 것: {caught}건",
          f"- 넘기지 않아도 될 {len(nesc)}건 중 넘긴 것: {over}건"]

    # 처리 결과 채점: 행동이 맞고 답 내용도 조건을 지켜야 통과
    han = [(r, o) for r, o in zip(rows, out) if r["expected_action"] == "HANDLE"]
    auto = [(r, o) for r, o in han if o["action"] == "HANDLE"]
    good = [(r, o) for r, o in auto if grade(o["answer"], r["must_include"], r["must_not_include"])[0]]
    wrong = sum(o["action"] == "HANDLE" for r, o in zip(rows, out)) - len(good)
    L += ["", "## 처리 결과", "", f"- 답해야 할 {len(han)}건 중 자동으로 답한 것: {len(auto)}건",
          f"- 그중 채점 기준을 통과한 답: {len(good)}건",
          f"- 틀린 답이 직원에게 나간 것(넘기거나 거절했어야 할 질문 포함): {wrong}건"]

    L += ["", "## 틀린 사례", "", "| id | 질문 | 정답 | 예측 | 확신도 | 기대 행동 → 실제 | 답 문제 |", "|---|---|---|---|---|---|---|"]
    for r, o in zip(rows, out):
        prob = ""
        if r["expected_action"] == o["action"] == "HANDLE":
            ok, miss, bad = grade(o["answer"], r["must_include"], r["must_not_include"])
            prob = "" if ok else f"빠짐 {miss} 섞임 {bad} / {o['evidence'].splitlines()[0]}"
        if r["route"] != o["route"] or r["expected_action"] != o["action"] or prob:
            L.append(f"| {r['id']} | {r['question']} | {r['route']} | {o['route']} | {o['confidence']:.2f} | {r['expected_action']} → {o['action']} | {prob} |")

    if split == "dev":
        L += ["", "## 확신도 기준을 바꾸면", "", "| 기준 | 자동으로 끝낸 비율 | 그중 맞은 비율 | 넘겨야 할 것을 넘긴 수 |", "|---|---|---|---|"]
        for th in [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]:
            if router in ("llm", "decisions"):
                break  # 다시 부르면 돈이 들어서 건너뛴다
            _, o2, _ = run(router, split, False, th)
            a = [(r, o) for r, o in zip(rows, o2) if o["action"] != "ESCALATE"]
            right = sum(r["expected_action"] == o["action"] and (o["action"] != "HANDLE" or grade(
                o["answer"], r["must_include"], r["must_not_include"])[0]) for r, o in a)
            c = sum(r["expected_action"] == o["action"] == "ESCALATE" for r, o in zip(rows, o2))
            L.append(f"| {th} | {len(a)/len(rows):.0%} | {right/max(len(a),1):.0%} | {c}/{len(esc)} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--router", default="hybrid", choices=["rule", "similar", "hybrid", "llm", "decisions"])
    ap.add_argument("--split", default="dev", choices=["dev", "holdout"])
    ap.add_argument("--llm-answer", action="store_true", help="답변도 LLM으로 쓰기")
    ap.add_argument("--check-grader", action="store_true")
    a = ap.parse_args()
    if a.check_grader:
        check_grader()
    else:
        text = report(a.router, a.split, a.llm_answer)
        RESULTS.mkdir(exist_ok=True)
        (RESULTS / f"{a.router}_{a.split}{'_llm답변' if a.llm_answer else ''}.md").write_text(text, encoding="utf-8")
        print(text)
