import pytest

from calc import total_score


BOUNDS = {
    "att": (0, 10),
    "lab": (0, 40),
    "quiz1": (0, 10),
    "quiz2": (0, 10),
    "exam": (0, 30),
}

NOMINAL_VALID = {
    "att": 5,
    "lab": 20,
    "quiz1": 5,
    "quiz2": 5,
    "exam": 15,
}


def _make_kwargs(overrides=None):
    data = dict(NOMINAL_VALID)
    if overrides:
        data.update(overrides)
    return data


def test_valid_zero_and_max_boundaries():
    assert total_score(0, 0, 0, 0, 0) == 0
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "field, low, high",
    [
        ("att", 0, 10),
        ("lab", 0, 40),
        ("quiz1", 0, 10),
        ("quiz2", 0, 10),
        ("exam", 0, 30),
    ],
)
def test_per_field_valid_boundaries_and_sum(field, low, high):
    low_kwargs = _make_kwargs({field: low})
    low_result = total_score(**low_kwargs)
    assert low_result == sum(low_kwargs.values())
    assert 0 <= low_result <= 100

    high_kwargs = _make_kwargs({field: high})
    high_result = total_score(**high_kwargs)
    assert high_result == sum(high_kwargs.values())
    assert 0 <= high_result <= 100


@pytest.mark.parametrize(
    "field, bad_value",
    [
        ("att", -1),
        ("att", -0.01),
        ("att", 10.01),
        ("att", 11),
        ("lab", -1),
        ("lab", -0.01),
        ("lab", 40.01),
        ("lab", 41),
        ("quiz1", -1),
        ("quiz1", -0.01),
        ("quiz1", 10.01),
        ("quiz1", 11),
        ("quiz2", -1),
        ("quiz2", -0.01),
        ("quiz2", 10.01),
        ("quiz2", 11),
        ("exam", -1),
        ("exam", -0.01),
        ("exam", 30.01),
        ("exam", 31),
    ],
)
def test_single_invalid_field_raises_value_error(field, bad_value):
    kwargs = _make_kwargs({field: bad_value})
    with pytest.raises(ValueError):
        total_score(**kwargs)


@pytest.mark.parametrize(
    "field, base_val, delta",
    [
        ("att", 0, 2),
        ("att", 3.5, 4.5),
        ("lab", 0, 10),
        ("lab", 12.5, 15.5),
        ("quiz1", 0, 3),
        ("quiz1", 2.0, 5.5),
        ("quiz2", 1, 4),
        ("quiz2", 4.5, 3.5),
        ("exam", 0, 10),
        ("exam", 8.5, 12.0),
    ],
)
def test_monotonic_additive_increase_within_cap(field, base_val, delta):
    low, high = BOUNDS[field]
    assert low <= base_val < base_val + delta <= high

    base_kwargs = _make_kwargs({field: base_val})
    increased_kwargs = _make_kwargs({field: base_val + delta})

    base_score = total_score(**base_kwargs)
    increased_score = total_score(**increased_kwargs)

    assert increased_score - base_score == pytest.approx(delta)
    assert 0 <= base_score <= increased_score <= 100
