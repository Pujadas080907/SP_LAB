"""
Q5. Token Categorization and File Storage
"""

from lark import Lark, Token
from collections import Counter

grammar = r"""
start: item+

item: KEYWORD
    | IDENTIFIER
    | NUMBER
    | OPERATOR

KEYWORD.2: "int" | "float" | "if" | "else" | "while" | "return"

IDENTIFIER: /[a-zA-Z_][a-zA-Z0-9_]*/
NUMBER: /\d+(\.\d+)?/
OPERATOR: "+" | "-" | "*" | "/" | "="

%ignore WS
WS: /[ \t\r\n]+/
"""

parser = Lark(grammar, parser="lalr", lexer="basic", propagate_positions=True)

data = "int x = 10 x = x + 5 return x"

tree = parser.parse(data)

ids = []
nums = []
ops = []
keys = []

for token in tree.scan_values(lambda v: isinstance(v, Token)):
    if token.type == "IDENTIFIER":
        ids.append(token.value)

    elif token.type == "NUMBER":
        nums.append(token.value)

    elif token.type == "OPERATOR":
        ops.append(token.value)

    elif token.type == "KEYWORD":
        keys.append(token.value)

with open("identifiers.txt", "w") as f:
    f.write("\n".join(ids))

with open("numbers.txt", "w") as f:
    f.write("\n".join(nums))

with open("operators.txt", "w") as f:
    f.write("\n".join(ops))

with open("keywords.txt", "w") as f:
    f.write("\n".join(keys))

print("Identifier Frequency:", Counter(ids))
print("Number Frequency:", Counter(nums))
print("Operator Frequency:", Counter(ops))
print("Keyword Frequency:", Counter(keys))

print("\nFiles created successfully:")
print("identifiers.txt, numbers.txt, operators.txt, keywords.txt")