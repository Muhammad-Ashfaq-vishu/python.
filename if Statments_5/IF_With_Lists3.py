# Checking for Special Items

Friend_List = ["Jamil","Waqas","Aftab","Aziz"]

# for Friend_List in Friend_List:
#     print("Hello",Friend_List.title(),".")

# print("How are you All")

# or second version of this code 

for Friend in Friend_List:
    if Friend == 'Jamil':
        print("Hello jamil")
else:
    print("Hello",Friend.title())


# Checking That a List Is Not Empty
MyList = []

if MyList:
    for value in MyList:
        print("Hello")
else:
    print("How are you")


    # practice 

# 5-8. Hello Admin: Make a list of five or more usernames, including the name 
# 'admin'. Imagine you are writing code that will print a greeting to each user 
# after they log in to a website. Loop through the list, and print a greeting to 
# each user:
# •	 If the username is 'admin', print a special greeting, such as Hello admin, 
# would you like to see a status report?
# •	 Otherwise, print a generic greeting, such as Hello Eric, thank you for logging in again

user_list = ["Vishu","Aftab","Jamil","Waqas","Aziz","admin"]

for user in user_list:
    if user in user_list and 'a':
        print("Wellcome",user.title())
    elif  user_list == 'admin':
        print("Hello admin")



# 5-10. Checking Usernames: Do the following to create a program that simulates 
# how websites ensure that everyone has a unique username.
# •	 Make a list of five or more usernames called current_users.
# •	 Make another list of five usernames called new_users. Make sure one or 
# two of the new usernames are also in the current_users list.
# •	 Loop through the new_users list to see if each new username has already 
# been used. If it has, print a message that the person will need to enter a 
# new username. If a username has not been used, print a message saying 
# that the username is available.
# •	 Make sure your comparison is case insensitive. If 'John' has been used, 
# 'JOHN' should not be accepted.

current_users = ["Vishu","Aftab","Jamil","Waqas","Aziz"]
new_users = ["Kami","Basir","Rauf","Vishu","Aziz"]

for name in new_users:
    if name not in current_users:
        print(name.title(),"the name is Avalible")
    if name in current_users :
        print(name.title(),"Please enter a new name")
    




