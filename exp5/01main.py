"""
Tokenization Using EBNF Grammar

"""


from lark import Lark, Token

grammar = r"""
start: statement+

statement: declaration
         | assignment

declaration: TYPE IDENTIFIER ASSIGN expr SEMI
assignment: IDENTIFIER ASSIGN expr SEMI

expr: term ((PLUS | MINUS | MUL | DIV) term)*

term: NUMBER | IDENTIFIER

TYPE.2: "int" | "float"

IDENTIFIER: /[a-zA-Z_][a-zA-Z0-9_]*/
NUMBER: /\d+(\.\d+)?/

ASSIGN: "="
PLUS: "+"
MINUS: "-"
MUL: "*"
DIV: "/"
SEMI: ";"

%ignore WS
WS: /[ \t\r\n]+/
"""

parser = Lark(grammar, parser="lalr")

data = "int x = 10; y = x + 3.14;"

tree = parser.parse(data)

for token in tree.scan_values(lambda v: hasattr(v, 'type')):
    print(token.type, token.value)