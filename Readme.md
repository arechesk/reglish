# Reglish — полная спецификация

**Версия 1.0**

## 1. Общее описание

**Reglish** — регуляризованный вариант английского языка. Лексика и написание заимствуются из английского; морфология, словообразование и синтаксические конструкции строятся по единым правилам без исключений. Reglish не является отдельным естественным языком и не является искусственным языком типа эсперанто: это **морфологически регуляризованный английский**.

Цели:

1. Сохранить английские корни и узнаваемое написание.
2. Устранить супплетивизм и нерегулярные формы (неправильные глаголы, множественные, степени сравнения, формы `be`, `do`, местоимений).
3. Сделать порождение любой формы предсказуемым: **одно правило — одна форма**.
4. Обеспечить механическую конвертируемость English → Reglish правилами.

## 2. Принципы дизайна

1. **Лексика — английская.** Корень не переводится и не заменяется.
2. **Орфография — английская.** Написание корней сохраняется: `home, cactus, friend, shop, see, go`.
3. **Морфология — регулярная.** Все грамматические значения выражаются фиксированными суффиксами и служебными словами.
4. **Нет алломорфии.** Суффикс имеет один вид; небольшие орфографические правила (см. §4.6) предсказуемы.
5. **Нет согласования.** Глагол не меняется по лицу и числу, кроме регулярного `-s` в 3-м лице ед. ч.
6. **Нет двойного маркирования.** Если прошедшее выражено вспомогательным `doed`, смысловой глагол стоит в базовой форме.
7. **Закреплённые исключения минимальны:** только `I / me / my`.

## 3. Фонология и орфография

Reglish сохраняет английское написание и английское произношение. Регулярность касается **морфологии**, а не орфоэпии. Это осознанный компромисс: попытка сделать чтение полностью фонематическим потребовала бы переписать все корни и потерять узнаваемость.

Следствия:

- Немые буквы сохраняются: `knife, hour, debt`.
- `-ough` сохраняется: `though, through, thought`.
- Омографы различаются контекстом: `read` /riːd/ vs `read` /red/.
- Правила орфографии суффиксов — см. §4.6.

## 4. Морфология

### 4.1 Существительные

**Число.**

- Множественное: `+ s`.
- Если слово кончается на `s` → `+ es`.
- Если слово кончается на `e` → `+ s`.
- Никаких `men, children, feet, sheep, cacti, analyses`.

| English | Reglish |
|---|---|
| man – men | `man – mans` |
| child – children | `child – childs` |
| foot – feet | `foot – foots` |
| sheep – sheep | `sheep – sheeps` |
| cactus – cacti | `cactus – cactuses` |
| bus – buses | `bus – buses` |
| analysis – analyses | `analysis – analysises` |

**Падеж.** Категория падежа отсутствует; отношения выражаются предлогами и порядком слов.

**Притяжание.** `'s` сохраняется: `my friend's cactus`.

### 4.2 Артикли и детерминативы

- Неопределённый: всегда `a`, без `an`: `a apple`, `a hour`.
- Определённый: `the`, неизменно.
- Указательные: `this / that / these / those` сохраняются как есть.
- Количественные: `some, any, many, much, few, little` сохраняются.

### 4.3 Местоимения

Субъектные формы — английские: `I, you, he, she, it, we, they`.

**Закреплённое исключение для `I`:** `I` (субъект), `me` (объект), `my` (притяжательное).

Для остальных — регулярные суффиксы:

| Субъект | Объект `+m` | Притяжательное `+s` |
|---|---|---|
| I | **me** | **my** |
| you | youm | yous |
| he | hem | hes |
| she | shem | shes |
| it | itm | its |
| we | wem | wes |
| they | theym | theys |

Возвратные: `myself, yourself, himself, herself, itself, ourselves, themselves` — сохраняются как есть (регулярны по английской модели).

### 4.4 Глагол

**Базовая форма.** Инфинитив и форма после `will`, `do/doed`, `not` — базовая форма корня: `go, see, say, do, be, have`.

**Прошедшее время.**

- Всегда `+ ed`.
- Если основа на `-e` → `+ d`: `make → maked`, `have → haved`.
- Если основа на `-ee` → `+ d`: `see → seed`, `agree → agreed`.
- Причастие прошедшего времени совпадает с прошедшим.

| English | Reglish |
|---|---|
| go – went – gone | `go – goed – goed` |
| see – saw – seen | `see – seed – seed` |
| say – said – said | `say – sayed – sayed` |
| do – did – done | `do – doed – doed` |
| have – had – had | `have – haved – haved` |
| make – made – made | `make – maked – maked` |
| be – was/were – been | `be – beed – beed` |

