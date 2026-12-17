# Лаб 13: Автомат тест үүсгэлтийн аргуудын харьцуулалт

- Овог нэр: Г. Саранчимэг
- Оюутны код: B232274001

## Орчин

Командын гаралт:

```text
python --version
Python 3.13.2

pip freeze | Select-String "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

## Хэсэг A: Pynguin

Pynguin хайлтын generator 25 test экспортолсон. Бүгд амжилттай ажилласан.

- Line: 97.4%
- Branch: 96.7%
- Нуугдсан алдааг олсон уу: Үгүй. Pynguin-ийн assertion-ууд нь regression маягийн автомат тооцоолол бөгөөд тухайн төгсгөлийн зан төлөвийг тайлбарлашгүй.
- Үүссэн test-үүд өгсөн утгын дагуу hard-coded/asserted хандлага хадгалдаг тул manual test-ээс ялгарах дүрэмгүй oracle биш.
- `test_5` нь `letter_grade(-1636)`-д `ValueError` шаардаж, ясны мужаас гадуурх error contract-ийг шалгаж байна.
- `test_23` нь бүх утгыг 0 ашиглан `total_score=0`, scholarship=100 зэрэг одоогийн зан төлөвийг regression маягаар хадгалж байна.
- `test_9` нь төрлийн хувиргалтын, хэт өндөр/сөрөг утгатай аргументуудаас `ValueError` үүсэх замыг дагалдаж байна.
- Pynguin зарим test-д TypeError эсвэл буруу төрлийн аргументтой тестийг хүлээлэгүй exception байдлаар xfail тавьсан; энэ нь алдаа олсон болохыг батлахгүй.

## Хэсэг B: Hypothesis

12 property test нь гаралтын олонлог, талбар тус бүрийн алдааны гэрээ, муж/хязгаар, монотон шинж гэсэн дөрвөн төрлийг хамарна. `total_score`-ийн таван талбарын алдааны гэрээ тус бүрд зөвхөн тухайн талбарыг хүчинтэй мужаас гаргаж, үлдсэн дөрвийг хүчинтэй мужид генератороор барина.

`@example` болон `xfail`-гүй `test_total_score_rejects_invalid_lab`-д Hypothesis `lab=41`-ийг олж, бусад талбарыг `0` болгон хумив. Анхны улаан гаралт `results/hypothesis-bug.txt`-д хадгалагдсан. Алдаатай код `calc.py`-ийн 64-р мөрөнд лабын дээд хязгаарыг 50 гэж шалгаж байсныг 40 болгож зассан. Монотон шинжийг `test_total_score_is_monotonic_in_attendance` шалгана.
- Line: 76.9%
- Branch: 70.0%
- Нуугдсан алдааг олсон уу: Тийм, `@example`-гүй Hypothesis shrinking-ээр олсон.

## Хэсэг C: LLM-д суурилсан тест

| AI | Model/хувилбар | Prompt | Давталтын өмнө (Line/Branch) | Давталтын дараа (Line/Branch) | Нуугдсан алдаа |
|---|---|---|---:|---:|---|
| AI 1: GitHub Copilot | GitHub Copilot coding assistant, 2026-12-10 | prompts/ai1.md | 89.7% / 86.7% | 97.4% / 96.7% | Тийм, `test_total_score_lab_upper_boundary` |
| AI 2: Google Gemini | Gemini web app, Auto mode (underlying model/version UI-д ил гараагүй), 2026-12-17 | prompts/ai2.md | 35.9% / 26.7% | 35.9% / 26.7% | Тийм, `test_single_invalid_field_raises_value_error[lab-40.01]` |
| AI 3: Anthropic Claude | Sonnet 5.5 Medium, 2026-12-18 | prompts/ai3.md | 32.0% / 0.0% | 32.0% / 0.0% | Тийм, `test_single_out_of_range_field_raises_value_error[lab-above-max]` |

Засварын бүртгэл:

| Бодит тестийн нэр | Унасан мөр | Алдаатай кодын мөр | Илрүүлэлт ба засвар |
|---|---|---|---|
| `test_total_score_rejects_invalid_lab` (`tests_hypothesis/test_properties.py`) | 77 | `calc.py:62` (`lab > 50`) | Hypothesis `lab=41` болгон хумисан; шалгалтыг `lab > 40` болгож зассан |
| `test_total_score_lab_upper_boundary` (`tests_ai1/test_calc.py`) | 46 | `calc.py:62` (`lab > 50`) | Анхны улаан үр дүн `results/pytest-ai1-original-red.txt`; код зассаны дараа тест ногоон |
| `test_single_invalid_field_raises_value_error[lab-40.01]` (`tests_ai2/test_calc.py`) | 84 | `calc.py:62` (`lab > 50`) | Gemini-ээс үүссэн тест; анхны улаан үр дүн `results/pytest-ai2-before.txt`; зассаны дараа ногоон |
| `test_single_out_of_range_field_raises_value_error[lab-above-max]` (`tests_ai3/test_calc.py`) | 76 | `calc.py:62` (`lab > 50`) | Claude-ээс үүссэн тест; анхны улаан үр дүн `results/pytest-ai3-before.txt` (`28 passed, 1 failed`); зассаны дараа `results/pytest-ai3-after.txt` (`29 passed`) |

AI 1-ийн анхны улаан run `--runxfail`-аар `26 passed, 1 failed`; зассаны дараа `27 passed`. Gemini-ийн AI 2 suite-ийн анхны улаан run `results/pytest-ai2-before.txt`-д `34 passed, 2 failed`; зассаны дараа `36 passed`. Бүх suite-ийн эцсийн run `100 passed`. Gemini UI дээр Auto mode л харагдсан тул underlying model/version-ийг таамаглаж бичээгүй.

Claude-ийн AI 3 suite нь 29 тесттэй. Анхны улаан run `results/pytest-ai3-before.txt`-д `28 passed, 1 failed`; унасан тохиолдол нь зөвхөн `lab=41`-ийг мужаас гадуур гэж танихгүй байв. Засварын дараа `results/pytest-ai3-after.txt`-д `29 passed`; Claude-ийн харуулсан model нь Sonnet 5.5 Medium. Шинэчилсэн бүх suite-ийн эцсийн run `129 passed`.

## Нэгдсэн харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---:|---:|---|
| Pynguin | 97.4% | 96.7% | Үгүй |
| Hypothesis (шинэ property suite) | 76.9% | 70.0% | Тийм |
| AI 1 (GitHub Copilot suite) | 97.4% | 96.7% | Тийм |
| AI 2 (Google Gemini, Auto mode) | 35.9% | 26.7% | Тийм |
| AI 3 (Anthropic Claude, Sonnet 5.5 Medium) | 32.0% | 0.0% | Тийм |

## Дүгнэлт

Pynguin орчин үеийн зан төлөвийг автоматаар илрүүлж 97.4% line болон 96.7% branch хамралалтай болсон. Гэхдээ өндөр хамралал өөрөө алдаа олдог гэсэн үг биш, учир assertion нь одоогийн output-г regression маягаар барьдаг. Pynguin-н сайн тал нь олон төрлийн code path, exception зам, random объект залгахад хурдан хамрах явдал юм. Hypothesis-ийн шинэ property suite нь алдааны гэрээ, муж, гаралтын олонлог, монотон шинжийг шалгаж, explicit example-гүй shrinking-ээр `lab=41` алдааг илрүүлсэн. AI 1-ийн тестүүд засварын дараа 27 тест pass болж coverage 97.4% line, 96.7% branch болсон. AI 2-ын тестийг Google Gemini web app-аар үүсгэж, яг prompt, Auto mode, огноог `prompts/ai2.md`-д хадгалсан; UI underlying model/version-ийг ил гаргаагүй. AI 3-ын тестийг Claude Sonnet 5.5 Medium-ээр үүсгэж, prompt болон UI-д харагдсан model, огноог `prompts/ai3.md`-д тэмдэглэсэн. Гурван өөр үйлчилгээ/үйлчилгээний хувилбараас үүсгэсэн тестүүд `lab=41` алдааг барьж, эцсийн нийлбэр suite 129 тесттэй болов. Үйлдвэрийн төсөлд Pynguin-ийг fuzz/regression surface-д, Hypothesis-ийг property/domain contract-д, AI-ийг coverage gap дуусгах тестэд ашиглах нь зүйтэй. Эцэст нь coverage болон mutation score хамтаар held-out defects-г хэмжих нь зөв дүгнэлт өгнө.
