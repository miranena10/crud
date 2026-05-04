def calculate_average(marks):
    return sum(marks) / len(marks)

def assign_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

while True:
    print("\n--- Grade Management System ---")
    
    name = input("Enter student name (or 'exit' to quit): ")
    
    if name.lower() == 'exit':
        print("Exiting program...")
        break

    marks = []
    
    for i in range(3):
        mark = float(input(f"Enter marks for subject {i+1}: "))
        marks.append(mark)

    avg = calculate_average(marks)
    grade = assign_grade(avg)

    print("\n--- Result ---")
    print("Student Name:", name)
    print("Marks:", marks)
    print("Average:", avg)
    print("Grade:", grade)