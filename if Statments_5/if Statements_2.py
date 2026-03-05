# When you understand conditional tests, you can start writing if statements. 
# Several different kinds of if statements exist, and your choice of which to 
# use depends on the number of conditions you need to test. You saw several 
# examples of if statements in the discussion about conditional tests, but now 
# let’s dig deeper into the topic

# for example 
age = 18
if age >= 18:
    print("You are old enough to vote")
    print("Have you registered to vote yet?")

# if-else Statements

My_Age = 17
if My_Age >= 18:
    print("You can vote")
else:
    print("You can't vote ")


# The if-elif-else Chain
light = "Yellow"

if light == "Green":
    print("You can go")
elif light == "Yellow":
    print("Slow down")
elif light == "Red":
    print("Please Stop!")
else:
    print("Light is not working")

# Omitting the else Block
# light = "Yellow"

# if light == "Green":
#     print("You can go")
# elif light == "Yellow":
#     print("Slow down")
# elif light == "Red":
#     print("Please Stop!")        # you can remove the else block and it will still work with elif in python else block in not reqiure always


# Testing Multiple Conditions
My_Fav_Sports =  ["Cricket","Badminton","Football"]

if 'Cricket' in My_Fav_Sports:
    print("I love cricket more than myself")
if 'Badminton' in My_Fav_Sports:
    print("Sometime i play!")
if "Runing" in My_Fav_Sports:
    print("Ruunig")  # this will not work  because runing is not in the list
if "Football" in My_Fav_Sports:
    print("I Like CR7 SUuuuuuuuuuuuuuuuuuuuuuuu")



# practice 
# 5-3. Alien Colors #1: Imagine an alien was just shot down in a game. Create a 
# variable called alien_color and assign it a value of 'green', 'yellow', or 'red'.
# •	Write an if statement to test whether the alien’s color is green. If it is, print 
# a message that the player just earned 5 points.
# •	Write one version of this program that passes the if test and another that 
# fails. (The version that fails will have no output.)

alien_color = 'green'

if alien_color == "green":
    print("player just earned 5 points")

if alien_color == "Red":
    print("This have no output")


#  Alien Colors #2: Choose a color for an alien as you did in Exercise 5-3, and 
# write an if-else chain.
# •	 If the alien’s color is green, print a statement that the player just earned 
# 5 points for shooting the alien.
# •	 If the alien’s color isn’t green, print a statement that the player just earned 
# 10 points.
# •	 Write one version of this program that runs the if block and another that 
# runs the else block.

if alien_color == "green":
    print("Player just earned 5 points")
else:
    print("Player earned 10 points")



# 5-5. Alien Colors #3: Turn your if-else chain from Exercise 5-4 into an if-elif￾else chain.
# •	 If the alien is green, print a message that the player earned 5 points.
# •	 If the alien is yellow, print a message that the player earned 10 points.
# •	 If the alien is red, print a message that the player earned 15 points.
# •	 Write three versions of this program, making sure each message is printed 
# for the appropriate color alien.

if alien_color == "green":
    print("player just earned 5 points")
elif alien_color == "Yellow":
    print("Player just earned 10 points")
elif  alien_color == "Red":
    print("Game is over")


# 5-6. Stages of Life: Write an if-elif-else chain that determines a person’s 
# stage of life. Set a value for the variable age, and then:
# •	 If the person is less than 2 years old, print a message that the person is 
# a baby.
# •	 If the person is at least 2 years old but less than 4, print a message that 
# the person is a toddler.
# •	 If the person is at least 4 years old but less than 13, print a message that 
# the person is a kid.
# •	 If the person is at least 13 years old but less than 20, print a message that 
# the person is a teenager.
# •	 If the person is at least 20 years old but less than 65, print a message that 
# the person is an adult.
# •	 If the person is age 65 or older, print a message that the person is an 
# elder.

age = 13
if age <= 2:
    print("The person is a Baby")
elif age <= 13 :
    print("The person is a kid")
elif age <= 19 and age > 13:
    print("The person is a teen")    
elif age >= 19 and age < 65:
    print("the person is an adult")
elif age >= 65:
    print("The person is older")
else:
    print("or He might be an Alien")



# 5-7. Favorite Fruit: Make a list of your favorite fruits, and then write a series of 
# independent if statements that check for certain fruits in your list.
# •Make a list of your three favorite fruits and call it favorite_fruits.
# • Write five if statements. Each should check whether a certain kind of fruit 
# is in your list. If the fruit is in your list, the if block should print a statement, 
# such as You really like bananas

Fav_Fruits = ["Mango","Orange","Grapes"]

if 'Mango' in Fav_Fruits:
    print("I like mango")
if "Orange" in Fav_Fruits:
    print('i like orange')
if 'Grapes' in Fav_Fruits:
    print("I like Grapes")