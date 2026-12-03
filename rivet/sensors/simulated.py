import math
from .base import DistanceSensor

class SimulatedDistanceSensor(DistanceSensor):
    def __init__(self, distance_m: float):
        if distance_m is None or isinstance(distance_m, bool) or not isinstance(distance_m, (int, float)):
            raise ValueError("La distance doit être un flottant ou un int")
        if not math.isfinite(distance_m):
            raise ValueError("Une distance doit être finie")
        if distance_m < 0:
            raise ValueError("Une distance ne peut pas être négative")
        self.distance_m = distance_m

    def read_distance_m(self) -> float:
        return self.distance_m