**Будущее время.** Всегда `will + базовая форма`; `will` неизменен для всех лиц.

- `I will go`, `he will go`, `they will go`.

**3-е лицо ед. ч. настоящего.** `+ s`; после `s` → `+ es`.

- `he goes`, `she sees`, `it bes`, `he does`.
- `he watches`, `he passes` (после `s`, `sh`, `ch`, `x` — `es`).

**Прогрессив.** `be + V-ing`; `-ing` присоединяется без изменений:

- `I be going`, `he bes runing`, `they be stoping`.
- Не удваиваем согласную: `runing`, `stoping`.
- Не меняем `y` на `i`: `studying` сохраняется.

**Перфект.** `have + причастие прошедшего`:

- `I have goed`, `he has seed`, `they haved goed`.

**Пассив.** `be + причастие прошедшего`:

- `The cactus bes eated`, `The cactus beed eated`.

**Вопрос.** С помощью `do` / `doed`:

- Настоящее: `Do you go?`, `Does he go?`
- Прошедшее: `Doed you go?`, `Doed he go?`
- Смысловой глагол — в базовой форме: `What doed you say?`
- Запрещено `doed you sayed`: два показателя прошедшего.

Вопрос без `do` возможен для `be` и модальных: `Be you at home?`, `Will you go?`.

**Отрицание.** `do / does / doed + not + базовая форма`:

- `I do not go`, `he does not go`, `I doed not go`.
- Для `be`: `I be not at home`, `he bes not at home`, `I beed not at home`.
- Для будущего: `I will not go`.

**Императив.** Базовая форма: `Go home!`, `Be good!`.

**Модальные глаголы.** `will, can, may, must, shall` — неизменяемы. Прошедшее выражается через `doed + модальный` или контекст:

- `I doed can go` = I could go.
- `would, could, should, might` заменяются конструкцией `doed + will/can/shall/may`.

### 4.5 Прилагательные и наречия

**Сравнение.** Всегда `+ er` / `+ est`:

- `good → gooder → goodest`
- `bad → bader → badest`
- `far → farer → farest`
- `little → littler → littlest`
- `many/much → manyer/mucher → manyest/muchest` (или `more/most` как аналитическая альтернатива — см. ниже)

Аналитическое сравнение допускается для длинных прилагательных: `more beautiful`, `most beautiful`. Это английская модель и она регулярна.

**Наречия.** `Adj + ly`:

- `good → goodly` (вместо `well`).
- `fast, hard, late, early` сохраняются как наречия без `-ly`.
- `hardly` сохраняется со значением «едва».

### 4.6 Орфографические правила суффиксов

1. Не удваиваем конечную согласную: `stop → stoped`, `run → runing`.
2. Не меняем `y` на `i`: `study → studyed`, `happy → happyer`.
3. После `s` в множественном и 3-м лице — `es`: `cactuses`, `buses`, `passes`.
4. После `-e` в прошедшем — `d`: `maked`, `haved`.
5. После `-ee` в прошедшем — `d`: `seed`, `agreed`.
6. В остальных случаях — `ed`: `goed`, `sayed`, `doed`.

### 4.7 Числительные

Количественные сохраняются: `one, two, three, four, five...`.

Порядковые — регулярно `+ th`, с орфографическими правилами:

- `one → oneth`, `two → twoth`, `three → threeth`, `four → fourth`, `five → fiveth`, `twenty → twentyth`.
- Допускается сохранение `first, second, third` как закреплённых исключений (опционально, по решению пользователя).

## 5. Синтаксис

- Базовый порядок: **SVO**.
- Прилагательное перед существительным: `a good cactus`.
- Наречие перед глаголом или в конце: `He goodly goed home`.
- Вопрос: `do/doed + subject + base verb` или `will + subject + base verb`.
- Отрицание: `subject + do/doed + not + base verb`.
- Придаточные — по английской модели: `I think that he goed home`.
- Относительные местоимения: `who, which, that` сохраняются.

## 6. Лексика и адаптация

- Источник — английский.
- Написание корня сохраняется.
- Заимствования адаптируются к английской орфографии, но не к морфологии: `cactus → cactuses`, `criterion → criterions`, `phenomenon → phenomenons`.
- Имена собственные не изменяются: `Paris, Marx, iPhone`.
- Аббревиатуры сохраняются: `USA, TV`.

## 7. Правила конвертации English → Reglish

Для rule-based конвертера:

