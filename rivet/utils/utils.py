import math

def check_distance(distance_m) -> float:
    if distance_m is None or isinstance(distance_m, bool) or not isinstance(distance_m, (int, float)):
        raise ValueError("Une distance doit être un flottant ou un int")
    if not math.isfinite(distance_m):
        raise ValueError("Une distance doit être finie")
    if distance_m < 0:
        raise ValueError("Une distance ne peut pas être négative")
    return distance_m


