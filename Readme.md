# Reglish — полная спецификация

**Версия 1.2** (errata к v1.1: `gos/dos`, `itmself`, `wemselves`, `haves`, `littler/littlest`, отказ от `more/most`, уточнение принципа «без исключений»)

## 1. Общее описание

**Reglish** — регуляризованный вариант английского языка. Лексика и написание заимствуются из английского; морфология, словообразование и синтаксические конструкции строятся по единым правилам. Reglish не является отдельным естественным языком и не является искусственным языком типа эсперанто: это **морфологически регуляризованный английский**.

Цели:

1. Сохранить английские корни и узнаваемое написание.
2. Устранить супплетивизм и нерегулярные формы (неправильные глаголы, множественные, степени сравнения, формы `be`, `do`, местоимений, рефлексивов).
3. Сделать порождение любой формы предсказуемым: **одно правило — одна форма**.
4. Обеспечить механическую конвертируемость English → Reglish правилами.

## 2. Принципы дизайна

1. **Лексика — английская.** Корень не переводится и не заменяется.
2. **Орфография — английская.** Написание корней сохраняется: `home, cactus, friend, shop, see, go`.
3. **Морфология — регулярная.** Все грамматические значения выражаются фиксированными суффиксами и служебными словами.
4. **Нет алломорфии.** Суффикс имеет один вид; орфографические правила (§4.6) предсказуемы.
5. **Нет согласования.** Глагол не меняется по лицу и числу, кроме регулярного `-s` в 3-м лице ед. ч.
6. **Нет двойного маркирования.** Если прошедшее выражено вспомогательным `doed`, смысловой глагол стоит в базовой форме.
7. **Без морфологических исключений, кроме закрытых лексических классов и словарно заданных свойств.** Закрытые классы:
   - `I / me / my / myself`;
   - `fast, hard, late, early` как наречия без `-ly`;
   - `hardly` со значением «едва»;
   - неисчисляемые существительные и pluralia tantum;
   - имена собственные и аббревиатуры;
   - `used to`, `be used to` как готовая английская конструкция.

## 3. Фонология и орфография

Reglish сохраняет английское написание и английское произношение. Регулярность касается **морфологии**, а не орфоэпии. Это осознанный компромисс: попытка сделать чтение полностью фонематическим потребовала бы переписать все корни и потерять узнаваемость.

Следствия:

- Немые буквы сохраняются: `knife, hour, debt`.
- `-ough` сохраняется: `though, through, thought`.
- Омографы различаются контекстом: `read` /riːd/ vs `read` /red/.
- Правила орфографии суффиксов — §4.6.

## 4. Морфология

### 4.1 Существительные

**Число.**

- Множественное: `+ s`.
- Если слово кончается на `s, sh, ch, x, z` → `+ es`.
- Если слово кончается на `e` → `+ s`.
- Согласные не удваиваются, `y` не меняется на `i`, `f` не меняется на `v`.

| English | Reglish |
|---|---|
| man – men | `man – mans` |
| woman – women | `woman – womans` |
| child – children | `child – childs` |
| foot – feet | `foot – foots` |
| tooth – teeth | `tooth – tooths` |
| goose – geese | `goose – gooses` |
| mouse – mice | `mouse – mouses` |
| louse – lice | `louse – louses` |
| ox – oxen | `ox – oxes` |
| person – people | `person – persons` |
| sheep – sheep | `sheep – sheeps` |
| deer – deer | `deer – deers` |
| fish – fish | `fish – fishes` |
| species – species | `species – specieses` |
| aircraft – aircraft | `aircraft – aircrafts` |
| cactus – cacti | `cactus – cactuses` |
| fungus – fungi | `fungus – funguses` |
| nucleus – nuclei | `nucleus – nucleuses` |
| criterion – criteria | `criterion – criterions` |
| phenomenon – phenomena | `phenomenon – phenomenons` |
| analysis – analyses | `analysis – analysises` |
| crisis – crises | `crisis – crisises` |
| thesis – theses | `thesis – thesises` |
| index – indices | `index – indexes` |
| matrix – matrices | `matrix – matrixes` |
| formula – formulae | `formula – formulas` |
| bureau – bureaux | `bureau – bureaus` |
| leaf – leaves | `leaf – leafs` |
| wolf – wolves | `wolf – wolfs` |
| knife – knives | `knife – knifes` |
| potato – potatoes | `potato – potatos` |
| tomato – tomatoes | `tomato – tomatos` |
| hero – heroes | `hero – heros` |
| city – cities | `city – citys` |
| boy – boys | `boy – boys` |
| bus – buses | `bus – buses` |
| watch – watches | `watch – watches` |
| box – boxes | `box – boxes` |
| quiz – quizzes | `quiz – quizes` |
| kiss – kisses | `kiss – kisses` |
| pass – passes | `pass – passes` |
| passer-by – passers-by | `passer-by – passer-bys` |
| mother-in-law – mothers-in-law | `mother-in-law – mother-in-laws` |

