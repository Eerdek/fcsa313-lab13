"""
tests_ai1 / tests_ai2 доторх AI-ийн бичсэн файлуудыг ӨӨРЧЛӨХГҮЙгээр (verbatim) хадгалахын тулд
зориуд суулгасан алдааг (total_score: lab > 50 гэж шалгадаг, спек 0-40) илрүүлдэг тестүүдийг
энд xfail(strict=True) гэж тэмдэглэнэ. Алдаа зассан өдөр эдгээр нь XPASS болж (strict) suite
улаан болно -> regression хамгаалалт. Шалгалт: results/C-after-fix.txt (засвартай calc дээр 352 passed).
"""
import pytest

_BUG_REASON = "SEEDED BUG: total_score accepts lab in (40, 50]; spec says lab 0-40, result <= 100"

# Параметргүй, lab 41..50-ыг шууд шалгадаг AI тестүүд
_BUG_TESTS = {
    "test_total_score_lab_above_40_rejected",  # Claude v1
    "test_total_score_lab_limit_is_40",  # ChatGPT v1
}


def pytest_collection_modifyitems(config, items):
    for item in items:
        if "tests_ai" not in str(item.fspath):
            continue
        callspec = getattr(item, "callspec", None)
        lab = callspec.params.get("lab") if callspec else None
        hits_bug = lab is not None and 40 < lab <= 50
        if hits_bug or item.originalname in _BUG_TESTS:
            item.add_marker(pytest.mark.xfail(strict=True, reason=_BUG_REASON))
