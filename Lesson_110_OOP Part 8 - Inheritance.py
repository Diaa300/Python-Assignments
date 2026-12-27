# ------------------------------
# -- OOP Part 8 - Inheritance --
# ------------------------------


class Food: # Base Class

    def __init__(self, name, price):

        self.name = name
        self.price = price

        print(f"{self.name} Is Created From Base Class")

    def eat(self):

        print("Eat Method From Base Class")

class Apple(Food): # Derived Class

    def __init__(self, name, price, amount):

        # Food.__init__(self, name)

        super.__init__(name, price)

        self.amount = amount

        print(f"{self.name} Is Created From Derived Class And Price Is {self.price} And Amount Is {self.amount}")

# food_one = Food("Pizza")                
food_two = Food("Pizza", 150)                
food_two.eat()