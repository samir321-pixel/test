# 1 ---
# Create a class named `Vehicle`.
# The constructor should accept two parameters: `name` and `volume`.

class Vehicle:
    def __init__(self, name, volume):
        self.name = name
        self.volume = volume


vehicle_obj = Vehicle("Car", 20)
vehicle_obj = Vehicle("Car2", 30)
vehicle_obj = Vehicle("Car3", 0)


# 2 ---
# create a class `Transport`
# In the constructor initialize an empty array `vehicles`.
class Transport:

    def __init__(self, vehicles):
        self.vehicles = []
        # super().__init__(volumne)

    @classmethod
    def add_vehicle(self, vehicle, ):
        if vehicle.volume > 0:
            self.vehicles.append(vehicle)
        return vehicles


Transport.add_vehicle(vehicle_obj)
# 3 ---
# Add a method named `add_vehicle` to the `Transport` class.
# The method should take a parameter named `vehicle`, representing an instance of the Vehicle class.
# Add the vehicle to the vehicles list only if its volume is greater than zero.


# 4 ---
# Implement a method named `total_volume` within the `Transport` class.
# This method should return a dictionary that groups the total volume of vehicles by their respective names.

# 5 ---
# Create a subclass named `ShippingLine`, inheriting from the Transport class.
# Override the `add_vehicle` method in the ShippingLine class.
# Modify the method so that it only adds vehicles with names containing the word `ship`.

# 6 ---
# Create four instances of the `Vehicle` class with the names ("car", "cargo_ship", "car", "ship").
# Ensure that the volume for each vehicle is a positive integer.
# Instantiate objects of both the `Transport` class and the `ShippingLine` class.
# Add all four vehicles to each of these objects.
