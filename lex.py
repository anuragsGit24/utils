import re

keywords = [
    'int', 'float', 'char', 'if', 'else',
    'while', 'for', 'switch', 'return'
]

operators = [
    '+', '-', '*', '/', '=', '==',
    '>', '<', '>=', '<=', '!='
]

special_symbols = ['(', ')', '{', '}', ';', ',']

code = input("Enter code:\n")

tokens = re.findall(
    r'[a-zA-Z_][a-zA-Z0-9_]*|\d+|==|!=|>=|<=|[+\-*/=><(){};,]',
    code
)

print("\nTOKENS:\n")

for t in tokens:
    if t in keywords:
        print(t, "-> Keyword")

    elif t in operators:
        print(t, "-> Operator")

    elif t in special_symbols:
        print(t, "-> Special Symbol")

    elif t.isdigit():
        print(t, "-> Number")

    elif t.isidentifier():
        print(t, "-> Identifier")

    else:
        print(t, "-> Invalid Token")