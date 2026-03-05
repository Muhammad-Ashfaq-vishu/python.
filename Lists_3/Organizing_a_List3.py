# Organizing a List
"""Often, your lists will be created in an unpredictable order, because you can’t 
always control the order in which your users provide their data. Although 
this is unavoidable in most circumstances, you’ll frequently want to present 
your information in a particular order. Sometimes you’ll want to preserve the 
original order of your list, and other times you’ll want to change the origi￾nal order. 
Python provides a number of different ways to organize your lists, 
depending on the situation."""


# Sorting a List Permanently with the sort() Method
"""Python’s sort() method makes it relatively easy to sort a list. Imagine we 
have a list of cars and want to change the order of the list to store them 
alphabetically. To keep the task simple, let’s assume that all the values in 
the list are lowercase"""
cars = ["Bmw","Audi","Civic","Toyota","Hilux"]
Sort_car = cars.sort()
print(cars)


# Sorting a List Temporarily with the sorted() Function
"""To maintain the original order of a list but present it in a sorted order, you 
can use the sorted() function. The sorted() function lets you display your list 
in a particular order but doesn’t affect the actual order of the list.
Let’s try this function on the list of cars"""

MyList = ["zhir agya Hum","This is another element","What you think about is ALiens Exist"]
print(MyList)
print(sorted(MyList))  # this sort the list just for this line
print(MyList)



# Printing a List in Reverse Order
"""To reverse the original order of a list, you can use the reverse() method. 
If we originally stored the list of cars in chronological order according to 
when we owned them, we could easily rearrange the list into reverse chron￾ological order"""


MyList2 = [1,2,3,4,5,6,7,8,9]
print(MyList2)
MyList2.reverse()
print(MyList2)


# Finding the Length of a List
# You can quickly find the length of a list by using the len() function
MyList3 = [1,2,3,4,5,6,7,8]
print("The length of the list is:",len(MyList3))


# '''3-8. Seeing the World: Think of at least five places in the world you’d like to 
# visit.
# • Store the locations in a list. Make sure the list is not in alphabetical order.
# •Print your list in its original order. Don’t worry about printing the list neatly, 
# just print it as a raw Python list.
# •Use sorted() to print your list in alphabetical order without modifying the 
# actual list.
# •Show that your list is still in its original order by printing it.
# • Use sorted() to print your list in reverse alphabetical order without chang￾ing the order of the original list.
# • Show that your list is still in its original order by printing it again.
# • Use reverse() to change the order of your list. Print the list to show that its 
# order has changed.
# • Use reverse() to change the order of your list again. Print the list to show 
# it’s back to its original order.
# • Use sort() to change your list so it’s stored in alphabetical order. Print the 
# list to show that its order has been changed.
# • Use sort() to change your list so it’s stored in reverse alphabetical order.
# Print the list to show that its order has changed.'''


Fav_Place = ["Dir","London","Tokyo","Mexico","NewYork"]
print(Fav_Place)
print(sorted(Fav_Place))
print(Fav_Place)
Fav_Place.reverse()
print(Fav_Place)
Fav_Place.reverse()
print(Fav_Place)
Fav_Place.sort()
print(Fav_Place)
Fav_Place.sort()
print(Fav_Place)