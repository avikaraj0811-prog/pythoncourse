radius = float(input("Enter the radius of your circle : "))
def circumference(radius):
    
    #the input statement is not showing in the terminal, what do i do?
    
    result = 2 * 3.142 * radius
    return result
print(f"{round(circumference(radius), 2)} is the circumference of your cicle of {radius:g} radius")

