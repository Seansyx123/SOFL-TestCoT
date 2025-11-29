
from pathlib import Path
import json

BASE = Path(__file__).resolve().parent.parent / "artifacts"

def ensure(*p):
    d = BASE.joinpath(*p); d.mkdir(parents=True,exist_ok=True); return d

def save_nl_and_sofl(bm, tid, req, sofl):
    nl = ensure("nl_requirements", bm)/f"{tid}.json"
    nl.write_text(json.dumps({"task_id":tid,"benchmark":bm,"requirement":req},indent=2,ensure_ascii=False))
    if sofl:
        (ensure("sofl_specs",bm)/f"{tid}.txt").write_text(sofl)

def save_generated_tests(bm, tid, lang, code, user_tests, oracle):
    d = ensure("generated_tests",bm)
    ext="py" if lang.lower()=="python" else "txt"
    out = d/f"{tid}.{ext}"
    body = f"# code\n{code}\n# user tests\n{user_tests}\n# oracle tests\n{oracle}"
    out.write_text(body)

def save_trace(bm, tid, trace):
    d = ensure("traces",bm)/f"{tid}.jsonl"
    with d.open("w") as f:
        for rec in trace:
            f.write(json.dumps(rec,ensure_ascii=False)+"\n")
