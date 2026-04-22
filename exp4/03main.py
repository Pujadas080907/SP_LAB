"""
3. Write Python code to restrict identifier length to 10 characters and print an error

message if an identifier exceeds this limit.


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

#extra code
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    if len(t.value)>10:
        print("Error: Identifier too long ->", t.value)
        return None
    return t

t_ignore = ' \t'


def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    t.lexer.skip(1)



lexer = lex.lex()

data = "short_id = 10 longidentifiername = 20"

lexer.input(data)

for tok in lexer:
    print(tok)



