# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics

def grade(percent):
    if percent >= 90: return "A"
    if percent >= 75: return "B"
    if percent >= 60: return "C"
    if percent >= 40: return "D"
    return "F"

def main():
    students = []
    n = int(input("Enter number of students: "))
    if n <= 0:
        print("Enter at least one student."); return
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = input("Roll number: ")
        name = input("Name: ")
        marks = tuple(float(input(f"Marks in subject {j + 1} (0-100): ")) for j in range(4))
        if any(mark < 0 or mark > 100 for mark in marks):
            raise ValueError("Marks must be between 0 and 100.")
        students.append((roll, name, marks))
    records = []
    subject_totals = [0.0] * 4
    print("\n--- STUDENT REPORT ---")
    for roll, name, marks in students:
        total = sum(marks); percentage = total / 4; letter = grade(percentage)
        records.append((name, percentage, total, letter))
        for j, mark in enumerate(marks): subject_totals[j] += mark
        print(f"{roll:>8} | {name:<18} | Total: {total:6.1f} | Percentage: {percentage:5.1f}% | Grade: {letter}")
    topper = max(records, key=lambda item: item[1])
    lowest = min(records, key=lambda item: item[1])
    print(f"\nClass topper: {topper[0]} ({topper[1]:.1f}%)")
    print(f"Lowest scorer: {lowest[0]} ({lowest[1]:.1f}%)")
    print("Subject averages:", tuple(round(total / n, 2) for total in subject_totals))
    passed_all = sum(all(mark >= 40 for mark in marks) for _, _, marks in students)
    print("Students passing all subjects:", passed_all)
    ranking = tuple((name, round(percent, 2)) for name, percent, _, _ in sorted(records, key=lambda item: item[1], reverse=True))
    print("Ranked tuple:", ranking)

if __name__ == "__main__":
    main()
