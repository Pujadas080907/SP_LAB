"""
2. Write Python code to ignore whitespace, tabs, and comments (// single-line and

/* multi-line */) in the input source program using PLY.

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

# extra baki pura code question 1 ka

def t_COMMENT_SINGLE(t):
    r'//.*'
    pass

def t_COMMENT_MULTI(t):
    r'/\*[\s\S]*?\*/'
    pass


def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)
    
def t_error(t):
    t.lexer.skip(1)


lexer = lex.lex()

data = """
x = 10 + 20   // this is a comment
y = 30.5 /* multi-line
comment */ + z
"""

lexer.input(data)

for tok in lexer:
    print(tok)
