---
routerMode: hash
theme: default
title: 'Принципы ООП, исключения и перегрузка операторов'
lecture: '12'
topics: класс и экземпляр, инкапсуляция, наследование, полиморфизм, обработка исключений, перегрузка операторов, планирование измерений
colorSchema: auto
mdc: true
drawings:
  persist: false
duration: 90min
fonts:
  provider: none
---

<div class="cover-bg"></div>

<div class="cover-body flex flex-col justify-center h-full">

<h1>Основы программирования</h1>

<h2 class="!mt-0">Лекция 12. Основные принципы ООП,<br>исключения и перегрузка операторов</h2>

<div class="cover-rule"></div>

###### Лекторы

<p class="text-[var(--ink-2)] mt-8">
1. Вячеслав Алексеевич Чузлов<br>
к.т.н., доцент ОХИ ИШПР ТПУ
</p>
<p class="text-[var(--ink-2)] mt-8">
2. Игорь Михайлович Долганов<br>
к.т.н., доцент ОХИ ИШПР ТПУ
</p>

</div>

<!--
В ЛК-11 объект хранил данные газового баллона и выполнял расчёт. Здесь два разных объекта получат одну команду. В конце по тому же принципу у интервалов времени появятся собственные операции.
-->

---
layout: image-left
image: /pics/photo_2026-02-19_14-53-38.jpg
class: chapter flex flex-col items-center justify-center
---

# Объекты и методы

Объектно-ориентированное программирование (ООП) представляет программу как систему взаимодействующих объектов. Каждый объект обладает состоянием и поведением.

<!--
Напомнить, что у баллона из ЛК-11 метод работал с данными конкретного экземпляра. Здесь сначала важен сам выбор действия. Для этого достаточно двух объектов без дополнительных полей.
-->

---

# Класс, экземпляр и метод

**Класс** описывает тип объектов. **Экземпляром** называют отдельный объект этого класса. **Метод** задаёт действие, которое объект может выполнить.

<div class="code-figure">

```python
class Cat:
    def sleep(self) -> str:
        return "Кот свернулся в клубок"

class Parrot:
    def sleep(self) -> str:
        return "Попугай закрыл глаза"

cat = Cat()
bird = Parrot()
```

<div class="pair-pets">
<StoryIcon kind="cat" caption="cat" />
<StoryIcon kind="parrot" caption="bird" />
</div></div>

Оба класса задают своё поведение при вызове `sleep()`. Дополнительные данные для этого действия не нужны. Поэтому у `Cat()` и `Parrot()` пустые скобки.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Показать, где заканчивается определение каждого класса и создаются объекты. В этих классах достаточно унаследованного инициализатора. Объект можно создать без клички, места и других параметров. Обе реализации возвращают строку, за вывод отвечает вызывающий код.
-->

---

# Выбор метода по типу объекта

```python
for pet in (bird, cat):
    print(pet.sleep())
```

В каждой итерации `pet` указывает на очередной объект со слайда 3. Python находит метод в классе этого объекта и передаёт сам объект в параметр `self`.

<DispatchPath />

