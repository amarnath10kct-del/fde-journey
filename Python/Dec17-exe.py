# Make a list of 5 fruits and print the first and last.
fruits = ["Apple","Orange","Banana","Berries","Pear"]
print(f"{fruits[1]} and {fruits[4]}")

# Print the list reversed using slicing.
fruits = ["Apple","Orange","Banana","Berries","Pear"]
print(fruits[::-1])

# Add up a list of numbers without sum().
num = [10,2,3,4,5]
total=0
for index,x in  enumerate(num, start=1):
    total= total+x
print(total)

# Find the largest number without max().
num = [1,2,3,4,5]
maxs = 0
for index,x in  enumerate(num, start=1):
    if x > maxs :
        maxs = x
print(maxs)

# Count how many numbers are even.
num = [1,2,3,4,5]
count =0
for index,x in  enumerate(num, start=1):
    if x%2==0:
        count+=1
print(count)

# # Remove duplicates while keeping the order.
# num = [2,2,3,4,3]
# ans = []


# # Read 5 numbers from input into a list
# num = []
# for x in range(5):
#     x = int(input())
#     num.append(x)
# print(num)

# Square every number with a list comprehension.
num = [1,2,3,4,5]
ans =[]
for index, x in enumerate(num , start=1):
    ans = [x**x for x in num]
print(ans)

# Keep only the numbers above 10 with a comprehension.
res =[x for x in ans if x > 10]
print(res)


# Find the second-largest number.


# Merge two lists and sort the result.

for x in 