| Английская форма | Reglish |
|---|---|
| `went, gone` | `goed` |
| `saw, seen` | `seed` |
| `said` | `sayed` |
| `did, done` | `doed` |
| `had` | `haved` |
| `was, were, been` | `beed` |
| `am, are` | `be` |
| `is` | `bes` |
| `men` | `mans` |
| `children` | `childs` |
| `feet` | `foots` |
| `cacti` | `cactuses` |
| `better, best` | `gooder, goodest` |
| `worse, worst` | `bader, badest` |
| `well` (adv) | `goodly` |
| `him, his` | `hem, hes` |
| `her, hers` | `shem, shes` |
| `us, our` | `wem, wes` |
| `them, their` | `theym, theys` |
| `me, my` | `me, my` (сохраняются) |
| `an` | `a` |
| `did you say?` | `doed you say?` |
| `could/would/should/might` | `doed can/will/shall/may` |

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
```

Перевод:

> Вчера мой друг и я пошли в магазин. Мы увидели много кактусов. Мой друг сказал: «Этот кактус лучше моего кактуса». Я сказал: «Что ты сказал? Мой кактус — самый лучший кактус в магазине». Мы купим два кактуса. Они увидят нас дома. Мой друг скажет: «Наши кактусы дома лучше».

## 9. Известные ограничения

1. **Орфоэпия остаётся английской и нерегулярной.** Reglish регулирует морфологию, а не чтение.
2. **Омонимия входа.** Конвертер должен различать `left` (past от `leave` vs прилагательное), `found` (past от `find` vs глагол «основывать»), `read` (/riːd/ vs /red/).
3. **Фразовые глаголы** конвертируются морфологически (`gave up → gived up`), но их значения не выводятся из частей.
4. **Модальные** не имеют полноценной парадигмы; прошедшее выражается через `doed + modal`.
5. **Порядковые числительные** регуляризуются (`oneth, twoth, threeth`), что может выглядеть непривычно; `first, second, third` могут сохраняться опционально.
6. **Согласование в сложных конструкциях** (passive + perfect + progressive) требует аккуратной последовательности вспомогательных глаголов; правила заданы, но требуют тестирования.

## 10. Итог

Reglish — это английский с **регулярной морфологией и сохранённой лексикой и орфографией**. Он устраняет основные нерегулярности английского (неправильные глаголы, множественные, сравнения, `be`, `do`, местоимения, `a/an`) и оставляет закреплённым только `I / me / my`. Он полностью конвертируем из английского правилами на уровне морфологии и допускает механическую реализацию в виде rule-based конвертера при условии решения задачи POS-теггинга и снятия омонимии на входе.
Все шесть замечаний справедливы. Ниже — решения и правки к спецификации. Принимаю по каждому пункту одно решение, чтобы не плодить варианты.

---

## 1. Рефлексивы: регуляризуем, а не закрепляем

Рефлексив строится **от объектной формы + `self`/`selves`**, единообразно для всех лиц:

| Субъект | Объект | Рефлексив ед. | Рефлексив мн. |
|---|---|---|---|
| I | me | `meself` (или `myself` как часть исключения I) | — |
| you | youm | `youmself` | `youmselves` |
| he | hem | `hemself` | — |
| she | shem | `shemself` | — |
| it | it | `itself` (уже регулярно) | — |
| we | wem | — | `wemselves` |
| they | theym | — | `theymselves` |

Решение по `I`: поскольку `I/me/my` — единственный закреплённый класс, к нему добавляется `myself` как четвёртая форма того же класса. Всё остальное — регулярно от объектной формы.

Итог: `theymselves`, `youmselves`, `wemselves`, `hemself`, `shemself`, `youmself`. Никаких `themselves/ourselves/yourselves/himself/herself` как закреплённых форм.

---

## 2. `-es`: унифицируем для существительных и глаголов

Правило одно для обеих частей речи:

> **`-es` после `s, sh, ch, x, z`; в остальных случаях `-s`.**
> После `-e` — просто `-s`. Согласные не удваиваются, `y` не меняется на `i`.

| Слово | Мн. / 3sg | Reglish |
|---|---|---|
| bus | buses | `buses` |
| watch | watches | `watches` (и сущ., и глагол) |
| box | boxes | `boxes` |
| quiz | quizzes | `quizes` (без удвоения `z`) |
| kiss | kisses | `kisses` |
| pass | passes | `passes` |
| city | cities | `citys` |
| cactus | cacti | `cactuses` |

Так `watch → watchs` не возникает: и существительное, и глагол дают `watches`. Асимметрия устранена.

---

## 3. Притяжательные местоимения: сливаем определитель и предикатив

Английский различает `my` (определитель) и `mine` (предикатив). Reglish это различие **не сохраняет**: одна форма на лицо, употребляется и атрибутивно, и предикативно.

| Лицо | Форма | Атрибутивно | Предикативно |
|---|---|---|---|
| I | `my` | `my cactus` | `The cactus is my.` |
| you | `yous` | `yous cactus` | `The cactus is yous.` |
| he | `hes` | `hes cactus` | `The cactus is hes.` |
| she | `shes` | `shes cactus` | `The cactus is shes.` |
| it | `its` | `its spine` | `The spine is its.` |
| we | `wes` | `wes cactus` | `The cactus is wes.` |
| they | `theys` | `theys cactus` | `The cactus is theys.` |

Коллизия `ours → wes` исчезает: `wes` — единственная форма, `ours` отдельно не существует. Это тот же приём, что английский применил к `its`. Спецификация дополняется явным запретом на `mine/yours/hers/ours/theirs`.

---

## 4. Генитив множественного: всегда `-'s`

