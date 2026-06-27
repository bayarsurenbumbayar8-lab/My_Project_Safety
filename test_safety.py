from Safety import Safety, Cow, Chicken, Pig, AnimalFactory
import pytest



def test_factory_creates_cow():
    animal = AnimalFactory.create("cow", "Rex")
    assert isinstance(animal, Cow)


def test_factory_unknown_raises():
    with pytest.raises(ValueError):
        AnimalFactory.create("dragon", "Smaug")


def test_weather_increases_safety():
    rex = Cow("Rex")
    before = rex.safety
    rex.face_bad_weather()
    assert rex.safety > before          


def test_predator_costs_energy():
    buddy = Pig("Buddy")
    before = buddy.energy
    buddy.face_predator()
    assert buddy.energy < before        



def test_same_event_gives_different_outcomes():
    cow = Cow("Rex")
    chicken = Chicken("Whiskers")
    pig = Pig("Buddy")
    for a in (cow, chicken, pig):
        a.respond("predator")
    
    assert chicken.stress > cow.stress
    assert chicken.stress > pig.stress


def test_cow_shelters_best_from_weather():
    cow = Cow("Rex")
    chicken = Chicken("Whiskers")
    for a in (cow, chicken):
        a.respond("weather")
    assert cow.safety > chicken.safety



def test_stats_stay_limited():
    rex = Cow("Rex")
    for _ in range(20):
        rex.respond("predator")
        rex.respond("weather")
    assert 0 <= rex.stress <= 100
    assert 0 <= rex.safety <= 100
    assert 0 <= rex.energy <= 100



def test_respond_returns_action_string():
    rex = Cow("Rex")
    line = rex.face_bad_weather()
    assert "Rex" in line and "barn" in line