# ----------------------------------
# -- OOP Part 11 => Encapsulation --
# ----------------------------------

# class Member:

#     def __init__(self, name):

#         self.name = name  # Public

# one = Member("Diaa")
# print(one.name)
# one.name = "Youssef"
# print(one.name)

print("*" * 50)

# class Member:

#     def __init__(self, name):

#         self._name = name  # Protected

# one = Member("Diaa")
# print(one._name)
# one.name = "Youssef"
# print(one._name)

print("*" * 50)

class Member:

    def __init__(self, name):

        self.__name = name  # Private

    def say_hello(self):

        return f"Hello {self.__name}"

one = Member("Diaa")
print(one.say_hello())

print(one._Member__name)

print("*" * 50)