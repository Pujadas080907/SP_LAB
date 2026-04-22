
"""
Q1. Write a program to analyze a text file and report:
Number of lines
Number of words
Number of characters (excluding whitespace)
Number of blank lines


Output:
Lines: 14
Blank Lines: 4
Words: 47
Characters: 271


"""


"""
1) line = file.readline()
2) blank line = line.strip() == ""
3) word = line.split()
4) char(in a sentence) = line.replace(" ", "").replace("\n", "")     --------> line = abcd is ok 
                         next line          -> abcdisoknextline



"""

def analyze_file(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    total_lines = len(lines)
    blank_line = sum(1 for line in lines if line.strip() == "")
    total_words = sum(len(line.split()) for line in lines)
    total_chars = sum(len(line.replace(" ", "").replace("\n", "")) for line in lines)

    print("Total lines:", total_lines )
    print("Blank lines:", blank_line )
    print("Total words:", total_words )
    print("Total chars:", total_chars )


analyze_file("input.txt")