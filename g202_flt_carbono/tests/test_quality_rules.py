def stop_if_critical_failure(rule_name, severity, rows_failed):
    if str(severity).upper() == "CRITICAL" and rows_failed > 0:
        raise RuntimeError(
            f"Regla crítica fallida: {rule_name}. Filas fallidas: {rows_failed}"
        )


def test_critical_failure_blocks():
    try:
        stop_if_critical_failure("valid_month", "CRITICAL", 3)
        assert False, "Expected RuntimeError"
    except RuntimeError as exc:
        assert "valid_month" in str(exc)


def test_non_critical_does_not_block():
    stop_if_critical_failure("volume_anomaly", "HIGH", 10)


def test_pass_critical():
    stop_if_critical_failure("valid_month", "CRITICAL", 0)
