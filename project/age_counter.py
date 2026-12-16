age = int(input("Enter your age : "))
if age is int:
    if age % 2 == 0:
        print(f"Your age, {age}, is an even number.")
    else:
        print(f"Your age, {age}, is an odd number.")
else:
    print("Sorry, you entered something wrong, please try again")