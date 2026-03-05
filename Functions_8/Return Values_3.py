"""A function doesn’t always have to display its output directly. Instead, it can 
process some data and then return a value or set of values. The value the 
function returns is called a return value. The return statement takes a value 
from inside a function and sends it back to the line that called the function. 
Return values allow you to move much of your program’s grunt work into 
functions, which can simplify the body of your program"""

# Returning a Simple Value

def get_name(first_name,Last_name):
    full_name = first_name + '' + Last_name
    return full_name.title()   # we we retrun something we can acess during print of the statment 
 
coder = get_name("Ashfaq","Vishu")
print(coder)

# Making an Argument Optiona
# Sometimes it makes sense to make an argument optional so that people 
# using the function can choose to provide extra information only if they 
# want to. You can use default values to make an argument optional.


# just a project in my mind lets try
def user_name(FirstName,Middle_Name,LastName):
    user = FirstName + ' ' +  Middle_Name + ' ' + LastName
    return user.title()

names = user_name("muhammad","Ashfaq","Vishu")
print(names)



# Returning a Dictionary
# A function can return any kind of value you need it to, 
# including more com￾plicated data structures like lists and 
# dictionaries. For example, the follow￾ing function takes 
# in parts of a name and returns a dictionary representing 
# a person:

def build_person(first_name,last_name):
    perosn = {'first': first_name, 'last': last_name}
    return perosn

persons = build_person(first_name="Ahfaq",last_name="Vishu")
print(persons)



# practice 
# 8-6. City Names: Write a function called city_country() that takes in the name 
# of a city and its country. The function should return a string formatted like this
def city_country(city,country):
    both = city + ' ' + country
    return both

boths = city_country(city='Peshawar',country='pakistan')
print(boths)


# 8-7. Album: Write a function called make_album() that builds a dictionary 
# describing a music album. The function should take in an artist name and an 
# album title, and it should return a dictionary containing these two pieces of 
# information. Use the function to make three dictionaries representing different 
# albums. Print each return value to show that the dictionaries are storing the 
# album information correctly.


def make_album(artist_name,title):
    dict = {'artist_name': artist_name,"title":title}
    return dict

karan_khan = make_album("Karan Khan","Zartaar")
print(karan_khan)
Honey_singh = make_album("Honey singh","Millionire")
print(Honey_singh)
young_stuners = make_album('Young_stuners','Agency')
print(type(young_stuners),young_stuners)


# 8-8. User Albums: Start with your program from Exercise 8-7. Write a while

 