# Using the range() Function
# Python’s range() function makes it easy to generate a series of numbers. 
# For example, you can use the range() function to print a series of numbers 
# like this:

for value in range(0,5):
    print(value)
# or 
for value in range(50,100):   # last digit is not included
    print(value)



# Using range() to Make a List of Numbers
# If you want to make a list of numbers, you can convert the results of range()
# directly into a list using the list() function. When you wrap list() around a 
# call to the range() function, the output will be a list of numbers.
# In the example in the previous section, we simply printed out a series of 
# numbers. We can use list() to convert that same set of numbers into a list:
number =list(range(0,12))
print(number)

# We can also use the range() function to tell Python to skip numbers 
# in a given range. For example, here’s how we would list the even numbers 
# between 1 and 10:
even_Num = list(range(2,10,2))   #the last 2 will be added to the first two mean i if we have 3 intger in range() first and third will be added 
print(even_Num) 


# You can create almost any set of numbers you want to using the range()
# function. For example, consider how you might make a list of the first 10 
# square numbers (that is, the square of each integer from 1 through 10). In 
# Python, two asterisks (**) represent exponents. Here’s how you might put 
# the first 10 square numbers into a list

squares = []

for value in range(1,11):
     squares.append(value**2)
     print(squares)
    


# Simple Statistics with a List of Numbers
# A few Python functions are specific to lists of numbers. For example, you 
# can easily find the minimum, maximum, and sum of a list of numbers:
List = [12,23,34,45,65,34,43]
print(min(List))
print(max(List))
print(sum(List))



# List Comprehensions
# The approach described earlier for generating the list squares consisted of 
# using three or four lines of code. A list comprehension allows you to generate 
# this same list in just one line of code. A list comprehension combines the 
# for loop and the creation of new elements into one line, and automatically 
# appends each new element. List comprehensions are not always presented 
# to beginners, but I have included them here because you’ll most likely see 
# them as soon as you start looking at other people’s code.

sq = [value**2 for value in range(1,11)]
print(sq)


sq1 = [number+12 for number in range(1,20)]
print(sq1)


# practice

# 4-3. Counting to Twenty: Use a for loop to print the numbers from 1 to 20, 
# inclusive.

for num in range(1,21):
    print(num)

# 4-6. Odd Numbers: Use the third argument of the range() function to make a list 
# of the odd numbers from 1 to 20. Use a for loop to print each number

for value in range(1,21,2):
    print(value)


# 4-7. Threes: Make a list of the multiples of 3 from 3 to 30. Use a for loop to 
# print the numbers in your list.

list1 = []

for value in range(1,31):
    list1.append(value*3)
    print(list1)


# 4-8. Cubes: A number raised to the third power is called a cube. For example, 
# the cube of 2 is written as 2**3 in Python. Make a list of the first 10 cubes (that 
# is, the cube of each integer from 1 through 10), and use a for loop to print out 
# the value of each cube.
list2 = []

for value in range(1,11):
    list2.append(value**3)
    print(list2)



# 4-9. Cube Comprehension: Use a list comprehension to generate a list of the 
# first 10 cubes

list3 = [value**3 for value in range(1,11)]
print(list3)