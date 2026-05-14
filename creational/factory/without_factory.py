# Without Factory — object creation mixed into business logic

class Dog:
    def speak(self): return "Woof!"

class Cat:
    def speak(self): return "Meow!"

class Bird:
    def speak(self): return "Tweet!"

def get_animal(animal_type):
    # This if-else grows every time you add an animal
    if animal_type == "dog":
        return Dog()
    elif animal_type == "cat":
        return Cat()
    elif animal_type == "bird":
        return Bird()
    # Forgot to add? Runtime error. Adding new type = edit this function.

animal = get_animal("dog")
print(animal.speak())