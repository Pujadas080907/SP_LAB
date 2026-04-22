"""
Q2. Construct an LL(1) Parser using a Given Grammar

"""


# LL(1) Parser Implementation

def parse(input_string):
    stack = ['$', 'E']
    input_string = list(input_string) + ['$']

    parsing_table = {
        ('E', 'i'): ['T', "E'"],
        ('E', '('): ['T', "E'"],

        ("E'", '+'): ['+', 'T', "E'"],
        ("E'", ')'): ['e'],
        ("E'", '$'): ['e'],

        ('T', 'i'): ['F', "T'"],
        ('T', '('): ['F', "T'"],

        ("T'", '+'): ['e'],
        ("T'", '*'): ['*', 'F', "T'"],
        ("T'", ')'): ['e'],
        ("T'", '$'): ['e'],

        ('F', 'i'): ['i'],
        ('F', '('): ['(', 'E', ')']
    }

    pointer = 0

    while len(stack) > 0:
        top = stack.pop()
        current = input_string[pointer]

        if top == current:
            pointer += 1

        elif (top, current) in parsing_table:
            production = parsing_table[(top, current)]

            if production != ['e']:
                stack.extend(reversed(production))

        else:
            print("Parsing Error")
            return

    print("String Accepted")


# Hard coded input
parse("i+i*i")