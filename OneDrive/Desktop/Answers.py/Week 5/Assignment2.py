class Vrooms:
    def __init__(self, name):
        self.name = name

    def start_engine(self):
        return f"{self.name}'s engine started!"
    

class Car(Vrooms):
    def __init__(self, name, move):
        super().__init__(name)
        self.move = move
        

    def start_engine(self):
        print(f"Hurry!!{self.name}'s engine started! It's {self.move} away 🙆‍♀️😭")


class Boat(Vrooms):
    def __init__(self, name, move):
        super().__init__(name)
        self.move = move
   

    def start_engine(self):
        print(f"Hurry!!{self.name}'s engine started! It's {self.move} away 🙆‍♀️😭")


class Plane(Vrooms):
    def __init__(self, name, move):
        super().__init__(name)
        self.move = move
        

    def start_engine(self):
        print(f"Hurry!!{self.name}'s engine started! It's {self.move} away 🙆‍♀️😭")


class Bike(Vrooms):
    def __init__(self, name, move):
        super().__init__(name)
        self.move = move
        

    def start_engine(self):
        print(f"Hurry!!{self.name}'s engine started! It's {self.move} away 🙆‍♀️😭")


class Train(Vrooms):
    def __init__(self, name, move):
        super().__init__(name)
        self.move = move
       

    def start_engine(self):
        print(f"Hurry!!{self.name}'s engine started! It's {self.move} away 🙆‍♀️😭")


print("All aboard the Vrooms Express! 🚗✈️🚢🚲🚆 Let's get moving!")
mode_of_transport = input("How will you be travelling today honey? Choose your mode of transport (car, boat, plane, bike, train): ").strip().lower()

if mode_of_transport == "car":
    vehicle = Car("Car", "driving")
elif mode_of_transport == "boat":
    vehicle = Boat("Boat", "sailing")
elif mode_of_transport == "plane":
    vehicle = Plane("Plane", "flying")
elif mode_of_transport == "bike":
    vehicle = Bike("Bike", "pedaling")
elif mode_of_transport == "train":
    vehicle = Train("Train", "chugging")
else:
    print("Invalid mode of transport. Please choose from car, boat, plane, bike, or train.")
    exit()

vehicle.start_engine()

