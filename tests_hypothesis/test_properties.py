"""
Хэсэг B — Hypothesis property-based тестүүд (calc.py).

Лекц 13-ын каталогоос ашигласан шинж чанарын ТӨРЛҮҮД:
  1. Гаралтын олонлог (output-set)      — буцаах утга тодорхой олонлогт багтана.
  2. Алдааны гэрээ (error contract)     — спекээс гаднах оролт ValueError өгнө.
  3. Муж/инвариант (range invariant)    — буцаах утга заасан мужид.
  4. Монотон (monotonic)                — оролт өсөхөд гаралт муудахгүй/буурахгүй.
  5. Метаморф (metamorphic)             — оролтын хувиргалт гаралтад тодорхой нөлөө.

ЗОРИУДЫН АЛДАА: total_score нь `lab`-ийг спекийн дагуу 0..40 биш, 0..50 гэж
шалгадаг (`lab > 50`). Үүнээс болж (а) lab 41..50 буруу оролтыг хүлээн авдаг,
(б) буцаах утга 100-г давж болдог. Эдгээрийг олдог 2 property-г xfail(strict)
гэж тэмдэглэв — алдаа зассан өдөр эдгээр xfail гэнэт PASS болж regression-г барина.
"""
import pytest
from hypothesis import given, strategies as st, settings, assume
import calc


# --------------------------------------------------------------------------
# letter_grade
# --------------------------------------------------------------------------

# (1) Гаралтын олонлог: хүчинтэй оноо үргэлж таван үсгийн нэг.
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# (2) Алдааны гэрээ: 0..100-аас гаднах оноо ValueError.
@given(score=st.floats(allow_nan=False, allow_infinity=False))
def test_letter_grade_out_of_range_raises(score):
    assume(score < 0 or score > 100)
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# (4) Монотон: оноо өсөхөд үнэлгээ хэзээ ч муудахгүй (A>B>C>D>F = 4..0).
@given(
    a=st.floats(min_value=0, max_value=100, allow_nan=False),
    b=st.floats(min_value=0, max_value=100, allow_nan=False),
)
def test_letter_grade_monotonic(a, b):
    pts = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
    lo, hi = sorted((a, b))
    assert pts[calc.letter_grade(lo)] <= pts[calc.letter_grade(hi)]


# --------------------------------------------------------------------------
# gpa
# --------------------------------------------------------------------------

# (3) Муж/инвариант: хүчинтэй дүнгийн голч 0..4.
@given(scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False), min_size=1, max_size=30))
def test_gpa_in_range(scores):
    assert 0.0 <= calc.gpa(scores) <= 4.0


# (2) Алдааны гэрээ: хоосон жагсаалт ValueError.
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# --------------------------------------------------------------------------
# scholarship
# --------------------------------------------------------------------------

# (1) Гаралтын олонлог: тэтгэлэг зөвхөн {0, 50, 70, 100}.
@given(
    g=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=40),
    viol=st.booleans(),
)
def test_scholarship_in_valid_set(g, credits, viol):
    assert calc.scholarship(g, credits, viol) in {0, 50, 70, 100}


# (5) Метаморф: зөрчилтэй бол gpa/credits ямар ч байсан үргэлж 0.
@given(
    g=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=40),
)
def test_scholarship_violation_forces_zero(g, credits):
    assert calc.scholarship(g, credits, True) == 0


# (4) Монотон: зөрчилгүй үед credits өсөхөд тэтгэлэг буурахгүй (gpa тогтмол).
@given(
    g=st.floats(min_value=0, max_value=4, allow_nan=False),
    c1=st.integers(min_value=0, max_value=40),
    c2=st.integers(min_value=0, max_value=40),
)
def test_scholarship_monotonic_in_credits(g, c1, c2):
    lo, hi = sorted((c1, c2))
    assert calc.scholarship(g, lo, False) <= calc.scholarship(g, hi, False)


# (2) Алдааны гэрээ: gpa эсвэл credits муж гадуур бол ValueError.
@given(
    g=st.floats(allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=-50, max_value=50),
)
def test_scholarship_out_of_range_raises(g, credits):
    assume(g < 0 or g > 4 or credits < 0)
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


# --------------------------------------------------------------------------
# total_score — энд НУУЦ АЛДАА нуугдаж байна
# --------------------------------------------------------------------------

# Спекийн дагуух хүчинтэй муж: att 0-10, lab 0-40, quiz 0-10, exam 0-30.
_att = st.integers(min_value=0, max_value=10)
_lab_spec = st.integers(min_value=0, max_value=40)
_quiz = st.integers(min_value=0, max_value=10)
_exam = st.integers(min_value=0, max_value=30)


# (4/5) Монотон: бүрэлдэхүүн өсөхөд нийт оноо буурахгүй (нийлбэр тул).
@given(att=_att, lab=_lab_spec, q1=_quiz, q2=_quiz, exam=_exam, d=st.integers(min_value=0, max_value=10))
def test_total_score_monotonic_in_attendance(att, lab, q1, q2, exam, d):
    assume(att + d <= 10)
    assert calc.total_score(att, lab, q1, q2, exam) <= calc.total_score(att + d, lab, q1, q2, exam)


# (2) Алдааны гэрээ: att/quiz/exam спекээс гадуур бол ValueError (lab хүчинтэй тогтмол).
@given(
    att=st.integers(min_value=-5, max_value=15),
    q1=st.integers(min_value=-5, max_value=15),
    q2=st.integers(min_value=-5, max_value=15),
    exam=st.integers(min_value=-5, max_value=35),
)
def test_total_score_rejects_out_of_spec_components(att, q1, q2, exam):
    assume(att < 0 or att > 10 or q1 < 0 or q1 > 10 or q2 < 0 or q2 > 10 or exam < 0 or exam > 30)
    with pytest.raises(ValueError):
        calc.total_score(att, 20, q1, q2, exam)  # lab=20 хүчинтэй


# (3) Муж/инвариант (АЛДАА ОЛОГЧ #1):
# Бусад бүрэлдэхүүнийг дээд ХҮЧИНТЭЙ утганд (att=10, quiz=10/10, exam=30 → 60)
# тогтоож, lab-ийг код зөвшөөрдөг 0..50 мужид үүсгэнэ. Спек "буцаах утга ҮРГЭЛЖ
# 0-100" гэдэг. lab>40 үед total = 60+lab нь 100-г давна (lab=41 → 101).
@pytest.mark.xfail(strict=True, reason="SEEDED BUG: total_score accepts lab up to 50, result can exceed 100 (spec max lab=40)")
@given(lab=st.integers(min_value=0, max_value=50))
def test_total_score_result_within_0_100(lab):
    result = calc.total_score(10, lab, 10, 10, 30)
    assert 0 <= result <= 100


# (2) Алдааны гэрээ (АЛДАА ОЛОГЧ #2):
# lab-ийг спекээс ӨРГӨН (-5..60) үүсгэнэ. Спек ёсоор lab>40 бол ValueError
# байх ёстой ч код lab 41..50-г хүлээж авдаг.
@pytest.mark.xfail(strict=True, reason="SEEDED BUG: total_score does not reject lab in 41..50 (spec says lab max 40)")
@given(lab=st.integers(min_value=-5, max_value=60))
def test_total_score_rejects_out_of_spec_lab(lab):
    assume(lab < 0 or lab > 40)  # спекээс гаднах lab
    with pytest.raises(ValueError):
        calc.total_score(5, lab, 5, 5, 15)
