def student_result():
    name = input("Enter student name: ")
    total = 0
    for i in range(1, 6):
        marks = float(input("Enter marks of subject {i}: marks of subject {i}: "))
        total += marks 
        average = total / 5
def calculate_grade(avg):
    if avg >= 90:
        grade = 'A+'
    elif avg >= 80:
        grade =  'A'
    elif avg >= 70:
        grade =  'B'
    elif avg >= 60:
         grade =  'C'
    elif avg >= 50:
        grade =  'D'
    else:
       grade =  'F'

    if avg >= 50:
        status = "PASS"
    else:
        Status = "FAIL"

        print("Student Name :", __name__)
        print("Average Marks: ", round)
