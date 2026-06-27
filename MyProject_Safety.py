from abc import ABC, abstractmethod
class Safety(ABC):

    def __init__(self, name, safety):
        self.name = name
        self.safety = 100
        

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
    def during_storm(self, safety):
        return safety - 20
class Chicken(Safety):
    def bad_weather(self):
        return f"{self.name} needs a fox-proof coop!"
    def predator_threat(self):
        return f"{self.name} fears foxes!"
    def during_storm(self, safety):
        return safety - 30
class Pig(Safety):
    def bad_weather(self):
        return f"{self.name} needs a sty!"
    def predator_threat(self):
        return f"{self.name} fears dogs!"
    def during_storm(self, safety):
        return safety - 25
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

    
