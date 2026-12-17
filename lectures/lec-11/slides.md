---
# ─────────────────────────────────────────────────────────────────────────────
# HEADMATTER -- шапка лекции. Поля title/lecture/topics попадают в оглавление
# сайта (см. tools/build_site.py), поэтому заполняйте их у каждой лекции.
# ─────────────────────────────────────────────────────────────────────────────
routerMode: hash
theme: default
title: 'Классы и объекты'
lecture: '11'
topics: класс, объект, экземпляр, __init__, self, атрибуты объекта, атрибуты класса, методы, __str__, __repr__, __eq__, свойство, property, статический метод, классовый метод, dataclass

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

<h2 class="!mt-0">Лекция 11. Классы и объекты</h2>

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

# Расчёт газового баллона

Баллон кислорода: объём 40 л, давление 150 атм, температура 20 °C.
Молярная масса кислорода M = 0,032 кг/моль.

<div class="conds">
<span><b>а</b>V = 0,040 м³</span>
<span><b>б</b>p = 15 198 750 Па</span>
<span><b>в</b>T = 293,15 К</span>
</div>

<v-click>

- Уравнение состояния идеального газа 
$$
p \cdot V = n \cdot R \cdot T, \\ 
R = 8,314 \ Дж/(моль·К).
$$

- Количество вещества: 
$$
n = \dfrac{p \cdot V}{R \cdot T} = \dfrac{15 198 750 \cdot 0,040}{8,314 · 293,15} = 249,4 \ моль.
$$

- Масса газа: $m = n \cdot M = 249,4 \cdot 0,032 = 7,98 \ кг$.

- Плотность: $\rho = \dfrac{m}{V} = 199,55 \ кг/м^3$. 
Плотность считается по неокруглённым массе и объёму: деление округлённых 7,98 кг на 0,040 м³ даёт 199,5 кг/м³.

</v-click>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Дать две минуты. Единицы: 1 атм = 101 325 Па; 40 л = 0,040 м³; T = t + 273,15. Все три величины относятся к одному баллону -- это понадобится на слайде 4, где данные одного баллона разложены по трём спискам.
-->

---

# Та же задача в коде

<div class="cols-wide">

<div>

```python
R = 8.314

def amount(pressure: float, volume: float,
           temperature: float) -> float:
    """Количество вещества, моль: pV = nRT."""
    return pressure * volume / (R * temperature)

def mass(pressure: float, volume: float,
         temperature: float, molar_mass: float) -> float:
    """Масса газа, кг."""
    return amount(pressure, volume, temperature) * molar_mass

print(round(amount(15198750, 0.040, 293.15), 1))
print(round(mass(15198750, 0.040, 293.15, 0.032), 2))
```

</div>

<div>

<pre class="output">249.4
7.98</pre>

