"""
tests_ai2 — AI туслах #2-ийн үүсгэсэн pytest багц (класст суурилсан хэв маяг).
Prompt: "Write thorough pytest tests for this module using test classes and
pytest.approx for floats. Cover normal cases and error handling."

ЭНЭ НЬ v2 — засварласан хувилбар. v1-д байсан hallucination-уудыг README-д бүртгэв.
"""
import pytest
import calc


class TestLetterGrade:
    def test_typical_a(self):
        assert calc.letter_grade(95) == "A"

    def test_typical_mid(self):
        assert calc.letter_grade(75) == "C"

    def test_fail(self):
        assert calc.letter_grade(42) == "F"

    def test_below_zero_raises(self):
        with pytest.raises(ValueError):
            calc.letter_grade(-5)

    def test_above_hundred_raises(self):
        # v1-д AI `match="must be between"` (англи) гэж бичсэн — мессеж монгол тул
        # унасан (hallucination). Засвар: match-ийг хассан.
        with pytest.raises(ValueError):
            calc.letter_grade(120)


class TestGpa:
    def test_single(self):
        assert calc.gpa([91]) == pytest.approx(4.0)

    def test_mixed(self):
        # B(3) + C(2) + D(1) = 6 / 3 = 2.0
        assert calc.gpa([85, 75, 65]) == pytest.approx(2.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            calc.gpa([])


class TestScholarship:
    def test_top(self):
        assert calc.scholarship(3.9, 16, False) == 100

    def test_mid(self):
        assert calc.scholarship(3.5, 13, False) == 70

    def test_low(self):
        assert calc.scholarship(3.1, 8, False) == 50

    def test_none(self):
        assert calc.scholarship(2.5, 20, False) == 0

    def test_violation_zeroes(self):
        assert calc.scholarship(4.0, 20, True) == 0

    def test_bad_gpa_raises(self):
        with pytest.raises(ValueError):
            calc.scholarship(5.0, 10, False)

    def test_bad_credits_raises(self):
        with pytest.raises(ValueError):
            calc.scholarship(3.0, -3, False)


class TestTotalScore:
    # ТЭМДЭГЛЭЛ: энэ багц total_score-ийг зөвхөн хүчинтэй мужид шалгасан тул
    # lab 41..50-ийн нууц алдааг ХАРААГҮЙ (доорх дүгнэлт хэсгийг үз).
    def test_min(self):
        assert calc.total_score(0, 0, 0, 0, 0) == 0

    def test_typical(self):
        assert calc.total_score(8, 30, 7, 6, 25) == 76

    def test_max_valid(self):
        assert calc.total_score(10, 40, 10, 10, 30) == 100

    def test_negative_attendance_raises(self):
        with pytest.raises(ValueError):
            calc.total_score(-1, 20, 5, 5, 10)

    def test_exam_too_high_raises(self):
        with pytest.raises(ValueError):
            calc.total_score(5, 20, 5, 5, 40)


class TestTotalScoreIteration:
    # ХАМРАЛТААР ДАВТАЛТ (Лекц 13-ын мөчлөг): v1-д дутуу байсан мөр 63 (lab-ийн
    # ValueError) ба 65 (quiz-ийн ValueError)-ийг хаахаар AI-д нэмэлт тест бичүүлэв.
    # АНХААР: энэ нь хамралтыг 100% болгодог ч lab=41..50 нууц алдааг БАС олохгүй —
    # учир нь lab=60 нь код дээр ч (>50) алдаа шиддэг. Хамралт ≠ алдаа олдоц.
    def test_lab_way_too_high_raises(self):
        with pytest.raises(ValueError):
            calc.total_score(5, 60, 5, 5, 15)   # lab=60 > 50 → мөр 63

    def test_quiz2_too_high_raises(self):
        with pytest.raises(ValueError):
            calc.total_score(5, 20, 5, 11, 15)   # quiz2=11 > 10 → мөр 65
