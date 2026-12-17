import pytest
import calc


# ==========================================
# letter_grade(score)
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (0.01, "F"),
        (59.99, "F"),
        (60, "D"),
        (60.01, "D"),
        (69.99, "D"),
        (70, "C"),
        (70.01, "C"),
        (79.99, "C"),
        (80, "B"),
        (80.01, "B"),
        (89.99, "B"),
        (90, "A"),
        (90.01, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ==========================================
# gpa(scores)
# ==========================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 50], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
    ],
)
def test_gpa_valid_scores(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -0.01],
        [90, 100.01],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ==========================================
# scholarship(gpa_val, credits, has_violation)
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        # Зөрчилтэй тохиолдол
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.0, 12, True, 0),

        # 100% тэтгэлэг
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.8, 16, False, 100),
        (3.99, 15, False, 100),

        # 70% тэтгэлэг
        (3.4, 12, False, 70),
        (3.4, 15, False, 70),
        (3.79, 14, False, 70),
        (3.79, 12, False, 70),

        # 50% тэтгэлэг
        (3.0, 0, False, 50),
        (3.0, 12, False, 50),
        (3.39, 11, False, 50),
        (3.79, 11, False, 50),

        # Тэтгэлэггүй
        (0, 0, False, 0),
        (2.99, 20, False, 0),
        (2.0, 15, False, 0),
    ],
)
def test_scholarship_valid_cases(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (3.5, -1),
        (-1, -1),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (0, 0, 0),
        (4, 0, 100 if False else 50),
        (4, 15, 100),
        (3.4, 12, 70),
        (3.0, 0, 50),
    ],
)
def test_scholarship_exact_boundaries(
    gpa_val, credits, expected
):
    assert calc.scholarship(
        gpa_val, credits, False
    ) == expected


# ==========================================
# total_score(att, lab, quiz1, quiz2, exam)
# ==========================================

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
    ],
)
def test_total_score_valid_cases(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(
        att, lab, quiz1, quiz2, exam
    )

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 41, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# Regression / Specification tests
# ==========================================

def test_total_score_maximum_is_100():
    result = calc.total_score(10, 40, 10, 10, 30)

    assert result == 100


def test_total_score_lab_limit_is_40():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


def test_total_score_never_exceeds_100():
    result = calc.total_score(10, 40, 10, 10, 30)

    assert result <= 100
