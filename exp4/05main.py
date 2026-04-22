"""
5. Write Python code to handle lexical errors gracefully:

o Detect illegal characters

o Print the line and column number of the error

o Skip the invalid character and continue scanning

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

#extra strats from here

def find_column(input_data,lexpos):
    last_newline = input_data.rfind('\n',0,lexpos)
    if last_newline <0:
        last_newline = -1
    return lexpos - last_newline

    
def t_error(t):
    col = find_column(t.lexer.lexdata, t.lexpos)
    print(f"Illegal character '{t.value[0]}' at line {t.lineno}, column {col}")
    t.lexer.skip(1)


lexer = lex.lex()

data = """x = 10 + 20
y = 30 @ 5
z = 7 $ 2"""

lexer.input(data)

for tok in lexer:
    print(tok)



# type, value, line number, position
