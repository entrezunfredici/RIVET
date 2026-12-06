from .base import DistanceSensor
from rivet.utils.utils import check_distance

class SequenceDistanceSensor(DistanceSensor):
    def __init__(self, distance_list: list[float]):
        if distance_list is None or isinstance(distance_list, bool) or not isinstance(distance_list, list):
            raise TypeError("La liste de distance doit être une liste")
        self.distance_list = distance_list.copy()
        self.i = 0

    def read_distance_m(self) -> float:
        if self.i >= len(self.distance_list):
            raise StopIteration("Plus de distances a mesurer")
        distance_m = check_distance(self.distance_list[self.i])
        self.i += 1
        return distance_m
