# Animal Safety Project

## Topic
My word was `Safety`. I model a system where different livestock animals
have to keep themselves safe when a threat hits the farm.

## Structure

-`Safety` — abstract base class with `hide(event)` as abstract method and `status()` as shared method
-`Cow`, `Chicken`, `Pig` — subclasses that inherit from `Safety`
-`AnimalFactory` — Factory pattern that builds animals from a text label


## Where the polimorphism is
`hide(event)` — same method call, different text response AND different safety change per animal AND per event. Two dimensions of difference.
The safety score `(self.safety)` starts at 50 and gets modified differently by each animal.

## OOP concepts used
- Abstraction (abstract base class with `@abstractmethod`)
- Inheritance (`Cow`, `Chicken`, `Pig` inherit from `Safety`)
- Polymorphism (each subclass overrides `hide`, which changes state)
- Factory pattern (`AnimalFactory` builds animals from a label)

## Testing and tools
- Tested with pytest. Tests check behaviour and state changes
- Run the demo with `python Safety.py`; run tests with `pytest`.
- Version controlled with git.
