import subprocess, tempfile, textwrap, os

def run_python(code:str, tests:str, timeout=6):
    prog = textwrap.dedent(f"{code}\n\n{tests}\nprint('__ALL_TESTS_PASSED__')")
    with tempfile.TemporaryDirectory() as td:
        path = os.path.join(td, "prog.py")
        open(path,"w",encoding="utf-8").write(prog)
        p = subprocess.run(["python", path], capture_output=True, text=True, timeout=timeout)
        ok = "__ALL_TESTS_PASSED__" in (p.stdout or "")
        return ok, p.stdout, p.stderr

def build_feedback(stdout, stderr):
    msg = (stderr or stdout or "").splitlines()[-10:]
    return "Execution feedback:\n" + "\n".join(msg)
