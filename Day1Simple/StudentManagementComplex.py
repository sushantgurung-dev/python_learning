students = []
scores = []

def add_student(name, score, age):
    studentinfo = {"student_name": name, "student_age": age, "student_score": score}
    students.append(studentinfo)
    scores.append(score)

def remove_student(student_name_to_remove):
    global students
    students = [student for student in students if student["student_name"] != student_name_to_remove]

def edit_student(name, score):
    for student in students:
        if student["student_name"] == name:
            student["student_score"] = score
            print(f"{name}'s score has been updated to {score}.")

while True:
    print("""
    1. Add student
    2. Remove student
    3. Update Student Score
    4. Print All Students with Pass/Fail
    5. Show average score
    6. List Students Above Average
    7. List All Unique Scores
    8. Exit
    """)
    user_input = input("Enter your suggestion: ")
    if user_input not in ("1","2","3","4","5","6","7","8"):
        print("!!! ----- Please enter a valid option !!! ----- !!!\n------------------------------------------------")
    elif user_input != "1" and len(students) == 0:
        print("!!! ----- Please add student ----- !!!\n------------------------------------------------")
    elif user_input == "1":
        print("------------------------Adding Students------------------------")
        student_name = input("Enter Student Name: ")
        student_age = input("Enter Student Age: ")
        student_score = int(input("Enter Score Number: "))
        add_student(student_name, student_score, student_age)
        print(f"{student_name} of age {student_age} with {student_score} has been added to the list")

    elif user_input == "2":
        print("------------------------Remove from Student list with Pass/Fail------------------------")
        student_name = input("Enter Student Name to remove: ")
        remove_student(student_name)
        print(f"{student_name} has been removed from the list")


    elif user_input == "3":
        print("------------------------Edit Student score ------------------------")
        student_name = input("Enter Student Name to edit: ")
        student_score = int(input("Enter Score Number to edit: "))
        edit_student(student_name,student_score)
        print(f"{student_name} has been removed from the list")

    elif user_input == "4":
        print("------------------------Remove from Student list with Pass/Fail------------------------")
        for index, student in enumerate(students):
            passed_or_failed = "Pass" if student["student_score"] >= 40 else "Fail"
            print(f"{student} has score {scores[index]} - {passed_or_failed}")
    elif user_input in ("5","6"):
        total_student_score = 0
        average_score = sum(student["student_score"] for student in students) / len(students)
        if user_input == "3":
            print(f"------------------------Showing average score------------------------")
            print(f"Average score is : {average_score}")
        else:
            print(f"------------------------Showing students with more than average score------------------------")
            for index, student in enumerate(students):
                if scores[index] > average_score:
                    print(f"{student["student_name"]} has score {student["student_score"]} more average score {average_score}")

    elif user_input == "7":
        print("Printing unique student with unique scores -----------------")
        scores_unique = []
        for index, student in enumerate(students):
            if student["student_score"] not in scores_unique:
                print(f"{student["student_name"]} has score {scores[index]}")
                scores_unique.append(student["student_score"])
    else:
        print("Exiting the program")
        break
