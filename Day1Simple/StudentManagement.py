students = []
scores = []
while True:
    print("What do you want to do with the program?\n\t1. Add Students\n\t2. Print All score with Pass and fail"
          "\n\t3. Show average\n\t4. List of students above average\n\t5. Exit")
    user_input = input("Enter your suggestion: ")
    if user_input == "1":
        print("------------------------Adding Students------------------------")
        student_name = input("Enter Student Name: ")
        student_score = int(input("Enter Score Number: "))
        students.append(student_name)
        scores.append(student_score)
        print(f"{student_name} with {student_score} has been added to the list")
    elif user_input == "2":
        print("------------------------Showing Student list with Pass/Fail------------------------")
        if len(students) == 0:
            print("!!! ----- Please add student ----- !!!")
        else:
            for index, student in enumerate(students):
                passed_or_failed = "Pass" if scores[index] >= 40 else "Fail"
                print(f"{student} has score {scores[index]} - {passed_or_failed}")
    elif user_input in ("3","4"):
        if len(students) == 0:
            print("!!! ----- Please add student ----- !!!")
        else:
            total_student_score = 0
            for score in scores:
                total_student_score += score
            average_score = total_student_score / len(students)
            if user_input == "3":
                print(f"------------------------Showing average score------------------------")
                print(f"Average score is : {average_score}")
            else:
                print(f"------------------------Showing students with more than average score------------------------")
                for index, student in enumerate(students):
                    passed_or_failed = True if scores[index] > average_score else False
                    if passed_or_failed:
                        print(f"{student} has score {scores[index]} more average score {average_score}")
    else:
        print("Exiting the program")
        break
