

student_grades={
    'Sally': [95],
    'Mark':[85],
    'John':[76],

}


def calculate_average_grade(student_grades):
    total_grade = 0
    total_students = len(student_grades)

    
    for grades in student_grades.values():
        total_grade += grades[0]
    
    average = total_grade / total_students
    return average


average = calculate_average_grade(student_grades)
print(f"Average grade: {average:.2f}")
