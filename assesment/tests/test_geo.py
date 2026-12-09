from src.utils.geo import haversine_km


def test_haversine_identidade_e_distancia_conhecida():
    assert haversine_km(-23.55, -46.63, -23.55, -46.63) == 0
    distancia = haversine_km(-23.5505, -46.6333, -22.9068, -43.1729)
    assert 360 < distancia < 362
