# ----------------------------------------------------------
# -- OOP Part 4 => Instance Attributes And Methods Part 2 --
# ----------------------------------------------------------


class Member:

    def __init__(self, first_name, middle_name, last_name, gender):

        self.fname = first_name
        self.mname = middle_name
        self.lname = last_name
        self.gender = gender

    def full_name(self):

        return f'{self.fname} {self.mname} {self.lname}'

    def name_with_title(self):

        if self.gender == "Male":
            
            return f"Hello Mr {self.fname}"
        
        elif self.gender == "Female":
        
            return f"Hello Miss {self.fname}"

        else:

            return f'Hello {self.fname}'

    def get_all_info(self):

        return f"{self.name_with_title()}, Your Full Name Is: {self.full_name()}"
        

member1 = Member("Diaa", 'Ragab', 'El-Sayed', "Male")
member2 = Member("Yousef", 'Amr', 'El-Sayed', "Male")
member3 = Member("Eyad", 'Hosny', "Adly", "Male")
member4 = Member("Ahmed", 'Waeal', 'Ahmed', "Male")

print(member1.full_name())
print(member2.name_with_title())
print(member3.get_all_info())
print(member4.get_all_info())