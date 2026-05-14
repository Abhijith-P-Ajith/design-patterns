# With Factory Method — creation logic encapsulated

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self): pass

class Dog(Animal):
    def speak(self): return "Woof!"

class Cat(Animal):
    def speak(self): return "Meow!"

class AnimalFactory:
    registry = {}

    @classmethod
    def register(cls, name, animal_class):
        cls.registry[name] = animal_class

    @classmethod
    def create(cls, name) -> Animal:
        animal_class = cls.registry.get(name)
        if not animal_class:
            raise ValueError(f"Unknown animal: {name}")
        return animal_class()

# Register once — adding new animal = just register it
AnimalFactory.register("dog", Dog)
AnimalFactory.register("cat", Cat)

animal = AnimalFactory.create("dog")
print(animal.speak())  # Woof!
# Adding new type never touches existing code