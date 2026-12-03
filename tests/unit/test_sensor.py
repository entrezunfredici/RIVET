import pytest
from rivet.sensors import DistanceSensor, IncompleteSensor, ConcreteSensor

def test_create_distance_sensor():
    with pytest.raises(TypeError):
        DistanceSensor()

def test_create_incomplete_sensor():
    with pytest.raises(TypeError):
        IncompleteSensor()

def test_create_concrete_sensor():
    sensor = ConcreteSensor()
    assert sensor.read_distance_m() == 150
