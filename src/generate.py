
import argparse, yaml, json, os
from src.model_io.openai_client import OpenAIClient
from src.self_test import run_python, build_feedback
from src.sofl_cot import extract_code_and_tests
from src.artifact_logger import save_nl_and_sofl, save_generated_tests, save_trace

def load(path):
    out=[]
    for line in open(path):
        line=line.strip()
        if line: out.append(json.loads(line))
    return out

def solve(client, template, item, cfg):
    bm=item.get("benchmark","demo")
    tid=item["task_id"]
    req=item["requirement"]
    sofl=item.get("sofl_cot","")
    oracle=item.get("oracle_tests","")
    lang=item.get("language","python")

    save_nl_and_sofl(bm, tid, req, sofl)
    prompt=template.format(requirement=req, sofl_cot_stub=sofl)
    text=client.complete(prompt)
    parsed=extract_code_and_tests(text)
    user=parsed["tests_user"] or ""
    tests=user+"\n"+oracle

    max_iters=int(cfg.get("self_test",{}).get("max_iters",3))
    timeout=int(cfg.get("self_test",{}).get("timeout_sec",6))
    trace=[]

    for step in range(max_iters+1):
        ok,out,err=run_python(parsed["code"],tests,timeout)
        trace.append({"step":step,"ok":ok,"stdout":out,"stderr":err,"code":parsed["code"],"user":user})
        if ok: break
        fb=build_feedback(out,err)
        prompt=template.format(requirement=req, sofl_cot_stub=sofl)+"\n\n"+fb
        text=client.complete(prompt)
        parsed=extract_code_and_tests(text)
        user=parsed["tests_user"] or ""
        tests=user+"\n"+oracle

    save_trace(bm,tid,trace)
    save_generated_tests(bm,tid,lang,parsed["code"],user,oracle)
    return {"task_id":tid,"ok":ok,"iters":len(trace)}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--config",default="configs/gpt_openai.yaml")
    ap.add_argument("--data",default="data/example_tasks.jsonl")
    ap.add_argument("--out",default="results_demo.jsonl")
    a=ap.parse_args()
    cfg=yaml.safe_load(open(a.config))
    client=OpenAIClient(cfg["model"],cfg.get("rate_limit_tps",2))
    template=open("prompts/sofl_cot_template.txt").read()
    tasks=load(a.data)
    os.makedirs(os.path.dirname(a.out),exist_ok=True)
    with open(a.out,"w") as f:
        for item in tasks:
            r=solve(client,template,item,cfg)
            f.write(json.dumps(r)+"\n")

if __name__=='__main__':
    main()
