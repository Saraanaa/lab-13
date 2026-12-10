import pytest
import calc


@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam, expected", [(0, 0, 0, 0, 0, 0), (10, 40, 10, 10, 30, 100), (5, 20, 5, 5, 15, 50)])
def test_total_score_valid_ranges(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize("args", [(11, 20, 5, 5, 15), (5, 51, 5, 5, 15), (5, 20, 11, 5, 15), (5, 20, 5, 11, 15), (5, 20, 5, 5, 31)])
def test_total_score_rejects_field_overflow(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.parametrize("gpa_val, credits", [(-0.1, 0), (4.1, 0), (3.0, -1)])
def test_scholarship_rejects_invalid_domain(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_violation_overrides_scholarship():
    assert calc.scholarship(4.0, 30, True) == 0


@pytest.mark.parametrize("score, grade", [(100, "A"), (90, "A"), (89, "B"), (80, "B"), (79, "C"), (70, "C"), (69, "D"), (60, "D"), (59, "F"), (0, "F")])
def test_letter_grade_boundaries(score, grade):
    assert calc.letter_grade(score) == grade


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_rejects_outside_domain(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_empty_and_average():
    with pytest.raises(ValueError):
        calc.gpa([])
    assert calc.gpa([100, 80, 60, 40]) == pytest.approx(2.0)


@pytest.mark.parametrize("gpa_val, credits, expected", [(3.8, 15, 100), (3.4, 12, 70), (3.0, 12, 50), (2.0, 20, 0)])
def test_scholarship_branches(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.xfail(strict=True, reason="AI found hidden bug: 41 lab points are accepted instead of raising")
def test_hidden_lab_bug():
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)
