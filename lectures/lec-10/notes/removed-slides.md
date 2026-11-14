# Лекция 10: слайды, снятые 13.11.2026

Возврат к задаче, «Данные изменились» и «Частые ошибки» сняты: преподаватель разрешил не делать их в каждой лекции. Текст сохранён для возврата: вставить в `slides.md` перед сводкой (первые два) и после неё (третий), разделяя строками `---`.

# Возврат к задаче: показания приборов в СИ

<div class="cols-wide">

<div class="code-sm code-tight">

```python
from collections.abc import Callable

def celsius_to_kelvin(t: float) -> float:
    return t + 273.15

def fahrenheit_to_kelvin(t: float) -> float:
    return (t - 32) * 5 / 9 + 273.15

def make_converter(factor: float) -> Callable[[float], float]:

    def convert(value: float) -> float:
        return value * factor

    return convert

TO_SI = {'C': celsius_to_kelvin, 'F': fahrenheit_to_kelvin,
         'K': lambda t: t, 'кПа': make_converter(1000),
         'атм': make_converter(101325)}

def to_si(value: float, unit: str) -> float:
    """Показание прибора в единицах СИ: K или Па."""
    return TO_SI[unit](value)

log = [(25, 'C'), (77, 'F'), (101.325, 'кПа'), (2, 'атм')]
for value, unit in log:
    print(value, unit, '->', round(to_si(value, unit), 2))
```

</div>

<div>

<pre class="output">25 C -> 298.15
77 F -> 298.15
101.325 кПа -> 101325.0
2 атм -> 202650</pre>

- Задача со слайда 2 в общем виде: показания термометров и манометров из журнала переводятся в единицы СИ одной функцией `to_si()`.
- В таблице `TO_SI` -- функции из `def` (слайд 3), `lambda` и замыкания `make_converter()` (слайд 13). Вызываются они одинаково: `TO_SI[unit](value)`.
- Программа собрана из разобранного: новых приёмов нет.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

<!--
Строки документации у celsius_to_kelvin() и fahrenheit_to_kelvin() опущены ради места: функции те же, что на слайде 3.
-->

---

# Данные изменились: давление в мм рт. ст.

<div class="cols-wide">

<div>

```python
# продолжение программы со слайда 31
TO_SI['мм рт. ст.'] = make_converter(101325 / 760)

readings = [(760, 'мм рт. ст.'), (750, 'мм рт. ст.')]
for value, unit in readings:
    print(value, unit, '->', round(to_si(value, unit), 2))
```

<pre class="output">760 мм рт. ст. -> 101325.0
750 мм рт. ст. -> 99991.78</pre>

</div>

<div>

- Барометр показывает давление в миллиметрах ртутного столба. Нормальное атмосферное давление -- 760 мм рт. ст. = 101 325 Па, поэтому множитель равен 101325 / 760.
- Для новой единицы достаточно одной строки: функция перевода создаётся вызовом `make_converter()` и добавляется в таблицу.
- Функция `to_si()` и прежние записи таблицы не изменились. С цепочкой `if` в теле `to_si()` новая единица потребовала бы изменить саму функцию.

</div>

</div>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>

---

# Частые ошибки

<ol class="steps">
<li><b>Повторный перебор объекта <code>map</code>, <code>filter</code> или генератора:</b> второй раз значений нет. Результат, нужный несколько раз, сохраняют в список.</li>
<li><b>Вызов вместо функции:</b> <code>map(celsius_to_kelvin(), temps)</code> – <code>TypeError: celsius_to_kelvin() missing 1 required positional argument: 't'</code>. Функцию передают без скобок.</li>
<li><b><code>Callable</code> без импорта</b> (Python 3.12 и 3.13): <code>NameError: name 'Callable' is not defined. Did you mean: 'callable'?</code></li>
<li><b>Присваивание во вложенной функции без <code>nonlocal</code>:</b> <code>UnboundLocalError</code>.</li>
<li><b>Рекурсия без базового случая</b> или с недостижимым базовым случаем: <code>RecursionError</code>.</li>
<li><b>Обёртка без <code>return</code>:</b> <code>func(*args, **kwargs)</code> без <code>return</code> – декорированная функция возвращает <code>None</code>.</li>
<li><b>Декоратор без <code>@wraps(func)</code>:</b> справка показывает <code>wrapper</code> вместо функции.</li>
<li><b><code>@cache</code> и список в аргументах:</b> <code>TypeError: unhashable type: 'list'</code>.</li>
<li><b><code>next()</code> для исчерпанного генератора:</b> <code>StopIteration</code>.</li>
</ol>

<div class="slide-no">Слайд {{ $nav.currentPage }} / {{ $nav.total }}</div>