**Падеж.** Категория падежа отсутствует; отношения выражаются предлогами и порядком слов.

**Притяжание (генитив).** Всегда `-'s`, для единственного и множественного:

| English | Reglish |
|---|---|
| the man's cactus | `the man's cactus` |
| the men's cactuses | `the mans's cactuses` |
| the cactus's spine | `the cactus's spine` |
| the cacti's spines | `the cactuses's spines` |
| the boys' toys | `the boys's toys` |

Допустимая альтернатива — `of`-конструкция: `the cactuses of the mans`.

**Неисчисляемые и pluralia tantum.** Лексическое свойство, не морфологическое исключение:

- `advice, information, news, furniture, luggage, equipment, progress, research` — неисчисляемые; множественного нет.
- `scissors, trousers, police` — pluralia tantum; форма не перестраивается, счёт через `a pair of`.
- Если слово переосмыслено как исчисляемое, множественное регулярно: `advices`, `furnitures`.

### 4.2 Артикли и детерминативы

- Неопределённый: всегда `a`, без `an`: `a apple`, `a hour`.
- Определённый: `the`, неизменно.
- Указательные: `this / that / these / those` сохраняются.
- Количественные: `some, any, many, much, few, little` сохраняются.

### 4.3 Местоимения

Субъектные формы — английские: `I, you, he, she, it, we, they`.

**Закреплённый класс `I`:** `I` (субъект), `me` (объект), `my` (притяжательное и предикативное), `myself` (рефлексив).

**Объектные, притяжательные и рефлексивные** — регулярные суффиксы `+ m`, `+ s`, `+ self/selves`. Притяжательное местоимение **одно на лицо**, употребляется и атрибутивно, и предикативно. Формы `mine/yours/hers/ours/theirs` не существуют.

| Субъект | Объект `+m` | Притяжательное `+s` | Рефлексив |
|---|---|---|---|
| I | **me** | **my** | **myself** |
| you | youm | yous | youmself / youmselves |
| he | hem | hes | hemself |
| she | shem | shes | shemself |
| it | itm | its | **itmself** |
| we | wem | wes | wemselves |
| they | theym | theys | theymselves |

Примеры:

- `They will see wem.` — They will see us.
- `This is wes cactus.` — This is our cactus.
- `The cactus is wes.` — The cactus is ours.
- `They helped theymselves.` — They helped themselves.
- `We helped wemselves.` — We helped ourselves.
- `We helped wem.` — We helped us.
- `He helped hemself.` — He helped himself.
- `It helped itmself.` — It helped itself.

Рефлексив строится от **объектной** формы + `self/selves`; только `myself` входит в закреплённый класс `I`.

### 4.4 Глагол

**Базовая форма.** Инфинитив и форма после `will`, `do/doed`, `not` — базовая форма корня: `go, see, say, do, be, have`.

**Прошедшее время.** Всегда `+ ed`; после `-e` или `-ee` → `+ d`. Причастие прошедшего совпадает с прошедшим.

| English | Reglish |
|---|---|
| go – went – gone | `go – goed – goed` |
| see – saw – seen | `see – seed – seed` |
| say – said – said | `say – sayed – sayed` |
| do – did – done | `do – doed – doed` |
| have – had – had | `have – haved – haved` |
| make – made – made | `make – maked – maked` |
| be – was/were – been | `be – beed – beed` |
| agree – agreed | `agree – agreed` |
| study – studied | `study – studyed` |
| stop – stopped | `stop – stoped` |
| run – ran – run | `run – runed` |
| give – gave – given | `give – gived` |

**Будущее.** Всегда `will + базовая форма`; `will` неизменен для всех лиц.

- `I will go`, `he will go`, `they will go`.

**3-е лицо ед. ч. настоящего.** `+ s`; после `s, sh, ch, x, z` → `+ es`.

- `he gos`, `she sees`, `it bes`, `he dos`.
- `he watches`, `he passes`, `he quizes`.
- Запрещены `he goes`, `he does` — после `o` действует правило `+ s`.

**Прогрессив.** `be + V-ing`; `-ing` без изменений:

- `I be going`, `he bes runing`, `they be stoping`, `she be studying`.

**Перфект.** `have + причастие прошедшего`; `have` подчиняется общему правилу 3-го лица (`haves`):

- `I have goed`, `he haves seed`, `they have goed`.

**Пассив.** `be + причастие прошедшего`:

- `The cactus bes eated`, `The cactus beed eated`, `The cactus will be eated`.

**Perfect progressive.** `have + beed + V-ing`:

- `I have beed going`, `he haves beed going`, `the cactuses have beed being eated`.

**Вопрос.** Через `do / dos / doed`; смысловой глагол в базовой форме:

- `Do you go?`, `Dos he go?`
- `Doed you go?`, `Doed he go?`
- `What doed you say?`
- Запрещено `doed you sayed` — два показателя прошедшего.
- Для `be` и модальных — без `do`: `Be you at home?`, `Will you go?`.

**Отрицание.** `do / dos / doed + not + базовая форма`:

- `I do not go`, `he dos not go`, `I doed not go`.
- Для `be`: `I be not at home`, `he bes not at home`, `I beed not at home`.
- Для будущего: `I will not go`.

**Императив.** Базовая форма: `Go home!`, `Be good!`.

**Модальные.** `will, can, may, must, shall` — неизменяемы. Прошедшие/ирреальные аналоги строятся как `doed + модальный`; `doed` — показатель прошедшего/ирреалиса, модальный стоит в базовой форме:

| English | Reglish |
|---|---|
| would | `doed will` |
| could | `doed can` |
| should | `doed shall` |
| might | `doed may` |

Примеры:

- `I doed can go.` — I could go.
- `I doed will go.` — I would go.
- `Doed will you be at home?` — Would you be at home?
- После `will` всегда базовая форма; `will doed` запрещено.

**Субъюнктив.** Форма совпадает с прошедшим:

- `I wish I beed a cactus.` — I wish I were a cactus.
- `If he goed home...` — If he went home...
- `It bes important that he go.` — субъюнктив настоящего = базовая форма.

**Условные конструкции.**

- Реальное: `If I go home, I will see hem.`
- Нереальное: `If I goed home, I doed will see hem.`

**Existential `there`.** `there + be` по общему правилу:

- `There bes a cactus.`
- `There be cactuses.`
- `There beed a cactus.`
- `There will be a cactus.`

**Tag-questions.** `do/dos/doed/be/will` + субъектное местоимение + `not`:

- `You goed home, doed you not?`
- `He bes a friend, bes he not?`
- `They will go, will they not?`
- `It bes good, bes it not?`

**`used to`.** `use → used` по общему правилу: `I used to go`; `be used to` — `I be used to going`.

**Каузатив.** `make/have/let + object + base verb`: `He maked me go`.

**Герундий.** `V-ing` без изменений: `I like going`.

**Инфинитив.** `to + base`: `I want to go`.

### 4.5 Прилагательные и наречия

**Сравнение.** Всегда `+ er` / `+ est`; если прилагательное кончается на `-e`, конечная `-e` опускается (§4.6):

- `good → gooder → goodest`
- `bad → bader → badest`
- `far → farer → farest`
- `little → littler → littlest`
- `nice → nicer → nicest`
- `late → later → latest`
- `happy → happyer → happyest`
- `big → biger → bigest`
- `many/much → manyer/mucher → manyest/muchest`

**Аналитическое сравнение** строится регулярно через `mucher/muchest + прилагательное`:

- `mucher beautiful`, `muchest beautiful`.
- Формы `more/most` как отдельные маркеры не существуют.

**Наречия.** `Adj + ly`:

- `good → goodly` (вместо `well`).
- `happy → happyly` (без `y → i`).
- `fast, hard, late, early` сохраняются как наречия без `-ly` (закрытый класс).
- `hardly` сохраняется со значением «едва» (закрытый класс).

### 4.6 Орфографические правила суффиксов

Единое правило для существительных, глаголов, прилагательных и наречий:

1. После `s, sh, ch, x, z` → `+ es`: `buses`, `watches`, `boxes`, `quizes`, `kisses`, `passes`.
2. После `-e` → `+ s` или `+ d`: `horses`, `maked`.
3. После `-ee` в прошедшем → `+ d`: `seed`, `agreed`.
4. В остальных случаях → `+ s` / `+ ed`: `mans`, `goed`, `sayed`, `doed`.
5. Не удваиваем конечную согласную: `stoped`, `runing`, `quizes`, `biger`.
6. Не меняем `y` на `i`: `studyed`, `citys`, `happyer`, `happyly`.
7. Не меняем `f` на `v`: `leafs`, `wolfs`, `knifes`.
8. **`-e` опускается перед `-er/-est`:** `nicer`, `nicest`, `littler`, `littlest`, `later`, `latest`.
9. **`-ly` присоединяется без изменений:** `goodly`, `happyly`.
10. **`-ing` присоединяется без изменений:** `going`, `runing`, `stoping`, `studying`.

### 4.7 Числительные

Количественные сохраняются: `one, two, three, four, five...`.

Порядковые — регулярно `+ th`:

- `one → oneth`, `two → twoth`, `three → threeth`, `four → fourth`, `five → fiveth`, `twenty → twentyth`.
- Формы `first, second, third` не используются.

## 5. Синтаксис

- Базовый порядок: **SVO**.
- Прилагательное перед существительным: `a good cactus`.
- Наречие перед глаголом или в конце: `He goodly goed home`.
- Вопрос: `do/dos/doed + subject + base verb` или `will + subject + base verb`.
- Отрицание: `subject + do/dos/doed + not + base verb`.
- Придаточные — по английской модели: `I think that he goed home`.
- Относительные местоимения: `who, which, that` сохраняются.
- Условные, субъюнктив, `there`, tag-questions, пассив, perfect progressive, каузатив, герундий, инфинитив — см. §4.4.

## 6. Лексика и адаптация

- Источник — английский.
- Написание корня сохраняется.
- Заимствования адаптируются к английской орфографии, но не к морфологии: `cactus → cactuses`, `criterion → criterions`, `phenomenon → phenomenons`.
- Имена собственные не изменяются: `Paris, Marx, iPhone`.
- Аббревиатуры сохраняются: `USA, TV`.

## 7. Правила конвертации English → Reglish

| Английская форма | Reglish |
|---|---|
| `went, gone` | `goed` |
| `goes` | `gos` |
| `saw, seen` | `seed` |
| `said` | `sayed` |
| `did, done` | `doed` |
| `does` | `dos` |
| `had` | `haved` |
| `has` | `haves` |
| `was, were, been` | `beed` |
| `am, are` | `be` |
| `is` | `bes` |
| `men` | `mans` |
| `children` | `childs` |
| `feet` | `foots` |
| `cacti` | `cactuses` |
| `better, best` | `gooder, goodest` |
| `worse, worst` | `bader, badest` |
| `less, least` | `littler, littlest` |
| `more, most` | `mucher, muchest` |
| `well` (adv) | `goodly` |
| `him, his` | `hem, hes` |
| `her, hers` | `shem, shes` |
| `us, our` | `wem, wes` |
| `them, their` | `theym, theys` |
| `me, my, myself` | `me, my, myself` (закреплены) |
| `himself, herself` | `hemself, shemself` |
| `itself` | `itmself` |
| `ourselves` | `wemselves` |
| `yourselves` | `youmselves` |
| `themselves` | `theymselves` |
| `mine, yours, hers, ours, theirs` | `my, yous, shes, wes, theys` |
| `an` | `a` |
| `did you say?` | `doed you say?` |
| `does he go?` | `dos he go?` |
| `would / could / should / might` | `doed will / doed can / doed shall / doed may` |
| `if I went` | `if I goed` |
| `I wish I were` | `I wish I beed` |
| `there is / are` | `there bes / there be` |
| `first, second, third` | `oneth, twoth, threeth` |

Порядок конвертации: токенизация → раскрытие сокращений → лемматизация → POS-теггинг → снятие омонимии → трансформация → орфографическая генерация → постобработка.

## 8. Образец текста

```text
Yesterday my friend and I goed to a shop.
We seed many cactuses.
My friend sayed: "This cactus bes gooder than my cactus."
I sayed: "What doed you say? My cactus bes the goodest cactus in the shop."
We will buy two cactuses.
They will see wem at home.
My friend will say: "Wes cactuses be gooder at home."
The cactuses helped theymselves to water.
If my friend goed home, he doed will water hes cactus.
There bes a cactus in every pot.
```

Перевод:

> Вчера мой друг и я пошли в магазин. Мы увидели много кактусов. Мой друг сказал: «Этот кактус лучше моего кактуса». Я сказал: «Что ты сказал? Мой кактус — самый лучший кактус в магазине». Мы купим два кактуса. Они увидят нас дома. Мой друг скажет: «Наши кактусы дома лучше». Кактусы сами помогли себе водой. Если бы мой друг пошёл домой, он полил бы свой кактус. В каждом горшке есть кактус.

## 9. Известные ограничения

1. **Орфоэпия остаётся английской и нерегулярной.** Reglish регулирует морфологию, а не чтение.
2. **Омонимия входа.** Конвертер должен различать `left` (past от `leave` vs прилагательное), `found` (past от `find` vs «основывать»), `read` (/riːd/ vs /red/), `its` (английское притяжательное vs Reglish `it + s`), `his/her` (английские притяжательные vs Reglish-формы), `does` (3sg от `do`). Требуется POS-разметка и лемматизация с учётом контекста.
3. **Фразовые глаголы** конвертируются морфологически (`gave up → gived up`), но их значения не выводятся из частей. Таблица §7 неполная; для полного покрытия нужен словарь.
4. **Модальные** не имеют полной парадигмы; прошедшее/ирреалис выражается через `doed + modal`.
5. **Порядковые** регуляризуются (`oneth, twoth, threeth`), что непривычно, но регулярно.
6. **Генитив множественного** громоздок (`cactuses's`), но однозначен; альтернатива — `of`-конструкция.
7. **Притяжательные местоимения** слиты с определителями (`wes` = our/ours); различие атрибутивного и предикативного употребления снято.
8. **Неисчисляемость** остаётся словарной; при переосмыслении множественное регулярно.
9. **Сложные вспомогательные цепочки** (passive + perfect + progressive) требуют аккуратной последовательности: `The cactus haves beed being eated` — регулярно, но громоздко.
10. **Компаунды** (`passer-by`, `mother-in-law`) требуют парсера компаундов; множественное ставится в конец: `passer-bys`, `mother-in-laws`.
11. **Имена собственные, аббревиатуры, иноязычные вкрапления** не регуляризуются.

