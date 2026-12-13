"""Примеры к лекции 12. Классы, наследование и обработка исключений."""


class Cat:
    def sleep(self) -> str:
        return "Кот свернулся в клубок"


class Parrot:
    def sleep(self) -> str:
        return "Попугай закрыл глаза"


class Car:
    engine_type = "не указан"

    def __init__(self, brand: str, color: str) -> None:
        self.__brand = brand
        self.color = color
        self._speed = 0

    @property
    def brand(self) -> str:
        return self.__brand

    @property
    def speed(self) -> int:
        return self._speed

    @property
    def color(self) -> str:
        return self._color

    @color.setter
    def color(self, value: str) -> None:
        self._color = value.strip().lower()

    @speed.setter
    def speed(self, value: int) -> None:
        if value < 0:
            raise ValueError("Скорость не может быть отрицательной")
        self._speed = value

    def go(self, increase: int) -> None:
        if increase > 0:
            self._speed += increase

    def brake(self, decrease: int) -> None:
        if decrease > 0:
            self._speed = max(0, self._speed - decrease)

    def engine_info(self) -> str:
        return f"{self.brand}, {self.engine_type}"


class GasolineCar(Car):
    engine_type = "бензиновый"


class ElectricCar(Car):
    engine_type = "электрический"

    def __init__(self, brand: str, color: str, motors: int) -> None:
        super().__init__(brand, color)
        self.motors = motors

    def engine_info(self) -> str:
        info = super().engine_info()
        return f"{info}, моторов {self.motors}"


def read_step(text: str) -> int:
    """Возвращает шаг в секундах. При неверном вводе возбуждает ValueError."""
    seconds = int(text)
    if seconds <= 0:
        raise ValueError("Шаг должен быть больше нуля")
    return seconds


if __name__ == "__main__":
    cat = Cat()
    bird = Parrot()
    for pet in (bird, cat):
        print(pet.sleep())

    car = Car("Ferrari", "красный")
    car.color = "  СИНИЙ  "
    print(car.brand, car.color)

    car.go(30)
    car.brake(50)
    print(car.speed)

    petrol = GasolineCar("Ferrari", "красный")
    electric = ElectricCar("Tesla", "бирюзовый", 2)  # Tesla Roadster
    for car in (petrol, electric):
        print(car.engine_info())

    text = "12,5"
    try:
        mass = float(text)
        print(mass, "г")
    except ValueError:
        print("Дробную часть отделите точкой")
    print("Конец ввода")

    for text in ("два", "0"):
        try:
            step = int(text)
            print(300 // step)
        except ValueError:
            print("Введите целое число")
        except ArithmeticError:
            print("Ошибка в расчёте")

    car = Car("Ferrari", "красный")
    car.go(30)
    try:
        car.speed = -150
    except ValueError as error:
        print(error)
    print(car.speed)
