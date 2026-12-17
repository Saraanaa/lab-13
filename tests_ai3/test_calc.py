import pytest

from calc import total_score


FIELDS = ("att", "lab", "quiz1", "quiz2", "exam")

LIMITS = {
    "att": (0, 10),
    "lab": (0, 40),
    "quiz1": (0, 10),
    "quiz2": (0, 10),
    "exam": (0, 30),
}

BASELINE = {
    "att": 5,
    "lab": 20,
    "quiz1": 5,
    "quiz2": 5,
    "exam": 15,
}


def build_args(**overrides):
    args = dict(BASELINE)
    args.update(overrides)
    return args


def test_all_minimums_give_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_all_maximums_give_one_hundred():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_typical_values_return_their_sum():
    assert total_score(7, 33, 8, 9, 21) == 78


def test_keyword_arguments_return_sum():
    assert total_score(att=5, lab=20, quiz1=5, quiz2=5, exam=15) == 50


@pytest.mark.parametrize("field", FIELDS)
@pytest.mark.parametrize("bound_index", [0, 1], ids=["at-min", "at-max"])
def test_each_field_accepts_its_exact_bounds(field, bound_index):
    value = LIMITS[field][bound_index]
    args = build_args(**{field: value})
    result = total_score(**args)
    assert result == sum(args.values())
    assert 0 <= result <= 100


def _invalid_cases():
    cases = []
    for field in FIELDS:
        low, high = LIMITS[field]
        cases.append(pytest.param(field, low - 1, id=f"{field}-below-min"))
        cases.append(pytest.param(field, high + 1, id=f"{field}-above-max"))
    return cases


@pytest.mark.parametrize("field,bad_value", _invalid_cases())
def test_single_out_of_range_field_raises_value_error(field, bad_value):
    args = build_args(**{field: bad_value})
    invalid = [
        name
        for name, value in args.items()
        if not (LIMITS[name][0] <= value <= LIMITS[name][1])
    ]
    assert invalid == [field]

    with pytest.raises(ValueError):
        total_score(**args)


@pytest.mark.parametrize("field", FIELDS)
def test_increasing_a_component_raises_total_by_exactly_that_amount(field):
    low, high = LIMITS[field]
    delta = high - low

    before = total_score(**build_args(**{field: low}))
    after = total_score(**build_args(**{field: low + delta}))

    assert after - before == delta
