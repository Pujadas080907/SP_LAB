"""
Write Python code using PLY to implement a lexical analyzer that recognizes:

o Identifiers (letters followed by letters/digits)

o Numbers (integers and floats)

o Arithmetic operators (+, -, *, /)

o Assignment operator (=)

"""

import ply.lex as lex

tokens = (
    'ID',
    'INT',
    'FLOAT',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'EQUALS'
)


t_PLUS = r'\+'
t_MINUS = r'\-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_EQUALS = r'='
t_FLOAT = r'[0-9]+\.[0-9]+'
t_INT = r'[0-9]+'
t_ID = r'[a-zA-Z_][a-zA-Z0-9_]'

t_ignore = ' \t'

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

    
def t_error(t):
    t.lexer.skip(1)


lexer = lex.lex()

data = "x = 10 + 20.5 - y * 3 / z "

lexer.input(data)

for tok in lexer:
    print(tok)



# type, value, line number, position
