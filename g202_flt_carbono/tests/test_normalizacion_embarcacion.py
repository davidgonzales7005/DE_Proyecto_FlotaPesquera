import re


def normalize_text(value: str) -> str:
    if value is None:
        return ""
    value = value.strip().upper()
    value = re.sub(r"\s+", " ", value)
    return value


def normalize_vessel_name(value: str) -> str:
    value = normalize_text(value)
    value = value.replace(".", "")
    value = value.replace("-", " ")
    value = re.sub(r"\s+", " ", value).strip()
    return value


def test_normalize_vessel_name_spaces():
    assert normalize_vessel_name("  tasa   1 ") == "TASA 1"


def test_normalize_vessel_name_punctuation():
    assert normalize_vessel_name("Maria-Elena.") == "MARIA ELENA"


def test_normalize_text():
    assert normalize_text("anchoveta") == "ANCHOVETA"
