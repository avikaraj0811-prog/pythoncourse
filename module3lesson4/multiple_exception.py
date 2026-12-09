try:
    num1 = int(input("Enter a number : "))
    num2 = int(input("Enter a number : "))
    result = num1 / num2
    print("The result = ", result)
except ZeroDivisionError:
    print("Division by 0 is error")
except ValueError:
    print("Please valid whole numbers")
except:
    print("Wrong input")
else:
    print("No exception")
finally:
    print("This will print no matter what you try.")