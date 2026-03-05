# age of my frineds

friend_age = {"waqas": 19,"Jamil":19.1}
print(friend_age)
print(friend_age["Jamil"])
print(friend_age["waqas"]) #we can also print thier values using thier keys
print(type(friend_age))  # so this is a simple dict that we store data in a key value pair




# Adding New Key-Value Pairs
# Dictionaries are dynamic structures, and you can add new key-value pairs 
# to a dictionary at any time. For example, to add a new key-value pair, you 
# would give the name of the dictionary followed by the new key in square 
# brackets along with the new value
my_dict = {"Head":"89Runs","Warner":"90","AdamZampa": "3wik"}
print(my_dict)
my_dict["AdamZampa"] = "2wick"
my_dict["Head"] = "just_80_Runs"
print(my_dict)


# Starting with an Empty Dictionary
my_dict1 = {}

my_dict1["Name"] = "Vishu"
my_dict1["Age"] = 19
my_dict1["Is_student"] = True
print(my_dict1)
print("the type of my_dict1 is",type(my_dict1))
print(my_dict1["Name"])  # WE CAN FIND A SINGLE VALUE LIKE THIS


# Removing Key-Value Pairs
# When you no longer need a piece of information that’s stored in a diction￾ary,
# you can use the del statement to completely remove a key-value pair. 
# All del needs is the name of the dictionary and the key that you want to 
# remove

cricket_Players = {"ViratKholi":"Batsman","TrentBolt":"Bowler","Hardik_pandya":"AllRounder"}
print(cricket_Players,type(cricket_Players))
#we can delete a value like this using thier keys
del cricket_Players["Hardik_pandya"]
print(cricket_Players) # so Mr hardik pandya is deleted



# A Dictionary of Similar Object
my_friend_Profs = {
    'waqas':'BsNursing',
    'Aftab':'BsMlt',
    'Aziz' : 'BsMlt',
    'Jamil': "BsComputer Engineering"
}
print(my_friend_Profs)
print('Jamil profs is ',my_friend_Profs["Jamil"])
print("Aftab profs is",my_friend_Profs["Aftab"])



# practice
# 6-1. Person: Use a dictionary to store information about a person you know.
# Store their first name, last name, age, and the city in which they live. You 
# should have keys such as first_name, last_name, age, and city. Print each 
# piece of information stored in your dictionary

# i know about me so i will store my info 😀
vishu = {
    "name":"Ishfaq vishu",
    "age" : 19,
     "Is_student" : True, 
     "Department": "Software engineering",
     "Life Goals" : "To live life with peace"

}
print("His name is ", vishu["name"])
print("His age is", vishu["age"])
print("Is He is Student",vishu["Is_student"])
print("His department is",vishu["Department"])
print("His Goal is ", vishu["Life Goals"])


# 6-2. Favorite Numbers: Use a dictionary to store people’s favorite numbers.
# Think of five names, and use them as keys in your dictionary. Think of a favorite 
# number for each person, and store each as a value in your dictionary. Print 
# each person’s name and their favorite number. 

people  = {
 "Mine" : 5,
 "Person1": 3,
 "person2" : 23,
 "person3" : 12,
 "person4" : 4
}

print('MY fav number is',people["Mine"])
print("person1 fav number is",people["Person1"])
print("person2 fav number is",people["person2"])
print("person3 fav number is",people["person3"])
print("person4 fav number is",people["person4"])


