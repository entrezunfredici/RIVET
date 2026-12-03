from .base import DistanceSensor

class IncompleteSensor(DistanceSensor):
    pass

class ConcreteSensor(DistanceSensor):
    def read_distance_m(self) -> float:
        return 150
