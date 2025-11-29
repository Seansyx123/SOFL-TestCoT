import re
def extract_code_and_tests(llm_text:str):
    code = re.search(r"```(?:python|java|cpp)?\s*(.*?)```", llm_text, re.S)
    code = code.group(1) if code else llm_text
    tests = re.findall(r"assert .*", llm_text)
    return {"code": code, "tests_user": "\n".join(tests), "sofl_trace": llm_text}
