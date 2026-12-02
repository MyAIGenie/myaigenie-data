"""Video #1 experiment runner: ask Gemini the same question N times (fresh request each time).

Usage:
  python3 -I scripts/video01_run.py --runs 10 --tag trial     # 10-run trial
  python3 -I scripts/video01_run.py --runs 100 --tag full --only q1_fact q2_random q3_movie q4_catname
  python3 -I scripts/video01_run.py --runs 100 --tag extra --only q2b_random_maxtemp q2c_random_100

Design: tests/video01/DESIGN.md. Prompts/settings: tests/video01/prompts.json.
Saves every raw response to data/video01/<tag>/raw/<question>/<run>.json (never overwritten),
then writes data/video01/<tag>/results.csv and prints a summary.
Reads GEMINI_API_KEY from .env and never prints it.
"""
import argparse
import collections
import csv
import datetime as dt
import json
import pathlib
import re
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "tests" / "video01" / "prompts.json").read_text())
URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
DELAY_S = 4.5            # spacing between requests (stays under free-tier per-minute limits)


def api_key():
    for line in (ROOT / ".env").read_text().splitlines():
        if line.startswith("GEMINI_API_KEY="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("GEMINI_API_KEY missing in .env")


def ask(key, model, prompt, generation_config=None):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}   # API defaults unless a config is set
    if generation_config:
        body["generationConfig"] = generation_config
    req = urllib.request.Request(
        URL.format(model=model), data=json.dumps(body).encode(), method="POST",
        headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return body, json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 5:
                wait = 20 * (attempt + 1)
                print(f"    HTTP {e.code}, retry in {wait}s")
                time.sleep(wait)
                continue
            raise SystemExit(f"HTTP {e.code}: {e.read().decode()[:300]}")


def answer_text(resp):
    try:
        parts = resp["candidates"][0]["content"]["parts"]
        return "".join(p.get("text", "") for p in parts if not p.get("thought")).strip()
    except (KeyError, IndexError):
        return ""


def normalise(text):
    t = text.strip().lower()
    t = re.sub(r"[\"'“”‘’*_`]", "", t)          # quotes and markdown marks
    t = re.sub(r"[.!?]+$", "", t).strip()        # trailing full stop etc.
    t = re.sub(r"^the\s+", "", t)                # "The Godfather" -> "godfather"
    return re.sub(r"\s+", " ", t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--only", nargs="*", help="question ids to run (default: all)")
    args = ap.parse_args()
    questions = [q for q in CFG["questions"] if not args.only or q["id"] in args.only]

    key, model = api_key(), CFG["model"]
    out = ROOT / "data" / "video01" / args.tag
    for q in questions:
        qdir = out / "raw" / q["id"]
        qdir.mkdir(parents=True, exist_ok=True)
        print(f"{q['id']}: {q['prompt']}")
        for n in range(1, args.runs + 1):
            f = qdir / f"{n:03d}.json"
            if f.exists():
                continue                          # resume: never re-ask or overwrite
            started = dt.datetime.now(dt.timezone.utc).isoformat()
            request, resp = ask(key, model, q["prompt"], q.get("generation_config"))
            rec = {"question_id": q["id"], "run": n, "model_requested": model,
                   "model_version": resp.get("modelVersion"), "request": request,
                   "started_utc": started, "finished_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                   "answer": answer_text(resp), "usage": resp.get("usageMetadata"), "response": resp}
            f.write_text(json.dumps(rec, indent=1, ensure_ascii=False))
            print(f"  run {n:3d}: {rec['answer'][:60]!r}")
            time.sleep(DELAY_S)

    # results.csv + summary (built only from the saved raw files)
    rows = []
    for q in questions:
        for f in sorted((out / "raw" / q["id"]).glob("*.json")):
            rec = json.loads(f.read_text())
            norm = normalise(rec["answer"])
            valid = bool(norm) and len(norm.split()) <= 8 and "\n" not in rec["answer"].strip()
            if "valid_answers" in q:
                valid = norm in q["valid_answers"]
            correct = (norm == q["answer_key"]) if "answer_key" in q else ""
            rows.append({"question_id": q["id"], "run": rec["run"], "model_version": rec["model_version"],
                         "started_utc": rec["started_utc"], "answer_raw": rec["answer"],
                         "answer_norm": norm, "valid": valid, "correct": correct})
    with open(out / "results.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    print("\n=== SUMMARY ===")
    for q in questions:
        qr = [r for r in rows if r["question_id"] == q["id"]]
        c = collections.Counter(r["answer_norm"] for r in qr)
        top, top_n = c.most_common(1)[0]
        extra = ""
        if "answer_key" in q:
            extra = f" | correct {sum(r['correct'] for r in qr)}/{len(qr)}"
        print(f"{q['id']}: {len(qr)} answers, {len(c)} distinct, top {top!r} {top_n}/{len(qr)}, "
              f"invalid {sum(not r['valid'] for r in qr)}{extra}")
        print("   ", dict(c.most_common()))


if __name__ == "__main__":
    main()
