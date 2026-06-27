# Animal Safety Project

## Topic
My word was `Safety`. I modelled system where different livestock animals need different kinds of safety. 

## Structure
- `Safety` - an abstract base class. It defines that every animal must have a `bad_weather()` and `predator_threat()` method, but doesn't say what the thing is.
-`Cow`, `Chicken`, and `Pig` - subclasses that inherit from `Safety`. Each one implements `bad_weather()` and `predator_threat()` in its own way ({Rex needs a barn, Whiskers needs a fox-proof coop, Buddy needs a sty},
{Rex fears wolves, Whiskers fears foxes, Buddy fears dogs}).

## Where the polimorphism is
The `bad_weather` and `predator_threat` methods are polymorphic. When I loop over a list of different animals and call `bad_weather` or `predator_threat` on each, every animal responds in its own way, even though I call the method the same way each time.

## OOP concepts used
- Abstraction (abstract base class with @abstractmethod)
- Inheritance (Cow,Chicken, and Pig inherit from Safety)
- Polymorphism (each subclass overrides bad_weather()and predator_threat())
- Factory pattern (AnimalFactory builds animals from a label)

## Testing and tools
- Tested with pytest (one test per animal, plus a polymorphism test
  and Factory tests)
- Version controlled with git