# Defining a Tuple
# A tuple looks just like a list except you use parentheses instead of square 
# brackets. Once you define a tuple, you can access individual elements by 
# using each item’s index, just as you would for a list

tup = ("Hello its me tuple","Tuple","Vishu",12,34)
print(tup)


# we can acsess tup elments by their index like list 
print("\nthis is by index")
print(tup[0:3])
print(tup[0:4])
print(tup[0:2])



# Looping Through All Values in a Tuple
# You can loop over all the values in a tuple using a for loop, just as you did 
# with a list:
my_Tup = ("i love python but hate coding","I can code 12/16hr like netflix binge wtach but still hate coding","Empty one",12)
for tup in my_Tup:
    print("\n" ,tup)



# 4-13. Buffet: A buffet-style restaurant offers only five basic foods. Think of five 
# simple foods, and store them in a tuple.
# •	Use a for loop to print each food the restaurant offers.

food_tup = ["Omelet","Coffe","Bread","Cold_drink","Biryani"]

for food in food_tup:
    print("\n",food)