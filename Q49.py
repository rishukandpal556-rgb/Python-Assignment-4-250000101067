"""Q49: Use a user-defined module to calculate marks summary."""
from student_marks_module import calculate_summary

marks = [float(value) for value in input("Enter marks separated by spaces: ").split()]
if marks:
    total, average, grade = calculate_summary(marks)
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)
else:
    print("Enter at least one mark.")
