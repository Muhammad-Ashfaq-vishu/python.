# The while Loop in Action
# You can use a while loop to count up through a series of numbers. For 
# example, the following while loop counts from 1 to 5:


num1 = 1

while  num1 <= 5:
    print(num1)
    num1 += 1


# Using break to Exit a Loop

num2 = 1

while num2 <= 5:
    print(num2)
    break
print(num2)



# You can use the break statement in any of Python’s loops. For example, you could use 
# break to quit a for loop that’s working through a list or a dictionary


# Using continue in a Loop

cur_Num = 0

while cur_Num < 10:
    print(cur_Num)
    cur_Num += 1
    if cur_Num % 2 == 0:
        continue
    print(cur_Num)
 


prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

# message = ""
#    while message != 'quit':
#  message = input(prompt)
#  print(message)
    

message = ""

while message != "quit":
   message = input(prompt)
   print(message) 




