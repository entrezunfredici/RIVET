from abc import ABC, abstractmethod

class DistanceSensor(ABC):
    @abstractmethod
    def read_distance_m(self) -> float:
        pass
