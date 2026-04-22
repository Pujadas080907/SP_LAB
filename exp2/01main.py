"""
Write a program to design a basic lexical analyzer that identifies operator. 

"""



import re
vaild_operators = {
    "+","-","*","/", "%", "=",
    "==",">","<",">=","<="
}

def lexical_ana(filename):
    with open(filename, 'r') as f:
        code = f.read()

    operators = re.findall(r'[+\-*%=<>]+', code)

    valid = []
    inValid = []

    for op in operators:
        if op in vaild_operators:
            valid.append(op)
        else:
            inValid.append(op)

    print("valid", valid)
    print("invalid", inValid)

lexical_ana("source.txt")
