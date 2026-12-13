"""Расписание измерений и примеры перегрузки операторов из ЛК-12."""

from __future__ import annotations

from types import NotImplementedType


def read_step(text: str) -> int:
    """Возвращает положительный шаг измерений в секундах."""
    seconds = int(text)
    if seconds <= 0:
        raise ValueError("Шаг должен быть больше нуля")
    return seconds


class Interval:
    """Знаковый интервал времени в целых секундах."""

    def __init__(self, seconds: int) -> None:
        """Сохраняет число секунд."""
        self.seconds = seconds

    def __str__(self) -> str:
        """Печатает знак, минуты и оставшиеся секунды."""
        sign = "-" if self.seconds < 0 else ""
        seconds = abs(self.seconds)
        return f"{sign}{seconds // 60} мин {seconds % 60} с"

    def __mul__(self, factor: int) -> Interval | NotImplementedType:
        """Умножает интервал на целое число."""
        if not isinstance(factor, int):
            return NotImplemented
        return Interval(self.seconds * factor)

    def __rmul__(self, factor: int) -> Interval | NotImplementedType:
        """Поддерживает целый множитель слева."""
        return self.__mul__(factor)

    def __add__(self, other: Interval) -> Interval | NotImplementedType:
        """Складывает интервалы."""
        if not isinstance(other, Interval):
            return NotImplemented
        return Interval(self.seconds + other.seconds)

    def __sub__(self, other: Interval) -> Interval | NotImplementedType:
        """Вычитает интервалы."""
        if not isinstance(other, Interval):
            return NotImplemented
        return Interval(self.seconds - other.seconds)

    def __truediv__(self, other: Interval) -> float | NotImplementedType:
        """Возвращает отношение длительностей."""
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds / other.seconds

    def __floordiv__(self, other: Interval) -> int | NotImplementedType:
        """Считает целые интервалы длины other."""
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds // other.seconds

    def __mod__(self, other: Interval) -> Interval | NotImplementedType:
        """Возвращает оставшийся интервал."""
        if not isinstance(other, Interval):
            return NotImplemented
        return Interval(self.seconds % other.seconds)

    def __eq__(self, other: object) -> bool | NotImplementedType:
        """Сравнивает длительности."""
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds == other.seconds

    def __ne__(self, other: object) -> bool | NotImplementedType:
        """Сравнивает длительности."""
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds != other.seconds

    def __lt__(self, other: Interval) -> bool | NotImplementedType:
        """Сравнивает длительности."""
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds < other.seconds

    def __le__(self, other: Interval) -> bool | NotImplementedType:
        """Сравнивает длительности."""
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds <= other.seconds

    def __gt__(self, other: Interval) -> bool | NotImplementedType:
        """Сравнивает длительности."""
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds > other.seconds

    def __ge__(self, other: Interval) -> bool | NotImplementedType:
        """Сравнивает длительности."""
        if not isinstance(other, Interval):
            return NotImplemented
        return self.seconds >= other.seconds

    def __pos__(self) -> Interval:
        """Возвращает копию интервала."""
        return Interval(+self.seconds)

    def __neg__(self) -> Interval:
        """Меняет направление отсчёта."""
        return Interval(-self.seconds)

    def __abs__(self) -> Interval:
        """Возвращает модуль интервала."""
        return Interval(abs(self.seconds))


class Ratio:
    """Безразмерный коэффициент."""

    def __init__(self, value: float) -> None:
        """Сохраняет значение коэффициента."""
        self.value = value

    def __pow__(self, power: object) -> Ratio | NotImplementedType:
        """Возводит коэффициент в целую степень."""
        if not isinstance(power, int):
            return NotImplemented
        return Ratio(self.value ** power)


class Vector:
    """Пара координат вектора на плоскости."""

    def __init__(self, x: float, y: float) -> None:
        """Сохраняет координаты."""
        self.x, self.y = x, y

    def __matmul__(self, other: object) -> float | NotImplementedType:
        """Вычисляет скалярное произведение двух векторов."""
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x * other.x + self.y * other.y


