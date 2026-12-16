# Say whether a number is positive, negative or zero.
num = int(input("Enter a Number: "))
if num > 0 :
    print("Positive Number")
elif num == 0 :
    print("Number is Zero")
else:
    print("Negative Number")

# Say whether a number is even or odd.
num1 = int(input("Enter a Number: "))
if num1 % 2 ==0:
    print("Entered Number is Even")
else:
    print("Entered Number is Odd")

# Turn a mark out of 100 into a grade (A, B, C or F).
mark = int(input("Enter the Mark:"))
if mark >= 90 and mark <=100:
    print("Grade is A")
elif mark >=75 and mark < 90:
    print("Grade is B")
elif mark >= 50 and mark <75:
    print("Grade is C")
elif mark >=0 and mark <50:
    print("Grade is F")
else :
    print("Please Enter Valid Mark")

# Print the multiplication table for a number from 1 to 10.
num2 = int(input("Enter a number: "))
for i in range(1,11):
    print(f"{num2} * {i} = {num2 *i}")

# Add up the numbers from 1 to N with a loop.
num3 = int(input("Enter a Number "))
total = 0 
for i in range(1,num3+1):
    total = total + i
print(f"Sum = {total}")

# FizzBuzz for 1 to 30.
for i in range (1,31):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 ==0:
        print("Fizz")
    elif i% 5==0:
        print("Buzz")
    else:
        print(i)