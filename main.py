"""
AMSA_PRO - Simple Student Grade Calculator
A beginner-friendly Python program that calculates a student's average
and assigns a letter grade.
"""

def get_valid_mark(subject):
    while True:
        try:
            mark = float(input(f"Enter your mark for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Please enter a mark between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

def get_letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    return "F"

def main():
    print("=" * 38)
    print("       STUDENT GRADE CALCULATOR")
    print("=" * 38)

    student_name = input("Enter student name: ").strip()
    if not student_name:
        student_name = "Student"

    subjects = ["Programming", "Database", "Statistics"]
    marks = {}

    for subject in subjects:
        marks[subject] = get_valid_mark(subject)

    average = sum(marks.values()) / len(marks)
    letter_grade = get_letter_grade(average)

    print("\n" + "=" * 38)
    print(f"RESULTS FOR: {student_name}")
    print("=" * 38)
    for subject, mark in marks.items():
        print(f"{subject:<18} {mark:>6.2f}/100")
    print("-" * 38)
    print(f"{'Average':<18} {average:>6.2f}/100")
    print(f"{'Letter grade':<18} {letter_grade:>6}")
    print("Status: " + ("PASS" if average >= 60 else "NEEDS IMPROVEMENT"))
    print("=" * 38)

if __name__ == "__main__":
    main()
