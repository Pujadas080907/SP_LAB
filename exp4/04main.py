"""
4. Write Python code to store tokens in separate files based on their type:

o keywords.txt

o identifiers.txt

o operators.txt

o numbers.txt

"""

import ply.lex as lex

tokens = (
    'ID',
    'KEYWORD',
    'INT',
    'FLOAT',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'EQUALS'
)

keywords = {'if', 'else', 'while', 'for', 'return'}

t_PLUS = r'\+'
t_MINUS = r'\-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_EQUALS = r'='
t_FLOAT = r'[0-9]+\.[0-9]+'
t_INT = r'[0-9]+'

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    if t.value in keywords:
        t.type = 'KEYWORD'
    return t

t_ignore = ' \t'

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

    
def t_error(t):
    t.lexer.skip(1)


lexer = lex.lex()

data = "if x = 10 + 20 else y = 30.5 * z"

lexer.input(data)

#extra

f_keywords = open("keywords.txt", "w")
f_identifiers = open("identifiers.txt", "w")
f_operators = open("operators.txt", "w")
f_numbers = open("numbers.txt", "w")


for tok in lexer:
    if tok.type == 'KEYWORD':
        f_keywords.write(tok.value + "\n")
    elif tok.type == 'ID':
        f_identifiers.write(tok.value + "\n")
    elif tok.type in ['PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'EQUALS']:
        f_operators.write(tok.value + "\n")
    elif tok.type in ['INT', 'FLOAT']:
        f_numbers.write(str(tok.value) + "\n")

f_keywords.close()
f_identifiers.close()
f_operators.close()
f_numbers.close()
