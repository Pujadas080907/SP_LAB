"""
Write a Python program to recognize strings that match the following regular expression patterns:        
a*     
a*b+   
abb
The program should accept input strings from the user and display which pattern(s) the string matches.


"""

import re

string = input("Enter your input string: ")

pattern = r"a*"

if re.fullmatch(pattern, string):
    print(f"Accepted : The matching pattern is {pattern} and the input string is {string}")
else:
    print("Rejected")