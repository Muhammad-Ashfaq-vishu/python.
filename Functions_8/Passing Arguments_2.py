# Because a function definition can have multiple parameters, a function call 
# may need multiple arguments. You can pass arguments to your functions 
# in a number of ways. You can use positional arguments, which need to be in 
# the same order the parameters were written; keyword arguments, where each 
# argument consists of a variable name and a value; and lists and dictionaries 
# of values. Let’s look at each of these in turn.

# Positional Arguments
"""When you call a function, Python must match each argument in the function call with a parameter in the function definition. 
The simplest way to 
do this is based on the order of the arguments provided. Values matched 
up this way are called positional arguments.
To see how this works, consider a function that displays information 
about pets. The function tells us what kind of animal each pet is and the 
pet’s name, as shown here:"""              


def friend_info(name,age):
    print('\n My friend name is',name)
    print("\n His age is",age)

friend_info("jamil",19)
# Multiple Function Calls
friend_info("Aftab",19)
friend_info("waqas",19)
friend_info("aziz",19)


# Order Matters in Positional Arguments
"""You can get unexpected results if you mix up the order of the arguments in 
a function call when using positional arguments:"""
 
friend_info(19,"Vishu") # so the order matters 


# Keyword Arguments
"""A keyword argument is a name-value pair that you pass to a function. You 
directly associate the name and the value within the argument, so when you 
pass the argument to the function, there’s no confusion (you won’t end up
with a harry named Hamster). Keyword arguments free you from having 
to worry about correctly ordering your arguments in the function call, and 
they clarify the role of each value in the function call.
Let’s rewrite pets.py using keyword arguments to call describe_pet():"""
                                                        
def myfunc(Name,Age):
    print("My Name is",Name,"and my age is",Age)

myfunc(Name="Vishu",Age=19)



# Default Values
# When writing a function, you can define a default value for each parameter. 
# If an argument for a parameter is provided in the function call, Python uses 
# the argument value. If not, it uses the parameter’s default value. So when 
# you define a default value for a parameter, you can exclude the correspond￾ing 
# argument you’d usually write in the function call. Using default values 
# can simplify your function calls and clarify the ways in which your functions 
# are typically used

def myfunc2(Name1,age=19):
    print("My name is",Name1,"and my age is",age)

myfunc2(Name1="Vishu")


# Equivalent Function Calls
# Because positional arguments, keyword arguments, and default values can 
# all be used together, often you’ll have several equivalent ways to call a function. 
# Consider the following definition for describe_pets() with one default 
# value provided:


# practice 
# 8-3. T-Shirt: Write a function called make_shirt() that accepts a size and the 
# text of a message that should be printed on the shirt. The function should print 
# a sentence summarizing the size of the shirt and the message printed on it.
# Call the function once using positional arguments to make a shirt. Call the 
# function a second time using keyword arguments.

def make_shirt(size,text_message):
    print("The size of the shirt is",size,"and the message on the shirt is",text_message)

make_shirt("xl","Python is cool")
make_shirt(size=2,text_message="what is the meaning of the python is it a snake?")


# 8-4. Large Shirts: Modify the make_shirt() function so that shirts are large 
# by default with a message that reads I love Python. Make a large shirt and a 
# medium shirt with the default message, and a shirt of any size with a different 
# message.

def maake_shirt2( message,size="Large",):
    print("The size is",size,"an the message is",message)

maake_shirt2(message="Hey i love python")



# 8-5. Cities: Write a function called describe_city() that accepts the name of 
# a city and its country. The function should print a simple sentence, such as 
# Reykjavik is in Iceland. Give the parameter for the country a default value.
# Call your function for three different cities, 

def describe_city(city_name,country="pakistan"):
    print(city_name,"is in",country)

describe_city(city_name="peshawar")
describe_city(city_name="Lahore")
describe_city(city_name="multan")


