#PYTHON CALCULATOR
operator = input("Enter an operator(+,-,*,/): ")
num1 = float(input("Enter your first num: "))
num2 = float(input("Enter your second num: "))
if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    print(num1 / num2)
else:
    print("please enter correctly! ")