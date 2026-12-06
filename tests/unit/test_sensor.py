import pytest
from rivet.sensors import DistanceSensor, SimulatedDistanceSensor, SequenceDistanceSensor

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
    ("150","Une distance doit être un flottant ou un int"),
    (None,"Une distance doit être un flottant ou un int"),
    (-250.0,"Une distance ne peut pas être négative"),
    (float("nan"),"Une distance doit être finie"),
    (float("inf"),"Une distance doit être finie"),
    (float("-inf"),"Une distance doit être finie"),
]

@pytest.mark.parametrize("distance_m, error", test_false_values_list)
def test_create_simulated_distanceSensor_with_false_value(distance_m, error):
    with pytest.raises(ValueError, match=error):
        SimulatedDistanceSensor(distance_m)

test_distance_list_list = [
    [250.0, 180, 100, 220],
    [0, 180.0, 50, 220]
]

@pytest.mark.parametrize("distance_list", test_distance_list_list)
def test_create_sequence_distance_sensor_with_value(distance_list):
    sequence_sensor = SequenceDistanceSensor(distance_list)
    for distance_m in distance_list:
        assert sequence_sensor.read_distance_m() == distance_m


@pytest.mark.parametrize("distance_list", test_distance_list_list)
def test_create_sequence_distance_sensor_out_of_range(distance_list):
    sequence_sensor = SequenceDistanceSensor(distance_list)
    for _ in distance_list:
        sequence_sensor.read_distance_m()
    with pytest.raises(StopIteration, match="Plus de distances a mesurer"):
        sequence_sensor.read_distance_m()

test_distance_list_bad_list = [
    ("[250.0, 180, 100, 220]","La liste de distance doit être une liste"),
    (False,"La liste de distance doit être une liste"),
    (35,"La liste de distance doit être une liste")
]

@pytest.mark.parametrize("distance_list, error", test_distance_list_bad_list)
def test_create_sequence_distance_sensor_bad_list(distance_list, error):
    with pytest.raises(TypeError, match=error):
        SequenceDistanceSensor(distance_list)

test_distance_double_list_list = [
    ([250.0, 180, 100, 220],[0, 180.0, 50, 220])
]

@pytest.mark.parametrize("distance_list_one, distance_list_two", test_distance_double_list_list)
def test_create_sequence_distance_list_save(distance_list_one, distance_list_two):
    sequence_sensor_one = SequenceDistanceSensor(distance_list_one)
    sequence_sensor_two = SequenceDistanceSensor(distance_list_two)
    for i, distance_m in enumerate(distance_list_one):
        assert sequence_sensor_one.read_distance_m() == distance_m
        assert sequence_sensor_two.read_distance_m() == distance_list_two[i]

@pytest.mark.parametrize("distance_list", test_distance_list_list)
def test_create_sequence_distance_sensor_with_modified_list(distance_list):
    local_distance_list = distance_list.copy()
    sequence_sensor = SequenceDistanceSensor(local_distance_list)
    for i, distance_m in enumerate(local_distance_list):
        local_distance_list[i]=distance_m*2
        assert sequence_sensor.read_distance_m() == distance_m
