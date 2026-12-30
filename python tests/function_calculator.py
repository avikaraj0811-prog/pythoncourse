while True:
    print("Welcome to calculator!")
    operator = input("Enter an operation(+, *, -, /) : ")
    
    if operator not in ("+", "*", "-", "/"):
        print("Wrong input, try again")
    else:
        try:
            num1 = float(input("Enter the first number : "))
            num2 = float(input("Enter the second number : "))
        except ValueError:
            print("Please enter a valid number")

    def add(a,b):
        return a + b
    def subtract(a, b):
        return a - b
    def multiply(a,b):
        return a * b
    def divide(a, b):
        try:
            return a / b 
            
        except ZeroDivisionError:
            print("Please enter a number that is not zero(0)")
            return None
    if operator == "+":
        print(f"The sum of your two numbers is {add(num1,num2)}")
    elif operator == "-":
        print(f"The difference of your numbers is {subtract(num1,num2)}")
    elif operator == "*":
        print(f"The product of your numbers is {multiply(num1,num2)}")
    elif operator == "/":
        print(f"The quotient of your numbers is {divide(num1,num2)}")
    again = input("Do you want to calculate again? Yes or No? ")
    again = again.strip().lower()
    if again == "yes":
        continue 
    else:
        break