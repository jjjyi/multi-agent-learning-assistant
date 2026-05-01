def verify_code(code):
    if "def" in code and "return" in code:
        return "代码结构基本正确"
    return "可能存在问题"