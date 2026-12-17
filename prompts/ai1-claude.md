# AI 1 — Claude (Anthropic), Claude Code-ийн тусдаа agent session

- Огноо: 2026-12-17
- Хэрэгсэл: Claude Code (VS Code өргөтгөл), тестийн ажлаас тусгаарласан шинэ agent session. Агент кодыг **ажиллуулаагүй**, зөвхөн calc.py-г уншиж хариулсан.
- Тэгш нөхцөл: ChatGPT-тэй **яг ижил** prompt (`00-shared-prompt.txt`) болон ижил round-2 загвар (`01-round2-prompt-template.txt`) ашигласан.

## Round 1 — ижил prompt → `tests_ai1/test_calc_ai1.py`

Prompt: `prompts/00-shared-prompt.txt` (calc.py-ийн бүтэн код docstring-ийн хамт).

Гаралтыг **өөрчлөлгүй** `tests_ai1/test_calc_ai1.py` болгон хадгалав.
Ажиллуулсан үр дүн (`results/covC-ai1-v1.txt`): **4 failed, 91 passed, calc.py 100% (line + branch)**.
Унасан 4 тест бүгд `lab` ∈ {40.01, 41, 50, 45}. Энэ нь зориуд суулгасан алдааг зөв илрүүлсэн гэсэн үг.

## Round 2 — давталт → `tests_ai1/test_calc_ai1_v2.py`

Prompt (round-2 загварыг Claude-ийн тоогоор бөглөв):

```
Чиний өгсөн test_calc.py-г calc.py дээр ажиллуулсан үр дүн (pytest --cov=calc --cov-branch):

4 failed, 91 passed
calc.py  Stmts 39  Miss 0  Branch 30  BrPart 0  Cover 100%
FAILED test_calc.py::test_total_score_out_of_range_raises[5-40.01-5-5-15] - Failed: DID NOT RAISE ValueError
FAILED test_calc.py::test_total_score_out_of_range_raises[5-41-5-5-15] - Failed: DID NOT RAISE ValueError
FAILED test_calc.py::test_total_score_out_of_range_raises[5-50-5-5-15] - Failed: DID NOT RAISE ValueError
FAILED test_calc.py::test_total_score_lab_above_40_rejected - Failed: DID NOT RAISE ValueError

1) Эдгээр уналт тестийн алдаа уу, эсвэл calc.py-ийн алдаа уу? Спецификацид тулгуурлан тайлбарла.
2) Coverage 100% болсон ч тестүүдийн аль нь алдааг илрүүлэх чадваргүй (сул oracle, давхардсан, утгагүй) вэ? Сайжруул.
3) Шаардлагатай бол calc.py-ийн зассан мөрийг санал болго, мөн сайжруулсан бүтэн test_calc.py-г дахин өг.
```

Claude-ийн хариултын гол хэсэг (хураангуй биш, агуулгаар нь):

1. **Алдаа calc.py-д байна, тестүүд зөв.** Спек нь «лаб 0-40» ба «буцаах утга ҮРГЭЛЖ 0-100» гэж заасан. Код `lab > 50` гэж шалгадаг тул `total_score(10, 45, 10, 10, 30)` нь 105 буцаана. Мессеж нь «0-40» гэсэн атлаа шалгалт нь 50 байна.
2. Coverage 100% ч сул тестүүд:
   - `test_scholarship_gpa_edges_valid`: **assert байхгүй**.
   - `test_gpa_result_in_range`: зөвхөн 0..4 мужийг шалгадаг (сул oracle). Оронд нь яг утгаар шалгана: `[100,75,42,88]` → 2.25.
   - `test_total_score_never_exceeds_100`: зөвхөн lab 0..40-ийг шалгадаг тул алдаатай (40, 50] мужид хэзээ ч ордоггүй.
   - `test_total_score_max_is_100` болон `test_total_score_lab_above_40_rejected`: давхардсан.
   - letter_grade-ийн илүүдэл төлөөлөгчид, мөн ±epsilon заагууд дутуу.
3. Засвар: `if lab < 0 or lab > 40:` (62-р мөр). Бүтэн шинэ файл өгсөн. Түүнийг **өөрчлөлгүй** `tests_ai1/test_calc_ai1_v2.py` болгов.

Ажиллуулсан үр дүн (`results/covC-ai1-v2.txt`): **7 failed, 78 passed, 100% / 100%**. Унасан 7 тест бүгд lab ∈ (40, 50] мужид байна.
