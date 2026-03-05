# You’ll often find it useful to pass a list to a function, whether it’s a list of 
# names, numbers, or more complex objects, such as dictionaries. When you 
# pass a list to a function, the function gets direct access to the contents of 
# the list. Let’s use functions to make working with lists more efficient

def greet_user(names):
    for name in names:
        msg = "Hello" + ' ' + name.title() + "!"
        print(msg) 

usernames = ["Vishu","Jamil","Waqas"]
greet_user(usernames)


# Modifying a List in a Function
unprinted_desgins = ['iphone case','robot pendent', 'dodecahedron']
comp_models = []

while unprinted_desgins:
    current_desgin = unprinted_desgins.pop()
    print("Printing model: " + current_desgin)
    comp_models.append(current_desgin)

    for comp in comp_models:
        print(comp)



# practice 
# 8-9. Magicians: Make a list of crickter’s names. Pass the list to a function 
# called show_crcckter(), which prints the name of each crcickter in the list

crcickter = ["Virat Kholi","Ishan Kishan","Noor Ahamd", "Farhan","Head"]

def cricketer(names):
    print(names)

cricketer(crcickter)
cricketer(crcickter)
cricketer(crcickter)
cricketer(crcickter)
cricketer(crcickter)       # now call the function whehnever you want