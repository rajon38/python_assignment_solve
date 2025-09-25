def check_student_marks(marks, student_name):
    if any(mark < 40 for mark in marks):
        return f"{student_name} has FAILED"
    else:
        average = sum(marks) / len(marks)
        return f"{student_name}'s average marks: {average:.2f}"

student_1 = [40, 35, 70, 90, 56]

student_2 = [57, 35, 80, 98, 46]

print(f'{check_student_marks(student_1, "Student 1")}')

print(f'{check_student_marks(student_2, "Student 2")}')

