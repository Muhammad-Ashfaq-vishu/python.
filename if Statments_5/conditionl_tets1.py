# At the heart of every if statement is an expression that can be evaluated as 
# True or False and is called a conditional test. Python uses the values True and 
# False to decide whether the code in an if statement should be executed. If a 
# conditional test evaluates to True, Python executes the code following the if
# statement. If the test evaluates to False, Python ignores the code following 
# the if statement.


# checking for Equality
# Most conditional tests compare the current value of a variable to a specific 
# value of interest. The simplest conditional test checks whether the value of a 
# variable is equal to the value of interest

name = "vishu"
name2 = "jamil"
print(name == "vishu")
print(name2 == "jamil")   # so they both give us true



# Ignoring Case When Checking for Equality
# Testing for equality is case sensitive in Python. For example, two values with 
# different capitalization are not considered equal
Name = "Vishu"
print(Name == "vishu") # this wrong because the python is case sensitive


# Checking for Inequality
# When you want to determine whether two values are not equal, you can 
# combine an exclamation point and an equal sign (!=). The exclamation 
# point represents not, as it does in many programming languages.

My_Name = "Vishu"

if name != 'Ishfaq':
    print("Ashfaq_vishu")




# Numerical Comparisons 
# Testing numerical values is pretty straightforward. For example, the follow￾ing code checks whether a person is 18 years old:

age = 18
print(age==18)

# You can also test to see if two numbers are not equal. For example, the 
# following code prints a message if the given answer is not correct:
answer = 18
if answer != 42:
    print("Answer is incorrect please try again!")

# and 
# Using and to Check Multiple Conditions
# To check whether two conditions are both True simultaneously, use the key￾word and 
# to combine the two conditional tests; if each test passes, the over￾all expression evaluates to
# True. If either test fails or if both tests fail, the 
# expression evaluates to False.

age1 = 18
age2 = 17
if age1 >= 15 and age2 >= 14:  
    print("you are right")   

# Or 
# Using or to Check Multiple Conditions
# The keyword or allows you to check multiple conditions as well, but it 
# passes when either or both of the individual tests pass. An or expression 
# fails only when both individual tests fail.

age3 = 20
age4 = 21
if age3 >= 19 or age4 >= 23:
    print("One condition work") 

# another example where both condtion is false 
age5 = 15
age6 = 14
if age5 >= 20 or age6 >= 18:
    print("Hello world")
else:
    print("You are correct both condtion is incrocet so the else block will run")



# Checking Whether a Value Is in a List
myList = ["jamil","waqas","Aftab","Aziz","Vishu"]

if 'Vishu' in myList:
    print("user alredy exist with that name")
else:
    print("User registred")    

# anothor example 

if "Ishfaq" in myList:
    print("User alredy exist with that name ")
else:
    print("New user added")



# Boolean Expressions
# As you learn more about programming, you’ll hear the term Boolean 
# expression at some point. A Boolean expression is just another name for a 
# conditional test. A Boolean value is either True or False, just like the value 
# of a conditional expression after it has been evaluated.
# Boolean values are often used to keep track of certain conditions, such 
# as whether a game is running or whether a user can edit certain content on 
# a website:
is_student = True
is_Godd_at_study = False




    
