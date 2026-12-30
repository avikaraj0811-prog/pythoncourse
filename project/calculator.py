while True:
    print("Welcome to calculator!")
    operator = input("Enter an operation(+, -, *, /) : ")

    if operator not in ("+", "-", "*", "/"):
        print("Wrong input, try again")
    else:
        try:
            num1 = float(input("Enter the first number : "))
            num2 = float(input("Enter the second number : "))
        except ValueError:
            print("Please enter a valid number")

    def add(a, b):
        return a+b

    def subtract(a, b):
        return a-b

    def multiply(a, b):
        product = a*b
        return a*b

    def divide(a, b):
        if b == 0:
            return None
        return a / b



    if operator == "+":
            print(f"The sum of your numbers is {add(num1,num2)}")
            
            
    elif operator == "-":
            print(subtract(num1, num2))
            
    elif operator == "*":
            print(multiply(num1, num2))
    
    elif operator == "/":
            print(divide(num1, num2))

    again = input("Do you want to calculate again? (yes/no): ")
    again = again.strip().lower()
    if again == "yes":
        continue 
    else:
        break
        



            
                

        