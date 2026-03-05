# Moving Items from One List to Another
# Consider a list of newly registered but unverified users of a website. After 
# we verify these users, how can we move them to a separate list of confirmed 
# users? One way would be to use a while loop to pull users from the list of 
# unconfirmed users as we verify them and then add them to a separate list of 
# confirmed users. Here’s what that code might look like



# Start with users that need to be verified, 
# and an empty list to hold confirmed users.

Un_Confirmed_User =  ["Vishu","Aftab","Jamil","Waqas"]
Confirmed = []

while Un_Confirmed_User:
    cur_user = Un_Confirmed_User.pop()

    print("Verfying user : ", cur_user.title())
    Confirmed.append(cur_user)
    print("\nThe following users have been confirmed:")
    for confirm in Confirmed:
        print(confirm.title())


# Removing All Instances of Specific Values from a List

Habits = ["be Alone","Less talk","bored youersef","NO junk and no Sugar"]

while 'bored youersef' in Habits:
    Habits.remove('bored youersef')
    print(Habits)



responses = {}

polling_active = True

while polling_active:
    # for person name and response
    name = input("Enter your name: ")
    response = input("Which mountain would you like to climb someday?: ")

    #store the response in the dict 
    responses[name] = response

    repeat = input("Would you like to let another person respond? (yes/ no) ")
    if repeat == 'no':
        polling_active =  False

        print("\n--- Poll Results ---")
        for name, response in responses.items():
           print(name + " would like to climb " + response + ".")