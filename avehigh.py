def student_marks(marks):
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("Average:", average)
    print("Highest:", highest)
    print("Lowest:", lowest)


marks = [80, 90, 75, 85, 95]

student_marks(marks)