#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"/Zp\xe0\xda\xfd")


def test_1():
    var_0 = calc_.gpa(scores=b"$.")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_2():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1,
            credits=b"2\xe0\x13\xb3\x0e\xac\x99=\x94~ZA+\t\xc2\xa3\x01w]",
            has_violation={True, 758.37},
        )


def test_3():
    var_0 = True
    var_57 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=True
    )
    assert var_57 == 5
    var_58 = 3.8
    var_63 = calc_.scholarship(gpa_val=var_58, credits=var_57, has_violation=None)
    assert var_63 == 50


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x870\xbaO\xecC\x7f\x81\x1b\xd5\x04IY\x0b3\xa0T")


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1636)


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores="")


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x1aM\xc9\x1c\x8c\t\x04PQ")


def test_8():
    var_0 = calc_.gpa(scores=[True])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=True
    )
    assert var_20 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_9():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=216.02, quiz1=calc_.total_score, quiz2={"D": 1440}, exam=set()
        )


def test_10():
    var_0 = True
    var_20 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=True
    )
    assert var_20 == 5
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_20, credits=var_0, has_violation=False)


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=415, lab=3377.86, quiz1=0, quiz2=hash, exam={3.0, -1594.95}
        )


def test_12():
    var_26 = str
    var_27 = calc_.scholarship(gpa_val=True, credits=1440, has_violation=var_26)
    assert var_27 == 0


def test_13():
    var_0 = calc_.gpa(scores=b"$.")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=2843, quiz2=var_0, exam=object)


def test_14():
    var_26 = bytes
    var_29 = calc_.scholarship(gpa_val=True, credits=1440, has_violation=var_26)
    assert var_29 == 0
    var_30 = calc_.scholarship(gpa_val=var_29, credits=var_29, has_violation=None)
    assert var_30 == 0


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"9Y\xcc")


def test_16():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-5350,
            lab={},
            quiz1=lambda *args, **kwargs: "Буруу оролт",
            quiz2=(),
            exam=1807,
        )


def test_17():
    var_0 = calc_.gpa(scores=b"$.")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=-1430, quiz1={"Q", -731.75}, quiz2=False, exam=hash
        )


def test_18():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"E\xbb\x85\xa3\xfc\xe9&\x02N\xcd\xcb\xc1\x872")


def test_19():
    var_0 = calc_.gpa(scores=[True])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=True
    )
    assert var_20 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_36 = float
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=-1963.54, quiz2=var_0, exam=var_36
        )


def test_20():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-3527, has_violation=b"W")


def test_21():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=-2328.92, exam=var_0)


def test_22():
    var_0 = calc_.gpa(scores=b"$.")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=False,
            quiz1=var_0,
            quiz2=1693.48,
            exam=complex(2049.1, 4742.119),
        )


def test_23():
    var_0 = False
    var_72 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_72 == 0
    var_80 = 2241.37
    var_81 = 3.8
    var_82 = calc_.scholarship(gpa_val=var_81, credits=var_80, has_violation=None)
    assert var_82 == 100
    calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_24():
    var_0 = True
    var_57 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=True
    )
    assert var_57 == 5
    var_58 = 3.8
    var_63 = calc_.scholarship(gpa_val=var_58, credits=var_57, has_violation=None)
    assert var_63 == 50
    var_73 = 3.8
    with pytest.raises(ValueError):
        calc_.total_score(att=var_73, lab=var_0, quiz1=var_73, quiz2=True, exam=799.16)
