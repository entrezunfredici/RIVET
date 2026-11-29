import pytest
from rivet.sensors import DistanceSensor

def test_create_distance_sensor():
    with pytest.raises(TypeError):
        DistanceSensor()
