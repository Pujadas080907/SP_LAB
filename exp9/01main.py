"""
Implement shift Reduce parser

E → E+E
E → E*E
E → (E)
E → id

"""

stack = []

s = input("Enter your string: ").strip()
inp_str = s+"$"

pro = {
    "E+E": "E",
    "E*E": "E",
    "(E)": "E",
    "id": "E"
}

def reduce():
    global stack
    ss = "".join(stack)

    for r,l in pro.items():
        if r in ss:
            idx = ss.find(r)

            for _ in range(len(r)):
                stack.pop(idx)
            #inserting reduced symbol at the poistion idx
            stack.insert(idx,l)

            print("Reduce", r,"->",l)
            print("Stack = ", "".join(stack))

            return True
    return False
    

pointer = 0
while pointer <len(inp_str) - 1:
    ch = inp_str[pointer]
    stack.append(inp_str[pointer])
    pointer += 1
    print("Shift", ch)

    print("Stack = ", "".join(stack))

    while reduce():
        pass


if stack == ['E'] and inp_str[pointer] == '$':
    print("Accepted")

else:
    print("Rejected")
