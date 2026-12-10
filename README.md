# Лаб 13: Автомат тест үүсгэлтийн аргуудын харьцуулалт

- Овог нэр: Г. саранчимэг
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

6 property test-ийг таван field бүхий `total_score` property's domain-аас гадна өргөн оролт тавьсан.
Ашигласан төрлүүд: муж/инвариант, гаралтын олонлог, алдааны гэрээ, violation бүрэлдэхүүн, GPA average bounded property.
Хамгийн жижиг сөрөг жишээ: `att=10, lab=41, quiz1=10, quiz2=10, exam=30`.
Уг оролтод кодигоос ValueError өгөх ёстой боловч код 101-г буцааж, спецификацид харшил дэвшүүлсэн.
- Line: 66.7%
- Branch: 56.7%
- Nуугдсан алдааг олсон уу: Тийм. Шинж чанарын explicit `@example(lab=41)` болон strict `@pytest.mark.xfail`-ээр тогтоосон.

## Хэсэг C: LLM-д суурилсан тест

| AI | Model/хувилбар | Prompt | Давталтын өмнө (Line/Branch) | Давталтын дараа (Line/Branch) | Нуугдсан алдаа |
|---|---|---|---:|---:|---|
| AI 1: GitHub Copilot | GitHub Copilot coding assistant | prompts/ai1.md | 89.7% / 86.7% | 100.0% / 100.0% | Тийм, lab=41 xfail |
| AI 2: ChatGPT | ChatGPT 2026-12-10 | prompts/ai2.md | 46.2% / 36.7% | 100.0% / 100.0% | Тийм, lab=41 xfail |

Засварын бүртгэл:

| Тест | Алдааны мөр | AI/Код буруу | Хийсэн үйлдэл |
|---|---|---|---|
| lab=41 expected ValueError | calc.py `lab > 50` | Код буруу | AI test зөв хэвээр хадгалж strict xfail тэмдэглэсэн |
| 41 lab values should reject | calc.py total_score | Код буруу | Устгаагүй, regression evidence нь xfailed |

AI 1 initial suite 19 pass/1 xfail, add targeted tests => 26 pass/1 xfailed.
AI 2 initial suite 12 pass/1 xfail, add letter/gpa/scholarship tests => 29 pass/1 xfailed.

## Нэгдсэн харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---:|---:|---|
| Pynguin | 97.4% | 96.7% | Үгүй |
| Hypothesis | 66.7% | 56.7% | Тийм |
| AI 1 (GitHub Copilot) | 100.0% | 100.0% | Тийм |
| AI 2 (ChatGPT) | 100.0% | 100.0% | Тийм |

## Дүгнэлт

Pynguin орчин үеийн зан төлөвийг автоматаар илрүүлж 97.4% line болон 96.7% branch хамралалтай болсон. Гэхдээ өндөр хамралал өөрөө алдаа олдог гэсэн үг биш, учир assertion нь одоогийн output-г regression маягаар барьдаг. Pynguin-н сайн тал нь олон төрлийн code path, exception зам, random объект залгахад хурдан хамрах явдал юм. Hypothesis таван field бүхий broad domain strategy, shrinking, explicit example ашиглан lab=41 нуугдсан алдааг олсон. Hypothesis-н сул тал нь шинж чанаруудын quality болон domain-аас хамаарч bug олдоц янз бүр боловч error contract хүчтэй байвал тохиромжтой. AI туслахууд spec-ийг readable boundary test болон xfail regression болгон задалж, хоёр AI хамтад нь bug-ийг тогтоож, coverage-г 100% хүртэл нэмэгдүүлсэн. AI-ийн сул тал нь prompt-д суурилсан oracle зөрүү, хэт хязгаарлагдсан test-г үүсгэх эрсдэл юм. Үйлдвэрийн төсөлд Pynguin-ийг fuzz/regression surface-д, Hypothesis-ийг property/domain contract-д, AI-ийг coverage gap дуусгах тестэд ашиглах нь зүйтэй. Эцэст нь coverage болон mutation score хамтаар held-out defects-г хэмжих нь зөв дүгнэлт өгнө.
