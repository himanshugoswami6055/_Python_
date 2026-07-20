class property:
    location ="New Delhi"
    pincode=110068

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __add__(self, other):                      # DUNDER OR MAGIC METHOD
        return self.age + other.age
    
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Location: {self.location}, Pincode: {self.pincode}"

class house(property):
    def __init__(self, name, age, house_no):
        super().__init__(name, age)                     # overiding the constructor of the parent class
                                                        #overloading is not possible in python, we can achieve it by using default arguments
        self.house_no = house_no

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}, House No: {self.house_no}, Location: {self.location}, Pincode: {self.pincode}")
    
    @classmethod
    def get_location(cls):
        cls.location = "Mumbai"  # changing the location for all instances of the class
        return cls.location
    
    @staticmethod
    def get_pincode():
        return property.pincode  # accessing the pincode of the parent class
    
# creating a object to call the methods of the class ( during initaializing an object contructor is called automatically)
house1 = house("John Doe", 30, "A-101")
house2 = house("Jane Doe", 25, "B-202")
### end of creating objects

# dunder methods are called automatically when we use the operators on the objects of the class
print(house1 + house2)  # using the __add__ method to add the ages of two instances
print(house1)  # using the __str__ method to print the details of the instance

######

# calling the methods of the class using the object of the class
house1.display()
print(house.get_location())
print(house.location)
print(house1.get_pincode())


               ######   abstraction   ######

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

