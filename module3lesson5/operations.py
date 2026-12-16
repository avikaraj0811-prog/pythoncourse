import math
num = 23.56
num_floorvalue = math.floor(num)
print(f"The floor value of {num} is {num_floorvalue}")
num_ceilvalue = math.ceil(num)
print(f"The ceil value of {num} is {num_ceilvalue}")
num2 = 10
num3 = -15
print("The value of num2 after copying the sign from num3 is ", math.copysign(num2,num3))
num4 = -96
print("The absolute value of num4 is  ", math.fabs(num4))
x = 24
y = 56
print("The HCF of x and y is ", math.gcd(x,y))