import json, sys
def pass_at_1(path):
    n, c = 0, 0
    for line in open(path,encoding="utf-8"):
        n += 1
        c += 1 if json.loads(line)["ok"] else 0
    return c / max(n,1)

if __name__=="__main__":
    print(f"Pass@1 = {pass_at_1(sys.argv[1]):.4f}")