## 10. Итог

Reglish — это английский с **регулярной морфологией и сохранённой лексикой и орфографией**. Он устраняет основные нерегулярности английского: неправильные глаголы, множественные, сравнения, `be`, `do`, местоимения, рефлексивы, `a/an`, порядковые, генитив, модальные прошедшие, условные, субъюнктив, `there`, tag-questions. Единственный закреплённый класс — `I / me / my / myself`; всё остальное выводится по общим правилам. Система полностью конвертируема из английского правилами на уровне морфологии и допускает механическую реализацию в виде rule-based конвертера при условии решения задачи POS-теггинга и снятия омонимии на входе.

## 11. NMT-контур (EN→Reglish)

Экспериментальный контур дообучения seq2seq на teacher-корпусе по образцу `rusit`, но с базовой моделью **Helsinki-NLP/opus-mt-en-fr** (MarianMT).

- Источник английских предложений: локальные текстовые файлы (`--texts`) и/или английская часть `Helsinki-NLP/opus-100` (`en-fr`) через `--hf-en-fr`.
- Учитель: rule-based `reglish.translate()` (`teacher: rule-based-v1.2`).
- Готовый датасет `data/nmt`: **12 000 train + 1 500 val + 1 500 test** (15 000 пар, `seed=42`), плюс быстрый поднабор `data/nmt_dummy`: **800 / 100 / 100**.

