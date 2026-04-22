""" 
Write a program to design a basic lexical analyzer that identifies tokens.

exp1 - 5 == exp2 
"""


import keyword
import re

def lexical_analyzer(filename):
    with open(filename, 'r') as f:
        code = f.read()

    tokens = re.findall(r'\b\w+\b|[+\-*/%=<>(),]', code)
    for token in tokens:
        if keyword.iskeyword(token):
            print(token, "-> Keyword")
        elif token.isidentifier():
            print(token, "-> identifer")
        elif token.isnumeric():
            print(token, "-> literal")
        elif token in "+-*/%=<>":
            print(token, "-> operator")
        else:
            print(token, "-> Delimiter")

lexical_analyzer("source.txt")
