# class BMW 
class BMW:
    def fuel_type(self):
        print("BMW uses petrol")

    def max_speed(self):
        print("BMW has a maximum speed of 250 km/h")

# class Ferrari 
class Ferrari:
    def fuel_type(self):
        print("Ferrari uses petrol")

    def max_speed(self):
        print("Ferrari has a maximum speed of 350 km/h")


# creating objects 
car1 = BMW()
car2 = Ferrari()

# Polymorphism 
for car in (car1, car2):
    car.fuel_type()
    car.max_speed()
    print()