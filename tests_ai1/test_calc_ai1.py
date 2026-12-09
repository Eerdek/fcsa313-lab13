"""
tests_ai1 — AI туслах #1-ийн үүсгэсэн pytest багц (parametrize хэв маяг).
Prompt: "Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд,
алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий."

ЭНЭ НЬ v2 — засварласан хувилбар. v1-д байсан hallucination-уудыг README-д бүртгэв.
"""
import pytest
import calc


# ---------------- letter_grade: зааг утгууд ----------------
@pytest.mark.parametrize("score,expected", [
    (100, "A"), (90, "A"), (89.99, "B"), (80, "B"),
    (79.99, "C"), (70, "C"), (69.99, "D"), (60, "D"),
    (59.99, "F"), (0, "F"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("bad", [-0.01, -1, 100.01, 150])
def test_letter_grade_out_of_range(bad):
    with pytest.raises(ValueError):
        calc.letter_grade(bad)


# ---------------- gpa ----------------
@pytest.mark.parametrize("scores,expected", [
    ([95], 4.0), ([85, 85], 3.0), ([95, 55], 2.0), ([100, 0], 2.0),
])
def test_gpa_values(scores, expected):
    assert calc.gpa(scores) == expected


def test_gpa_empty_raises():
    # v1-д AI буруугаар `gpa([]) == 0.0` гэж бичсэн (hallucination) — спек ValueError гэдэг.
    with pytest.raises(ValueError):
        calc.gpa([])


# ---------------- scholarship ----------------
@pytest.mark.parametrize("gpa_val,credits,viol,expected", [
    (4.0, 15, False, 100),
    (3.8, 15, False, 100),
    (3.5, 12, False, 70),
    (3.4, 12, False, 70),
    (3.0, 9, False, 50),
    (2.9, 20, False, 0),
    (4.0, 15, True, 0),      # зөрчил бүх зүйлийг дардаг
])
def test_scholarship_table(gpa_val, credits, viol, expected):
    assert calc.scholarship(gpa_val, credits, viol) == expected


@pytest.mark.parametrize("gpa_val,credits", [(-0.1, 10), (4.1, 10), (3.0, -1)])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ---------------- total_score ----------------
@pytest.mark.parametrize("args,expected", [
    ((0, 0, 0, 0, 0), 0),
    ((10, 40, 10, 10, 30), 100),     # спекийн дээд хүчинтэй → яг 100
    ((5, 20, 5, 5, 15), 50),
])
def test_total_score_valid(args, expected):
    assert calc.total_score(*args) == expected


@pytest.mark.parametrize("args", [
    (-1, 20, 5, 5, 15),      # att < 0
    (11, 20, 5, 5, 15),      # att > 10
    (5, 20, 11, 5, 15),      # quiz1 > 10
    (5, 20, 5, 5, 31),       # exam > 30
])
def test_total_score_invalid_components(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


# Спекийг ДАГАСАН тест: docstring "lab 0-40" ба "буцаах утга 0-100" гэдэг.
# AI-д спецификацийг өгсөн тул энэ хоёр баталгааг бичиж, нууц алдааг ОЛНО.
# (xfail: код lab-ийг 50 хүртэл зөвшөөрдөг тул унана — алдаа зассан өдөр PASS болно.)
@pytest.mark.xfail(strict=True, reason="SEEDED BUG: spec says lab max 40, code allows up to 50")
@pytest.mark.parametrize("lab", [41, 45, 50])
def test_total_score_lab_above_spec_must_raise(lab):
    with pytest.raises(ValueError):
        calc.total_score(10, lab, 10, 10, 30)
