# 1. Create a class (blueprint) for Smartphone
class Smartphone:
    # Constructor (to give each phone its own unique values)
    def _init_(self, brand, model, price):
        self.brand = brand   # attribute
        self.model = model   # attribute
        self.price = price   # attribute

    # Method (action the phone can do)
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def text(self, message):
        print(f"{self.brand} {self.model} sends message: {message}")

# 2. Inheritance (SuperPhone inherits from Smartphone)
class SuperPhone(Smartphone):
    def face_unlock(self):
        print(f"{self.brand} {self.model} unlocks with Face ID! 🔓")

# Create objects (real phones)
phone1 = Smartphone("Samsung", "Galaxy S21", 1200)
phone2 = SuperPhone("Apple", "iPhone 15", 1500)

# Use them
phone1.call("08012345678")
phone2.text("Hello Love 💕")
phone2.face_unlock()