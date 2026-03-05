def make_pizza(size,*toppings):
    print("\n making a " + str(size)) 
    for topping in toppings:
        print('-' + topping)