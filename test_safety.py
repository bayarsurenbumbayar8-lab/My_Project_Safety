from Safety import Cow, Chicken, Pig, AnimalFactory
import pytest

def test_factory_creates_cow():
    animal = AnimalFactory.create("cow", "Rex")
    assert isinstance(animal, Cow)
def test_factory_creates_chicken():
    animal = AnimalFactory.create("chicken", "Whiskers")
    assert isinstance(animal, Chicken)

def test_factory_creates_pig():
    animal = AnimalFactory.create("pig", "Buddy")
    assert isinstance(animal, Pig)
def test_factory_unknown_raises():
    with pytest.raises(ValueError):
        AnimalFactory.create("dragon", "Smaug")

def test_polymorphism_weather():
    animals = [Cow("Rex"), Chicken("Whiskers"), Pig("Buddy")]
    results = [a.hide("weather") for a in animals]
    assert results[0] == "Rex slowly walks into the barn."
    assert results[1] == "Whiskers hurries into the fox-proof coop."
    assert results[2] == "Buddy lies around inside the sty."
    assert animals[0].safety == 80
    assert animals[1].safety == 65
    assert animals[2].safety == 78
def test_polymorphism_predator():
    animals = [Cow("Rex"), Chicken("Whiskers"), Pig("Buddy")]
    results = [a.hide("predator") for a in animals]
    assert results[0] == "Rex hides from the wolves."
    assert results[1] == "Whiskers scatters from the fox."
    assert results[2] == "Buddy locks into the sty, away from the dogs."

    assert animals[0].safety == 25
    assert animals[1].safety == 10
    assert animals[2].safety == 15
def test_cow_status():
    rex = Cow("Rex")
    assert rex.status() == "Rex      | safety  50"