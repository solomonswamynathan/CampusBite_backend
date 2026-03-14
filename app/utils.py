from math import radians, sin, cos, sqrt, atan2
from app.config import settings

def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371000
    phi1, phi2 = radians(lat1), radians(lat2)
    delta_phi = radians(lat2 - lat1)
    delta_lambda = radians(lon2 - lon1)
    
    a = sin(delta_phi/2)**2 + cos(phi1) * cos(phi2) * sin(delta_lambda/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c

def is_within_campus(latitude: float, longitude: float) -> bool:
    distance = calculate_distance(
        settings.CAMPUS_LATITUDE,
        settings.CAMPUS_LONGITUDE,
        latitude,
        longitude
    )
    return distance <= settings.CAMPUS_RADIUS_METERS
