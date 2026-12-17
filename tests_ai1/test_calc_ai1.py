"""
calc модулийн pytest тестүүд — спецификаци (docstring) дээр үндэслэв.
Зааг утга, алдааны зам, parametrize ашигласан.
"""
import pytest

import calc


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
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
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (30, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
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
        ([95, 92, 99], 4.0),
        ([90, 89.99], 3.5),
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


def test_gpa_result_in_range():
    result = calc.gpa([100, 75, 42, 88])
    assert 0 <= result <= 4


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
        # 100%
        (3.8, 15, False, 100),
        (4.0, 30, False, 100),
        # 3.8 боловч кредит хүрэхгүй -> 70
        (3.8, 14, False, 70),
        # 70%
        (3.4, 12, False, 70),
        (3.79, 15, False, 70),
        (3.79, 20, False, 70),
        # 3.4 боловч кредит хүрэхгүй -> 50
        (3.4, 11, False, 50),
        # 50%
        (3.0, 0, False, 50),
        (3.39, 12, False, 50),
        (3.8, 0, False, 50),
        # 0
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
    ],
)
def test_scholarship_rules(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (-1, 15),
        (4.01, 15),
        (5, 15),
        (3.5, -1),
        (3.5, -0.5),
    ],
)
@pytest.mark.parametrize("has_violation", [True, False])
def test_scholarship_invalid_input_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize("gpa_val", [0, 4])
def test_scholarship_gpa_edges_valid(gpa_val):
    # 0 ба 4 нь зөвшөөрөгдсөн хязгаар
    calc.scholarship(gpa_val, 0, False)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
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
        # ирц
        (-1, 20, 5, 5, 15),
        (10.01, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        # лаб (спец: 0-40)
        (5, -1, 5, 5, 15),
        (5, 40.01, 5, 5, 15),
        (5, 41, 5, 5, 15),
        (5, 50, 5, 5, 15),
        # сорил 1
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        # сорил 2
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        # шалгалт
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 30.01),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


def test_total_score_max_is_100():
    # Спец: буцаах утга ҮРГЭЛЖ 0-100 хооронд
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize("lab", [0, 10, 20, 30, 40])
def test_total_score_never_exceeds_100(lab):
    result = calc.total_score(10, lab, 10, 10, 30)
    assert 0 <= result <= 100


def test_total_score_lab_above_40_rejected():
    # Лаб 40-өөс их бол нийт оноо 100-аас хэтрэх тул ValueError байх ёстой
    with pytest.raises(ValueError):
        calc.total_score(10, 45, 10, 10, 30)
