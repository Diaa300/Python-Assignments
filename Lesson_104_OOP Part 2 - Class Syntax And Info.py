# Class: blueprint/constructor (not "Construtor") for creating objects (instances)
# Syntax: class MyClass: -> PascalCase (UpperCamelCase); contains attributes & methods
# __init__: dunder/magic initializer called automatically on instantiation
# self: reference to the current instance (1st param; keep name 'self' by convention)
# Missing/practical note: avoid mutable class defaults; use type hints & __repr__ for debugging

class member:

    def __init__(self):

        print("A New Member Has Been Added")


member1 = member()
member2 = member()
member3 = member()

print(member1.__class__)

my_dict = {
    'name' : "Diaa",
    'age' : '16',
    'monthly_salary' : 5000,
    'yearly_salary' : '' # Somthing
}