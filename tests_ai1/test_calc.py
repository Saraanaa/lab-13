import pytest
import calc


@pytest.mark.parametrize("score, expected", [(0, "F"), (59.99, "F"), (60, "D"), (69.99, "D"), (70, "C"), (79.99, "C"), (80, "B"), (89.99, "B"), (90, "A"), (100, "A")])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_outside_domain(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize("gpa_val, credits, violation, expected", [(3.8, 15, False, 100), (3.5, 12, False, 70), (3.0, 11, False, 50), (2.9, 30, False, 0), (4.0, 30, True, 0)])
def test_scholarship_decisions(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


def test_gpa_empty_and_average():
    with pytest.raises(ValueError):
        calc.gpa([])
    assert calc.gpa([90, 80, 70]) == pytest.approx(3.0)


def test_total_score_rejects_negative_lab():
    with pytest.raises(ValueError):
        calc.total_score(10, -1, 10, 10, 30)


@pytest.mark.parametrize("gpa_val, credits", [(-0.1, 10), (4.1, 10), (3.0, -1)])
def test_scholarship_rejects_invalid_domain(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("args", [(11, 20, 5, 5, 15), (5, 20, 11, 5, 15), (5, 20, 5, -1, 15), (5, 20, 5, 5, 31)])
def test_total_score_rejects_remaining_fields(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.xfail(strict=True, reason="AI found hidden bug: lab must be 0-40 but calc accepts 41")
def test_total_score_lab_upper_boundary():
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)
