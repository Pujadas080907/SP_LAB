inp = ""
index = 0

def E():
    global index
    T()
    E_dash()

def E_dash():
    global index
    if inp[index] == '+':
        index += 1
        T()
        E_dash()

def T():
    global index
    F()
    T_dash()

def T_dash():
     global index
     if(inp[index] == '*'):
         index += 1
         F()
         T_dash()

def F():
    global index
    if(inp[index] == 'i'):
        index += 1
    elif (inp[index] == '('):
        index += 1
        E()
        if(inp[index] == ')'):
            index += 1
        else:
            error()
    else:
        error()

def error():
    raise Exception("Rejected")

inp = input("Enter the string: ")
inp = inp+'$'


index = 0

try:
    E()
    if inp[index] == '$':
        print("Accepted")
    else:
        print("Rejected")
except:
    print("Rejected")
    