Для второго прохода `pet.sleep()` даёт тот же результат, что и `Cat.sleep(cat)`. В цикле достаточно одного вызова. Проверять вид животного по условию не требуется.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Прочитать схему слева направо. Для bird Python находит Parrot.sleep и связывает его с bird. Затем та же строка работает с cat и Cat.sleep. Внутри метода self указывает на тот же объект, что и pet снаружи. Подчеркнуть, что печатает строку print. [Методы экземпляров](https://docs.python.org/3.14/tutorial/classes.html#method-objects).
-->

---
layout: image-left
image: /pics/photo_2026-02-19_14-53-38.jpg
class: chapter flex flex-col items-center justify-center
---

# Абстракция и инкапсуляция

Состояние объекта и правила его изменения

<!--
Перейти от действий к состоянию. На экране две машины одного класса могут отличаться цветом и скоростью. Нужен способ сохранить эти данные и согласовать их изменение с работой спидометра.
-->

---

# Состояние и поведение объекта

**Абстракция** позволяет выделить существенные для задачи свойства и действия объекта. Для изображения автомобиля и спидометра нужны марка, цвет и скорость.

<div class="code-figure">

```python
class Car:
    def __init__(self, brand: str, color: str) -> None:
        self.brand = brand
        self.color = color
        self.speed = 0

car = Car("Ferrari", "красный")
car.speed = -10
print(car.speed)
```

<StoryIcon kind="car" caption="Ferrari, красный цвет" paint="#ff0000" />
</div>

<pre class="output">-10</pre>

**Состояние** объекта задают значения его атрибутов. **Поведение** задают методы. Пока запись в `speed` ничем не ограничена, на спидометр может попасть отрицательное число.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Это первая, самостоятельная версия Car. Поля доступны извне по обычным именам. Показывается модуль скорости в км/ч, поэтому даже при движении назад значение на шкале неотрицательно. Присваивание допустимо для Python, но нарушает требование модели. Вторая версия на слайде 8 заменяет эту.
-->

---

# Доступ к атрибутам в Python

Для работы с объектом класс предоставляет **публичный интерфейс**. Он определяет, к каким именам можно обращаться и как ими пользоваться.

| Имя | Назначение | Что делает Python |
|---|---|---|
| `color` | Публичное имя. Цвет можно узнать через `car.color`. | Оставляет имя без изменения. |
| `_speed` | Внутреннее имя. По соглашению с ним работают внутри класса и классов, созданных на его основе. | Оставляет имя без изменения. Запись извне технически возможна. |
| `__brand` | Закрытое имя. Помогает избежать совпадения имён в классах. | Внутри определения `Car` заменяет его на `_Car__brand`. |

Одно подчёркивание часто называют признаком **защищённого** атрибута. Строгого запрета на доступ в Python нет. Запись через публичное имя можно контролировать с помощью **свойства**.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Напомнить соглашение из ЛК-11. Слова «защищённый» и «закрытый» здесь описывают намерение автора. Обращение по преобразованному имени всё ещё возможно. Подкласс расширяет базовый класс. На слайде 14 показано, что произойдёт с одинаковыми именами в двух классах. Двойные подчёркивания с обеих сторон в __init__ указывают на специальный метод. [Имена в классах](https://docs.python.org/3.14/tutorial/classes.html#private-variables).
-->

---

# Свойства, геттеры и сеттеры

**Свойство** связывает обращение к атрибуту с вызовом метода. При чтении работает **геттер**, при присваивании вызывается **сеттер**.

<div class="listing" data-notes-class="Car"><div>

```python
class Car:
    def __init__(self, brand: str,
                 color: str) -> None:
        self.__brand = brand
        self.color = color
        self._speed = 0

    @property
    def brand(self) -> str:
        return self.__brand

    @property
    def speed(self) -> int:
        return self._speed
```

</div><div>

```python
    @property
    def color(self) -> str:
        return self._color

    @color.setter
    def color(self, value: str) -> None:
        self._color = value.strip().lower()
```

В новой версии `Car` у свойств `brand` и `speed` есть только геттеры.

У свойства `color` есть и сеттер. Он срабатывает уже в `__init__` при первом присваивании `self.color = color`.

</div></div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Обе колонки составляют один класс, правая продолжает левую. Определение класса завершается до создания первого объекта. В момент вызова __init__ сеттер уже существует. Декоратор @property создаёт свойство с геттером, @color.setter добавляет к нему сеттер. Присваивание self.color внутри сеттера снова вызвало бы сеттер. Для хранения служит _color. [Свойства в Python](https://docs.python.org/3.14/library/functions.html#property).
-->

---

# Изменение цвета через сеттер

```python
car = Car("Ferrari", "красный")
car.color = "  СИНИЙ  "
print(car.brand, car.color)
```

<div class="paint-change">
<StoryIcon kind="car" caption="Красный кузов" paint="#ff0000" />
<div><code>value = "  СИНИЙ  "</code><b>↓</b><code>value.strip().lower()</code><b>↓</b><code>_color = "синий"</code></div>
<StoryIcon kind="car" caption="Синий кузов" paint="#123dff" />
</div>

<pre class="output">Ferrari синий</pre>

Метод `strip()` убирает пробелы по краям, `lower()` переводит буквы в нижний регистр. Геттер возвращает сохранённое значение. Оба метода доступа определены на слайде 8.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Одна машина показана до и после присваивания. Название марки дано для учебной модели. Указать на одинаковую запись car.color в присваивании и при чтении, затем сопоставить её с двумя разными методами на предыдущем слайде.
-->

---

# Изменение скорости через методы

**Инкапсуляция** объединяет состояние и операции над ним в классе. Публичный интерфейс позволяет менять состояние по правилам класса. В `Car` со слайда 8 добавляются два метода.

<div class="listing" data-notes-class="Car"><div>

```python
    def go(self, increase: int) -> None:
        if increase > 0:
            self._speed += increase

    def brake(self, decrease: int) -> None:
        if decrease > 0:
            self._speed = max(
                0, self._speed - decrease
            )
```

</div><div>

```python
car = Car("Ferrari", "красный")
car.go(30)
car.brake(50)
print(car.speed)
```

<pre class="output">0</pre>

Функция `max` выбирает большее значение из `0` и `30 - 50`. Скорость остаётся неотрицательной.

</div></div>

<div class="gauges"><SpeedDial :step="0" /><i>→</i><SpeedDial :step="1" /><i>→</i><SpeedDial :step="2" /></div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Показать три показания спидометра одного экземпляра. До появления сеттера скорости на слайде 23 присваивание car.speed = -10 вызвало бы AttributeError, потому что у свойства есть только геттер. При прямой записи в car._speed правило обходится. Соглашение о доступе и реальная проверка значения выполняют разные задачи.
-->

---
layout: image-left
image: /pics/photo_2026-02-19_14-53-38.jpg
class: chapter flex flex-col items-center justify-center
---

# Наследование и полиморфизм


<!--
Две машины имеют марку, цвет и скорость. Для описания двигателя у электромобиля дополнительно требуется число моторов. Разделить данные экземпляра, общие данные класса и способ формирования строки.
-->

---

# Базовый класс и подкласс

**Наследование** позволяет определить новый класс на основе существующего. Новый класс называют **подклассом**, исходный класс называют **базовым**.

<div class="listing" data-notes-class="Car"><div>

В класс `Car` со слайдов 8 и 10 добавляются атрибут класса и метод.

```python
    engine_type = "не указан"

    def engine_info(self) -> str:
        return f"{self.brand}, {self.engine_type}"
```

</div><div>

Подкласс указывает тип двигателя и использует готовый метод.

```python
class GasolineCar(Car):
    engine_type = "бензиновый"

petrol = GasolineCar("Ferrari", "красный")
print(petrol.engine_info())
```

<pre class="output">Ferrari, бензиновый</pre>

</div></div>

<div class="lookups"><div><code>petrol.engine_info()</code><span>→</span><span>В GasolineCar метода нет</span><span>→</span><b>Car.engine_info</b></div></div>

Параметр `self` получает `petrol`. Поэтому `self.engine_type` берётся из `GasolineCar`.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Сначала добавить фрагмент слева в тело Car. Круглые скобки после GasolineCar указывают базовый класс. У GasolineCar нет собственного __init__, срабатывает Car.__init__. Атрибут класса engine_type общий для бензиновых машин. Для второй машины другого цвета достаточно создать ещё один экземпляр. Если нужна лишь подпись с типом двигателя, хватит обычного атрибута без новых классов. [Наследование](https://docs.python.org/3.14/tutorial/classes.html#inheritance).
-->

---

# Назначение super()

`super` в Python является встроенным **классом**. Вызов `super()` создаёт объект, через который поиск метода продолжается после текущего класса. В этой иерархии следующим идёт `Car`.

<div class="code-figure">

```python
class ElectricCar(Car):
    engine_type = "электрический"

    def __init__(self, brand: str, color: str,
                 motors: int) -> None:
        super().__init__(brand, color)
        self.motors = motors

    def engine_info(self) -> str:
        info = super().engine_info()
        return f"{info}, моторов {self.motors}"

electric = ElectricCar("Tesla", "бирюзовый", 2)
```

<StoryIcon kind="electric" caption="Tesla Roadster" />
</div>

Оба инициализатора заполняют **один экземпляр**. После общих полей добавляется `motors`.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
На рисунке Tesla Roadster. В brand хранится марка Tesla. Название модели в этом примере нужно только для подписи. Для примера выбрана [версия Roadster с двумя электромоторами](https://www.motortrend.com/news/first-look-2028-tesla-roadster-performance-thrust-rocket). Car определён на слайдах 8, 10 и 12. Сначала пройти строку super().__init__, затем вернуться к self.motors. При вызове super().engine_info() Python найдёт реализацию в Car с тем же self. В этом методе super() эквивалентен super(ElectricCar, self). В общем случае поиск идёт по порядку разрешения методов, поэтому выражение «создать объект родителя» неверно. [Встроенный класс super](https://docs.python.org/3.14/library/functions.html#super).
-->

---

# Наследование и доступ к атрибутам

Методы и свойства наследуются. В этом примере поля экземпляра создаёт `__init__`.

<CarHierarchy />

| В `ElectricCar` | Результат для `electric` со слайда 13 |
|---|---|
| `self.brand` | Унаследованный геттер из `Car` возвращает `"Tesla"`. |
| `self._speed` | Поле создано в `Car.__init__` и содержит 0. |
| `self.__brand` | Python ищет `_ElectricCar__brand`. Такого поля нет. |

Геттер `Car.brand` читает `self._Car__brand`. Через него марка доступна и в подклассе.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Дерево показывает классы. Поля экземпляра появляются при присваивании. Вызов Car.__init__ создал _Car__brand, _color и _speed в том же electric, а ElectricCar.__init__ добавил motors. Выражение self.__brand в методе ElectricCar обращалось бы к другому имени и вызвало бы AttributeError. Публичное свойство brand унаследовано независимо от этого преобразования. Для _speed имя не меняется. [Преобразование имён](https://docs.python.org/3.14/tutorial/classes.html#private-variables).
-->

---

# Выбор реализации метода

**Переопределение** задаёт в подклассе собственную реализацию унаследованного метода. У обеих машин со слайдов 12 и 13 метод `engine_info()` возвращает строку.

```python
for car in (petrol, electric):
    print(car.engine_info())
```

<div class="figures-row vehicle-pair">
<StoryIcon kind="car" paint="#ff0000" caption="GasolineCar → Car.engine_info" />
<StoryIcon kind="electric" caption="ElectricCar.engine_info → super().engine_info()" />
</div>

<pre class="output">Ferrari, бензиновый
Tesla, электрический, моторов 2</pre>

Если меняется только цвет, новый класс не нужен. У электромобиля меняется само правило составления строки. Его метод дополняет общее описание числом моторов.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
В обоих случаях первым проверяется класс экземпляра. Для petrol метод находится в Car. Для electric поиск останавливается в ElectricCar. Уже внутри метода super().engine_info() получает общую часть строки от Car. Для electric.brake(50) собственного метода нет, используется Car.brake. Как и с животными на слайде 4, текст цикла не зависит от числа реализаций.
-->

---

# Четыре принципа ООП

| Принцип | Определение | Пример |
|---|---|---|
| **Абстракция** | Выделение существенных для задачи свойств и операций объекта при исключении несущественных деталей. | Спидометр показывает скорость независимо от типа двигателя. |
| **Инкапсуляция** | Объединение данных и операций в классе с отделением публичного интерфейса от внутренней реализации. | Метод `brake` изменяет `_speed` с учётом нижней границы. |
| **Наследование** | Механизм определения класса на основе другого класса с возможностью использовать, расширять и переопределять его поведение. | Метод `brake` обе машины получают от `Car`. |
| **Полиморфизм** | Возможность работать с объектами разных типов через общий интерфейс. Реализация операции выбирается по типу объекта. | Для `car.engine_info()` вызывается метод `Car` или `ElectricCar`. |

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Общий интерфейс описывает доступные операции и ожидаемый результат. Здесь рассматривается полиморфизм при вызове методов. На слайде 4 он возможен у двух независимых классов, на слайде 15 он показан вместе с наследованием. Ещё раз отделить абстракцию, которая задаёт состав модели, от инкапсуляции, которая задаёт границу доступа.
-->

---
layout: image-left
image: /pics/photo_2026-02-19_14-53-38.jpg
class: chapter flex flex-col items-center justify-center
---

# Исключения и проверка данных


<!--
Перейти от ограничений модели к механизму, который позволяет сообщить о нарушении правила. Сначала float отклонит строку, затем класс сам отклонит неподходящее значение.
-->

---

# Чтение сообщения об ошибке

**Исключение** представляет собой объект, который сообщает о событии, прерывающем обычное выполнение программы. Если подходящего обработчика нет, программа останавливается и Python показывает стек вызовов (`traceback`).

```python
mass = float("12,5")
print(mass)
```

<pre class="output traceback">Traceback (most recent call last):
  File "mass.py", line 1, in &lt;module&gt;
    mass = float("12,5")
ValueError: could not convert string to float: '12,5'</pre>

<div class="lookups"><div><b>Последняя строка</b><span>→</span><span>Тип исключения</span><span>→</span><code>ValueError</code></div><div><b>Строка выше</b><span>→</span><span>Место ошибки</span><span>→</span><code>float("12,5")</code></div></div>

Для десятичной дроби `float` ожидает точку. До `print` выполнение не дошло.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Начать с последней строки. Затем указать имя файла и номер строки. В примере показан сокращённый вывод, способ выделения позиции зависит от версии и среды. Напомнить, что в ЛК-4 такое значение встречалось в строке из таблицы. [Исключения Python](https://docs.python.org/3.14/tutorial/errors.html#exceptions).
-->

---

# Обычный ход программы и обработка ошибки

В блок `try` помещают операцию, при которой возможно исключение. В этом примере блок `except ValueError` обрабатывает ошибку преобразования строки в число.

```python
text = "12,5"
try:
    mass = float(text)
    print(mass, "г")
except ValueError:
    print("Дробную часть отделите точкой")
print("Конец ввода")
```

<div class="routes">
<div><code>"12.5"</code><span>→</span><b>Преобразование успешно</b><span>→</span><span>12.5 г</span></div>
<div><code>"12,5"</code><span>→</span><b>ValueError</b><span>→</span><span>Дробную часть отделите точкой</span></div>
</div>

При `ValueError` Python пропускает остаток `try` и выполняет обработчик. В обоих случаях последней строкой будет «Конец ввода».

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Это два отдельных запуска с разным text. На пути с запятой print(mass, "г") пропускается. Обработчик печатает подсказку. Повторный ввод сам по себе не происходит. [Обработка исключений](https://docs.python.org/3.14/tutorial/errors.html#handling-exceptions).
-->

---

# Фрагмент иерархии исключений

Обработчик подходит для указанного класса исключений и **всех его подклассов**.

<ExceptionHierarchy />

| Выражение | Тип исключения | Подходящий обработчик |
|---|---|---|
| `int("два")` | `ValueError` | `except ValueError:` |
| `300 // 0` | `ZeroDivisionError` | `except ArithmeticError:` |
| `300 // "2"` | `TypeError` | `except TypeError:` |

`ZeroDivisionError` наследуется от `ArithmeticError`. Блок `except ValueError` эту ошибку не перехватит.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Начать с ошибки деления на ноль. Проследить путь вверх через ArithmeticError и Exception к BaseException. ValueError находится в другой части дерева. Обработчик Exception подходит всем трём примерам и слишком широк для отдельной ошибки ввода. [Иерархия встроенных исключений](https://docs.python.org/3.14/library/exceptions.html#exception-hierarchy).
-->

---

# Порядок выбора обработчика

За 300 секунд нужно подсчитать число полных интервалов. Шаг вводится в секундах. Блоки `except` проверяются сверху вниз до первого совпадения.

```python
for text in ("два", "0"):
    try:
        step = int(text)
        print(300 // step)
    except ValueError:
        print("Введите целое число")
    except ArithmeticError:
        print("Ошибка в расчёте")
```

<pre class="output">Введите целое число
Ошибка в расчёте</pre>

Строку `"два"` отклоняет `int`. Ноль успешно преобразуется в число. При делении возникает `ZeroDivisionError`, поэтому срабатывает обработчик его базового класса `ArithmeticError`.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
На слайде 20 видна причина выбора второго обработчика. Если программе нужна своя подсказка про ноль, except ZeroDivisionError следует поместить перед except ArithmeticError. В обратном порядке более общий класс перехватит исключение раньше. В прикладном коде лучше явно проверять шаг до расчёта. [Обработка исключений](https://docs.python.org/3.14/tutorial/errors.html#handling-exceptions).
-->

---

# Возбуждение исключения с помощью raise

Оператор `raise` возбуждает исключение. Выполнение функции прерывается, Python ищет подходящий обработчик. Шаг между замерами должен быть **больше нуля**.

```python
def read_step(text: str) -> int:
    seconds = int(text)
    if seconds <= 0:
        raise ValueError("Шаг должен быть больше нуля")
    return seconds
```

| Ввод | Что происходит | Чем заканчивается вызов |
|---|---|---|
| `"120"` | Условие ложно | `return` возвращает число 120 |
| `"0"` или `"-5"` | Условие истинно | `raise` возбуждает `ValueError` |
| `"два"` | Преобразование не удалось | `int` возбуждает `ValueError` |

Аннотация `-> int` описывает результат при обычном возврате. Знак `|` объединяет типы. Запись `-> int | ValueError` означала бы **возврат** числа или объекта исключения.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Знак | в аннотации объединяет допустимые типы результата. При raise вызывающий код не получает результата. Возможные исключения описывают в строке документации функции. Аннотация NoReturn или Never подходит для функции, которая вообще не возвращает управление обычным образом. read_step может вернуть число, поэтому здесь нужен int. [Аннотации типов](https://typing.python.org/en/latest/spec/special-types.html#noreturn), [оператор raise](https://docs.python.org/3.14/reference/simple_stmts.html#the-raise-statement).
-->

---

# Проверка скорости в сеттере

В `Car` к геттеру `speed` со слайда 8 добавляется сеттер. `as error` даёт имя объекту исключения.

```python
    @speed.setter
    def speed(self, value: int) -> None:
        if value < 0:
            raise ValueError("Скорость не может быть отрицательной")
        self._speed = value
```

<div class="listing validation" data-notes-class="Car"><div>

```python
car = Car("Ferrari", "красный")
car.go(30)
try:
    car.speed = -150
except ValueError as error:
    print(error)
print(car.speed)
```

</div><div>

<span class="slides-only">Вывод программы</span>

<pre class="output">Скорость не может быть отрицательной
30</pre>

</div></div>

<div class="state-path"><div><small>До записи</small><b>30 км/ч</b></div><i aria-hidden="true">→</i><div><small>Попытка задать −150 км/ч</small><b>raise ValueError</b></div><i aria-hidden="true">→</i><div><small>После обработки</small><b>30 км/ч</b></div></div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Аннотация -> None показывает результат при успешном завершении сеттера. При ошибке управление сразу переходит к except. Сеттер размещается в классе после геттера speed. Экземпляр создаётся после дополнения класса. Проверка идёт первой. Если записать в поле до raise, обработчик сам не восстановит прежнее значение.
-->

---
layout: image-left
image: /pics/photo_2026-02-19_14-53-38.jpg
class: chapter flex flex-col items-center justify-center
---

# Перегрузка операторов

Один знак и разные операции

<div class="op-intro"><div><code>3 + 2</code><span>→</span><b>5</b></div><div><code>"3" + "2"</code><span>→</span><b>"32"</b></div><div><code>[3] + [2]</code><span>→</span><b>[3, 2]</b></div></div>

<!--
Знак один и тот же. Для целых чисел получается сумма, для строк и списков соединяются две последовательности. Прежде чем реализовать собственную операцию, нужно определить данные, которые будет хранить объект.
-->

---

# Интервал времени как объект

Интервал хранит длительность в секундах. Метод `__str__` готовит строку для `print`.

```python
class Interval:
    def __init__(self, seconds: int) -> None:
        self.seconds = seconds

    def __str__(self) -> str:
        sign = "-" if self.seconds < 0 else ""
        seconds = abs(self.seconds)
        return f"{sign}{seconds // 60} мин {seconds % 60} с"

a = Interval(180)
b = Interval(120)
print(Interval(375))
```

<pre class="output">6 мин 15 с</pre>

Частное `375 // 60` даёт 6 полных минут, остаток `375 % 60` даёт 15 секунд. Для сдвига назад метод сохраняет знак отдельно и разбирает модуль числа.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
В вычислениях удобно иметь одну единицу времени, а при выводе нужны минуты и секунды. В дальнейших примерах a и b хранят 180 и 120 секунд. Все новые методы дописываются в класс до строк создания экземпляров.
-->

---

# Сложение двух интервалов

**Перегрузка оператора** задаёт смысл операции для объектов своего класса. В выражении `a + b` объекты `a` и `b` называют **операндами**. В `Interval` со слайда 25 добавляется метод `__add__`.

```python
    def __add__(self, other: "Interval") -> "Interval":
        return Interval(self.seconds + other.seconds)
```

```python
total = a + b
print(total)
```

<div class="sum-path">
<div><small>self получает a</small><b>180 с</b></div><i>+</i>
<div><small>other получает b</small><b>120 с</b></div><i>→</i>
<div><small>Новый объект total</small><b>Interval(300)</b></div>
</div>

<pre class="output">5 мин 0 с</pre>

Кавычки позволяют сослаться на `Interval` внутри его определения. Метод возвращает новый интервал. Значения `a` и `b` сохраняются.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Переопределение на слайде 15 заменяет метод базового класса. Перегрузка определяет, что означает операция над объектами. Показать, что в теле метода складываются целые числа. Конструктор превращает результат сложения в объект. Первая версия рассчитана на два интервала. Следующий слайд заменяет этот метод версией с проверкой.
-->

---

# Типы операндов и аннотации

В Python 3.12 и 3.13 при определении класса его имя ещё недоступно. Первая из двух директив сохраняет аннотации как строки и позволяет писать `Interval` без кавычек.

```python
from __future__ import annotations
from types import NotImplementedType
```

Обе строки ставят в начале файла. В Python 3.14 аннотации вычисляются позже, поэтому первый импорт можно опустить. `NotImplementedType` обозначает тип значения `NotImplemented`.

```python
    def __add__(self, other: Interval) -> Interval | NotImplementedType:
        if not isinstance(other, Interval):
            return NotImplemented
        return Interval(self.seconds + other.seconds)
```

`isinstance()` проверяет принадлежность к `Interval` или его подклассу. Для `a + 2` метод возвращает `NotImplemented`. Python пробует метод правого операнда. Если оба типа не поддерживают операцию, возникает `TypeError`.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Этот метод заменяет версию со слайда 26. Вторая строка даёт имя NotImplementedType типу специального значения NotImplemented. Здесь метод действительно возвращает объект, поэтому тип включён в аннотацию через |. На слайде 22 raise прерывал выполнение. В Python 3.14 при отсутствии импорта работает отложенное вычисление, при наличии импорта аннотации остаются строками. [Аннотации в Python 3.14](https://docs.python.org/3.14/whatsnew/3.14.html#pep-649-pep-749-deferred-evaluation-of-annotations), [числовые операции](https://docs.python.org/3.14/reference/datamodel.html#emulating-numeric-types).
-->

---

# Умножение в двух порядках

Интервал `b` длится 120 с. Три таких интервала занимают 360 с. В класс `Interval` добавляются два метода.

```python
    def __mul__(self, factor: int) -> Interval | NotImplementedType:
        if not isinstance(factor, int):
            return NotImplemented
        return Interval(self.seconds * factor)

    def __rmul__(self, factor: int) -> Interval | NotImplementedType:
        return self.__mul__(factor)
```

<div class="lookups"><div><code>b * 3</code><span>→</span><span>Interval.__mul__</span><span>→</span><b>Interval(360)</b></div><div><code>3 * b</code><span>→</span><span>Interval.__rmul__</span><span>→</span><b>Interval(360)</b></div></div>

Для `3 * b` тип `int` не поддерживает такую пару. Python обращается к отражённому методу `__rmul__` правого операнда. Тот использует уже написанный `__mul__`.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
В обоих вызовах self обозначает интервал, factor равен трём. Продемонстрировать, где именно выполняется умножение секунд на целое число.
-->

---

# Полные интервалы и остаток времени

В 300 секундах дважды помещается шаг в 120 секунд. До конца остаётся 60 секунд.

<div class="cycle-window"><span>120 с</span><span>120 с</span><span>60 с</span></div>

```python
    def __floordiv__(self, other: Interval) -> int | NotImplementedType:
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds // other.seconds

    def __mod__(self, other: Interval) -> Interval | NotImplementedType:
        if not isinstance(other, Interval):
            return NotImplemented
        return Interval(self.seconds % other.seconds)
```

В классе `Interval` выражение `total // b` даёт число полных шагов `2`. Выражение `total % b` возвращает `Interval(60)`. Длительность шага должна быть положительной.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
В первом методе возвращается int, во втором создаётся новый интервал. Проверить сумму отрезков по шкале. total и b получены на слайдах 25 и 26.
-->

---

# Сравнение и деление интервалов

Сравнение длительностей даёт логическое значение, а их отношение показывает, во сколько раз одна длительность больше другой.

```python
    def __truediv__(self, other: Interval) -> float | NotImplementedType:
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds / other.seconds

    def __lt__(self, other: Interval) -> bool | NotImplementedType:
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds < other.seconds
```

```python
print(a / b, b < a)
```

<pre class="output">1.5 True</pre>

Для интервалов со слайда 25 отношение равно 180 с / 120 с = 1,5. Единицы сокращаются. Сравнение истинно, поскольку 120 меньше 180.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Это ещё два метода класса Interval. Сопоставить типы результатов для /, // и %. Для положительных длительностей / даёт число, // даёт число полных шагов, % даёт оставшееся время. [Операции сравнения](https://docs.python.org/3.14/reference/datamodel.html#object.__lt__).
-->

---

# Операторы и специальные методы

| Запись | Методы в том же порядке |
|---|---|
| `+`, `-`, `*`, `/` | `__add__`, `__sub__`, `__mul__`, `__truediv__` |
| `//`, `%`, `**`, `@` | `__floordiv__`, `__mod__`, `__pow__`, `__matmul__` |
| `+a`, `-a`, `abs(a)` | `__pos__`, `__neg__`, `__abs__` |
| `==`, `!=`, `<`, `<=`, `>`, `>=` | `__eq__`, `__ne__`, `__lt__`, `__le__`, `__gt__`, `__ge__` |
| `k * a` (число слева), `a += b` | `__rmul__` у `a`, `__iadd__` |
| `a[i]`, `a[i] = x`, `del a[i]` | `__getitem__`, `__setitem__`, `__delitem__` |
| `x in a`, `len(a)`, `str(a)` | `__contains__`, `__len__`, `__str__` |

Отдельного метода для `is` нет. Приоритет операторов задаёт язык. <span class="slides-only"><a :href="'./examples/operators.pdf'" target="_blank" rel="noopener">В справочнике</a></span><a class="konspekt" :href="'../../lec-12/examples/operator_examples.py'" download>В файле с примерами на Python</a> приведены определения классов и реализации, включая побитовые операции.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Ориентир для самостоятельной работы. Найти в таблице две формы минуса и связать число операндов с сигнатурой. Примеры методов помещены в приложение. Сравнение == относится к значениям, is проверяет тождество объектов.
-->

---
layout: image-left
image: /pics/photo_2026-02-19_14-53-38.jpg
class: chapter flex flex-col items-center justify-center
---

# Расписание измерений

Вода остывает 5 минут. Термометр записывает температуру в начале опыта и затем каждые 2 минуты.

<!--
Сначала проговорить правило включения границы. Если замер точно попал на момент окончания, показание учитывается. Остаток времени после последнего замера может быть равен нулю.
-->

---

# Класс для расчёта расписания

<span class="slides-only">Справа продолжается класс `Interval`. </span>Для расписания нужны `*`, `//` и `%`.

<div class="listing"><div>

```python
from __future__ import annotations
from types import NotImplementedType

class Interval:
    def __init__(self, seconds: int) -> None:
        self.seconds = seconds

    def __str__(self) -> str:
        sign = "-" if self.seconds < 0 else ""
        s = abs(self.seconds)
        return f"{sign}{s // 60} мин {s % 60} с"

    def __mul__(
        self, factor: int
    ) -> Interval | NotImplementedType:
        if not isinstance(factor, int):
            return NotImplemented
        return Interval(self.seconds * factor)
```

</div><div>

```python
    def __floordiv__(
        self, other: Interval
    ) -> int | NotImplementedType:
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds // other.seconds

    def __mod__(
        self, other: Interval
    ) -> Interval | NotImplementedType:
        if not isinstance(other, Interval):
            return NotImplemented
        return Interval(
            self.seconds % other.seconds
        )
```

</div></div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Показать класс одним блоком от импортов до последнего return. Это самодостаточная расчётная версия. Полный Interval со всеми дополнительными операциями доступен в operator_examples.py. В правой колонке отступы продолжают тело класса.
-->

---

# Три измерения за пять минут

Длительность опыта равна 300 с, шаг равен 120 с. Функция `read_step` приведена на слайде 22, класс `Interval` на слайде 33.

<MeasurementTimeline :step="120" />

<div class="listing schedule"><div>

```python
duration = Interval(300)
step = Interval(read_step("120"))
count = duration // step + 1
for i in range(count):
    print(step * i)
print("До конца опыта", duration % step)
```

</div><div>

<pre class="output">0 мин 0 с
2 мин 0 с
4 мин 0 с
До конца опыта 1 мин 0 с</pre>

</div></div>

В 300 с помещаются два полных шага. Начальный замер даёт ещё одно показание. Остаток `300 % 120` равен 60 с. Следующий замер вышел бы за пределы опыта.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Провести по точкам 0, 120 и 240 с. Сопоставить каждую строку вывода с точкой на схеме. Нулевой множитель даёт первое показание, count имеет тип int, а step и остаток имеют тип Interval. До следующего замера в момент 360 с опыт не продлится.
-->

---

# Если шаг измерений изменился

Опыт со слайда 34 длится 300 с. При шаге 100 с четвёртый замер совпадает с концом опыта.

<MeasurementTimeline :step="100" />

```python
for text in ("100", "0"):
    try:
        step = Interval(read_step(text))
        print("Число замеров", duration // step + 1)
    except ValueError as error:
        print(error)
```

<pre class="output">Число замеров 4
Шаг должен быть больше нуля</pre>

Нулевой остаток допустим. Нулевой шаг `read_step` отклоняет, чтобы избежать деления на ноль.

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Взять duration со слайда 34. Различать остаток 0 с и шаг 0 с, который привёл бы к делению на ноль. Первый расчёт включает момент 300 с. Во втором проходе ошибка возникает ещё до присваивания step. Для любой новой длительности нужны те же методы. В обработчике расчёт пропускается.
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

<br>

# Благодарю за внимание!


<!--
В PDF три программы доступны как вложения. В панели закладок есть шесть разделов и справочник. Ссылка на справочник ведёт к приложению. Пример смешения и обычного делителя вынесен в дополнительные материалы.
-->
