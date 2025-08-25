#----------Excercise 1----------------
input_number = int(input("Enter your number: "))
even = "even" if input_number % 2 == 0 else "odd"
print(f"The entered number {input_number} is {even}")

#----------Excercise 2----------------
input_number = int(input("Enter your number: "))
grade = "F"
if input_number >= 90:
    grade = "A"
elif input_number >= 80 and input_number < 90:
    grade = "B"
elif input_number >= 70 and input_number < 80:
    grade = "C"
elif input_number >= 60 and input_number < 70:
    grade = "D"

print (f"According to your score {input_number} your grade is {grade}")