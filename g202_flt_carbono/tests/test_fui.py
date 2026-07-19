def safe_divide(numerator, denominator):
    if denominator in (None, 0):
        return None
    return numerator / denominator


def fui_kg_t(diesel_kg, desembarque_t):
    return safe_divide(diesel_kg, desembarque_t)


def rendimiento_kg_l(desembarque_t, diesel_litros):
    if diesel_litros in (None, 0):
        return None
    return (desembarque_t * 1000.0) / diesel_litros


def test_fui():
    assert fui_kg_t(1000.0, 50.0) == 20.0


def test_safe_divide_zero():
    assert safe_divide(10, 0) is None


def test_rendimiento():
    assert rendimiento_kg_l(50.0, 1000.0) == 50.0
