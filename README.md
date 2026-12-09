# Лаборатори №13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

**Оюутан:** Эрдэнэбаяр
**Оюутны код:** B232270136
**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)

Гурван автомат тест үүсгэх аргыг нэг модуль (`calc.py`) дээр уралдуулж харьцуулав:
**(A) Pynguin** — хайлтад суурилсан, **(B) Hypothesis** — шинж чанарт суурилсан,
**(C) 2 AI туслах** — LLM-д суурилсан. Модульд нэг **нууц алдаа** суулгасан бөгөөд
аль арга түүнийг олохыг доор харуулав.

---

## 1. Ажлын орчин

```
$ python --version
Python 3.12.10

$ pip list | grep -E "pytest|hypothesis|coverage"
coverage         7.18.0
hypothesis       6.103.1
pytest           9.2.0
pytest-cov       7.1.0

OS: Windows 11 (10.0.26200)
```

**Орчны тэмдэглэл (чухал):**

- Даалгавар Linux/WSL-д зориулагдсан. Энэ компьютер дээр **WSL суулгаагүй**, зөвхөн
  Windows + Python 3.12 байсан тул арга тус бүрийг дараах байдлаар ажиллуулав:
  - **Pynguin (A)** нь Python **3.10/3.11** л дэмждэг, 3.12-д ажиллахгүй. Тиймээс
    Pynguin-г **GitHub Actions (Ubuntu + Python 3.11)** дээр ажиллуулж, үүссэн
    тестүүд болон хамралтыг артефактаар татаж авав (`.github/workflows/pynguin.yml`).
    Ажлын бүртгэл: Actions лог. Энэ нь давтагдах, ил тод орчин юм.
  - **Hypothesis (B), AI тестүүд (C)** нь Windows + Python 3.12 дээр локалд ажиллав.
  - Hypothesis-ийн ХАМГИЙН ШИНЭ хувилбар гарын үсэггүй `_native` (Rust) DLL-тэй
    бөгөөд энэ PC-гийн **Smart App Control** үүнийг хаадаг. Тиймээс цэвэр-Python
    `hypothesis==6.103.1`-ийг тогтоож ашиглав.

### Бай модуль ба спецификаци

`calc.py` нь Лаб 9/11-ийн тэтгэлэг тооцоологчийн Python хувилбар дээр
`total_score` функц нэмэгдсэн хувилбар. Функцүүд: `letter_grade`, `gpa`,
`scholarship`, `total_score`. Спецификаци (oracle) нь `calc.py`-гийн толгойн
docstring-д бий.

---

## 3. Хэсэг B — Hypothesis (шинж чанарт суурилсан тест)

`tests_hypothesis/test_properties.py` — нийт **13 тест (11 property + 2 алдаа ологч)**.
Лекц 13-ын каталогоос **5 өөр төрлийн** шинж чанар ашигласан (шаардлага 4+):

| # | Функц | Шинж чанар | Төрөл |
|---|---|---|---|
| 1 | `letter_grade` | буцаах утга ∈ {A,B,C,D,F} | Гаралтын олонлог |
| 2 | `letter_grade` | 0..100 гадуур → ValueError | Алдааны гэрээ |
| 3 | `letter_grade` | оноо өсөхөд үнэлгээ муудахгүй | Монотон |
| 4 | `gpa` | хүчинтэй дүнгийн голч ∈ [0, 4] | Муж/инвариант |
| 5 | `gpa` | хоосон жагсаалт → ValueError | Алдааны гэрээ |
| 6 | `scholarship` | буцаах утга ∈ {0,50,70,100} | Гаралтын олонлог |
| 7 | `scholarship` | `has_violation=True` → үргэлж 0 | Метаморф |
| 8 | `scholarship` | credits өсөхөд тэтгэлэг буурахгүй | Монотон |
| 9 | `scholarship` | gpa/credits муж гадуур → ValueError | Алдааны гэрээ |
| 10 | `total_score` | att/quiz/exam муж гадуур → ValueError | Алдааны гэрээ |
| 11 | `total_score` | бүрэлдэхүүн өсөхөд нийт буурахгүй | Монотон |
| **12** | `total_score` | **буцаах утга ∈ [0, 100]** | Муж/инвариант → **АЛДАА** |
| **13** | `total_score` | **спек гадуурх `lab` → ValueError** | Алдааны гэрээ → **АЛДАА** |

**Өргөн мужтай үүсгэлт (чухал).** Даалгаврын зааврын дагуу `total_score`-ийн оролтыг
спекээс **өргөн** мужид үүсгэв (`lab` 0..50 ба -5..60). Хэрэв зөвхөн хүчинтэй
0..40 мужид үүсгэсэн бол заагийн гаднах алдаа хэзээ ч олдохгүй байсан.

### Нууц алдаа ба хамгийн жижиг сөрөг жишээ (shrinking)

**Алдаа:** `total_score` нь `lab`-ийг спекийн дагуу 0–40 биш, кодод `lab > 50`
гэж шалгадаг. Үүнээс:
- (а) `lab` 41..50 **буруу оролтыг хүлээн авдаг** (ValueError шидэх ёстой);
- (б) буцаах утга **100-г давдаг** (спек "буцаах утга ҮРГЭЛЖ 0–100" гэдгийг зөрчинө).

Hypothesis хоёуланг нь олж, **shrinking** хийж хамгийн жижиг сөрөг жишээ `lab=41`-ийг
хэвлэв (`results/B-counterexample.txt`):

```
test_total_score_result_within_0_100:
    result = calc.total_score(10, lab, 10, 10, 30)
>   assert 0 <= result <= 100
E   assert 101 <= 100
E   Falsifying example: test_total_score_result_within_0_100(lab=41)

test_total_score_rejects_out_of_spec_lab:
>   with pytest.raises(ValueError):
E   Failed: DID NOT RAISE ValueError
E   Falsifying example: test_total_score_rejects_out_of_spec_lab(lab=41)
E   Explanation:
E       These lines were always and only run by failing examples:
E           calc.py:64            # total_score-ийн return мөр
```

`lab=41` нь алдаатай 41..50 мужийн хамгийн бага утга — Hypothesis яг заагийг оллоо.
Эдгээр хоёр property-г `@pytest.mark.xfail(strict=True)` гэж тэмдэглэв: suite ногоон
хэвээр (xfailed = хүлээгдсэн алдаа) боловч алдаа зассан өдөр xfail гэнэт PASS болж
regression-г барина.

### Хамралт (`results/covB-hypothesis.txt`)

```
Name      Stmts   Miss Branch BrPart  Cover
calc.py      39      0     30      0   100%
======= 11 passed, 2 xfailed in 12.58s =======
```

**Line 100%, Branch 100%.** Шинж чанарт суурилсан тест нь мянга мянган автомат
оролтоор бүх салаа мөрийг дайрч, зөвхөн хамралт бус **буруу зан төлөвийг** (спек
зөрчил) шууд илрүүлэв.

---
