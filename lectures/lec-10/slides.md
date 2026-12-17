---
# ─────────────────────────────────────────────────────────────────────────────
# HEADMATTER -- шапка лекции. Поля title/lecture/topics попадают в оглавление
# сайта (см. tools/build_site.py), поэтому заполняйте их у каждой лекции.
# ─────────────────────────────────────────────────────────────────────────────
routerMode: hash
theme: default
title: 'Функции высшего порядка, замыкания, рекурсия, декораторы и генераторы'
lecture: '10'
topics: функция как значение, словарь функций, функции высшего порядка, Callable, collections.abc, map, filter, вложенные функции, замыкания, nonlocal, рекурсия, базовый случай, RecursionError, алгоритм Евклида, functools.partial, декораторы, functools.wraps, functools.cache, функции-генераторы, yield, next, генераторные выражения

# ГЛАВНОЕ ДЛЯ СВЕТЛОЙ/ТЁМНОЙ ТЕМЫ:
#   auto  -- подхватывает системную тему студента, кнопка/клавиша d переключает
#   dark  -- только тёмная (так было раньше)
#   light -- только светлая
colorSchema: auto

# фон титульного слайда: две версии, выбор -- в самом слайде через <LightOrDark>
transition: slide-left
mdc: true
drawings:
  persist: false
duration: 90min

# Заметки докладчика видны только вам (клавиша p -> presenter mode)
---

<div class="cover-bg"></div>

<div class="cover-body flex flex-col justify-center h-full">

<h1>Основы программирования</h1>

<h2 class="!mt-0">Лекция 10. Функции высшего порядка, замыкания, рекурсия, декораторы и генераторы</h2>

<div class="cover-rule"></div>

###### Лекторы: 

<p class="text-[var(--ink-2)] mt-8">
1. Вячеслав Алексеевич Чузлов<br>
к.т.н., доцент ОХИ ИШПР ТПУ
</p>
<p class="text-[var(--ink-2)] mt-8">
2. Игорь Михайлович Долганов<br>
к.т.н., доцент ОХИ ИШПР ТПУ
</p>

</div>


---

# Температура в разных единицах

Показания трёх термометров нужно перевести в кельвины.

<div class="conds">
<span><b>а</b>25 °C</span>
<span><b>б</b>77 °F</span>
<span><b>в</b>300 K</span>
</div>

<v-click>

<div class="cols-2 mt-4">

<div>

- а) T = t + 273,15 = **298,15 K**.
- б) T = (t − 32) · 5/9 + 273,15 = **298,15 K**. По шкале Фаренгейта лёд тает при 32 °F, вода кипит при 212 °F.
- в) **300 K** -- перевод не нужен.

</div>

<div>

<div class="note">
Для давления было достаточно таблицы множителей (<a href="https://vchuzlov.github.io/test-lectures/lec-09/#/30">лекция 9, слайд 30</a>): значение умножается на число. Для температуры у каждой единицы своя формула, поэтому в таблице нужно хранить не числа, а функции.
</div>

</div>

</div>

</v-click>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Дать две минуты. Формулу для °F назвать, если зал её не помнит: шкала Фаренгейта встречается в американских справочниках и паспортах приборов.
-->

---

# Та же задача в коде

<div class="cols-wide">

<div>

```python
def celsius_to_kelvin(t: float) -> float:
    """Температура: °C -> K."""
    return t + 273.15

def fahrenheit_to_kelvin(t: float) -> float:
    """Температура: °F -> K."""
    return (t - 32) * 5 / 9 + 273.15

TO_KELVIN = {'C': celsius_to_kelvin,
             'F': fahrenheit_to_kelvin,
             'K': lambda t: t}

for value, unit in [(25, 'C'), (77, 'F'), (300, 'K')]:
    print(value, unit, '->', round(TO_KELVIN[unit](value), 2))
```

<pre class="output">25 C -> 298.15
77 F -> 298.15
300 K -> 300</pre>

</div>

<div>

