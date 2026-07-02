number1 = float(input("Enter first number: "))
num1 = int(number1)
sign = input("enter your sign (+, -, *, /):")
number2 = float(input("enter your number:"))
num2 = int(number2)
if sign == "+":
    print("your number is :", num1 + num2)
elif sign == "-":
    print("your number is :", num1 - num2)
elif sign == "*":
    print("your number is :", num1 * num2)
elif sign == "/":
    if num2 == 0:
        print("error zero is not divisible", num1 / num2)
else:
    print("please enter a +,-,*,/")



