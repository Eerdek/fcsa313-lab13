import pytest
import calc


# ==========================================
# 1. letter_grade(score)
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


@pytest.mark.parametrize(
    "score",
    [-0.01, -1, 100.01, 101],
)
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ==========================================
# 2. gpa(scores)
# ==========================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([90], 4.0),
        ([89.99], 3.0),
        ([80], 3.0),
        ([79.99], 2.0),
        ([70], 2.0),
        ([69.99], 1.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([0], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 50], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-0.01],
        [-1],
        [100.01],
        [101],
        [90, -1],
        [90, 101],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ==========================================
# 3. scholarship(gpa_val, credits, has_violation)
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # 100% scholarship
        (3.8, 15, 100),
        (3.8, 20, 100),
        (4.0, 15, 100),
        (4.0, 30, 100),

        # 70% scholarship
        (3.79, 15, 70),
        (3.8, 14.99, 70),
        (3.4, 12, 70),
        (3.79, 12, 70),
        (3.5, 14, 70),

        # 50% scholarship
        (3.39, 12, 50),
        (3.4, 11.99, 50),
        (3.0, 0, 50),
        (3.0, 12, 50),
        (3.79, 11, 50),
        (4.0, 0, 50),

        # No scholarship
        (2.99, 20, 0),
        (2.0, 15, 0),
        (0, 0, 0),
    ],
)
def test_scholarship_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(
        gpa_val, credits, False
    ) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (-1, 0),
        (4.01, 15),
        (5, 20),
        (3.5, -0.01),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (4.0, 20),
        (3.8, 15),
        (3.4, 12),
        (3.0, 0),
        (2.0, 20),
    ],
)
def test_scholarship_violation_overrides_award(gpa_val, credits):
    assert calc.scholarship(
        gpa_val, credits, True
    ) == 0


def test_scholarship_invalid_input_with_violation():
    with pytest.raises(ValueError):
        calc.scholarship(5.0, 20, True)


# ==========================================
# 4. total_score(att, lab, quiz1, quiz2, exam)
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        # Minimum values
        (0, 0, 0, 0, 0, 0),

        # Maximum values
        (10, 40, 10, 10, 30, 100),

        # Each component independently
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),

        # Mixed values
        (5, 20, 5, 5, 15, 50),
        (1, 10, 2, 3, 20, 36),

        # Boundary combinations
        (0, 40, 10, 10, 30, 90),
        (10, 40, 10, 10, 0, 70),
    ],
)
def test_total_score_valid(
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
        # Attendance boundaries
        (-0.01, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),

        # Lab boundaries
        (0, -0.01, 0, 0, 0),
        (0, 40.01, 0, 0, 0),

        # Quiz 1 boundaries
        (0, 0, -0.01, 0, 0),
        (0, 0, 10.01, 0, 0),

        # Quiz 2 boundaries
        (0, 0, 0, -0.01, 0),
        (0, 0, 0, 10.01, 0),

        # Exam boundaries
        (0, 0, 0, 0, -0.01),
        (0, 0, 0, 0, 30.01),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
