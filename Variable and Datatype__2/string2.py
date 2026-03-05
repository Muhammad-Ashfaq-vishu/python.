#string
"""A string is simply a series of characters. Anything inside quotes is considered a string in Python, and you can use single or double quotes around 
your strings like this: 
"This is a string."
'This is also a string."""

string = 'This is me string'
string2 = "this is also me string"


# Changing Case in a String with Methods
name = "ada lovelace"
print(name.title())

# or more methods 
name = "Ada Lovelace"
print(name.upper())
print(name.lower())


# Combining or Concatenating Strings
first_name = "ada"
last_name = "lovelace"
full_name = first_name + " " + last_name
print(full_name) 


# Exsersie 

# 2-3. Personal Message: Store a person’s name
#  in a variable, and print a mes￾sage to that
#  person. Your message should be simple, such as,
#  “Hello Eric, 
# would you like to learn some Python today?

message = "Hello vishu!"
print(message)


# 2-4. Name Cases: Store a person’s name in a variable, and then print that per￾son’s name in lowercase, uppercase, and titlecase.
Name = "Ashfaq vishu"
print(Name.lower())
print(Name.capitalize())
print(Name.title())


# 2-5. Famous Quote: Find a quote from a famous person you admire. Print the 
# quote and the name of its author. Your output should look something like the 
# following, including the quotation marks:
# Albert Einstein once said, “A person who never made a 
# mistake never tried anything new.”

Albert_Einstein = "“A person who Never made a mistake never tried anything new”"
print(Albert_Einstein)


# 2-6. Famous Quote 2: Repeat Exercise 2-5, but this time store the
# famous per￾son’s name in a variable called famous_person.
# Then compose your message and store it in a new variable called message. Print your message

famous_person = "“A person who Never made a mistake never tried anything new”"
message = famous_person
print(message)



# 2-7. Stripping Names: Store a person’s name, and include some whitespace 
# characters at the beginning and end of the name. Make sure you use each 
# character combination, "\t" and "\n", at least once.
# Print the name once, so the whitespace around the name is displayed.
# Then print the name using each of the three stripping functions, lstrip(), 
# rstrip(), and strip().

My_Name = "Muhammad \n Ashfaq \n vishu \t"
print(My_Name)
print(My_Name.lstrip())
print(My_Name.rstrip())
print(My_Name.strip())
