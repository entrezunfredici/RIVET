import pytest
from rivet.sensors import DistanceSensor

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
