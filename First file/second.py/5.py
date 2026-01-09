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

    if average >= 50:
        status = "PASS"
    else:
        Status = "FAIL"
    
    def pass_fail_status(avg):
      grade =  "Pass" if avg >= 50 else "Fail"
    
    def process_student():
        name = input("Enter student name:")
        mark = []
        for i in range (1, 6):
            m = float(input(f"Enter marks for subject {i}: "))
            marks.append(m)
        
        avg = calculate_average(marks)
        grade = calculate_grade(avg)
        status = pass_fail_status(avg)

        print("\n" + "=" * 40)
        print(f"Student : {name}")
        print(f"Average : {avg:.2f}")
        print(f"Grade   : {grade}")
        print(f"Status  : {status}")
        print("=" * 40)


# Main loop for multiple students 
while True:
    new_var = process_student()
    choice = input("\nProcess another student? (yes/no): "). lower()
    if choice != 'yes':
        break