"""
calc модулийн pytest тестүүд — спецификаци (docstring) дээр үндэслэв.
Зарчим:
  * Oracle бүр ЯГ хүлээгдэж буй утгыг шалгана (зөвхөн муж биш).
  * Зааг утга бүрийг хоёр талаас нь (x, x +/- epsilon) шалгана.
  * Спецификацийн инвариант (total_score <= 100)-ыг тусад нь шалгана.
"""
import pytest

import calc

EPS = 0.01


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
        # Зааг утгууд (хоёр талаас)
        (100, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
        # Анги бүрийн дотоод төлөөлөгч (нэг нэгээр)
        (95, "A"),
        (30, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-EPS, -1, 100 + EPS, 101])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([100, 0], 2.0),
        ([90, 80, 70, 60, 50], 2.0),
        ([90, 89.99], 3.5),
        # Өмнө нь зөвхөн 0..4 мужаар шалгадаг байсан -> одоо яг утга
        ([100, 75, 42, 88], 2.25),
    ],
)
def test_gpa_values(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[101], [-1], [90, 150], [80, -5]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        # Зөрчилтэй бол үргэлж 0
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.0, 0, True, 0),
        # 100%: gpa>=3.8 ба credits>=15
        (3.8, 15, False, 100),
        (4.0, 15, False, 100),
        (4.0, 30, False, 100),
        # gpa 3.8 боловч кредит хүрэхгүй -> 70
        (3.8, 14, False, 70),
        # 70%: gpa>=3.4 ба credits>=12
        (3.4, 12, False, 70),
        (3.79, 15, False, 70),
        # gpa 3.4 боловч кредит хүрэхгүй -> 50
        (3.4, 11, False, 50),
        # 50%: gpa>=3.0
        (3.0, 0, False, 50),
        (3.39, 12, False, 50),
        (3.8, 0, False, 50),
        # Зааг утгууд (өмнө нь assert-гүй байсан тест)
        (4, 0, False, 50),
        (0, 0, False, 0),
        # 0
        (2.99, 20, False, 0),
    ],
)
def test_scholarship_rules(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-EPS, 15),
        (4 + EPS, 15),
        (5, 15),
        (3.5, -1),
        (3.5, -0.5),
    ],
)
@pytest.mark.parametrize("has_violation", [True, False])
def test_scholarship_invalid_input_raises(gpa_val, credits, has_violation):
    # Зөрчилтэй байсан ч буруу оролтыг эхэлж татгалзах ёстой
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        # Талбар бүрийн дээд зааг (дангаараа)
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (9.5, 39.5, 9.5, 9.5, 29.5, 97.5),
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        # ирц 0-10
        (-EPS, 20, 5, 5, 15),
        (10 + EPS, 20, 5, 5, 15),
        # лаб 0-40 (спец) — 40-50 мужийг бүрэн хамруулсан
        (5, -EPS, 5, 5, 15),
        (5, 40 + EPS, 5, 5, 15),
        (5, 41, 5, 5, 15),
        (5, 45, 5, 5, 15),
        (5, 50, 5, 5, 15),
        (5, 50 + EPS, 5, 5, 15),
        # сорил 1: 0-10
        (5, 20, -EPS, 5, 15),
        (5, 20, 10 + EPS, 5, 15),
        # сорил 2: 0-10
        (5, 20, 5, -EPS, 15),
        (5, 20, 5, 10 + EPS, 15),
        # шалгалт 0-30
        (5, 20, 5, 5, -EPS),
        (5, 20, 5, 5, 30 + EPS),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize("lab", [0, 20, 40, 40 + EPS, 45, 50])
def test_total_score_invariant_never_exceeds_100(lab):
    """
    Спец: «Буцаах утга ҮРГЭЛЖ 0-100».
    Бусад талбар дээд утгатай үед функц оролтыг татгалзах (ValueError)
    ЭСВЭЛ 0..100 утга буцаах ёстой — 100-аас их утга буцаавал алдаа.
    """
    try:
        result = calc.total_score(10, lab, 10, 10, 30)
    except ValueError:
        return
    assert 0 <= result <= 100, f"lab={lab} үед нийт {result} > 100"
