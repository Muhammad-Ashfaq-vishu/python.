# Slicing a List
# To make a slice, you specify the index of the first and last elements you 
# want to work with. As with the range() function, Python stops one item 
# before the second index you specify. To output the first three elements 
# in a list, you would request indices 0 through 3, which would return ele￾ments 0, 1, and 2.

Fav_people= ["Raj shamani ","Cba Arsalan","Sam ALtman","Jack ma"]
print(Fav_people[0:3])
print(Fav_people[:3])
print(Fav_people[2:3])
print(Fav_people[0:])



# Looping Through a Slice
# You can use a slice in a for loop if you want to loop through a subset of 
# the elements in a list.
print("Here are my fav people")
for people in Fav_people[0:2]:
    print(people)
    


# Copying a List
# Often, you’ll want to start with an existing list and make an entirely new list 
# based on the first one. Let’s explore how copying a list works and examine 
# one situation in which copying a list is useful.
# To copy a list, you can make a slice that includes the entire original list 
# by omitting the first index and the second index ([:]). This tells Python to 
# make a slice that starts at the first item and ends with the last item, produc￾ing a copy of the entire list.
# For example, imagine we have a list of our favorite foods and want to 
# make a separate list of foods that a friend likes. This friend likes everything 
# in our list so far, so we can create their list by copying ours:


my_things = ["laptop","Phone","Wallet"]
Friend_things = my_things[:]


print("My things is",my_things)
print("my friend thing is",Friend_things)

my_things.append('watch')
Friend_things.append('ball')    #check the result both will be differ

print("My things is",my_things)
print("my friend thing is",Friend_things)

# practice 

# . Make a copy of the list of Fruits, and call it friend_Fruits.
# Then, do the following:
# •	 Add a new Fruits to the original list.
# •	 Add a different Fruits to the list friend_Fruits.
# •	 Prove that you have two separate lists. Print the message, My favorite 
# Fruits are:, and then use a for loop to print the first list. Print the message, 
# My friend’s favorite Fruits are:, and then use a for loop to print the sec￾ond list. 
# Make sure each new Fruits is stored in the appropriate list.

fav_fruits = ["Mango","Grapes","orange" ]
Friend_Fruits = fav_fruits[:]
print("THis is my fav fruits",fav_fruits)
print("this is my friend fav fruits",Friend_Fruits)

fav_fruits.append("cherry")
Friend_Fruits.append("banana")
for value in fav_fruits:
    print("this is my fav fruits ",value)
    print("this is my friend fruits ",value)




# list yaha par hoti he hatm ✔
