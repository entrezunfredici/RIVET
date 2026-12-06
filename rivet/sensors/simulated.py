from rivet.utils.utils import check_distance
from .base import DistanceSensor

class SimulatedDistanceSensor(DistanceSensor):
    def __init__(self, distance_m: float):
        self.distance_m = check_distance(distance_m)

    def read_distance_m(self) -> float:
        return self.distance_m
