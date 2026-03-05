# The input() function pauses your program and waits for the user to enter 
# some text. Once Python receives the user’s input, it stores it in a variable to 
# make it convenient for you to work with.
# For example, the following program asks the user to enter some text, 
# then displays that message back to the user

# sample the input 
name = input("Enter your name: ")
age = int(input("Enter your age: "))
# now run this code in the terminal 
print("His name is ", name)
print("His age is",age)



# practie 
# 7-1. Rental Car: Write a program that asks the user what kind of rental car they 
# would like. Print a message about that car, such as “Let me see if I can find you 
# a Subaru.”

car = input("What kind of rental  car you like Sir Let me see if I can find you  a Subaru. :  ")
print(car)


# 7-2. Restaurant Seating: Write a program that asks the user how many people 
# are in their dinner group. If the answer is more than eight, print a message saying 
# they’ll have to wait for a table. Otherwise, report that their table is ready

people = int(input("How many people are in their dinner group: "))

if people > 8:
    print("they’ll have to wait for a table")
else:
    print("Your table is ready")