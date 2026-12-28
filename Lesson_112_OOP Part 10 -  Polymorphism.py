# ---------------------------------
# -- OO2 Part 20 => Polymorphism --
# ---------------------------------

n1 = 10
n2 = 20

print(n1 + n2)

s1 = "Hello"
s2 = "Diaa"

print(s1 + " " + s2)

print(len([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(len("Diaa Ragab"))
print(len({"Key_One": 1, "Key_Two" : 2}))


class A:

    def do_something(self):

        print("From Class A")

        raise NotImplementedError("Derived Class Must Implement This Method")


class B(A):

    def do_something(self):

        print("From Class b")

class C(A):

    def do_something(self):

        print("From Class C")


my_instance = B()
my_instance.do_something()