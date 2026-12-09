#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_10 = calc_.gpa(scores=(False,))
    assert var_10 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_110 = calc_.total_score(
        att=var_10, lab=True, quiz1=var_10, quiz2=var_10, exam=var_10
    )
    assert var_110 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_1():
    var_10 = 10
    var_149 = calc_.scholarship(
        gpa_val=0, credits=var_10, has_violation=complex(115.706, -240.0810418)
    )
    assert var_149 == 0
    var_151 = calc_.scholarship(gpa_val=var_149, credits=False, has_violation="h")
    assert var_151 == 0
    var_153 = calc_.total_score(
        att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=var_10
    )
    assert var_153 == 50
    var_155 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-3482.28, credits=var_10, has_violation=var_155)


def test_2():
    var_10 = calc_.scholarship(gpa_val=True, credits=3.4, has_violation=False)
    assert var_10 == 0


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"E\xa1qW\xa3\xf2\xe7;W\x8ds")


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=set())


def test_5():
    var_10 = 10
    var_150 = calc_.total_score(
        att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=var_10
    )
    assert var_150 == 50
    var_155 = calc_.scholarship(
        gpa_val=0, credits=var_10, has_violation=complex(115.706, -240.0810418)
    )
    assert var_155 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-3590.14, lab=2, quiz1=var_155, quiz2="~eT0_>):gL\tN", exam=var_155
        )


def test_6():
    var_0 = calc_.gpa(scores=b"3")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_7():
    var_10 = 10
    var_148 = calc_.total_score(
        att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=var_10
    )
    assert var_148 == 50
    var_149 = calc_.scholarship(
        gpa_val=0, credits=var_10, has_violation=complex(115.706, -240.0810418)
    )
    assert var_149 == 0


def test_8():
    var_10 = 10
    var_160 = calc_.scholarship(
        gpa_val=0, credits=var_10, has_violation=complex(115.706, -240.0810418)
    )
    assert var_160 == 0
    var_161 = calc_.scholarship(gpa_val=3.8, credits=var_10, has_violation=var_160)
    assert var_161 == 50
    var_162 = calc_.total_score(
        att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=var_10
    )
    assert var_162 == 50
    var_163 = calc_.letter_grade(score=var_10)
    assert var_163 == "F"
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-2245.09)


def test_9():
    var_10 = calc_.scholarship(gpa_val=True, credits=3.4, has_violation=False)
    assert var_10 == 0
    var_139 = calc_.scholarship(gpa_val=3, credits=var_10, has_violation=var_10)
    assert var_139 == 50
    var_143 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_139,
            lab=var_143,
            quiz1=-814,
            quiz2=["_N`7=$=S/CPY", True],
            exam=var_143,
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-1999.79, has_violation=set())


def test_11():
    var_10 = 10
    var_138 = calc_.total_score(
        att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=var_10
    )
    assert var_138 == 50
    var_139 = calc_.letter_grade(score=var_138)
    assert var_139 == "F"
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_138, credits=var_139, has_violation=var_10)


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"WvC\xf7\xad")


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Zf\x16\x99\xb7\xfb\xa1\xd9\x9c")


def test_14():
    var_10 = 7
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_10,
            lab=1853,
            quiz1=lambda *args, **kwargs: "BCБуруу оролт",
            quiz2=var_10,
            exam=var_10,
        )


def test_15():
    var_10 = calc_.gpa(scores=(False,))
    assert var_10 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_66 = calc_.scholarship(gpa_val=var_10, credits=var_10, has_violation=var_10)
    assert var_66 == 0
    var_107 = str
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_66, lab=var_10, quiz1=-3707.45, quiz2=var_107, exam=set()
        )


def test_16():
    var_10 = calc_.gpa(scores=(False,))
    assert var_10 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_107 = str
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_10, lab=var_10, quiz1=194.23, quiz2=True, exam=var_107
        )


def test_17():
    var_10 = calc_.scholarship(gpa_val=True, credits=3.4, has_violation=False)
    assert var_10 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_10,
            lab=-585,
            quiz1={60, True, "Лаб 0-40 хооронд"},
            quiz2=complex(2132.8, -1315.309),
            exam=var_10,
        )


def test_18():
    var_10 = 8
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_10,
            lab=var_10,
            quiz1=var_10,
            quiz2=484,
            exam=lambda *args, **kwargs: 70,
        )


def test_19():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x1a&\x04M\xf3T\xdds\xd3\xa6")


def test_20():
    var_10 = calc_.scholarship(gpa_val=True, credits=3.4, has_violation=False)
    assert var_10 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_10, lab=var_10, quiz1=var_10, quiz2=-1656, exam={})


def test_21():
    var_10 = calc_.scholarship(gpa_val=3, credits=True, has_violation=set())
    assert var_10 == 50


def test_22():
    var_10 = 10
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=-3606
        )


def test_23():
    var_10 = 14
    var_149 = calc_.scholarship(
        gpa_val=0, credits=var_10, has_violation=complex(115.706, -240.0810418)
    )
    assert var_149 == 0
    var_151 = calc_.scholarship(gpa_val=3.8, credits=var_10, has_violation=var_149)
    assert var_151 == 70


def test_24():
    var_10 = 10
    var_161 = calc_.scholarship(
        gpa_val=0, credits=var_10, has_violation=complex(115.706, -240.0810418)
    )
    assert var_161 == 0
    var_162 = calc_.scholarship(gpa_val=3.8, credits=var_10, has_violation=var_161)
    assert var_162 == 50
    var_163 = calc_.total_score(
        att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=var_10
    )
    assert var_163 == 50


def test_25():
    var_10 = 27
    var_149 = calc_.scholarship(
        gpa_val=0, credits=var_10, has_violation=complex(115.706, -240.0810418)
    )
    assert var_149 == 0
    var_151 = calc_.scholarship(gpa_val=3.8, credits=var_10, has_violation=var_149)
    assert var_151 == 100
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=var_10
        )


def test_26():
    var_10 = 10
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_10, lab=var_10, quiz1=var_10, quiz2=var_10, exam=859.94
        )
