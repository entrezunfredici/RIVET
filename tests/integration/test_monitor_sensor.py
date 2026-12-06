import pytest
from rivet import Radar, RadarMonitor
from rivet.sensors import SequenceDistanceSensor, SimulatedDistanceSensor

radar_config = {"min_detection_distance_m": 10, "max_detection_distance_m": 200}

test_monitor_list = [
    (radar_config,150,True),
    (radar_config,5,False),
]

@pytest.mark.parametrize("radar,distance_m,detection",test_monitor_list)
def test_monitor_with_sensor(radar, distance_m, detection):
    radar_instance = Radar(radar["min_detection_distance_m"],radar["max_detection_distance_m"])
    radar_sensor = SimulatedDistanceSensor(distance_m)
    radar_monitor = RadarMonitor(radar_instance, radar_sensor)

    assert radar_monitor.check_detection() == detection

sequence_config_list = [
    (
        radar_config,
        [250.0, 180.0, 100.0, 220.0],
        [False, True, True, False]
    ),
]

@pytest.mark.parametrize("radar, distance_list, detection_list", sequence_config_list)
def test_monitor_with_sequence_sensor(radar, distance_list, detection_list):
    radar_instance = Radar(radar["min_detection_distance_m"],radar["max_detection_distance_m"])
    radar_sensor = SequenceDistanceSensor(distance_list)
    radar_monitor = RadarMonitor(radar_instance, radar_sensor)

    for detection in detection_list:
        assert radar_monitor.check_detection() == detection
    with pytest.raises(StopIteration, match="Plus de distances a mesurer"):
        radar_monitor.check_detection()
