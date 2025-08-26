# Base class
class Vehicle:
    def move(self):
        pass

# Child classes
class Car(Vehicle):
    def move(self):
        print("Driving")

class Plane(Vehicle):
    def move(self):
        print("Flying")

class Boat(Vehicle):
    def move(self):
        print("Sailing")

# Trying them out
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()
