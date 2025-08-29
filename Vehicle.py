# Base class
class Vehicle:
    def move(self):
        pass  # placeholder, to be defined later

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Try them out
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()