class Dog:
    def __init__ (self,color, breed):
        self.color = color
        self.breed = breed
    def dog (self):
        print(f"The dog breed, {self.breed}'s color is {self.color}")

a = Dog("brown", "labrador")
b = Dog("grey", "husky")

a.dog()
b.dog()