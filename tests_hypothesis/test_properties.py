from hypothesis import given, strategies as st

import pytest
import calc


@given(score=st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=st.floats(min_value=-1000, max_value=-0.000001, allow_nan=False, allow_infinity=False))
def test_letter_grade_rejects_below_domain(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(score=st.floats(min_value=100.000001, max_value=1000, allow_nan=False, allow_infinity=False))
def test_letter_grade_rejects_above_domain(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(
    gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=0, max_value=30),
    has_violation=st.booleans(),
)
def test_scholarship_violation_is_zero(gpa_val, credits, has_violation):
    if has_violation:
        assert calc.scholarship(gpa_val, credits, True) == 0


@given(
    scores=st.lists(
        st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False),
        min_size=1,
        max_size=20,
    )
)
def test_gpa_is_bounded(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30),
)
def test_total_score_valid_output_range(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


@given(
    att=st.one_of(st.integers(-10, -1), st.integers(11, 20)),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30),
)
def test_total_score_rejects_invalid_attendance(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    att=st.integers(0, 10),
    lab=st.one_of(st.integers(-10, -1), st.integers(41, 60)),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30),
)
def test_total_score_rejects_invalid_lab(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.one_of(st.integers(-10, -1), st.integers(11, 20)),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30),
)
def test_total_score_rejects_invalid_quiz1(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.one_of(st.integers(-10, -1), st.integers(11, 20)),
    exam=st.integers(0, 30),
)
def test_total_score_rejects_invalid_quiz2(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.one_of(st.integers(-10, -1), st.integers(31, 40)),
)
def test_total_score_rejects_invalid_exam(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    att=st.integers(0, 9),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30),
)
def test_total_score_is_monotonic_in_attendance(att, lab, quiz1, quiz2, exam):
    current = calc.total_score(att, lab, quiz1, quiz2, exam)
    increased = calc.total_score(att + 1, lab, quiz1, quiz2, exam)
    assert increased == current + 1