Апострофная форма после `-s` (`mans'`, `cactuses'`) вводит визуальную неоднозначность и плохо читается. Принимаем **единое `-'s`** для единственного и множественного:

| English | Reglish |
|---|---|
| the man's cactus | `the man's cactus` |
| the men's cactuses | `the mans's cactuses` |
| the cactus's spine | `the cactus's spine` |
| the cacti's spines | `the cactuses's spines` |
| the boys' toys | `the boys's toys` |

Двойное `s's` выглядит громоздко, но регулярно и однозначно. Альтернатива — только `of`-конструкция для множественного (`the cactuses of the mans`), но это уже выбор стиля; в спецификации фиксируем `-'s` как основной вариант, `of` — как допустимый.

---

## 5. Пробелы в грамматике: закрываем явно

**Условные конструкции.** В придаточном — настоящее или прошедшее; в главном — `will` или `doed will` (регулярное прошедшее от `will` = «would»):

- Реальное: `If I go home, I will see him.`
- Нереальное: `If I goed home, I doed will see him.`
- `doed will` = would, `doed can` = could, `doed shall` = should, `doed may` = might — уже зафиксировано в §4.4 как регулярная замена модальных.

**Субъюнктив.** Форма субъюнктива совпадает с прошедшим:

- `I wish I beed a cactus.` — I wish I were a cactus.
- `If he goed home...` — If he went home...
- `It bes important that he go.` — субъюнктив настоящего = базовая форма; сохраняется как есть.

**Existential `there`.** `there` + `be` по общему правилу:

- `There bes a cactus.` — There is a cactus.
- `There be cactuses.` — There are cactuses.
- `There beed a cactus.` — There was a cactus.
- `There will be a cactus.` — There will be a cactus.

**Tag-questions.** Строятся через `do/doed/be/will` + субъектное местоимение + `not`:

- `You goed home, doed you not?`
- `He bes a friend, bes he not?`
- `They will go, will they not?`
- Для `be`: `It bes good, bes it not?`

**`used to`.** Это регулярная форма: `use → used` (прошедшее по общему правилу), поэтому `I used to go` остаётся как есть. `be used to` — тоже регулярно: `I be used to going`. Отдельного правила не требуется.

**Прочие конструкции, которые стоит зафиксировать явно:**

- **Пассив:** `be + причастие` — `The cactus bes eated`, `The cactus beed eated`.
- **Perfect progressive:** `have + beed + V-ing` — `I have beed going`.
- **Каузатив:** `make/have/let + object + base verb` — `He maked me go`.
- **Герундий:** `V-ing` без изменений — `I like going`.
- **Инфинитив:** `to + base` — `I want to go`.

---

## Сводка правок к спецификации v1.1

1. **§4.3** — рефлексивы: объект + `self/selves`; для `I` — `myself` как часть исключения `I/me/my/myself`.
2. **§4.1 и §4.4** — единое правило `-es` после `s, sh, ch, x, z` для существительных и глаголов; без удвоения, без `y → i`.
3. **§4.3** — притяжательные: одна форма на лицо (`my, yous, hes, shes, its, wes, theys`); `mine/yours/hers/ours/theirs` запрещены.
4. **§4.1** — генитив: всегда `-'s`, включая множественное (`mans's`, `cactuses's`).
5. **§5** — добавить разделы: conditionals, subjunctive, existential `there`, tag-questions, passive, perfect progressive, causative, gerund, infinitive; зафиксировать `doed will/can/shall/may` как регулярные аналоги `would/could/should/might`.
6. **§9** — в ограничения добавить: «апострофная форма множественного громоздка (`cactuses's`), но регулярна; альтернатива — `of`-конструкция».

После этих правок система остаётся регулярной: единственный закреплённый класс — `I/me/my/myself`; всё остальное выводится по общим правилам.
