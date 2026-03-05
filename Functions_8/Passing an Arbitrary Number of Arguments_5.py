# Sometimes you won’t know ahead of time how many arguments a function 
# needs to accept. Fortunately, Python allows a function to collect an arbi￾trary number of arguments from the calling statement.


def friends(*All_Freinds):
    print(All_Freinds)

friends("jamil")
friends("waqas","Aftab","Aziz","Rauf")



# Using Arbitrary Keyword Arguments
# def biuld_profile(first,last,*user_info):
#     profile = {}

#     profile["first Name"] = first
#     profile["Last name"] = last

#     for keys , value in user_info.items():
#         profile[keys] = value
#         return profile
    
# user_profile = biuld_profile("Muhammad","Ashfaq")
   

# print(user_profile)