class Mask:
    """Четыре двоичных признака состояния прибора."""

    def __init__(self, bits: int) -> None:
        """Сохраняет только четыре младших бита."""
        self.bits = bits & 0b1111

    def __and__(self, other: object) -> Mask | NotImplementedType:
        """Обрабатывает признаки двух масок."""
        if not isinstance(other, Mask):
            return NotImplemented
        return Mask(self.bits & other.bits)

    def __or__(self, other: object) -> Mask | NotImplementedType:
        """Обрабатывает признаки двух масок."""
        if not isinstance(other, Mask):
            return NotImplemented
        return Mask(self.bits | other.bits)

    def __xor__(self, other: object) -> Mask | NotImplementedType:
        """Обрабатывает признаки двух масок."""
        if not isinstance(other, Mask):
            return NotImplemented
        return Mask(self.bits ^ other.bits)

    def __invert__(self) -> Mask:
        """Инвертирует четыре бита."""
        return Mask(~self.bits)

    def __lshift__(self, places: object) -> Mask | NotImplementedType:
        """Сдвигает биты влево."""
        if not isinstance(places, int):
            return NotImplemented
        return Mask(self.bits << places)

    def __rshift__(self, places: object) -> Mask | NotImplementedType:
        """Сдвигает биты вправо."""
        if not isinstance(places, int):
            return NotImplemented
        return Mask(self.bits >> places)


class Series:
    """Упорядоченная серия показаний одного прибора."""

    def __init__(self, values: list[float]) -> None:
        """Копирует показания."""
        self.values = values.copy()

    def __getitem__(self, index: int) -> float:
        """Возвращает показание по номеру."""
        return self.values[index]

    def __setitem__(self, index: int, value: float) -> None:
        """Заменяет показание."""
        self.values[index] = value

    def __delitem__(self, index: int) -> None:
        """Удаляет показание."""
        del self.values[index]

    def __contains__(self, value: object) -> bool:
        """Проверяет наличие значения."""
        return value in self.values

    def __len__(self) -> int:
        """Возвращает число показаний."""
        return len(self.values)

    def __iadd__(self, other: object) -> Series | NotImplementedType:
        """Дописывает показания в существующую серию."""
        if not isinstance(other, Series):
            return NotImplemented
        self.values.extend(other.values)
        return self


if __name__ == "__main__":
    duration = Interval(300)
    step = Interval(read_step("120"))
    count = duration // step + 1
    for i in range(count):
        print(step * i)
    print("До конца опыта", duration % step)

    for text in ("100", "0"):
        try:
            step = Interval(read_step(text))
            print("Число замеров", duration // step + 1)
        except ValueError as error:
            print(error)

    a, b = Interval(5), Interval(2)
    assert (a + b).seconds == 7 and (a - b).seconds == 3
    assert (a / b, a // b, (a % b).seconds) == (2.5, 2, 1)
    assert ((+a).seconds, (-a).seconds, abs(-a).seconds) == (5, -5, 5)
    assert (a == b, a != b, a < b, a <= b, a > b, a >= b) == (
        False, True, False, False, True, True)
    assert (Ratio(1.5) ** 2).value == 2.25
    u, v = Vector(1, 2), Vector(3, 4)
    assert u @ v == 11
    a, b = Mask(6), Mask(3)
    assert ((a & b).bits, (a | b).bits, (a ^ b).bits) == (2, 7, 5)
    assert ((~a).bits, (a << 1).bits, (a >> 1).bits) == (9, 12, 3)
    s = Series([10, 20])
    assert len(s) == 2 and s[0] == 10 and 20 in s
    s[0] = 12
    assert s.values == [12, 20]
    del s[0]
    assert s.values == [20]
    s = Series([10, 20])
    same = s
    s += Series([30])
    assert s is same and same.values == [10, 20, 30]
    print("Все примеры выполнены.")
