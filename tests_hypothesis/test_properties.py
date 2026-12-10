from hypothesis import example, given, strategies as st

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


@example(att=10, lab=41, quiz1=10, quiz2=10, exam=30)
@pytest.mark.xfail(strict=True, reason="Hidden bug: lab 41-50 is accepted although spec allows only 0-40")
@given(
    att=st.integers(min_value=-10, max_value=20),
    lab=st.integers(min_value=-10, max_value=60),
    quiz1=st.integers(min_value=-10, max_value=20),
    quiz2=st.integers(min_value=-10, max_value=20),
    exam=st.integers(min_value=-10, max_value=40),
)
def test_total_score_error_contract_and_output_bound(att, lab, quiz1, quiz2, exam):
    valid = (
        0 <= att <= 10
        and 0 <= lab <= 40
        and 0 <= quiz1 <= 10
        and 0 <= quiz2 <= 10
        and 0 <= exam <= 30
    )

    if not valid:
        with pytest.raises(ValueError):
            calc.total_score(att, lab, quiz1, quiz2, exam)
    else:
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
        assert 0 <= result <= 100
