# What Is a List
# A list is a collection of items in a particular order. You can make a list that 
# includes the letters of the alphabet, the digits from 0–9, or the names of 
# all the people in your family. You can put anything you want into a list, and
# he items in your list don’t have to be related in any particular way. Because 
# a list usually contains more than one element, it’s a good idea to make the 
# name of your list plural, such as letters, digits, or names. 
# In Python, square brackets ([]) indicate a list, and individual elements 
# in the list are separated by commas. Here’s a simple example of a list that 
# contains a few kinds of bicycles:

List = ["Ashfaq", "Vishu", 16.6, 175, "Etc"]
print(List,'the data type of this is', type(List))


# Accessing Elements in a List
"""Lists are ordered collections, so you can access any element in a list by 
telling Python the position, or index, of the item desired. To access an element
in a list, write the name of the list followed by the index of the item 
enclosed in square brackets"""
List1 = ["How are you", 120, 12.34, "This is empty"]
# Accessing the elements on the index we want 
# ⭐ index start from zero .
print(List1[2])




# Index Positions Start at 0, Not 1
# Python considers the first item in a list to be at position 0, not position 1. 
# This is true of most programming languages, and the reason has to do with 
# how the list operations are implemented at a lower level. If you’re receiving 
# unexpected results, determine whether you are making a simple off-by-one 
# error.
# The second item in a list has an index of 1. Using this simple counting 
# system, you can get any element you want from a list by subtracting one 
# from its position in the list. For instance, to access the fourth item in a list, 
# you request the item at index 3.
# The following asks for the bicycles at index 1 and index 3:
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[1])
print(bicycles[3])


# negitive indexing 
#Python has a special syntax for accessing the last element in a list. By ask￾ing for the item at index -1, Python always returns the last item in the list:
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[-1])
print(bicycles[-3])


# using Individual Values from a List
# You can use individual values from a list just as you would any other vari￾able. For example, you can use concatenation to create a message based on 
# a value from a list.
# Let’s try pulling the first bicycle from the list and composing a message 
# using that value. 
bicycles1 = ['trek', 'cannondale', 'redline', 'specialized']
message1 = "My first bicycle was a " + bicycles[0].title() + "."
print(message1)


# practice 
# 3-1. Names: Store the names of a few of your friends in a list called names. Print 
# each person’s name by accessing each element in the list, one at a time
names = ["Aftab","ishfaq_AKA_Aziz","Jamil","Waqas"]
print(names[0])
print(names[1])
print(names[2])
print(names[3])


# 3-2. Greetings: Start with the list you used in Exercise 3-1, but instead of just 
# printing each person’s name, print a message to them. The text of each message 
# should be the same, but each message should be personalized with the person’s name. 
print(names[0],"Is charming personalty")
print(names[1],"is so kind clean hearted")
print(names[2],"is calm ")
print(names[3],"Is understandable")


#  3-3 Your Own List: Think of your favorite mode of transportation, such as a 
# motorcycle or a car, and make a list that stores several examples. Use your list 
# to print a series of statements about these items, such as “I would like to own a 
# Honda motorcycle.
# insted of this i will take things i like
fav_things = ["Cricket","Reading_Books","Hangout_with_friends","Spent time with family","stay_alone","Solving_math",]
things_i_hate = ["Social media","late night work","Off course coding", "Boring_people"]
print("i love cricket",fav_things[0])
print("I love to",fav_things[3])
print("i hate",things_i_hate[0])
print("i hate",things_i_hate[3])




