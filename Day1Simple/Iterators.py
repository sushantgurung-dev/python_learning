from operator import truediv

students = ["Alice", "Bob", "Charlie"]
scores = [85, 32, 74]

print("#--------------- Excercise 1-------------------")
for index, student in enumerate(students):
    passed_or_failed = "Pass" if scores[index] >= 40 else "Fail"
    print(f"{student} has score {scores[index]} - {passed_or_failed}")

print("#--------------- Excercise 2-------------------")
total_student_score = 0
for score in scores:
    total_student_score += score
average_score = total_student_score / len(students)
print(f"Average score is : {average_score}")

print("#--------------- Excercise 3-------------------")
for index, student in enumerate(students):
    if average_score >= scores[index]:
        print(f"{student} has more than average score of {scores[index]}")

while True:
    name = input("Enter student name (or 'no' to stop): ")
    if name.lower() == "no":
        break
    score = int(input("Enter student score: "))
    students.append(name)
    scores.append(score)
