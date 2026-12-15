# Print your name, city and goal on three lines.
name = "Amar"
city = "Coimbatore"
goal = "Backend Developer"
print("Name: ", name)
print("City: ", city)
print("Goal: ", goal)

# Store two numbers and print their sum, difference, product and quotient.
a = int(input("Enter a number:"))
b = int(input("Enter a number:"))
print("Sum : ",a+b)
print("Difference : ",a-b)
print("Product : ",a*b)
print("Quotient : ",a/b)

# Ask the user for their name and greet them.
name = input("Enter your name:")
print(f"Hello,{name}! Welcome to Python.")

# Ask for an age and print the age they'll be in 5 years.
age = int(input("Enter your age:"))
print(f"Your current age is {age}")
after_age = age + 5
print(f"Your age after 5 years will be{after_age}")

# Convert Celsius to Fahrenheit using F = C × 9/5 + 32.
celsius = float(input("Enter the temperature in Celsius:"))
fahrenheit = (celsius * 9/5) + 32
print(f"The temperature in Fahrenheit is {fahrenheit}")

# Ask for the length and width of a rectangle and print its area and perimeter.
length  = float(input("Enter the length of the rectangle:"))
width  = float(input("Enter the width of the rectangle:"))
area = length * width
perimeter = 2 * (length + width)
print(f"The area of the rectangle is {area}")
print(f"The perimeter of the rectangle is {perimeter}")

# Ask for a number and print its square and cube.
number = int(input("Enter a number:"))
square = number * number
cube = number * number * number
print(f"The square of the number is {square}")
print(f"The cube of the number is {cube}")

# Swap two variables without using a third one: a, b = b, a
a = int(input("Enter a number:"))
b = int(input("Enter a number:"))
print(f"Before swapping: a = {a}, b = {b}")
a,b = b,a
print(f"After swapping: a = {a}, b = {b}")

# Ask for a number of minutes and print it as hours and minutes, using // and %.
minutes = int(input("Enter the number of minutes:"))
hours = minutes //60
remaining_minutes = minutes % 60
print(f"Hours: {hours}, Minutes: {remaining_minutes}")

# Ask for a price and a quantity, then print the total with 18% GST added.
product = int(input("Enter the price of the product:"))
quantity = int(input("Enter the quantity of the product:"))
subtotal = product * quantity
gst = subtotal * 0.18
total = subtotal + gst
print(f"Subtotal: {subtotal}")
print(f"GST: {gst}")
print(f"Total: {total}")
