""" Write a program to store student records in a file and compute class statistics. """


def student_record():
    n = int(input("Enter number of students: "))
    records = []

    for _ in range(n):
        roll = input("Roll No: ")
        name = input("Name: ")
        marks = float(input("marks: "))

        records.append((roll,name,marks))

    with open("student.txt", 'w') as f:
        for r in records:
            f.write(f"{r[0]} {r[1]} {r[2]} \n")

    marks_list = [r[2] for r in records]

    print("Avarage Marks: ",sum(marks_list)/n)
    print("Highest mark: ",max(marks_list))
    print("Lowest mark: ",min(marks_list))


student_record()
