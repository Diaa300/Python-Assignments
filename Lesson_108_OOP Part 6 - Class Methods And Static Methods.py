# ----------------------------------------------------
# -- OOP Part 6 => Class Methods And Static Methods --
# ----------------------------------------------------

class Member:

    not_allowed_names = ["Hell", "Shit"]
    users_num = 0

    @classmethod
    def show_users_count(cls):

        print(f"We Have {cls.users_num} Users In Our System.")
    
    @staticmethod
    def say_hello():

        print("Hello From Static Method")


    def __init__(self, first_name, middle_name, last_name, gender):

        self.fname = first_name
        self.mname = middle_name
        self.lname = last_name
        self.gender = gender

        Member.users_num += 1

    def full_name(self):

        if self.fname in Member.not_allowed_names:

            raise ValueError("Name Not Allowed")

        return f"{self.fname} {self.mname} {self.lname}"

    def name_with_title(self):

        if self.gender == "Male":
            
            return f"Hello Mr {self.fname}"
        
        elif self.gender == "Female":
        
            return f"Hello Miss {self.fname}"

        else:

            return f"Hello {self.fname}"

    def get_all_info(self):

        return f"{self.name_with_title()}, Your Full Name Is: {self.full_name()}"

    def delete_user(self):

        Member.users_num -= 1 

        return f"User {self.fname} Deleted."
        
print(Member.users_num)

member1 = Member("Diaa", "Ragab", "El-Sayed", "Male")
member2 = Member("Yousef", "Amr", "El-Sayed", "Male")
member3 = Member("Eyad", "Hosny", "Adly", "Male")
member4 = Member("Ahmed", "Waeal", "Ahmed", "Male")
member5 = Member("Basma", "Ragab", "El-Sayed", "Female")
member6 = Member("Shit", "Hell", "Metal", "Suiiii")

print(Member.users_num)

print(member6.delete_user())

print(Member.users_num)

print(member5.get_all_info())

print("*" * 50)

Member.show_users_count()
Member.say_hello()