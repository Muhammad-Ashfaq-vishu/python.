# Sometimes you’ll want to store a set of dictionaries in a list or a list of 
# items as a value in a dictionary. This is called nesting. You can nest a set 
# of dictionaries inside a list, a list of items inside a dictionary, or even a 
# dictionary inside another dictionary. Nesting is a powerful feature, as the 
# following examples will demonstrate


# A List of Dictionaries

name1 = {"name": "Anwer","age" : 27}
name2 = {"name": "Ali","age" : 19}
name3 = {"name": "khan","age" : 60}

people = [name1,name2,name3]

for peop in people:
    print(peop)


# A list in a dict 
phone = {
    "name" : ["Iphone","Sumsung","lava","oppo"]
}
print(phone)




# A Dictionary in a Dictionary
dict1 = {
    "Name ": "Vishu",
    "age ": "19,",
    "is_student" : "True",
    "Dict2": {
        "country":"Paksitan",
        "Likes": "Crciket",
        "Dislikes":"Noting"
    }
}

print(dict1)
print(dict1["Dict2"])



# practice 
# 6-8. Pets: Make several dictionaries, where the name of each dictionary is the 
# name of a pet. In each dictionary, include the kind of animal and the owner’s 
# name. Store these dictionaries in a list called pets. Next, loop through your list 
# and as you do print everything you know about each pet

cat = {"pet": "cat", "Owner":"Me"}
Tiger = {"Pet": "tiger",'Owner':"Ali"}  # i know he said pet but we can also keep tiger and lion as a pet 😜😎
lion = {"pet":"lion","owner":"Adil"}

pets = [cat,Tiger,lion]

for pet in pets:
    print(pet)

# 6-9. Favorite Places: Make a dictionary called favorite_places. Think of three 
# names to use as keys in the dictionary, and store one to three favorite places 
# for each person. To make this exercise a bit more interesting, ask some friends 
# to name a few of their favorite places. Loop through the dictionary, and print 
# each person’s name and their favorite places

fav_places = {
    "Waqas":"Chitral",
    "Jamil":"Muree",
    "Me":"MyHome Towen"
}
for keys, val in fav_places.items():
    print(keys.title(),"Likes",val.title())


# 6-11. Cities: Make a dictionary called cities. Use the names of three cities as 
# keys in your dictionary. Create a dictionary of information about each city and 
# include the country that the city is in, its approximate population, and one fact 
# about that city. The keys for each city’s dictionary should be something like 
# country, population, and fact. Print the name of each city and all of the infor￾mation you have stored about it

cities = {
    "Peshawar" : {
        "Countery":"Pakistan",
  "popuation":"aprox 1cr",
  "facts":" in lahore Anar kali bazaar is the oldest bazaar of Asia"
    },
    "Lahore" : {
        "Countery":"Pakistan",
  "popuation":"aprox 1cr",
  "facts":" in lahore Anar kali bazaar is the oldest bazaar of Asia"
    },
    "Islamabad" : {
         "Countery":"Pakistan",
  "popuation":"aprox 5 lakh",
  "facts":" islamabad is the second beautyfull captial in the world"
    },
}

print(cities)
