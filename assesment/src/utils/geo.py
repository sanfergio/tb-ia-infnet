"""Cálculos geográficos sem dependências externas."""

from math import asin, cos, radians, sin, sqrt


def haversine_km(
    latitude_origem: float,
    longitude_origem: float,
    latitude_destino: float,
    longitude_destino: float,
) -> float:
    """Retorna a distância em quilômetros entre dois pontos geográficos."""
    raio_terra_km = 6371.0088
    latitude_delta = radians(latitude_destino - latitude_origem)
    longitude_delta = radians(longitude_destino - longitude_origem)

    termo = (
        sin(latitude_delta / 2) ** 2
        + cos(radians(latitude_origem))
        * cos(radians(latitude_destino))
        * sin(longitude_delta / 2) ** 2
    )
    return 2 * raio_terra_km * asin(sqrt(termo))
