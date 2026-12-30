import sys
from pathlib import Path

import pytest
from pydantic import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src" / "api"))

from schemas import HousePredictionRequest  # noqa: E402

VALID = {
    "sqft": 1500,
    "bedrooms": 3,
    "bathrooms": 2,
    "location": "suburban",
    "year_built": 2000,
    "condition": "Fair",
}


def test_valid_request():
    req = HousePredictionRequest(**VALID)
    assert req.sqft == 1500
    assert req.condition == "Fair"


@pytest.mark.parametrize("field", list(VALID))
def test_missing_field_is_rejected(field):
    data = {k: v for k, v in VALID.items() if k != field}
    with pytest.raises(ValidationError):
        HousePredictionRequest(**data)


@pytest.mark.parametrize(
    "field, value",
    [
        ("sqft", 0),
        ("bedrooms", 0),
        ("bathrooms", 0),
        ("year_built", 1799),
        ("year_built", 2024),
    ],
)
def test_out_of_range_values_are_rejected(field, value):
    with pytest.raises(ValidationError):
        HousePredictionRequest(**{**VALID, field: value})
