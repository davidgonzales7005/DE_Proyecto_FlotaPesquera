def score_potencial(norm_cpue, norm_dist, norm_fui, w_cpue=0.60, w_dist=0.20, w_fui=0.20):
    return 100.0 * (w_cpue * norm_cpue - w_dist * norm_dist - w_fui * norm_fui)


def test_score_formula():
    assert round(score_potencial(1.0, 0.0, 0.0), 2) == 60.0


def test_score_penalizes_distance_and_fui():
    s = score_potencial(1.0, 1.0, 1.0)
    assert round(s, 2) == 20.0


def test_weights_sum():
    assert abs(0.60 + 0.20 + 0.20 - 1.0) < 1e-9
