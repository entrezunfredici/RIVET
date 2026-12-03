import pytest
from rivet.sensors import DistanceSensor, SimulatedDistanceSensor

def test_create_distance_sensor():
    with pytest.raises(TypeError):
        DistanceSensor()

class IncompleteSensor(DistanceSensor):
    pass

def test_create_incomplete_sensor():
    with pytest.raises(TypeError):
        IncompleteSensor()

class ConcreteSensor(DistanceSensor):
    def read_distance_m(self) -> float:
        return 150

def test_create_concrete_sensor():
    sensor = ConcreteSensor()
    assert sensor.read_distance_m() == 150.0
    assert isinstance(sensor, DistanceSensor)
    assert isinstance(sensor, ConcreteSensor)


test_distance_list = [150, 0, 250.0]

@pytest.mark.parametrize("distance_m", test_distance_list)
def test_create_SimulatedDistanceSensor_with_value(distance_m):
    simulated_sensor = SimulatedDistanceSensor(distance_m)
    assert simulated_sensor.read_distance_m() == distance_m

test_false_values_list = [
    ("150","La distance doit être un flottant ou un int"),
    (None,"La distance doit être un flottant ou un int"),
    (-250.0,"Une distance ne peut pas être négative"),
    (float("nan"),"Une distance doit être finie"),
    (float("inf"),"Une distance doit être finie"),
    (float("-inf"),"Une distance doit être finie"),
]

@pytest.mark.parametrize("distance_m, error", test_false_values_list)
def test_create_SimulatedDistanceSensor_with_false_value(distance_m, error):
    with pytest.raises(ValueError, match=error):
        SimulatedDistanceSensor(distance_m)


