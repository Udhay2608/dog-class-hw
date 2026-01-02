class Dog:
    animal = "dog"
    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

dog1 = Dog("Labrador", "Black")
dog2 = Dog("Beagle", "Brown")

print("Animal:", Dog.animal)
print("Breed:", dog1.breed, "Colour:", dog1.colour)
print("Breed:", dog2.breed, "Colour:", dog2.colour)
