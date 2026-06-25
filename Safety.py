from abc import ABC, abstractmethod
class Safety(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def bad_weather(self):
        ...

    
class Cow(Safety):
    def bad_weather(self):
        return f"{self.name} needs a barn!"
class Chicken(Safety):
    def bad_weather(self):
        return f"{self.name} needs a fox-proof coop!"
class Pig(Safety):
    def bad_weather(self):
        return f"{self.name} needs a sty!"
animals = [Cow("Rex"), Chicken("Whiskers"), Pig("Buddy")]
for animal in animals:
    print(animal.bad_weather())
class AnimalFactory:
    _registry =  {"cow": Cow, "chicken": Chicken, "pig": Pig}


    @classmethod
    def create(cls, kind, name):
        animal_class = cls._registry.get(kind)
        if animal_class is None:
            raise ValueError(f"Unknown animal kind: {kind}")
        return animal_class(name)

AnimalFactory.create("cow", "Rex")

    
