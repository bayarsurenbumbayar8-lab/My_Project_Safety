from abc import ABC, abstractmethod

def limit(value, low=0, high=100):
    return max(low, min(high, value))

class Safety(ABC):
    def __init__(self, name):
        self.name = name
        self.stress = 0
        self.safety = 50
        self.energy = 100
    def respond(self, event):
        intensity = self.intensity_of(event)

        self.stress = limit(self.stress + intensity)
        self.safety = limit(self.safety - intensity)

        action = self.hide(event)

        self.stress = limit(self.stress - self.safety //4)
        return action
    
    def face_bad_weather(self):
        return self.respond("weather")
    
    def face_predator(self):
        return self.respond("predator")
    
    @abstractmethod
    def intensity_of(self, event):
        ...
    
    @abstractmethod
    def hide(self, event):
        ...
    def status(self):
        return (f"{self.name:<8} | stress {self.stress:3d} "
                f"|safety {self.safety:3d} | energy {self.energy:3d}")
        

   
    
class Cow(Safety):
    def intensity_of(self, event):
        return {"weather": 15, "predator": 25}.get(event, 10)
    
    def hide(self, event):
        
        if event == "weather":
            self.safety = limit(self.safety + 35)
            self.energy = limit(self.energy - 10)
            return f"{self.name} slowly walks into the barn."
        

        #predator
        self.safety = limit(self.safety + 10)
        self.stress = limit(self.stress + 70)
        self.energy = limit(self.energy -40)
        return f"{self.name} crowds into the herd, away from the wolves."
    

        
class Chicken(Safety):
    def intensity_of(self, event):
        return {"weather": 15, "predator": 25}.get(event, 10)

    def hide(self, event):
        if event == "weather":
            self.safety = limit(self.safety + 23)
            self.energy = limit(self.energy - 25)
            return f"{self.name} hurries into the fox-proof coop."
        

        #predator
        self.safety = limit(self.safety + 5)
        self.stress = limit(self.stress + 80)
        self.energy = limit(self.energy -40)
        return f"{self.name} scatters from the fox."

class Pig(Safety):
    def intensity_of(self, event):
        return {"weather": 15, "predator": 25}.get(event, 10)

    def hide(self, event):
        if event == "weather":
            self.safety = limit(self.safety + 40)
            self.energy = limit(self.energy - 4)
            return f"{self.name} lies around inside the sty."
        

        #predator
        self.safety = limit(self.safety + 36)
        self.stress = limit(self.stress + 60)
        self.energy = limit(self.energy -12)
        return f"{self.name} locks into the sty, away from the dogs."

class AnimalFactory:
    _registry =  {"cow": Cow, "chicken": Chicken, "pig": Pig}


    @classmethod
    def create(cls, kind, name):
        animal_class = cls._registry.get(kind)
        if animal_class is None:
            raise ValueError(f"Unknown animal kind: {kind}")
        return animal_class(name)

def run_demo():
    
    animals = [Cow("Rex"), Chicken("Whiskers"), Pig("Buddy")]
    events = ["weather", "predator", "weather"]

    print("Start of day:")
    for a in animals:
        print("  " + a.status())

    for event in events:
        print(f"\n--- A {event} threat hits the farm ---")
        for a in animals:
            print("  " + a.respond(event))
        for a in animals:
            print("  " + a.status())


if __name__ == "__main__":
    run_demo()
    
