# A single Python dictionary can contain just a few key-value pairs or millions 
# of pairs. Because a dictionary can contain large amounts of data, Python lets 
# you loop through a dictionary. Dictionaries can be used to store information 
# in a variety of ways; therefore, several different ways exist to loop through 
# them. You can loop through all of a dictionary’s key-value pairs, through its 
# keys, or through its values.


# Looping Through All Key-Value Pairs

my_Name = {
    "Name:" : "Ashfaq",
    "NickName:": "Vishu",
    "FullName:": "Muhammad Ashfaq Vishu"
}

for key, value in my_Name.items():
    print("\n",key)
    print("\t",value)


# another example 
things_I_Like_In_MY_Friends = {
    "Aftab": " talking tone ",
    "Aziz" : "kindness",
    "Jamil": " calmness",
    "Waqas": " companey"
}

for key, value  in things_I_Like_In_MY_Friends.items():
    print("i like",key.title(),value.title())



# Looping Through All the Keys in a Dictionary
# The keys() method is useful when you don’t need to work with all of the 
# values in a dictionary. Let’s loop through the favorite_languages dictionary 
# and print the names of everyone who took the poll

Dict = {
    "Adam": "Go",
    "Ali" : "java",
     "Anwer": "Html",
     "Adil": "Javascript",
     "Ishfaq": "python"
        }


for name in Dict.keys():
    print(name.title())

# Looping Through All the values in a Dictionary
for name in Dict.values():
    print(name.title())

# looping through in both 
for Noom , Zubaan in Dict.items():
    print(Noom.title(),"Likes",Zubaan.title())


for Nooom in sorted(Dict.keys()):
    print(Nooom.title())

for noooom in sorted(Dict.values()):
    print(noooom.title())



# practice

# 6-5. players: Make a dictionary containing three major crciekt in the country .
# •	 Use a loop to print a sentence about each players, 
# •	 Use a loop to print the name of each player included in the dictionary.
# •	 Use a loop to print the name of each country included in the dictionary.
 
players = {
    "Paksitan" : "Farhan",
    "India" : "Ishan Kishan",
    "Afganistan" : "Noor Ahmad"   
}

for player in players.values():
    print(player.title(),"Is a Good player")

for crickter in players.values():
    print(crickter.title())

for country in players.keys():
    print(country.title())


