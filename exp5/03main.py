"""
Q3. Line and Column Number Reporting
"""

from lark import Lark, Token

grammar = r"""
start: WORD+

WORD: /[a-zA-Z_]+/

%ignore WS
WS: /[ \t\r\n]+/
"""

parser = Lark(grammar, parser="lalr", propagate_positions=True)

data = "hello world\ncompiler lab"

tree = parser.parse(data)

print("Tokens with line and column positions:")

for token in tree.scan_values(lambda v: isinstance(v, Token)):
    print(f"{token.type} : {token.value} @ line {token.line}, column {token.column}")