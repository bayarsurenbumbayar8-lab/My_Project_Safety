from Safety import Cow, Chicken, Pig, AnimalFactory
import pytest

def test_factory_creates_cow():
    animal = AnimalFactory.create("cow", "Rex")
    assert isinstance(animal, Cow)
def test_factory_unknown_raises():
    with pytest.raises(ValueError):
        AnimalFactory.create("dragon", "Smaug")

def test_cow_badweather():
    rex = Cow("Rex")
    assert rex.bad_weather() == "Rex needs a barn!"
def test_cow_predator_threat():
    rex = Cow("Rex")
    assert rex.predator_threat() == "Rex fears wolves!"
def test_chicken_badweather():
    whiskers = Chicken("Whiskers")
    assert whiskers.bad_weather() == "Whiskers needs a fox-proof coop!"
def test_cow_predator_threat():
    whiskers = Chicken("Whiskers")
    assert whiskers.predator_threat() == "Whiskers fears foxes/hawks!"
def test_pig_badweather():
    buddy = Pig("Buddy")
    assert buddy.bad_weather()=="Buddy needs a sty!"
def test_pig_predator_threat():
    buddy = Pig("Buddy")
    assert buddy.predator_threat()=="Buddy fears human!"
def test_polymorphism():
    animals = [Cow("Rex"), Chicken("Whiskers"), Pig("Buddy")]
    results = [a.bad_weather() for a in animals]
    assert results[0] == "Rex needs a barn!"
    assert results[1] == "Whiskers needs a fox-proof coop!"
    assert results[2] == "Buddy needs a sty!"
def test_polymorphism():
    animals = [Cow("Rex"), Chicken("Whiskers"), Pig("Buddy")]
    results = [a.predator_threat() for a in animals]
    assert results[0] == "Rex fears wolves!"
    assert results[1] == "Whiskers fears foxes/hawks!"
    assert results[2] == "Buddy fears human!"