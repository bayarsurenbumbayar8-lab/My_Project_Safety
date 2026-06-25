from abc import ABC, abstractmethod
class Safety(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def bad_weather(self):
        ...
    @abstractmethod
    def predator_threat(self):
        ...
    
    
class Cow(Safety):
    def bad_weather(self):
        return f"{self.name} needs a barn!"
    def predator_threat(self):
        return f"{self.name} fears wolves!"
class Chicken(Safety):
    def bad_weather(self):
        return f"{self.name} needs a fox-proof coop!"
    def predator_threat(self):
        return f"{self.name} fears foxes/hawks!"
class Pig(Safety):
    def bad_weather(self):
        return f"{self.name} needs a sty!"
    def predator_threat(self):
        return f"{self.name} fears human!"
animals = [Cow("Rex"), Chicken("Whiskers"), Pig("Buddy")]
for animal in animals:
    print(animal.bad_weather())
for animal in animals:   
    print(animal.predator_threat())
class AnimalFactory:
    _registry =  {"cow": Cow, "chicken": Chicken, "pig": Pig}


    @classmethod
    def create(cls, kind, name):
        animal_class = cls._registry.get(kind)
        if animal_class is None:
            raise ValueError(f"Unknown animal kind: {kind}")
        return animal_class(name)

rex = AnimalFactory.create("cow", "Rex")
print(rex.bad_weather())

    
