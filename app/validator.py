import ast

def validate_python_code(code_snippet):

    try:
        ast.parse(code_snippet)
        return True
    except:
        return False