- Значения словаря -- функции без скобок: `TO_KELVIN[unit]` возвращает функцию, `(value)` вызывает её. Словарь заменяет цепочку `if` ([лекция 7, слайд 10](https://vchuzlov.github.io/test-lectures/lec-07/#/10)).
- Имя функции называет результат ([лекция 8, слайд 17](https://vchuzlov.github.io/test-lectures/lec-08/#/17)): `celsius_to_kelvin` -- °C в кельвины.
- Для K перевод не нужен: `lambda t: t` ([лекция 9, слайд 26](https://vchuzlov.github.io/test-lectures/lec-09/#/26)) возвращает аргумент без изменений.

</div>

</div>

<div class="note">
Функция – такое же значение, как число или строка: её можно сохранить в словаре, передать в другую функцию, вернуть из функции и обернуть другой функцией. Это темы лекции.
</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Функции для °C и °F записаны через def: у них есть имена, аннотации и строки документации (лекция 9, слайд 28). Выражение lambda в словаре допустимо: PEP 8 не рекомендует только присваивать lambda имени (density = lambda m: m[1]).
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# Функция как значение

---

# Функция как значение

<div class="cols-wide" data-notes-join="1-2">

<div>

<div class="recall" data-from="Повтор со слайда 3">

```python
def celsius_to_kelvin(t: float) -> float:
    return t + 273.15

def fahrenheit_to_kelvin(t: float) -> float:
    return (t - 32) * 5 / 9 + 273.15

TO_KELVIN = {'C': celsius_to_kelvin,
             'F': fahrenheit_to_kelvin,
             'K': lambda t: t}
```

</div>

```python
to_kelvin = fahrenheit_to_kelvin       # второе имя
print(to_kelvin(77), to_kelvin is fahrenheit_to_kelvin)
print(to_kelvin.__name__, type(to_kelvin))

for unit, func in TO_KELVIN.items():
    print(unit, func.__name__, round(func(300), 2))
```

</div>

<div>

<pre class="output">298.15 True
fahrenheit_to_kelvin &lt;class 'function'&gt;
C celsius_to_kelvin 573.15
F fahrenheit_to_kelvin 422.04
K &lt;lambda&gt; 300</pre>

- `def` создаёт объект типа `function` ([лекция 8, слайд 17](https://vchuzlov.github.io/test-lectures/lec-08/#/17)).
- `to_kelvin` -- второе имя того же объекта: `is` возвращает `True` ([лекция 4, слайд 11](https://vchuzlov.github.io/test-lectures/lec-04/#/11)).
- Функции хранятся в словаре и перебираются в цикле, как числа.
- `__name__` -- имя из `def`, а не имя переменной; у `lambda` имени нет: `'<lambda>'`.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Код в пунктирной рамке повторяет определения со слайда 3: вместе с кодом под рамкой это целая программа, которую можно скопировать в Spyder и выполнить.
-->

---

# Аннотация `Callable`

<div class="small-table">

| Аннотация | Ожидаемая функция | Пример |
|---|---|---|
| `Callable[[float], float]` | аргумент `float` → результат `float` | `celsius_to_kelvin` |
| `Callable[[float, float], float]` | два аргумента `float` → результат `float` | `moles` (слайд 23) |
| `Callable[[], str]` | без аргументов → результат `str` | `next_label` (слайд 14) |
| `Callable` | любые аргументы и результат | `func` (слайд 23) |

</div>

<div class="cols-2">

<div>

- *callable* -- вызываемый: функция, `lambda`, класс. В квадратных скобках -- типы аргументов и тип результата.

</div>

<div>

- `collections.abc` -- часть модуля `collections` ([лекция 7, слайд 29](https://vchuzlov.github.io/test-lectures/lec-07/#/29)): имена видов объектов для аннотаций.

</div>

</div>

<div class="warn">
Импорт <code>from collections.abc import Callable</code> записывается в каждой программе с <code>Callable</code>. Без него в Python 3.12 и 3.13 – <code>NameError: name 'Callable' is not defined. Did you mean: 'callable'?</code> В Python 3.14 – позже, при обращении к <code>__annotations__</code>.
</div>

<div class="note">
<code>from typing import Callable</code> – устаревший с Python 3.9 псевдоним <code>collections.abc.Callable</code>; документация Python рекомендует <code>collections.abc</code>.
</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Слово callable студенты видели в сообщении TypeError: 'float' object is not callable (лекция 8, слайд 17). Аннотация Callable при вызове не проверяется, как и другие аннотации (лекция 9, слайд 16). abc -- abstract base classes, абстрактные базовые классы; классы разбираются в лекции 11, здесь достаточно назначения модуля. В Python 3.14 аннотации функций вычисляются отложенно (PEP 649): help() показывает Callable[[float], float] и без импорта. Студенты в Spyder могут работать с Python 3.12 или 3.13, поэтому импорт обязателен.
-->

---

# Функция, которая принимает функцию

<div class="cols-2" data-notes-join="1-2">

<div>

<div class="recall" data-from="Повтор со слайда 3">

```python
def celsius_to_kelvin(t: float) -> float:
    return t + 273.15
```

</div>

```python
from collections.abc import Callable

def apply_all(func: Callable[[float], float],
              values: list[float]) -> list[float]:
    """Применяет func к каждому значению."""
    result = []
    for v in values:
        result.append(func(v))
    return result

temps = [0, 25, 100]
print(apply_all(celsius_to_kelvin, temps))
print(apply_all(lambda p: p * 1000, [100, 250]))
```

<pre class="output">[273.15, 298.15, 373.15]
[100000, 250000]</pre>

</div>

<div>

<FigCartridge class="w-full mt-1" />

- Функция, которая принимает или возвращает функцию, -- **функция высшего порядка**: так устроены `sorted()` и `max()` с `key` ([лекция 9, слайд 25](https://vchuzlov.github.io/test-lectures/lec-09/#/25)).
- В `func` передаётся и выражение `lambda`: `lambda p: p * 1000` переводит килопаскали в паскали.
- `apply_all()` можно сравнить с прибором со сменными картриджами-функциями.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# `map`: обработка каждого элемента

<div class="cols-wide" data-notes-join="1-2">

<div>

<div class="recall" data-from="Повтор со слайда 3">

```python
def celsius_to_kelvin(t: float) -> float:
    return t + 273.15
```

</div>

```python
temps = [0, 25, 100]
kelvins = map(celsius_to_kelvin, temps)
print(type(kelvins))
print(list(kelvins))
print([celsius_to_kelvin(t) for t in temps])

line = '25.1 24.8 25.3'          # показания через пробел
print(list(map(float, line.split())))
```

</div>

<div>

<pre class="output">&lt;class 'map'&gt;
[273.15, 298.15, 373.15]
[273.15, 298.15, 373.15]
[25.1, 24.8, 25.3]</pre>

</div>

</div>

- `map` -- встроенный **класс**. Вызов `map(func, data)` создаёт объект, который выдаёт `func(x)` для каждого элемента по одному, при переборе. Список не создаётся: его собирает `list()`.
- Результат тот же, что у `apply_all()` (слайд 7) и генератора списка ([лекция 5, слайд 41](https://vchuzlov.github.io/test-lectures/lec-05/#/41)).
- В `map` передаётся любой вызываемый объект, в том числе класс `float`: строка показаний преобразуется в список чисел.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# `filter`: отбор по условию

<div class="cols-wide">

<div>

```python
GASES = {'H2': 2.016, 'CH4': 16.043, 'NH3': 17.031,
         'N2': 28.014, 'O2': 31.998, 'CO2': 44.009}

def lighter_than_air(gas: str) -> bool:
    """Газ легче воздуха: M < 29 г/моль."""
    return GASES[gas] < 29

print(list(filter(lighter_than_air, GASES)))
print([gas for gas in GASES if GASES[gas] < 29])
```

</div>

<div>

<pre class="output">['H2', 'CH4', 'NH3', 'N2']
['H2', 'CH4', 'NH3', 'N2']</pre>

</div>

</div>

- `filter` -- встроенный класс: оставляет элементы, для которых функция возвращает `True`, и выдаёт их по одному. Перебор словаря выдаёт ключи ([лекция 7, слайд 14](https://vchuzlov.github.io/test-lectures/lec-07/#/14)).
- Функция-условие -- утверждение, как `is_balanced()` ([лекция 8, слайд 17](https://vchuzlov.github.io/test-lectures/lec-08/#/17)). Тот же отбор выполняет генератор списка с условием ([лекция 5, слайд 42](https://vchuzlov.github.io/test-lectures/lec-05/#/42)).

<div class="note">
<b>Что выбрать.</b> Основной способ в курсе – генератор списка: выражение и условие записаны на месте. <code>map</code> и <code>filter</code> короче, когда функция уже определена: <code>map(float, line.split())</code>. Если для них нужна <code>lambda</code>, генератор списка понятнее: <code>[t + 273.15 for t in temps]</code>, а не <code>map(lambda t: t + 273.15, temps)</code>.
</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Газ легче воздуха собирают в сосуд, перевёрнутый вверх дном; молярная масса воздуха около 29 г/моль. map и filter нужно узнавать в чужом коде и в документации, даже если в своих программах используется генератор списка.
-->

---

# Что напечатает эта программа?

<div class="cols-2">

<div>

```python
def celsius_to_kelvin(t: float) -> float:
    return t + 273.15

temps = [0, 25, 100]
kelvins = map(celsius_to_kelvin, temps)
print(list(kelvins))
print(list(kelvins))
print(sum(kelvins))
```

<v-click at="1">

<pre class="output">[273.15, 298.15, 373.15]
[]
0</pre>

</v-click>

</div>

<div>

<v-click at="1">

Исправление: результат, нужный несколько раз, сохраняется в список.

```python
kelvins = list(map(celsius_to_kelvin, temps))
print(len(kelvins), round(sum(kelvins), 2))
```

<div class='output'>3 944.45</div>

</v-click>

</div>

</div>

<v-click at="1">

- Объект `map` выдаёт значения **один раз**. Первый вызов `list()` перебрал их все, второму значений не осталось: список пуст. `sum()` без значений возвращает 0.

</v-click>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала спросить зал. Частый ответ: два одинаковых списка и сумма около 944,45 -- объект map путают со списком (для списка print(sum(...)) напечатал бы 944.4499999999999).
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# Замыкания

---

# Функция внутри функции

<div class="cols-wide">

<div>

```python
def closest_gases(M: float,
                  gases: dict[str, float]) -> list[str]:
    """Газы в порядке близости молярной массы к M."""

    def difference(gas: str) -> float:
        return abs(gases[gas] - M)

    return sorted(gases, key=difference)

GASES = {'H2': 2.016, 'CH4': 16.043, 'N2': 28.014,
         'C2H6': 30.070, 'O2': 31.998, 'CO2': 44.009}
print(closest_gases(29.8, GASES)[:3])
difference('N2')
```

<pre class="output">['C2H6', 'N2', 'O2']
NameError: name 'difference' is not defined</pre>

</div>

<div>

- Молярная масса неизвестного газа -- 29,8 г/моль; ближайшие к ней газы справочника -- первые в списке.
- `difference()` -- **вложенная функция**: её имя локально в `closest_gases()`.
- `sorted()` вызывает функцию `key` с одним аргументом -- ключом словаря; `M` и `gases` она читает из **объемлющей** функции.
- Поиск имени: локальная → объемлющая → глобальная ([лекция 8, слайд 21](https://vchuzlov.github.io/test-lectures/lec-08/#/21)) → встроенные.

</div>

</div>

<div class="note">
Пустые строки отделяют вложенную функцию от остального тела: <a href="https://peps.python.org/pep-0008/#blank-lines">PEP 8</a> допускает их внутри функции для разделения логических частей.
</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
То же выражением lambda: sorted(gases, key=lambda gas: abs(gases[gas] - M)). Выражение lambda внутри функции -- тоже вложенная функция и тоже читает M и gases. Газ с M около 30 г/моль -- этан C2H6 (или NO); азот и кислород ближе всего после него.
-->

---

# Замыкание: функция возвращает функцию

<div class="cols-wide">

<div>

```python
from collections.abc import Callable

def make_converter(factor: float) -> Callable[[float], float]:
    """Создаёт функцию перевода: value * factor."""

    def convert(value: float) -> float:
        return value * factor

    return convert                 # функция, а не вызов

kpa_to_pa = make_converter(1000)
atm_to_pa = make_converter(101325)
print(kpa_to_pa(250), atm_to_pa(2))

TO_PA = {'Па': make_converter(1),
         'кПа': make_converter(1000),
         'атм': make_converter(101325)}
TO_PA['мм рт. ст.'] = make_converter(101325 / 760)
print(TO_PA['атм'](2), TO_PA['мм рт. ст.'](760))
```

<pre class="output">250000 202650
202650 101325.0</pre>

</div>

<div>

- `make_converter()` возвращает вложенную функцию `convert`. Вызов завершён, а `convert` по-прежнему использует его переменную `factor`.
- Функция вместе с сохранёнными переменными объемлющей функции -- **замыкание**. У каждого вызова `make_converter()` своя `factor`: 1000 и 101325.
- Таблица множителей `TO_PA` ([лекция 9, слайд 30](https://vchuzlov.github.io/test-lectures/lec-09/#/30)) заменяется таблицей функций. Новая единица -- одна строка: 760 мм рт. ст. = 101 325 Па.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Если останется время: funcs = [lambda: i for i in range(3)]; print([f() for f in funcs]) печатает [2, 2, 2]. Замыкание хранит переменную i, а не её значение в момент создания функции; к моменту вызова i = 2.
-->

---

# `nonlocal`: переменная объемлющей функции

<div class="cols-2">

<div>

```python
from collections.abc import Callable

def make_numbering(prefix: str) -> Callable[[], str]:
    """Создаёт нумерацию: проба-1, проба-2, ..."""
    count = 0

    def next_label() -> str:
        nonlocal count
        count += 1
        return f'{prefix}-{count}'

    return next_label

next_sample = make_numbering('проба')
print(next_sample(), next_sample(), next_sample())
```

<div class='output'>проба-1 проба-2 проба-3</div>

</div>

<div>

- `make_numbering()` создаёт нумерацию, `next_label()` возвращает следующую метку.
- `nonlocal count` указывает, что `count` -- переменная объемлющей функции; её значение сохраняется между вызовами `next_label()`.

##### Без строки `nonlocal count`

<div class='output'>UnboundLocalError: cannot access local variable 'count' where it is not associated with a value</div>

- Присваивание `count += 1` делает `count` локальной переменной `next_label()` -- та же ошибка, что в [лекции 8, слайд 21](https://vchuzlov.github.io/test-lectures/lec-08/#/21).

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# Что напечатает эта программа?

<div class="cols-2" data-notes-join="1-2">

<div>

<div class="recall" data-from="Повтор со слайда 14">

```python
from collections.abc import Callable

def make_numbering(prefix: str) -> Callable[[], str]:
    count = 0

    def next_label() -> str:
        nonlocal count
        count += 1
        return f'{prefix}-{count}'

    return next_label
```

</div>

</div>

<div>

```python
a = make_numbering('A')
b = make_numbering('B')
print(a(), a(), b(), a())
```

<v-click at="1">

<div class='output'>A-1 A-2 B-1 A-3</div>

`a` вызвана три раза: A-1, A-2, A-3; `b` -- один раз: B-1.

</v-click>

</div>

</div>

<v-click at="1">

- Каждый вызов `make_numbering()` создаёт новую переменную `count` и новую функцию `next_label`: у замыканий `a` и `b` разные переменные `count`.
- Глобальный счётчик был бы общим для всех проб; у замыкания счётчик свой.

</v-click>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала спросить зал. Частый ответ: A-1 A-2 B-3 A-4 -- счётчик считают общим. Свойство «у каждого вызова свои переменные» понадобится в разделе о рекурсии.
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# Рекурсия

---

# Рекурсивная функция

<div class="cols-2">

<div>

```python
def conc_after(c0: float, k: float, n: int) -> float:
    """Концентрация после n разбавлений в k раз."""
    if n == 0:                   # базовый случай
        return c0
    # рекурсивный шаг
    return conc_after(c0, k, n - 1) / k

print(conc_after(1.0, 10, 3))
print(conc_after(1.0, 10, 0))
```

<pre class="output">0.001
1.0</pre>

</div>

<div>

##### Тот же расчёт циклом

```python
def conc_after_loop(c0: float, k: float,
                    n: int) -> float:
    c = c0
    for _ in range(n):           # номер не нужен
        c /= k
    return c

print(conc_after_loop(1.0, 10, 3))
```

<div class='output'>0.001</div>

Число повторений известно заранее, поэтому здесь уместнее цикл `for` ([лекция 3, слайд 38](https://vchuzlov.github.io/test-lectures/lec-03/#/38)).

</div>

</div>

- При разбавлении в k раз концентрация уменьшается в k раз: 1,0 / 10³ = 0,001 моль/л.
- **Рекурсивная** функция вызывает саму себя: концентрация после n разбавлений -- концентрация после n − 1 разбавлений, делённая на k.
- **Базовый случай** n = 0 решается без рекурсии и останавливает вызовы.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# Порядок рекурсивных вызовов

<div class="cols-2">

<div>

```python
def conc_after(c0: float, k: float, n: int,
               depth: int = 0) -> float:
    """То же со слайда 17, с выводом вызовов."""
    pad = '  ' * depth           # отступ
    print(f'{pad}вызов: n = {n}')
    if n == 0:
        return c0
    c = conc_after(c0, k, n - 1, depth + 1) / k
    print(f'{pad}возврат: n = {n}, c = {c}')
    return c

conc_after(1.0, 10, 3)
```

</div>

<div>

<pre class="output">вызов: n = 3
  вызов: n = 2
    вызов: n = 1
      вызов: n = 0
    возврат: n = 1, c = 0.1
  возврат: n = 2, c = 0.01
возврат: n = 3, c = 0.001</pre>

</div>

</div>

- Каждый вызов получает **свои** локальные переменные `n`, `pad` и `c`, как каждый вызов `make_numbering()` -- свой `count` (слайд 15).
- Каждый вызов ожидает результата следующего. Деления на `k` выполняются после базового случая, в порядке n = 1, 2, 3.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# Рекурсия без базового случая

<div class="cols-2">

<div>

```python
def conc_after(c0: float, k: float, n: int) -> float:
    # базового случая нет
    return conc_after(c0, k, n - 1) / k

print(conc_after(1.0, 10, 3))
```

<div class='output'>RecursionError: maximum recursion depth exceeded</div>

</div>

<div>

Глубина рекурсии ограничена:

```python
import sys
print(sys.getrecursionlimit())
```

<div class='output'>1000</div>

</div>

</div>

- Без базового случая `n` уменьшается без конца: 3, 2, 1, 0, −1, … Деление не выполняется ни разу: каждый вызов ожидает результата следующего.
- **Глубина рекурсии** -- число вызовов, которые одновременно ожидают результата. Предел возвращает функция `sys.getrecursionlimit()` (модуль `sys` -- сведения об интерпретаторе); при его превышении -- `RecursionError`.
- Базовый случай должен достигаться при любом аргументе, который может получить функция: функция со слайда 17 при `n = -1` завершается той же ошибкой.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Слайд показывается, а не задаётся залу: ошибка RecursionError встречается впервые. Можно спросить, при каком n функция со слайда 17 тоже не остановится (ответ: при любом отрицательном).
-->

---

# Рекурсия: алгоритм Евклида

<div class="cols-wide">

<div>

```python
def gcd(a: int, b: int) -> int:
    """Наибольший общий делитель a и b."""
    if b == 0:                   # базовый случай
        return a
    return gcd(b, a % b)

print(gcd(12, 18), gcd(7, 5))

# в оксиде на 4 атома Fe приходится 6 атомов O
k = gcd(4, 6)
print(f'Fe{4 // k}O{6 // k}')
```

</div>

<div>

<pre class="output">6 1
Fe2O3</pre>

Простейшая формула вещества: числа атомов делятся на их НОД.

</div>

</div>

- Наибольший общий делитель (НОД) чисел `a` и `b` равен НОД чисел `b` и `a % b`; при `b == 0` НОД равен `a`.
- Вызовы: `gcd(12, 18)` → `gcd(18, 12)` → `gcd(12, 6)` → `gcd(6, 0)` → 6. Остаток `a % b` меньше делителя `b`, поэтому значение `b == 0` достигается.
- `gcd` -- общепринятое сокращение *greatest common divisor*; в модуле `math` есть готовая функция `math.gcd()`.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Число вызовов заранее неизвестно, поэтому та же задача решается циклом while (лекция 3): while b != 0: a, b = b, a % b. Рекурсивная запись повторяет определение: НОД(a, b) = НОД(b, a % b). Задача о простейшей формуле -- школьная: по массовым долям элементов находят отношение чисел атомов и сокращают его.
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# `partial` и декораторы

---

# `partial`: часть аргументов задана заранее

<div class="cols-2">

<div>

```python
from functools import partial

R = 8.314
def gas_volume(n: float, T: float = 273.15,
               p: float = 101325) -> float:
    """Объём газа, л: pV = nRT."""
    return n * R * T / p * 1000

volume_at_25c = partial(gas_volume, T=298.15)
print(round(volume_at_25c(2), 2))
volumes = map(volume_at_25c, [1, 2, 3])
print([round(v, 2) for v in volumes])
print(type(volume_at_25c))
```

<pre class="output">48.93
[24.46, 48.93, 73.39]
&lt;class 'functools.partial'&gt;</pre>

</div>

<div>

- `partial` -- класс модуля `functools`. Вызов `partial(func, аргументы)` создаёт объект, который вызывает `func` с заданными заранее и новыми аргументами: `volume_at_25c(2)` выполняет `gas_volume(2, T=298.15)`; 298,15 K = 25 °C.
- Объект `partial` вызывается как функция и подходит туда, где ожидается функция одного аргумента: в `map`, в параметр `key`.
- То же даёт `lambda n: gas_volume(n, T=298.15)`.
- Ряд функций SciPy (семестр 2), например поиск корня, принимает функцию одной переменной; остальные параметры можно зафиксировать `partial`.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# Декоратор: функция-обёртка

<div class="cols-2" data-notes-join="1-2">

<div class="code-sm">

```python
from collections.abc import Callable
from typing import Any

def count_calls(func: Callable) -> Callable:
    """Добавляет к func подсчёт вызовов."""
    calls = 0

    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal calls
        calls += 1
        print(f'{func.__name__}: вызов {calls}')
        return func(*args, **kwargs)

    return wrapper
```

- `wrapper` -- замыкание (слайд 13) с `nonlocal` (слайд 14): хранит `func` и `calls`. `*args` и `**kwargs` ([лекция 9, слайды 18, 21, 22](https://vchuzlov.github.io/test-lectures/lec-09/#/18)) передают `func` любые аргументы.

</div>

<div>

```python
def moles(m: float, M: float) -> float:
    """Количество вещества, моль."""
    return m / M

moles = count_calls(moles)
print(round(moles(9.0, 18.015), 2))
print(round(moles(88.0, 44.009), 2))
```

<pre class="output">moles: вызов 1
0.5
moles: вызов 2
2.0</pre>

Тело `moles()` не изменилось; после `moles = count_calls(moles)` имя `moles` связано с обёрткой.

</div>

</div>

- **Декоратор** -- функция, которая принимает функцию и возвращает новую с дополнительным действием. `Any` (модуль `typing`) -- любой тип.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Если в wrapper записать func(*args, **kwargs) без return, декорированная функция возвращает None: print(moles(9.0, 18.015)) печатает «moles: вызов 1» и None. Модуль typing содержит вспомогательные имена для аннотаций; из него в курсе нужен только Any. Callable и Iterator берутся из collections.abc (слайд 6).
-->

---

# Запись `@` и `functools.wraps`

<div class="cols-2">

<div>

```python
@count_calls                      # со слайда 23
def moles(m: float, M: float) -> float:
    """Количество вещества, моль."""
    return m / M

help(moles)
```

<pre class="output">Help on function wrapper in module __main__:

wrapper(*args: Any, **kwargs: Any) -> Any</pre>

- Запись `@count_calls` перед `def` равносильна `moles = count_calls(moles)`.
- Справка показывает `wrapper`, а не `moles()`.
- `@wraps(func)` -- декоратор с аргументом: `wrapper = wraps(func)(wrapper)`. Он переносит на `wrapper` имя, строку документации и аннотации `func`.

</div>

<div>

<div class="code-sm">

```python
# исправление -- functools.wraps
from collections.abc import Callable
from functools import wraps
from typing import Any

def count_calls(func: Callable) -> Callable:
    calls = 0

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal calls
        calls += 1
        print(f'{func.__name__}: вызов {calls}')
        return func(*args, **kwargs)

    return wrapper
```

</div>

Заново определим `moles` и вызовем `help`.

<pre class="output">Help on function moles in module __main__:

moles(m: float, M: float) -> float
    Количество вещества, моль.</pre>

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Запись @wraps(func) -- декоратор с аргументом: сначала вызывается wraps(func), результат применяется к wrapper. Собственные декораторы с аргументами в курсе не пишутся.
-->

---

# Что напечатает эта программа?

<div class="cols-2" data-notes-join="1-2">

<div>

<div class="recall" data-from="Повтор со слайда 24">

```python
from collections.abc import Callable
from functools import wraps
from typing import Any

def count_calls(func: Callable) -> Callable:
    calls = 0

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal calls
        calls += 1
        print(f'{func.__name__}: вызов {calls}')
        return func(*args, **kwargs)

    return wrapper
```

</div>

</div>

<div>

```python
@count_calls
def conc_after(c0: float, k: float, n: int) -> float:
    if n == 0:
        return c0
    return conc_after(c0, k, n - 1) / k

print(conc_after(1.0, 10, 2))
```

<v-click>

<pre class="output">conc_after: вызов 1
conc_after: вызов 2
conc_after: вызов 3
0.01</pre>

- Имя `conc_after` связано с обёрткой. Рекурсивный вызов в теле обращается к этому имени, то есть к обёртке: подсчитан каждый вызов.
- Для n = 2 вызовов три: n = 2, 1 и 0.

</v-click>

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала спросить зал. Частый ответ: один вызов -- декоратор считают обёрткой только внешнего вызова.
-->

---

# `functools.cache`: результат запоминается

<div class="cols-2">

<div>

```python
from functools import cache

M = {'H': 1.008, 'C': 12.011, 'O': 15.999}

@cache
def molar_mass(formula: str) -> float:
    """Молярная масса, г/моль."""
    print('  расчёт', formula)
    total = 0
    for el, n in parse_formula(formula).items():
        total += M[el] * n
    return total

for f in ['H2O', 'CO2', 'H2O', 'H2O']:
    print(f, round(molar_mass(f), 3))
```

<div class="recall" data-from="Из лекции 8">

`parse_formula()` -- состав вещества ([лекция 8, слайды 27–28](https://vchuzlov.github.io/test-lectures/lec-08/#/27)): для `'H2O'` возвращает `Counter({'H': 2, 'O': 1})`.

</div>

</div>

<div>

<pre class="output">  расчёт H2O
H2O 18.015
  расчёт CO2
CO2 44.009
H2O 18.015
H2O 18.015</pre>

- `@cache` запоминает результат для каждого набора аргументов: тело выполнено 2 раза на 4 вызова.
- Подходит для функций, результат которых зависит только от аргументов (таблица `M` не меняется, `print` в теле -- для наблюдения), и полезен при долгом расчёте.
- Аргументы должны быть хешируемыми ([лекция 6, слайд 36](https://vchuzlov.github.io/test-lectures/lec-06/#/36)): `molar_mass(['H2O'])` -- `TypeError: unhashable type: 'list'`.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Аргументы служат ключами словаря внутри cache, поэтому требование то же, что к ключам словаря и элементам множества. Если изменить таблицу M после первых вызовов, cache вернёт прежние значения: сохранённые результаты не обновляются.
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# Генераторы

---

# Функция-генератор: `yield`

<div class="cols-2">

<div>

```python
from collections.abc import Iterator

def dilutions(c0: float, k: float,
              steps: int) -> Iterator[float]:
    """Концентрации серии разбавлений в k раз."""
    c = c0
    for _ in range(steps):
        c /= k
        yield c

print(list(dilutions(1.0, 10, 3)))

g = dilutions(1.0, 10, 2)
print(next(g), next(g))
next(g)
```

<pre class="output">[0.1, 0.01, 0.001]
0.1 0.01
StopIteration</pre>

</div>

<div>

- Функция, в теле которой есть `yield`, -- **функция-генератор**. Её вызов не выполняет тело, а создаёт объект-генератор.
- `yield` выдаёт значение и приостанавливает функцию; следующий запрос продолжает её с того же места.
- `next()` запрашивает следующее значение; значений нет -- `StopIteration`. Цикл `for` и `list()` на `StopIteration` завершаются без ошибки.
- `Iterator[float]` -- объект, выдающий `float` по одному; модуль тот же, что у `Callable` (слайд 6).

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Не путать с генераторами списков из лекции 5: генератор списка сразу создаёт список. Генератор, как и объект map, выдаёт значения один раз (слайд 10).
-->

---

# Что напечатает эта программа?

<div class="cols-2">

<div>

```python
from collections.abc import Iterator

def dilutions(c0: float, k: float,
              steps: int) -> Iterator[float]:
    print('старт')
    c = c0
    for _ in range(steps):
        c /= k
        yield c

g = dilutions(1.0, 10, 3)
print('создан')
print(next(g))
print(next(g))
```

</div>

<div>

<v-click at="1">

<pre class="output">создан
старт
0.1
0.01</pre>

</v-click>

</div>

</div>

<v-click at="1">

- Вызов `dilutions()` создаёт генератор и тело не выполняет: первой печатается строка «создан».
- Первый `next()` выполняет тело от начала до первого `yield`: «старт» и 0.1. Второй `next()` продолжает после `yield`, поэтому «старт» больше не печатается.

</v-click>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала спросить зал. Частые ответы: «старт» первой строкой (вызов функции считают выполнением тела) или «старт» дважды.
-->

---

# Генераторное выражение

<div class="cols-2">

<div>

```python
import sys

masses = [9.0, 88.0, 16.0]         # H2O, CO2, O2, г
molar = [18.015, 44.009, 31.998]   # г/моль
total = sum(m / M for m, M in zip(masses, molar))
print(round(total, 3))

gen = (round(t + 273.15, 2) for t in [0, 25, 100])
print(type(gen))
print(list(gen), list(gen))

print(sys.getsizeof([t for t in range(100000)]))
print(sys.getsizeof((t for t in range(100000))))
```

<pre class="output">2.999
&lt;class 'generator'&gt;
[273.15, 298.15, 373.15] []
800984
200</pre>

</div>

<div>

- **Генераторное выражение** записывается как генератор списка ([лекция 5, слайд 41](https://vchuzlov.github.io/test-lectures/lec-05/#/41)), но в круглых скобках. Значения вычисляются по одному при переборе, список не создаётся.
- Если выражение -- единственный аргумент функции, вторые скобки не нужны: `sum(m / M for ...)`.
- Как и объект-генератор со слайда 28, выдаёт значения один раз.
- `sys.getsizeof()` возвращает размер объекта в байтах: сам список (ссылки на 100 000 чисел, без самих чисел) -- около 800 КБ, генератор -- 200 байт (Python 3.14; в 3.12 и 3.13 -- 192 байта).

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# Функция как значение: сводка

<div class="small-table tight-table">

| Задача | Средство | Пример |
|---|---|---|
| выбрать действие по ключу | словарь функций | `TO_KELVIN[unit](value)` |
| аннотировать параметр-функцию | `collections.abc.Callable` | `Callable[[float], float]` |
| применить функцию к каждому элементу | генератор списка, `map` | `map(float, line.split())` |
| отобрать элементы по условию | генератор списка с `if`, `filter` | `filter(lighter_than_air, GASES)` |
| функция для `key` с данными объемлющей функции | вложенная функция | `difference()` |
| создать функцию с сохранённым значением | замыкание | `make_converter(1000)` |
| изменить переменную объемлющей функции | `nonlocal` | счётчик в `make_numbering()` |
| свести задачу к такой же меньшего размера | рекурсия с базовым случаем | `conc_after()`, `gcd()` |
| зафиксировать часть аргументов | `functools.partial` | `partial(gas_volume, T=298.15)` |
| добавить действие, не меняя функцию | декоратор и `functools.wraps` | `@count_calls` |
| не повторять расчёт для тех же аргументов | `@functools.cache` | `molar_mass()` |
| выдавать значения по одному | функция-генератор, генераторное выражение | `dilutions()`, `(... for ...)` |

</div>

<div class="note">
Кроме рекурсии и генераторов, во всех строках функция используется как значение: её хранят, передают, возвращают и оборачивают.
</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---
layout: image-left
image: /pics/photo_2025-11-10_15-42-35.jpg
class: flex flex-col items-center justify-center
---

<LightOrDark>
  <template #dark>
    <img src='./pics/logo_dark.png'>
  </template>
  <template #light>
    <img src='./pics/logo_light.svg'>
  </template>
</LightOrDark>

<br><br><br>

# Благодарю за внимание!
