""""'You’ll often want to run through all entries in a list, performing the same 
task with each item. For example, in a game you might want to move every 
element on the screen by the same amount, or in a list of numbers you 
might want to perform the same statistical operation on every element. Or 
perhaps you’ll want to display each headline from a list of articles on a website. When you want to do the same action with every item in a list, you can 
use Python’s for loop """

MyList = ["Hello How are you i am back","tell me you fav movie ","my fav movies is 3Idoits, "]
for MyList in MyList:
    print(MyList)



# Doing More Work Within a for Loop

MyList2 = ["Vishu","Aftab","Aziz","waqas","Jamil"]

for MyList2 in MyList2:
    print(MyList2.title(),"YOU are Great")
    print("YOU have very soft herat", MyList2.title(),"\n")


# Indenting Unnecessarily After the Loop
'''If you accidentally indent code that should run after a loop has finished, that 
code will be repeated once for each item in the list. Sometimes this prompts 
Python to report an error, but often you’ll receive a simple logical error.
For example, let’s see what happens when we accidentally indent the 
line that thanked the magicians as a group for putting on a good show'''

My_List3 = ["Jamil","waqas","Aftab","Aziz"]

for My_list3 in My_List3:
    print(My_list3.title(),"You are Cute just kidding don't take serious")
    print(My_list3.title(),"You are Humble but not cute")

    
    print("Just joking you all are cute and Hubmle") 

# practice
# 4-1 Think of at least three kinds of your favorite fruits. Store these 
#  fruits names in a list, and then use a for loop to print the name of each  fruits.
# •	 Modify your for loop to print a sentence using the name of the  fruits 
# instead of printing just the name of the  fruits. For each  fruit you should 
# have one line of output containing a simple statement like I like this type of
#  fruit.
# •	 Add a line at the end of your program, outside the for loop, that states 
# how much you like this  fruit The output should consist of three or more lines 
# about the kinds of  fruit you like and then an additional sentence, such as 
# I really love this  fruit!


fav_fruits = ["Mango","Grapes","orange" ]

for fav_fruits in fav_fruits:
    print("i Like ",fav_fruits.title())


print("I love ",fav_fruits.title())   # this outside the loop so this will print only time 



# 4-2 Animals: Think of at least three different animals that have a common char￾acteristic. 
# Store the names of these animals in a list, and then use a for loop to 
# print out the name of each animal.
# •	 Modify your program to print a statement about each animal, such as 
# A dog would make a great pet.
# •	 Add a line at the end of your program stating what these animals have in 
# common. You could print a sentence such as Any of these animals would 
# make a great pet!

# ⭐ i will think about my 3 fav animal🥰

favAnimal = ["panda","cat","tiger"]

for i in favAnimal:
    print(i.title())
    print("The",i.title(),"is my fav")

print("Any of these animals would make a great pet!")