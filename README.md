# Лаб 13: Автомат тест үүсгэлтийн аргуудын харьцуулалт

- Овог нэр: Saraanaa
- Оюутны код: Тухайн асуултаар өгөөгүй
- Нийтэх GitHub: https://github.com/Saraanaa/lab-13

## Орчин

```text
Python 3.13.2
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
- Pynguin зарим test-д TypeError эсвэл буруу төрлийн аргументтой тестийг хүлээлэгүй exception байдлаар xfail тавьсан; энэ нь алдаа олсон болохыг батлахгүй.

## Хэсэг B: Hypothesis

6 property test-ийг таван field бүхий `total_score` property's domain-аас гадна өргөн оролт тавьсан.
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

Pynguin орчин үеийн зан төлөвийг автомат тайлж, дээрээ дамжуулсан ноолуудаар өндөр line, branch хамралал өгсөн. Гэхдээ өндөр хамралал өөрөө алдаа олдог гэсэн үг биш, учир assertion нь зөвхөн одоогийн output-г regression маягаар барьдаг. Pynguin-н хамгийн сайн хүч нь олон төрлийн code path-г амархан туршиж, byte/float/special object-оос алдааны замыг хайх явдал юм. Hypothesis спецификацийн 5 талбарыг өргөн random/explicit boundary strategy-гаар хамруулж нуугдсан алдааг тогтоож чадсан. Hypothesis-н хамгийн том давуу тал нь shrinking, explicit domain contracts, мөн metamodel-ийн гүн шинж чанар юм. Coverage өндөр байх алдаагүйг батлахгүй, учир random шугам property буруу хандалтгүй байж магадгүй. AI туслахууд spec-ийг ойлгоод readable pytest tests, boundary tables ба xfail regression үүсгэсэн учраас hidden bug-ийг зөв олсон. AI-ийн сул тал нь хүлээгдсэн oracle-зөрчил эсвэл хэт хязгаарлагдсан test-үүд хэрэглэгчийн prompt-д хамаарна. Үйлдвэрийн төсөлд Pynguin-ийг regression surface-ийг эхлээд харьцуулахад, Hypothesis-ийг бодит domain/property invariant тестэд, AI-ийг test inventory/coverage gap-г хурдан өргөжүүлэхэд ашиглах нь зүйтэй. Сүүлийн үүднээс, нийтлэг алдаа байвал two-plus independent AI/Hypothesis баталгаажуулалт нь хамгийн найдвартай. Үүсгэгдсэн test бүрийг spec-той тохируулах, coverage-аас гадна mutation testing хийж held-out defects шалгахад энэ lab-ийн гол утга оршино.