- `mass()` вызывает `amount()`: количество вещества считается один раз, в одном месте ([лекция 8](https://vchuzlov.github.io/test-lectures/lec-08/)).

- Число `15198750` записано в программе дважды, по одному разу в каждом вызове.

</div>

</div>

- Четыре числа идут подряд: `pressure`, `volume`, `temperature`, `molar_mass`. Порядок задаёт автор программы, а не запись формулы: перестановка двух чисел даёт правдоподобный, но неверный ответ.

- Количество вещества и масса -- свойства одного баллона, но в программе они разнесены по двум функциям и четырём аргументам.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Код слева целиком -- программа. Обратить внимание: аннотации и строки документации у обеих функций есть (лекция 9), но данные баллона нигде не собраны вместе.
-->

---

# Несколько баллонов в списках

<div class="cols-wide">

<div>

```python
R = 8.314

volumes = [0.040, 0.010]
pressures = [15198750, 101325]
temperatures = [293.15, 293.15]
molar_masses = [0.032, 0.028]

def masses(pressures: list[float], volumes: list[float],
           temperatures: list[float],
           molar_masses: list[float]) -> list[float]:
    """Массы газа во всех баллонах, кг."""
    result = []
    for index in range(len(volumes)):
        moles = (pressures[index] * volumes[index]
                 / (R * temperatures[index]))
        result.append(moles * molar_masses[index])
    return result

print([round(mass_kg, 2) for mass_kg in masses(
    pressures, volumes, temperatures, molar_masses)])
volumes.append(0.012)
print(masses(pressures, volumes, temperatures, molar_masses))
```

</div>

<div>

<pre class="output">[7.98, 0.01]
IndexError: list index out of range</pre>

- Добавлен третий баллон: один список стал длиннее, три остальных -- нет. Ошибка обнаруживается только при выполнении.

- Функция принимает четыре списка: значения одного баллона связаны только номером `index`, и эта связь нигде не записана. Аннотация `list[float]` -- список чисел ([лекция 9](https://vchuzlov.github.io/test-lectures/lec-09/)).

- Нужна запись, в которой данные одного баллона хранятся вместе, а расчёт обращается к ним по имени.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Данные и действия существуют отдельно: любая новая функция начинается с перечисления тех же четырёх аргументов, и в каждом вызове нужно помнить их порядок.
Отметить: одинаковой длины списков недостаточно, значения с одним номером должны относиться к одному баллону, и программа это не проверяет. Ответ на эту трудность -- класс (слайд 6). Первая строка вывода: [7.98, 0.01] -- масса 40 л кислорода при 150 атм и 10 л азота (N₂, 0,028 кг/моль) при 1 атм.
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# Класс и объект

---

# Класс, объект, экземпляр

<div class="cols-2">

<div class="code-sm">

```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(type(cyl))
print(cyl.volume, cyl.pressure)
```

<pre class="output">&lt;class '__main__.Cylinder'&gt;
0.04 15198750</pre>

</div>

- `class Cylinder:` -- объявление **класса**: описание, из чего состоит баллон и что он умеет. Имя класса записывается с заглавной буквы.

- `Cylinder(...)` -- вызов класса; он создаёт **объект** -- один конкретный баллон. Объект, созданный по классу, называют **экземпляром** этого класса.

- `__init__()` -- служебный метод инициализации: он выполняется при создании объекта, и в нём объект получает **атрибуты** `volume`, `pressure`, `temperature`, `molar_mass`. 

</div>

- `self` -- первый параметр: сам созданный объект; при вызове `Cylinder(...)` Python подставляет его сам. Метод `__init__()` ничего не возвращает.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
-> None: метод инициализации не должен возвращать значение (лекция 9). Аннотация -> None у __init__ появляется впервые: возвращаемое значение метода инициализации не используется. self не аннотируется: это не данные, а ссылка на объект. Рисунок показывает баллон и его подписи -- те четыре имени, которые в коде начинаются с self.
-->

---

# Что происходит при создании объекта

<div class="cols-wide">

<div>

```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

first = Cylinder(0.040, 15198750, 293.15, 0.032)
second = Cylinder(0.010, 101325, 293.15, 0.028)
print(first.volume, second.volume)
second.volume = 0.012
print(first.volume, second.volume)
```

</div>

<div>

<pre class="output">0.04 0.01
0.04 0.012</pre>

- Вызов `Cylinder(...)` сам вызывает `__init__()`; отдельно `__init__()` не вызывается.

- В `self` попадает новый объект: присваивания `self.volume = volume` создают четыре атрибута у этого баллона.

- Значения второго объекта не связаны с первым: изменение `second.volume` не меняет `first.volume`.

</div>

</div>

- Одна запись класса -- сколько угодно объектов: `first` и `second` -- разные объекты с разными значениями атрибутов.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Класс можно сравнить с чертежом, а объект -- с изделием, изготовленным по этому чертежу. Второй баллон: 10 л азота (N₂) при 1 атм. Если спросят, где хранятся значения, -- в самих объектах, слайд 8.
-->

---

# Свойства объекта

<div class="cols-wide">

<div class="code-sm">

```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(cyl.volume, cyl.temperature)
cyl.pressure = 101325                    # изменение атрибута
print(cyl.pressure)
print(cyl.__dict__)
```

</div>

<div>

<pre class="output">0.04 293.15
101325
{'volume': 0.04, 'pressure': 101325, 'temperature': 293.15, 'molar_mass': 0.032}</pre>

</div>

</div>

- **Свойство (поле) объекта** -- значение, записанное в объекте под именем: `cyl.volume` читается, `cyl.pressure = 101325` изменяется.

- `cyl.__dict__` -- словарь атрибутов объекта ([лекция 7](https://vchuzlov.github.io/test-lectures/lec-07/)): ключи -- имена, значения -- данные этого баллона. Атрибуты перечислены в порядке присваивания в `__init__()`. Атрибуты -- это свойства + методы объекта.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Атрибуты заданы в __init__: объект создаётся сразу со всеми четырьмя значениями, и ни одно из них не нужно проверять на существование. Проверка перед запуском: что напечатает последняя строка, если присваивания в __init__ переставить местами (изменится порядок ключей). Значение 101325 Па -- атмосферное, поэтому баллон теперь почти пуст.
-->

---

# Методы

<div class="cols-wide">

<div class="code-sm">

```python
R = 8.314

class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def amount(self) -> float:
        """Количество вещества, моль."""
        return self.pressure * self.volume / (R * self.temperature)

    def mass(self) -> float:
        """Масса газа, кг."""
        return self.amount() * self.molar_mass

cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(round(cyl.amount(), 1))
print(round(cyl.mass(), 2))
```

</div>

<div>

<pre class="output">249.4
7.98</pre>

- `amount()` и `mass()` -- **методы**: действия, записанные в классе и работающие с данными объекта через `self`. В отличие от функции, метод вызывается после точки и получает объект сам.

- `self` есть в определении метода и не передаётся при вызове: `cyl.amount()` вызывает `Cylinder.amount(cyl)`.

- `amount()` читает `self.pressure`, `self.volume`, `self.temperature`; `mass()` обращается к другому методу того же объекта -- `self.amount()`.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Определения совпадают с функциями со слайда 3; разница в том, что аргументы не передаются, а берутся из объекта.
Показать вызов через класс: Cylinder.amount(cyl) даёт то же число. Это объясняет, что такое self, но в программах так не пишут -- см. частые ошибки (слайд 32).
-->

---

# Свойство или метод

<div class="cols-wide" data-notes-join="1-2">

<div class="code-xs">

<div class="recall" data-from="Повтор со слайда 9">

```python
R = 8.314

class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def amount(self) -> float:
        """Количество вещества, моль."""
        return self.pressure * self.volume / (R * self.temperature)

    def mass(self) -> float:
        """Масса газа, кг."""
        return self.amount() * self.molar_mass
```

</div>

</div>

<div>

```python
cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(cyl.volume, type(cyl.volume))
print(round(cyl.amount(), 1), type(cyl.amount))
print(type(cyl.amount()))
```

<pre class="output">0.04 &lt;class 'float'&gt;
249.4 &lt;class 'method'&gt;
&lt;class 'float'&gt;</pre>

</div>

</div>

- `cyl.volume` -- свойство, значение типа `float`. `cyl.amount` без скобок -- сам метод (тип `method`); `cyl.amount()` -- вызов, результат типа `float`.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Правило чтения: после точки стоит имя; скобки после имени означают «выполнить и вернуть результат».
Здесь же объяснить, почему type(cyl.amount) не '<bound method ...>' в выводе: печатается только тип, а не сам метод. Если напечатать сам метод, в выводе будет адрес объекта, который меняется от запуска к запуску.
-->

---

# Что напечатает эта программа?

<!-- <div class="cols-2"> -->

<!-- <div> -->

```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float,
                 pressure: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure

first = Cylinder(0.040, 15198750)
second = Cylinder(0.040, 15198750)
second.pressure = 101325
print(first.pressure, second.pressure)
```

<!-- </div> -->

<!-- <div> -->

<v-click at="1">

<pre class="output">15198750 101325</pre>

</v-click>

<v-click at="1">

- Каждый объект хранит свои атрибуты: присваивание `second.pressure = 101325` изменило только второй баллон, первый сохранил исходное значение.

</v-click>

<!-- </div> -->

<!-- </div> -->

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала спросить зал, потом открыть ответ. Частый неверный ответ: «напечатается 101325 101325» -- присваивание принимают за изменение значения, общего для всех объектов класса. Ссылка на слайд 7: там то же самое показано на volume. Вывод: два объекта с одинаковыми данными независимы, пока не изменён атрибут одного из них.
-->

---
zoom: 0.9
---

# Атрибут класса

<div class="cols-wide">

<div class="code-sm">

```python
class Cylinder:
    """Газовый баллон."""

    R = 8.314                    # атрибут класса
    NORMAL_TEMPERATURE = 273.15  # нормальные условия, К

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def amount(self) -> float:
        """Количество вещества, моль."""
        return self.pressure * self.volume / (self.R * self.temperature)

cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(Cylinder.R, cyl.R, Cylinder.NORMAL_TEMPERATURE)
print(round(cyl.amount(), 1))
```

</div>

<div>

<pre class="output">8.314 8.314 273.15
249.4</pre>

- **Атрибут класса** записан в теле класса, вне методов: `R` и `NORMAL_TEMPERATURE` одинаковы для всех баллонов.

- Поиск имени идёт от объекта к классу: `cyl.R` не находит `R` в `cyl.__dict__` и берёт значение класса. Поэтому в методе работает `self.R`.

</div>

</div>

<div class="warn">
Изменяемый атрибут класса (список, словарь) общий для всех объектов; изменяемые данные хранятся в атрибутах объекта, в <code>__init__()</code>.
</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Константа вынесена в класс: значение R относится к баллонам, а не к модулю, и не повторяется в каждом методе. Пример изменяемого атрибута класса: Cylinder.tags = ['кислород'] и cyl.tags.append('поверен') изменят одно и то же значение для всех баллонов. Переход от слайда 9: константа R была глобальной переменной модуля, теперь это атрибут класса. NORMAL_TEMPERATURE понадобится на слайде 24, где создаётся баллон при нормальных условиях.
-->

---

# Что напечатает эта программа?

<div class="cols-2" data-notes-join="1-2">

<div>

<div class="recall" data-from="Из класса со слайда 12">

```python
class Cylinder:
    """Газовый баллон."""

    R = 8.314

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass
```

</div>

```python
first = Cylinder(0.040, 15198750, 293.15, 0.032)
second = Cylinder(0.010, 101325, 293.15, 0.028)
first.R = 8.0
print(first.R, second.R, Cylinder.R)
```

</div>

<div>



<v-click at="1">

<pre class="output">8.0 8.314 8.314</pre>

</v-click>

<v-click at="1">

- `first.R = 8.0` создаёт у первого баллона **атрибут объекта** `R`: при чтении `first.R` он перекрывает атрибут класса.

- `second.R` и `Cylinder.R` находят значение класса: объект `second` и сам класс не менялись.

- Для обычного атрибута присваивание после имени объекта относится к объекту; атрибут класса меняется только через `Cylinder.R = 8.0`. Исключение -- вычисляемое свойство (слайд 21).

</v-click>

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала спросить зал. Частые ответы: «8.0 8.0 8.0» -- присваивание принимают за изменение класса; «8.0 8.314 8.0» -- путают класс и объект. Правило одно: имя после точки ищется в объекте, затем в классе, а запись создаёт атрибут там, где записано.
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# Печать и сравнение объектов

---

# Объект без `__str__()`


```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(cyl)
print(type(cyl))
```

<pre class="output">&lt;__main__.Cylinder object at 0x1052b7d90&gt;
&lt;class '__main__.Cylinder'&gt;</pre>

- `print()` переводит объект в строку. Собственного правила у класса нет, поэтому используется общее правило всех объектов Python (`object.__repr__`): имя класса и адрес объекта в памяти.

- Адрес (`0x…`) может меняться от запуска к запуску: такую строку нельзя ни прочитать, ни сравнить с ожидаемой.


<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Адрес в выводе приведён как пример: точное значение зависит от запуска, в отличие от остальных выводов на слайдах. Так же выглядит объект в отладчике и в сообщении об ошибке.
-->

---
zoom: 0.9
---

# Методы `__str__()` и `__repr__()`

<div class="cols-wide" data-notes-join="1-2">

<!-- <div class="code-sm"> -->

```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def __str__(self) -> str:
        """Строка для чтения человеком."""
        return (f'Баллон {self.volume * 1000:.0f} л, '
                f'{self.pressure / 101325:.0f} атм')

    def __repr__(self) -> str:
        """Строка для программиста: данные объекта."""
        return (f'Cylinder(volume={self.volume}, '
                f'pressure={self.pressure}, '
                f'temperature={self.temperature}, '
                f'molar_mass={self.molar_mass})')

```

<!-- </div> -->

<div>

```python
cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(cyl)
print(repr(cyl))
print([cyl])
```

<pre class="output">Баллон 40 л, 150 атм
Cylinder(volume=0.04, pressure=15198750, temperature=293.15, molar_mass=0.032)
[Cylinder(volume=0.04, pressure=15198750, temperature=293.15, molar_mass=0.032)]</pre>

- `__str__()` -- строка для человека (`print()`, `str()`); 
- `__repr__()` -- строка для программиста (`repr()`, элементы списка). 

</div>

</div>


> Оба метода возвращают строку и ничего не печатают.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
:.0f -- формат f-строки: число без дробной части (лекция 4). По строке __repr__ видно, из каких значений собран объект.
Если определён только __str__, список всё равно покажет адрес: list печатает элементы через __repr__. Поэтому в курсе определяются оба метода: __str__ -- для print, __repr__ -- для списков, словарей и отладчика. Формат __repr__ повторяет запись вызова класса -- этим пользуются при отладке (dataclass делает так же, слайд 27).
-->

---

# Метод `__eq__()`: равенство по значениям

<div class="cols-wide">

<div class="code-sm">

```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def __eq__(self, other: 'Cylinder') -> bool:
        """Равенство по объёму, давлению и температуре."""
        return ((self.volume, self.pressure, self.temperature)
                == (other.volume, other.pressure, other.temperature))

first = Cylinder(0.040, 15198750, 293.15, 0.032)
second = Cylinder(0.040, 15198750, 293.15, 0.032)
print(first == second, first is second)
print(first == first)
```

</div>

<div>

<pre class="output">True False
True</pre>

- Без `__eq__()` оператор `==` сравнивает адреса; `__eq__()` задаёт сравнение по значениям. Оператор `is` проверяет, один ли это объект ([лекция 4](https://vchuzlov.github.io/test-lectures/lec-04/)).

- `other: 'Cylinder'` в кавычках: в 3.12–3.13 без них `NameError`, в 3.14 работает и `other: Cylinder` ([PEP 649](https://peps.python.org/pep-0649/)).

- Объект с `__eq__()` нехешируемый: `{first}` даёт `TypeError: unhashable type: 'Cylinder'` ([лекция 6](https://vchuzlov.github.io/test-lectures/lec-06/)).

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Аннотации: в 3.12–3.13 внутри класса его собственное имя ещё не определено, поэтому без кавычек -- NameError: name 'Cylinder' is not defined; в 3.14 аннотации вычисляются отложенно. В курсе кавычки используются во всех версиях. Нехешируемый объект нельзя положить в множество или сделать ключом словаря.
Кортежи сравниваются поэлементно (лекция 4): одна строка вместо трёх условий через and. Если объект сравнивают с числом, обращение other.volume даст AttributeError -- в курсе этот случай не разбирается. Отличие версий в аннотации показано так же, как имя Callable в лекции 10: в 3.12–3.13 сообщение появляется сразу, в 3.14 -- позже, при обращении к __annotations__.
-->

---

# Что напечатает эта программа?

<div class="cols-2" data-notes-join="1-2">

<div>

<div class="recall" data-from="Из класса со слайда 16, без __str__ и __eq__">

```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def __repr__(self) -> str:
        """Строка для программиста: данные объекта."""
        return (f'Cylinder(volume={self.volume}, '
                f'pressure={self.pressure}, '
                f'temperature={self.temperature}, '
                f'molar_mass={self.molar_mass})')
```

</div>

</div>

<div>

```python
first = Cylinder(0.040, 15198750, 293.15, 0.032)
second = Cylinder(0.040, 15198750, 293.15, 0.032)
print([first])
print(first == second)
```

<v-click at="1">

<pre class="output">[Cylinder(volume=0.04, pressure=15198750, temperature=293.15, molar_mass=0.032)]
False</pre>

</v-click>

<v-click at="1">

- В списке сработал `__repr__()`, а не `__str__()`: `print([first])` печатает элемент как данные объекта.

- `__eq__()` в классе нет, поэтому `==` сравнивает адреса: `False`, хотя данные совпадают.

</v-click>

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала спросить зал. Частые ответы: «напечатается то же, что print(cyl)» -- забывают, что список печатает через __repr__; и «True» -- считают, что одинаковые данные дают равенство. После ответа сослаться на слайд 17: с __eq__ вторая строка стала бы True.
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# Свойства и соглашения

---


# Декоратор `@property`: вычисляемое свойство

<div class="cols-wide" data-notes-join="1-2">

<div class="code-sm">

```python
class Cylinder:
    """Газовый баллон."""

    R = 8.314

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def amount(self) -> float:
        """Количество вещества, моль."""
        return self.pressure * self.volume / (self.R * self.temperature)

    def mass(self) -> float:
        """Масса газа, кг."""
        return self.amount() * self.molar_mass

    @property
    def density(self) -> float:
        """Плотность газа при данных условиях, кг/м³."""
        return self.mass() / self.volume

```

</div>

<div>

```python
cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(round(cyl.density, 2))
```

<pre class="output">199.55</pre>

- `density` -- **свойство**: метод, к которому обращаются без скобок. `@property` -- декоратор ([лекция 10](https://vchuzlov.github.io/test-lectures/lec-10/)); значение вычисляется при каждом чтении.

- Плотность не хранится в объекте: после изменения давления новое значение появится при следующем чтении.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Тот же результат дал бы метод density(); свойство выбрано потому, что плотность -- характеристика баллона, как volume, и читается так же. Согласовывать два атрибута не нужно.
Декоратор @property -- класс модуля builtins: запись @property над методом равносильна density = property(density), то есть имя density связывается с объектом класса property. При чтении cyl.density вызывается исходная функция, результат возвращается как значение. Общее устройство декораторов -- лекция 10.
-->

---

# Свойство только для чтения

<div class="cols-wide" data-notes-join="1-2">

<div class="code-xs">

<div class="recall" data-from="Из класса со слайда 20">

```python
class Cylinder:
    """Газовый баллон."""

    R = 8.314

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def amount(self) -> float:
        """Количество вещества, моль."""
        return self.pressure * self.volume / (self.R * self.temperature)

    def mass(self) -> float:
        """Масса газа, кг."""
        return self.amount() * self.molar_mass

    @property
    def density(self) -> float:
        """Плотность газа при данных условиях, кг/м³."""
        return self.mass() / self.volume
```

</div>

</div>

<div>

```python
cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(round(cyl.density, 2))
cyl.density = 200
```

<pre class="output">199.55
AttributeError: property 'density' of 'Cylinder' object has no setter</pre>

- У вычисляемого свойства нет метода записи, поэтому присваивание отклоняется: `AttributeError`.

- Записанное вручную значение разошлось бы с массой и объёмом при первом изменении давления.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Если изменение нужно, к свойству добавляют метод записи; в курсе он не используется -- вычисляемые величины только читаются.
Отличие от атрибута: cyl.pressure = 101325 проходит, cyl.density = 200 -- нет. Слово setter -- «метод записи»; подробности относятся к лекции 12.
-->

---

# Соглашение о `_имени`

<div class="cols-wide">

<div class="code-sm">

```python
class Cylinder:
    """Газовый баллон."""

    def __init__(self, volume: float, pressure: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self._inspection_date = None    # служебный атрибут

    def inspect(self, date: str) -> None:
        """Записывает дату поверки баллона."""
        self._inspection_date = date

cyl = Cylinder(0.040, 15198750)
cyl.inspect('2026-11-20')
print(cyl._inspection_date, len(cyl.__dict__))
help(Cylinder.inspect)
```

</div>

<div>

<pre class="output">2026-11-20 3
Help on function inspect in module __main__:

inspect(self, date: str) -> None
    Записывает дату поверки баллона.
</pre>

- Подчёркивание в начале имени -- **соглашение**, а не запрет: атрибут служебный, его меняют методами класса ([PEP 8](https://peps.python.org/pep-0008/#naming-conventions)).

- `help()` печатает заголовок метода и строку документации.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Python не мешает прочитать cyl._inspection_date или записать в него значение. Атрибут заведён в __init__ со значением None -- «даты пока нет» (лекция 2). Для краткости класс оставлен с двумя атрибутами данных. По help() читатель узнаёт, как записать дату, не заглядывая в _inspection_date.
Подчёркивание в конце имени (volume_) -- другое соглашение, для имён, совпадающих с ключевым словом; два подчёркивания с обеих сторон -- служебные методы (__init__, __str__). В курсе используется только одно подчёркивание в начале и служебные методы.
-->

---

# `@staticmethod`: метод без объекта и класса

<div class="cols-wide">

<div>

```python
class Cylinder:
    """Фрагмент класса: только статический метод."""

    @staticmethod
    def mmHg_to_pascals(pressure: float) -> float:
        """Давление: мм рт. ст. -> Па."""
        return pressure * 101325 / 760

print(round(Cylinder.mmHg_to_pascals(760), 0))
print(round(Cylinder.mmHg_to_pascals(150), 1))
```

</div>

<div>

<pre class="output">101325.0
19998.4</pre>

- `mmHg_to_pascals()` не получает ни `self`, ни `cls`: данных объекта у метода нет, для пересчёта достаточно аргумента.

- Вызов -- через класс: `Cylinder.mmHg_to_pascals(150)`; объект не нужен.

</div>

</div>

- 1 мм рт. ст. = 101325 / 760 Па; метод помещён в класс, потому что пересчёт относится к давлениям в баллонах.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Через объект результат вызова тот же. Внутри mmHg_to_pascals() имя self не определено.
Имя метода называет результат: паскали из миллиметров ртутного столба; `mmHg` -- обозначение единицы, как `kg` или `Pa`. Класс на слайде показан фрагментом: остальные методы к пересчёту отношения не имеют и только удлинили бы пример. 760 мм рт. ст. -- нормальное атмосферное давление, столько показывает барометр; вакуумметр измеряет разрежение, для этого примера он не подходит.
-->

---
zoom: 0.9
---

# `@classmethod`: другой способ создания объекта

<div class="cols-wide" data-notes-join="1-2">

<!-- <div class="code-xs"> -->

```python
class Cylinder:
    """Газовый баллон."""

    R = 8.314
    NORMAL_PRESSURE = 101325      # нормальные условия, Па
    NORMAL_TEMPERATURE = 273.15   # нормальные условия, К

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def amount(self) -> float:
        """Количество вещества, моль."""
        return self.pressure * self.volume / (self.R * self.temperature)

    @classmethod
    def at_normal_conditions(cls, volume: float,
                             molar_mass: float) -> 'Cylinder':
        """Баллон при нормальных условиях."""
        return cls(volume, cls.NORMAL_PRESSURE,
                   cls.NORMAL_TEMPERATURE, molar_mass)

```

<!-- </div> -->

<div>

```python
cyl = Cylinder.at_normal_conditions(0.040, 0.032)
print(cyl.pressure, cyl.temperature, round(cyl.amount(), 2))
```

<pre class="output">101325 273.15 1.78</pre>

- `at_normal_conditions()` -- **классовый метод**: первый параметр `cls` -- сам класс `Cylinder`, а не объект.

- `cls(...)` -- тот же вызов класса, что `Cylinder(...)`; давление и температура берутся из атрибутов класса.

- `-> 'Cylinder'` -- возвращается объект этого класса, запись строкой (слайд 17).

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Проверка: 0,040 м³ при нормальных условиях -- 1,78 моль; n = 101325 · 0,040 / (8,314 · 273,15).
Причина существования классового метода: у __init__ четыре аргумента, а для нормальных условий нужны два. Второй вариант -- значения по умолчанию в __init__; классовый метод удобнее, когда способов создания несколько. Наследование, ради которого cls и существует, -- лекция 12.
-->

---

# Метод, свойство, статический и классовый методы

<div class="small-table tight-table">

| Что нужно | Запись | Что доступно внутри | Как вызывается |
|---|---|---|---|
| действие с данными объекта | `def amount(self)` | `self` -- данные объекта | `cyl.amount()` |
| вычисляемая характеристика | `@property` + `def density(self)` | `self` | `cyl.density` (без скобок) |
| пересчёт, общий для класса | `@staticmethod` + `def mmHg_to_pascals(pressure)` | ничего: только аргументы | `Cylinder.mmHg_to_pascals(760)` |
| создание объекта другим способом | `@classmethod` + `def at_normal_cond(cls, …)` | `cls` -- сам класс | `Cylinder.at_normal_cond(0.040, 0.032)` |

</div>

- Различие в первом параметре: `self` -- объект, `cls` -- класс, у статического метода первого параметра нет.

<div class="note">
Выбор определяется вопросом «что нужно методу»: данные одного баллона – метод или свойство; только аргументы – статический метод; сам класс – классовый метод.
</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# Что напечатает эта программа?

<div class="cols-2" data-notes-join="1-2">

<div class="code-xs">

<div class="recall" data-from="Из класса со слайда 20">

```python
class Cylinder:
    """Газовый баллон."""

    R = 8.314

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def amount(self) -> float:
        """Количество вещества, моль."""
        n = (self.pressure * self.volume 
             / (self.R * self.temperature))
        return n

    def mass(self) -> float:
        """Масса газа, кг."""
        return self.amount() * self.molar_mass

    @property
    def density(self) -> float:
        """Плотность газа при данных условиях, кг/м³."""
        return self.mass() / self.volume
```

</div>

</div>

<div class="code-sm">


```python
cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(round(cyl.density(), 2))
```

<v-click at="1">

<pre class="output">TypeError: 'float' object is not callable</pre>

</v-click>


```python
cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
cyl.density = 200
```

<v-click at="1">

<pre class="output">AttributeError: property 'density' of 'Cylinder' object has no setter</pre>

</v-click>

<v-click at="1">

- `cyl.density` уже число: скобки после него -- вызов числа, `TypeError`. Присваивание свойству без метода записи -- `AttributeError` (слайд 21).

</v-click>

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала спросить зал. Частые ответы: «напечатается 199.55» -- свойство принимают за обычный метод; «присваивание пройдёт» -- забывают, что метода записи нет. Оба сообщения полезно показать целиком: они встретятся в лабораторных. Две программы на слайде намеренно разделены: после TypeError вторая строка первого запуска не выполнилась бы.
-->

---

# `@dataclass`: данные без шаблонного кода

<div class="cols-wide">

<div class="code-sm">

```python
from dataclasses import dataclass

@dataclass
class Cylinder:
    """Газовый баллон."""

    R = 8.314                    # атрибут класса, не поле

    volume: float
    pressure: float
    temperature: float
    molar_mass: float

    def amount(self) -> float:
        """Количество вещества, моль."""
        return self.pressure * self.volume / (self.R * self.temperature)

cyl = Cylinder(0.040, 15198750, 293.15, 0.032)
print(cyl)
print(round(cyl.amount(), 1))
print(cyl == Cylinder(0.040, 15198750, 293.15, 0.032))
```

</div>

<div>

<pre class="output">Cylinder(volume=0.04, pressure=15198750, temperature=293.15, molar_mass=0.032)
249.4
True</pre>

- `dataclass` импортируется из стандартного модуля `dataclasses`.

- По полям с аннотациями `@dataclass` строит `__init__())`, `__repr__()` и `__eq__()` (сравнение всех четырёх полей). `__str__()` нет, поэтому `print()` использует `__repr__()`.

- Методы остаются обычными; `R` без аннотации полем не становится.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
str(cyl) == repr(cyl) даёт True. @dataclass подходит для класса, который в основном хранит данные; правила печати и сравнения при необходимости переопределяют. Модуль dataclasses входит в поставку Python.
Обзорно: в лабораторных работах достаточно понимать, что @dataclass -- сокращение для класса данных. Порядок полей задаёт порядок аргументов __init__. Поле со значением по умолчанию (pressure: float = 101325) допустимо, если все следующие поля тоже имеют значения по умолчанию.
-->

---
layout: image-left
class: flex flex-col items-center justify-center
image: /pics/photo_2026-02-19_14-53-38.jpg
---

# Пример описания класса

---
zoom: .95
---

# Итоговая программа: класс

<div class="code-xs">

```python
class Cylinder:
    """Газовый баллон."""

    R = 8.314                    # универсальная газовая постоянная

    def __init__(self, volume: float, pressure: float,
                 temperature: float, molar_mass: float) -> None:
        """Создаёт баллон с заданными данными."""
        self.volume = volume
        self.pressure = pressure
        self.temperature = temperature
        self.molar_mass = molar_mass

    def amount(self) -> float:
        """Количество вещества, моль."""
        return self.pressure * self.volume / (self.R * self.temperature)

    def mass(self) -> float:
        """Масса газа, кг."""
        return self.amount() * self.molar_mass

    @property
    def density(self) -> float:
        """Плотность газа, кг/м³."""
        return self.mass() / self.volume

    def __str__(self) -> str:
        """Строка для чтения человеком."""
        return (f'Баллон {self.volume * 1000:.0f} л, '
                f'{self.pressure / 101325:.0f} атм')

    def __eq__(self, other: 'Cylinder') -> bool:
        """Равенство по объёму, давлению и температуре."""
        return ((self.volume, self.pressure, self.temperature)
                == (other.volume, other.pressure, other.temperature))
```

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# Итоговая программа: объекты

<div class="cols-wide">

<div>

<div class="recall" data-from="Продолжение класса со слайда 29">

Класс `Cylinder` определён на слайде 29; ниже -- создание объектов и печать.

</div>

```python
oxygen = Cylinder(0.040, 15198750, 293.15, 0.032)
oxygen_copy = Cylinder(0.040, 15198750, 293.15, 0.032)
argon = Cylinder(0.010, 101325, 293.15, 0.040)

print(oxygen)
print(round(oxygen.amount(), 1), round(oxygen.mass(), 2),
      round(oxygen.density, 2))
print(oxygen == oxygen_copy, oxygen is oxygen_copy)
print(argon)
```

</div>

<div>

<pre class="output">Баллон 40 л, 150 атм
249.4 7.98 199.55
True False
Баллон 10 л, 1 атм</pre>

- `print()` для объекта вызывает `__str__()`; `density` читается без скобок; `==` сравнивает данные, `is` -- объекты.

</div>

</div>

- Все величины совпадают с расчётом на слайде 2: 249,4 моль, 7,98 кг, 199,55 кг/м³. Плотность считается по неокруглённой массе (7,9815… кг); из округлённой получилось бы 7,98 / 0,040 = 199,5. Аргон: 10 л при 1 атм.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Баллоны oxygen и oxygen_copy одинаковы по данным: == даёт True, is -- False. Третий баллон (аргон, M = 0,040 кг/моль) показывает, что класс годится для любого газа: меняется только molar_mass.
-->


---

# Частые ошибки

<div class="tight-table">

| Что написано | Что происходит |
|---|---|
| `cyl = Cylinder` без скобок | `cyl` -- класс, а не баллон; `cyl.volume` даёт `AttributeError: type object 'Cylinder' has no attribute 'volume'` |
| атрибут создан вне `__init__()` (`cyl.note = '…'`) | у другого объекта его нет: `AttributeError: 'Cylinder' object has no attribute 'note'` |
| метод определён без `self` | `TypeError: Cylinder.amount() takes 0 positional arguments but 1 was given` |

</div>

- Проверка при чтении чужой программы: имя после точки со скобками -- вызов, без скобок -- значение.

- Строка `self` в определении метода обязательна и не передаётся при вызове. Пропуск `self` даёт `TypeError` при первом же вызове метода через объект.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Материал для разбора дома: в Spyder каждое сообщение воспроизводится за минуту. В лекции 12 к этому добавляются исключения -- их обработка и собственные классы исключений.
-->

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
