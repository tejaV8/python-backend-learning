class Vehicle:
    total_vehicles = 0

    def __init__(self, brand, model, rental_price):
        self.brand = brand
        self.model = model
        self.rental_price = rental_price
        Vehicle.total_vehicles += 1

    def display_details(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Rental Price: ₹{self.rental_price}")

    def calculate_rent(self, days):
        return self.rental_price * days


class Car(Vehicle):
    def __init__(self, brand, model, rental_price, seating_capacity):
        super().__init__(brand, model, rental_price)
        self.seating_capacity = seating_capacity

    def display_details(self):
        print("========== CAR DETAILS ==========\n")
        super().display_details()
        print(f"Seating Capacity: {self.seating_capacity}\n")


class Bike(Vehicle):
    def __init__(self, brand, model, rental_price, engine_capacity):
        super().__init__(brand, model, rental_price)
        self.engine_capacity = engine_capacity

    def display_details(self):
        print("========== BIKE DETAILS ==========\n")
        super().display_details()
        print(f"Engine Capacity: {self.engine_capacity} CC\n")


car1 = Car('Toyota', 'Innova', 2500, 7)
car2 = Car('Hyundai', 'Creta', 2000, 5)
bike1 = Bike('Royal Enfield', 'Classic 350', 800, 350)
bike2 = Bike('Yamaha', 'R15', 600, 155)

vehicles_with_days = [
    (car1, 3),
    (car2, 5),
    (bike1, 2),
    (bike2, 4)
]

for vehicle, days in vehicles_with_days:
    vehicle.display_details()
    print(f"Rental Duration: {days} days")
    print(f"Total Rent: ₹{vehicle.calculate_rent(days)}\n\n")

print("========== VEHICLE SUMMARY ==========\n")
print(f"Total Vehicles Created: {Vehicle.total_vehicles}")