Размер выбран из расчёта по задаче, а не по объёму корпуса: отображение детерминированное и почти монотонное, базовая модель уже знает английский, а Rule-based-учитель имеет ~284 записи закрытых классов (`rules.py`) и ~7 продуктивных суффиксных правил (`morph.py`). Этого достаточно, чтобы каждый частый класс встречался в обучении сотни раз, при этом генерация 15 000 пар на 4 процессах занимает несколько минут. Для оценки 1 500 предложений дают доверительный интервал точного совпадения около ±1.5%.

```bash
pip install -e ".[nmt]"

# пересборка корпуса (локальные английские тексты или en-часть opus-100)
python tools/build_parallel_corpus.py --texts /path/to/english/texts --out data/nmt
python tools/build_parallel_corpus.py --hf-en-fr --hf-limit 25000 --out data/nmt

# обучение на GPU
python tools/train_nmt.py --data data/nmt --output models/reglish-en-marian --fp16

# инференс и оценка
python tools/infer_nmt.py --model models/reglish-en-marian --text "She is better than me."
python tools/eval_nmt.py --model models/reglish-en-marian --data data/nmt/test.jsonl
```

`eval_nmt.py` считает `exact_match` (совпадение с teacher), `teacher_exact_match` (совпадение с `reglish.translate(en)`), `chrf` и `bleu`. Обучение в репозитории не запускалось: веса модели и чекпоинты не хранятся (`.gitignore`).