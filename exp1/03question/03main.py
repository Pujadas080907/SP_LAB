""" 
Write a program to delete specified line numbers from a text file.

changes will be happen in the given txt file
"""


def delete_line(filename, remove_lines):
    with open(filename, 'r') as f:
        lines = f.readlines()

    with open(filename, 'w') as f:
        i = 1
        for line in lines:
            if i not in remove_lines:
                f.write(line)
            i +=1

delete_line("input.txt", [2,6])
print("Specified lines removed successfully.")