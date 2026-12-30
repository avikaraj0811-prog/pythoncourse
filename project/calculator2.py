while True:
        print("Welcome to calculator!")
        user_input_operator = input("Enter the operator(only +, -, *, /) : ")
        if user_input_operator in "+-*/":
            if user_input_operator == "+":
                try:
                    user_choice_addition_num1 = int(input("Enter the first number you want to add : "))
                    user_choice_addition_num2 = int(input("Enter the second number you want to add : "))
                    sum = user_choice_addition_num1 + user_choice_addition_num2
                    print(f"The sum of your two numbers is {sum}")
                except ValueError:
                    print("Please try again and enter a valid whole number")
            elif user_input_operator == "-":
                try:
                    user_choice_subtraction_num1 = float(input("Enter the first number you want to subtract : "))
                    user_choice_subtraction_num2 = float(input("Enter the second number you want to subtract : "))
                    difference = user_choice_subtraction_num1 - user_choice_subtraction_num2 
                    print(f"The difference of your two numbers is {difference}")
                except ValueError:
                    print("Please try again and enter a valid whole number")
            elif user_input_operator == "*":
                try:
                    user_choice_multiplition_num1 = float(input("Enter the first number you want to multiply : "))
                    user_choice_multiplition_num2 = float(input("Enter the second number you want to multiply : "))
                    product = user_choice_multiplition_num1 * user_choice_multiplition_num2
                    print(f"The product of your two numbers is {product}")
                except ValueError:
                    print("Please try again and enter a valid whole number")
            elif user_input_operator == "/":
                try:
                    user_choice_division_num1 = float(input("Enter the first number you want to divide : "))
                    user_choice_division_num2 = float(input("Enter the second number you want to divide : "))
                    quotient = user_choice_division_num1 / user_choice_division_num2
                    remainder = user_choice_division_num1 % user_choice_division_num2
                    print(f"The quotient of your two numbers is {quotient}")
                    print(f"The remainder of your two numbers is {remainder}")
                except ValueError:
                    print("Please try again and enter a valid whole number")
                except ZeroDivisionError:
                    print("Please try again ")
        else:
            print("Wrong input, try again")
