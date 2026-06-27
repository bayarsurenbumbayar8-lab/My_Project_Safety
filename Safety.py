from abc import ABC, abstractmethod
class Safety(ABC):

    def __init__(self, name):
        self.name = name
        self.safety = 50
        
    
    @abstractmethod
    def hide(self, event):
        ...
    def status(self):
        return (f"{self.name:<8} | safety {self.safety:3d}")
    
    
class Cow(Safety):
    
   
    def hide(self, event):
        if event == "weather":
            self.safety += 30
            return f"{self.name} slowly walks into the barn."
        elif event == "predator":
            self.safety -= 25
            return f"{self.name} hides from the wolves."
    
        
       
class Chicken(Safety):
    
    def hide(self, event):
        if event == "weather":
            self.safety += 15
            return f"{self.name} hurries into the fox-proof coop."
        elif event == "predator":
            self.safety -= 40
            return f"{self.name} scatters from the fox."
class Pig(Safety):
    
    def hide(self, event):
        if event == "weather":
            self.safety += 28
            return f"{self.name} lies around inside the sty."
        elif event == "predator":
            self.safety -= 35
            return f"{self.name} locks into the sty, away from the dogs."



class AnimalFactory:
    _registry = {"cow": Cow, "chicken": Chicken, "pig": Pig}

    @classmethod
    def create(cls, kind, name):
        animal_class = cls._registry.get(kind)
        if animal_class is None:
            raise ValueError(f"Unknown animal kind: {kind}")
        return animal_class(name)

    
animals = [Cow("Rex"), Chicken("Whiskers"), Pig("Buddy")]
events = ["weather", "predator"]
print("Start of day:")
for a in animals:
    print("  " + a.status())
for event in events:
    print(f"\n--- A {event} threat hits the farm. ---\n")
    
    
    for animal in animals:
        before = animal.safety
        print(animal.hide(event))
        after = animal.safety
        lost = after - before
        print(f"  {animal.name} safety: {before} → {after} ({lost:+d})")
    
    
    print(f"\n{'Animal':<10} {'Safety':>8}")
    print("-" * 20)
    for animal in animals:
        print(f"{animal.name:<10} {animal.safety:>8}")
    rex = Cow("Rex")
print(repr(rex.status()))
