import pytest

import calc


@pytest.mark.parametrize(
    "scores",
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (5, 20, 5, 5, 15),
        (0, 40, 10, 0, 30),
        (10, 0, 0, 10, 0),
    ],
)
def test_total_score_valid_output_is_within_documented_bounds(scores):
    result = calc.total_score(*scores)

    assert 0 <= result <= 100
    assert result == sum(scores)


@pytest.mark.parametrize(
    "field, invalid_score",
    [
        ("att", -1),
        ("att", 11),
        ("lab", -1),
        ("lab", 41),
        ("quiz1", -1),
        ("quiz1", 11),
        ("quiz2", -1),
        ("quiz2", 11),
        ("exam", -1),
        ("exam", 31),
    ],
)
def test_total_score_rejects_one_invalid_field(field, invalid_score):
    scores = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    scores[field] = invalid_score

    with pytest.raises(ValueError):
        calc.total_score(**scores)


@pytest.mark.parametrize(
    "field, increment",
    [
        ("att", 1),
        ("lab", 7),
        ("quiz1", 2),
        ("quiz2", 3),
        ("exam", 10),
    ],
)
def test_total_score_increases_by_the_increment_to_any_component(field, increment):
    scores = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    increased_scores = scores.copy()
    increased_scores[field] += increment

    assert calc.total_score(**increased_scores) == calc.total_score(**scores) + increment
