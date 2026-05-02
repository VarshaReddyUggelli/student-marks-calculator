def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"

def calculate_student(name, marks):
    total = sum(marks)
    average = total / len(marks)
    grade = get_grade(average)
    status = "Pass" if average >= 50 else "Fail"
    return {
        "name": name,
        "total": total,
        "average": round(average, 2),
        "grade": grade,
        "status": status
    }

def main():
    subjects = ["Math", "Science", "English", "Telugu", "Hindi"]
    students = []
    
    print("=== Student Marks Calculator ===\n")
    
    num_students = int(input("How many students? "))
    
    for i in range(num_students):
        print(f"\nStudent {i+1}:")
        name = input("  Enter name: ")
        marks = []
        for subject in subjects:
            mark = float(input(f"  {subject} marks (out of 100): "))
            marks.append(mark)
        result = calculate_student(name, marks)
        students.append(result)
    
    print("\n========== RESULTS ==========")
    print(f"{'Name':<15} {'Total':<8} {'Average':<10} {'Grade':<8} {'Status'}")
    print("-" * 50)
    for s in students:
        print(f"{s['name']:<15} {s['total']:<8} {s['average']:<10} {s['grade']:<8} {s['status']}")
    
    averages = [s['average'] for s in students]
    best = students[averages.index(max(averages))]
    print(f"\nTop performer: {best['name']} with {best['average']}% average")

main()
