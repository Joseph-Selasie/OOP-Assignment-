# ---------------------
# Creating my own Class
#----------------------
class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")
        
        # Method to simulate charging the smartphone
    def charge(self, percentage):
        # battery level cannot exceed 100%
        if not hasattr(self, 'battery_level'):
            self.battery_level = 0
        self.battery_level = min(100, self.battery_level + percentage)
        print(f"{self.brand} {self.model} is charging to {self.battery_level}%.")

# inheritance eg: gaming smartphones that inherit from Smartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, price, battery_level, cooling_system):
        super().__init__(brand, model, price)
        self.battery_level = battery_level
        self.cooling_system = cooling_system

    # Extra method just for gaming smartphone
    def play_game(self, game):
        if self.battery_level > 10: 
            print(f"{self.brand} {self.model} is playing {game} with {self.cooling_system} cooling system.")
            self.battery_level -= 10
        else:
            print(f"{self.brand} {self.model} battery too low!")

# A general Vehicle class
class Vehicle:
    def move(self):
        pass  # this will be defined differently in each child class


# Car class inherits from Vehicle
class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")


# Plane class inherits from Vehicle
class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")


# Boat class inherits from Vehicle
class Boat(Vehicle):
    def move(self):
        print("Sailing on the water 🚤")


# ------------------------------
# TESTING THE PROGRAM
# ------------------------------

# Create two smartphone objects
phone1 = Smartphone("Samsung", "Galaxy S21", 70)
phone2 = GamingSmartphone("Asus", "ROG Phone 6", 80, 100, "Liquid Cooling")

# Use their methods
phone1.make_call("0241234567")       # Samsung makes a call
phone2.play_game("Call of Duty")     # Asus plays a game
phone2.charge(15)                    # Charge the gaming phone

# Show polymorphism with vehicles
print("\n--- Polymorphism in Action ---")
vehicles = [Car(), Plane(), Boat()]  # List of different vehicles
for v in vehicles:
    v.move()  # Each one moves in its own way