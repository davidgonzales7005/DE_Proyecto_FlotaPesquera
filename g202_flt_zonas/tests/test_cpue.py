def cpue(toneladas, horas):
    if horas in (None, 0):
        return None
    return toneladas / horas


def test_cpue():
    assert cpue(20.0, 10.0) == 2.0


def test_cpue_zero_hours():
    assert cpue(20.0, 0) is None
