num = int(input("Enter a number : "))
bin = ""
while num > 0:
    bin = str(num % 2) + bin
    num = num // 2
print(f"The binary form of you number is {bin}")