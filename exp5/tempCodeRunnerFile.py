"""
Tokenization Using EBNF Grammar

"""
from lark import Lark

grammar = r"""
?start: statement+
statement: IDENTIFIER "=" expr ";"
?expr: term (OP term)*
?term: NUMBER | IDENTIFIER

KEYWORD: "int" | "float" | "if" | "else" | "while" | "return"
IDENTIFIER: /[a-zA-Z_][a-zA-Z0-9_]*/
NUMBER: /\d+(\.\d+)?/
OP: "+" | "-" | "*" | "/" | "==" | "!=" | "<" | ">" | "<=" | ">="
DELIM: "(" | ")" | "{" | "}" | ";" | ","

%ignore WS
WS: /[ \t\n]+/
"""

parser = Lark(grammar, parser="lalr")

data = "int x = 10; y = x + 3.14;"

tree = parser.parse(data)

for token in tree.scan_values(lambda v: hasattr(v, 'type')):
    print(token.type, token.value)