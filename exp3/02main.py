"""
Write a Python program to recognize strings that match the following regular expression patterns:        
a*     
a*b+   
abb
The program should accept input strings from the user and display which pattern(s) the string matches.



"""

import re
def match(pattern, string):
    if re.fullmatch(pattern, string):
        return "Accepted"
    else:
        return "Rejected"


pattern = {
    "a*": r'a*', 
    "a*b+" : r'a*b+',
    "abb" : r'abb'
}

string = input("Enter your input  string: ")

for x,y in pattern.items():
    # match(pattern,string)
    print(f"Pattern {x} : {match(y, string)}")