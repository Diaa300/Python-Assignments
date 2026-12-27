# ---------------------------------
# -- OOP Part 7 => Magic Methods --
# ---------------------------------


class Skill:

    def __init__(self):

        self.skills = ["Html", "Css", "JavaScript"]

    def __str__(self):

        return f"This Is My Skills => {self.skills}"

    def __len__(self):

        return len(self.skills)

profile = Skill()
print(profile)
print(len(profile))



# print(profile.__init__)
# print(profile.__class__)


# my_string = "Diaa"

# print(type(my_string))
# print(my_string.__class__)
# print(dir(str))

# print("*" * 50)

# my_num = 7

# print(type(my_num))
# print(my_num.__class__)
# print(dir(str))

# print(str.upper(my_string))
