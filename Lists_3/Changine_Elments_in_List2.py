# Modifying Elements in a List
'''The syntax for modifying an element is similar to the syntax for accessing 
an element in a list. To change an element, use the name of the list followed 
by the index of the element you want to change, and then provide the new 
value you want that item to have.'''

MyList = ["why i am doing coding in life ", "why i take computer Science", "Doing coding with music is fun with lofi music"]
print(MyList)
MyList[0] = "because i dont know "
MyList[1] = "Because i hate biology and chemistry"
MyList[2] = "But with lofi music not rock"
print(MyList)


# Adding Elements to a List
# You might want to add a new element to a list for many reasons. For 
# example, you might want to make new aliens appear in a game, add new 
# data to a visualization, or add new registered users to a website you’ve 
# built. Python provides several ways to add new data to existing lists.


# Appending Elements to the End of a List
"""The simplest way to add a new element to a list is to append the item to the 
list. When you append an item to a list, the new element is added to the end 
of the list. Using the same list we had in the previous example, we’ll add the 
new element 'ducati' to the end of the list:"""
MyList1 = [12,"Vishu is Not a programmer", "Why coding is so boring without music", "How to get Flow state in coding"]
print(MyList1)
MyList1.append("Geting in flow state in coding jsut listen the lofi music and enjoy the problem solving")
print(MyList1)


# Inserting Elements into a List
# You can add a new element at any position in your list by using the insert()
# method. You do this by specifying the index of the new element and the 
# value of the new item.
MyList2 = ["What to write in this list i dont know", "What is your fav song", "I love to stay alone " "kiya me ik boring personlty kho"]
print(MyList2)
MyList2.insert(1,"Moji nahi lagta ki mi ik boring isnan kho because i hate boring peoples likin is ka ye matlab to nahi ki mi boring nahi kho skata.     i dont know .. ")
print(MyList2)



# Removing Elements from a List
""" Removing an Item Using the del Statement
If you know the position of the item you want to remove from a list, you can 
 use the del statement. """
# MyList3 = ["I am cute", "i am Good at math", "I love Ai", "I am boring "]
# print(MyList3)
# del MyList3(3)
# print(MyList3)
 

# Removing an Item Using the pop() Method
MyList4 =  ["this my another list item ", "another item",12,"Another","ok one last one"]
print(MyList4)
pop_MYList4 = MyList4.pop()
print(pop_MYList4) # so one element of the list is remove use pop method i think pop method remove random item i am not sure 
print(MyList4)



# Popping Items from any Position in a List
# You can actually use pop() to remove an item in a list at any position by 
# including the index of the item you want to remove in parentheses.
MyList5 = ["Ok is bar nahi liko ga ki this is my another list","what is list and what you think about list","Is list is useful"]
print(MyList5)
Pop_MyList5 = MyList5.pop(2)
print(Pop_MyList5)
print(MyList5)


# Removing an Item by Value
# Sometimes you won’t know the position of the value you want to remove 
# from a list. If you only know the value of the item you want to remove, you 
# can use the remove() method.
MyList6 = [12,23,34,23,"This time number warna number naraz kho jayingi"]
print(MyList6)
remove_MyList6 = MyList6.remove("This time number warna number naraz kho jayingi")
print(remove_MyList6)  # WHY THIS LINE RETRUN NONE 😐
print(MyList6)
# ⭐ The remove() method deletes only the first occurrence of the value you specify. If there’s 
# a possibility the value appears more than once in the list, you’ll need to use a loop to 
# d termine if all occurrences of the value have been removed


# practice✅

# 3-4. Guest List: If you could invite anyone, living or deceased, to dinner, who 
# would you invite? Make a list that includes at least three people you’d like to 
# invite to dinner. Then use your list to print a message to each person, inviting 
# them to dinner
Guest_list = ["Aftab","Waqas","AZIZ","Jamil"]
print(Guest_list[0],"The party is incomplete with you")
print(Guest_list[1],"please accept my invite",)
print(Guest_list[2],"The dinner is incomplete without your charm so please come")
print(Guest_list[3],"come and erase you tension")

# 3-5. Changing Guest List: You just heard that one of your guests can’t make the 
# dinner, so you need to send out a new set of invitations. You’ll have to think of 
# someone else to invite.
# •	 Start with your program from Exercise 3-4. Add a print statement at the 
# end of your program stating the name of the guest who can’t make it.
# •	 Modify your list, replacing the name of the guest who can’t make it with 
# the name of the new person you are inviting.
# •	 Print a second set of invitation messages, one for each person who is still 
# in your list
modify_list = Guest_list.pop(3)
print(Guest_list)
Guest_list.append("Rauf")
print(Guest_list)

# 3-6. More Guests: You just found a bigger dinner table, so now more space is 
# available. Think of three more guests to invite to dinner.
# •	 Start with your program from Exercise 3-4 or Exercise 3-5. Add a print
# statement to the end of your program informing people that you found a 
# bigger dinner table.
# •	 Use insert() to add one new guest to the beginning of your list.
# •	 Use insert() to add one new guest to the middle of your list.
# •	 Use append() to add one new guest to the end of your list.
# •	 Print a new set of invitation messages, one for each person in your list.
Guest_list.insert(0,"kami")
Guest_list.insert(1,"Imdad")
Guest_list.append("basir")
Guest_list.insert(2, "jamil")   # i will add jamil because without dinner is not possible 🥰
print(Guest_list)


# 3-7. Shrinking Guest List: You just found out that your new dinner table won’t 
# arrive in time for the dinner, and you have space for only two guests.
# •	 Start with your program from Exercise 3-6. Add a new line that prints a 
# message saying that you can invite only two people for dinner.
# •	 Use pop() to remove guests from your list one at a time until only two 
# names remain in your list. Each time you pop a name from your list, print 
# a message to that person letting them know you’re sorry you can’t invite 
# them to dinner.
# •	 Print a message to each of the two people still on your list, letting them 
# know they’re still invited.
# •	 Use del to remove the last two names from your list, so you have an empty 
# list. Print your list to make sure you actually have an empty list at the end 
# of your program.
print(Guest_list)

print(Guest_list[0],"Sorry you are not invted")
Guest_list.pop(0)

print(Guest_list[1],"sorry you are not invted")
Guest_list.pop(1)

print(Guest_list[3],"sorry you are not invited")
Guest_list.pop(3)

print(Guest_list[5],"sorry you are not invited")
Guest_list.pop(5)

print(Guest_list[6],"sorry you are not invited")
Guest_list.pop(6)

print(Guest_list[7],"sorry you are not invited")
Guest_list.pop(7)

print(Guest_list[2],"you are still invted")
print(Guest_list[4],"you are still inveted")
print(Guest_list)


# the program work until 4 index but not work after 5 index i dont't know why ..
#  awer deubbug karni ka koyi mod nahi kiwo ki mira fast/Roza he😐



