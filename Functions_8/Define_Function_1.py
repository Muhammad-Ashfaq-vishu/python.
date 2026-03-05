# Defining a Function
# Here’s a simple function named greet_user() that prints a greeting:

def greet_user():
    print("Hello To Functions")

greet_user()     # calling the function



# Passing Information to a Function
def greet_user2(username):
    print("Welcome to function",username.title())

greet_user2('vishu')


# practicce 
# 8-1. Message: Write a function called display_message() that prints one
# sen￾tence telling everyone what you are learning about in this chapter. Call the 
# function, and make sure the message displays correctly.

def disply_message():
    print("I am learning function in this chapter")

disply_message()




# 8-2. Favorite Book: Write a function called favorite_book() that accepts one 
# parameter, title. The function should print a message, such as One of my 
# favorite books is Alice in Wonderland. Call the function, making sure to 
# include a book title as an argument in the function call.

def fav_book(title):
    print("My fav book is",title)

fav_book("Can't Hurt me")

 