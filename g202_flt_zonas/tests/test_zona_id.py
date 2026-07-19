import math


def zone_id(lat, lon, resolution=0.5):
    lat_cell = math.floor(lat / resolution) * resolution
    lon_cell = math.floor(lon / resolution) * resolution
    return f"{lat_cell:.1f}_{lon_cell:.1f}"


def test_zone_id_grid():
    assert zone_id(-12.2, -77.4) == "-12.5_-77.5"


def test_same_cell():
    assert zone_id(-12.1, -77.1) == zone_id(-12.4, -77.4)
