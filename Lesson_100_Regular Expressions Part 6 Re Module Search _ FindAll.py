# ---------------------------------------------------
# -- Regex: Using search() and findall() in Python --
# ---------------------------------------------------
# search()  -> Finds the first match inside a string
# findall() -> Returns a list of all matches (or an empty list if none found)
# ---------------------------------------------------
# Basic Email Regex Pattern: [A-z0-9\.]+@[A-z0-9]+\.(com|net|org|info)
# ---------------------------------------------------


import re

# my_search = re.search(r"[A-Z]", "Diaa Ragab")

# print(my_search)
# print(my_search.span())
# print(my_search.string)
# print(my_search.group())

# is_email = re.search(r"[A-z0-9\.]+@[A-z0-9]+\.(com|net|org|info)", "Diaa@gemail.com")

# if is_email:

#     print("This A Valid Email")

# else:

#     print("This Not A Valid Email")    


email_input = input("Please Write Your Email: ")

search = re.findall(r"[A-z0-9\.]+@[A-z0-9]+\.com|net|org|info", email_input)

empty_list = []

if search != []:

    empty_list.append(search)

    print("Email Added")

else:

   print("Invalid Email")

for email in empty_list:

    print(email)