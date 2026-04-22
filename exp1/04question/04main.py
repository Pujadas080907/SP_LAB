"""
Write a program to copy contents from one file to another after removing comments.

# This is a comment line
Welcome to Python programming.
# This line should be removed
File handling is useful.
Learning comments removal.
# Another comment
End of file.


Welcome to Python programming.
File handling is useful.
Learning comments removal.
End of file.


"""

def copy_content(src, des):
    with open(src, 'r') as s:
        lines = s.readlines()


    with open(des, 'w') as w:
        for line in lines:
            if not line.strip().startswith("#"):
                w.write(line)

copy_content("source.txt","destination.txt")