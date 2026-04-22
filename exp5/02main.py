"""
Q2. Ignoring Whitespace and Comments
"""

from lark import Lark

grammar = r"""
start: statement+

statement: IDENTIFIER ASSIGN NUMBER SEMI

IDENTIFIER: /[a-zA-Z_][a-zA-Z0-9_]*/
NUMBER: /\d+/

ASSIGN: "="
SEMI: ";"

%ignore WS
%ignore /\/\/[^\n]*/
%ignore /\/\*[\s\S]*?\*\//

WS: /[ \t\r\n]+/
"""

parser = Lark(grammar, parser="lalr")

data = """
// single line comment
x = 10; /* multi-line comment */
y = 20;
"""

tree = parser.parse(data)

print("Comments and whitespace ignored successfully!")
print(tree.pretty())