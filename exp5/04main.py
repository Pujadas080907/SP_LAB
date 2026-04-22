"""
Q4. Custom Error Handling and Recovery
"""

from lark import Lark, UnexpectedInput

grammar = r"""
start: assignment+

assignment: IDENTIFIER ASSIGN NUMBER SEMI

IDENTIFIER: /[a-zA-Z_][a-zA-Z0-9_]*/
NUMBER: /\d+/

ASSIGN: "="
SEMI: ";"

%ignore WS
WS: /[ \t\r\n]+/
"""

parser = Lark(grammar, parser="lalr")

data = "x = 10 y = 20;"   # missing semicolon after 10

try:
    parser.parse(data)
    print("Parsing successful!")
except UnexpectedInput as e:
    print(f"Syntax Error at line {e.line}, column {e.column}")
    print("Recovery: Possible missing semicolon ';' before next statement.")