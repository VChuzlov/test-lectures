"""Смешение двух материальных потоков и деление смеси пополам. Расходы указаны в кг/ч. Ключи обозначают вещества."""

from __future__ import annotations

from math import isfinite
from types import NotImplementedType


def copy_rates(values: dict[str, float]) -> dict[str, float]:
    """Проверяет компонентные расходы до замены состояния потока."""
    result = {}
    for name, value in values.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Требуется обозначение компонента")
        if not isfinite(value) or value < 0:
            raise ValueError("Расход должен быть конечным и неотрицательным")
        result[name] = float(value)
    return result


class Flow:
    """Поток с произвольным набором компонентов и неотрицательными расходами."""

    def __init__(self, rates: dict[str, float]) -> None:
        """Принимает словарь компонентных расходов в кг/ч."""
        self._rates = copy_rates(rates)

    @property
    def rates(self) -> dict[str, float]:
        """Возвращает независимую копию текущих расходов."""
        return self._rates.copy()

    @rates.setter
    def rates(self, values: dict[str, float]) -> None:
        """Полностью заменяет состав, сохраняя собственную копию словаря."""
        self._rates = copy_rates(values)

    def rate(self, component: str) -> float:
        """Возвращает расход в кг/ч. Для отсутствующего компонента он равен нулю."""
        return self._rates.get(component, 0.0)

    def total(self) -> float:
        """Возвращает сумму расходов всех компонентов, кг/ч."""
        return sum(self._rates.values(), 0.0)

    def __add__(self, other: Flow) -> Flow | NotImplementedType:
        """Складывает расходы одноимённых веществ и создаёт поток смеси."""
        if not isinstance(other, Flow):
            return NotImplemented
        mixed = self.rates
        for name, rate in other._rates.items():
            mixed[name] = self.rate(name) + rate
        return Flow(mixed)

    def __sub__(self, other: Flow) -> Flow | NotImplementedType:
        """Возвращает остаток при допустимом отборе по каждому компоненту."""
        if not isinstance(other, Flow):
            return NotImplemented
        names = self._rates.keys() | other._rates.keys()
        return Flow({name: self.rate(name) - other.rate(name) for name in names})

    def __mul__(self, factor: float) -> Flow | NotImplementedType:
        """Масштабирует расходы на неотрицательный числовой коэффициент."""
        if not isinstance(factor, (int, float)):
            return NotImplemented
        rates = {name: value * factor for name, value in self._rates.items()}
        return Flow(rates)

    def __rmul__(self, factor: float) -> Flow | NotImplementedType:
        """Обрабатывает запись с коэффициентом слева."""
        return self.__mul__(factor)


def split_half(feed: Flow) -> tuple[Flow, Flow]:
    """Делит расход каждого вещества поровну между двумя выходами."""
    return feed * 0.5, feed * 0.5


if __name__ == "__main__":
    a = Flow({"N2": 30, "Ar": 10})
    b = Flow({"N2": 10, "Ar": 10})
    c = a + b
    d, e = split_half(c)
    for name in c.rates:
        print(name, c.rate(name), d.rate(name), e.rate(name))
        assert c.rate(name) == d.rate(name) + e.rate(name)
