LITROS_POR_GALON = 3.78541
DENSIDAD_DIESEL_KG_L = 0.832


def gallons_to_liters(gallons: float) -> float:
    return gallons * LITROS_POR_GALON


def liters_to_kg(liters: float) -> float:
    return liters * DENSIDAD_DIESEL_KG_L


def test_gallons_to_liters():
    assert round(gallons_to_liters(1.0), 5) == 3.78541


def test_liters_to_kg():
    assert liters_to_kg(100.0) == 83.2


def test_pipeline_conversion():
    diesel_kg = liters_to_kg(gallons_to_liters(1000.0))
    assert round(diesel_kg, 2) == round(1000.0 * 3.78541 * 0.832, 2)
