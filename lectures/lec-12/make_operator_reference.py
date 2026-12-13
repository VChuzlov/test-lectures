"""Собирает печатный справочник из методов в public/examples. Требуется ReportLab."""

import ast
from pathlib import Path
from textwrap import dedent

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


EXAMPLES = Path(__file__).resolve().parent / "public" / "examples"
WIDTH, HEIGHT = landscape(A4)
GREEN = colors.HexColor("#146542")
INK = colors.HexColor("#182720")
MUTED = colors.HexColor("#4b6156")


def load_fonts() -> None:
    """Подбирает шрифты с кириллицей и моноширинный шрифт."""
    for family, windows, linux in [
        ("Body", "segoeui.ttf", "DejaVuSans.ttf"),
        ("Bold", "segoeuib.ttf", "DejaVuSans-Bold.ttf"),
        ("Code", "consola.ttf", "DejaVuSansMono.ttf"),
    ]:
        candidates = [Path("C:/Windows/Fonts") / windows,
                      Path("/usr/share/fonts/truetype/dejavu") / linux]
        path = next(p for p in candidates if p.is_file())
        pdfmetrics.registerFont(TTFont(family, str(path)))


def read_methods() -> dict[tuple[str, str], list[str]]:
    """Извлекает заголовок и исполняемые строки каждого метода прямо из исходника."""
    methods = {}
    for file in ("flow_model.py", "operator_examples.py"):
        source = (EXAMPLES / file).read_text(encoding="utf-8")
        lines = source.splitlines()
        for cls in ast.parse(source).body:
            if not isinstance(cls, ast.ClassDef):
                continue
            for fn in cls.body:
                if isinstance(fn, ast.FunctionDef):
                    code = [lines[fn.lineno - 1], *lines[fn.body[0].end_lineno:fn.end_lineno]]
                    methods[cls.name, fn.name] = dedent("\n".join(code)).splitlines()
    return methods


# Каждая проверка в левой колонке начинается с исходных данных своей страницы.
PAGES = [
    ("Арифметика материальных потоков",
     'a = Flow({"N2": 30, "Ar": 10}), b = Flow({"He": 8}), d = Flow({"N2": 10}). Для вычитания сначала получить c = a + b.',
     [("Flow", "__add__", "c = a + b", "N2 30, Ar 10, He 8"),
      ("Flow", "__sub__", "c - d", "N2 20, Ar 10, He 8"),
      ("Flow", "__mul__", "a * 0.5", "N2 15, Ar 5"),
      ("Flow", "__rmul__", "0.5 * a", "N2 15, Ar 5")]),
    ("Арифметика длительностей",
     "a = Interval(5), b = Interval(2). Поле seconds хранит целое число секунд. Отношение двух длительностей безразмерно.",
     [("Interval", "__add__", "a + b", "Interval(7)"), ("Interval", "__sub__", "a - b", "Interval(3)"),
      ("Interval", "__truediv__", "a / b", "2.5"), ("Interval", "__floordiv__", "a // b", "2"),
      ("Interval", "__mod__", "a % b", "Interval(1)")]),
    ("Умножение и вывод времени",
     "step = Interval(120). Оба порядка умножения дают один и тот же интервал. Метод __str__ готовит строку для печати.",
     [("Interval", "__mul__", "step * 3", "Interval(360)"),
      ("Interval", "__rmul__", "3 * step", "Interval(360)"),
      ("Interval", "__str__", "str(step)", "2 мин 0 с")]),
    ("Шесть операций сравнения",
     "a = Interval(5), b = Interval(2). Во всех шести сравнениях класс сопоставляет число секунд.",
     [("Interval", "__eq__", "a == b", "False"), ("Interval", "__ne__", "a != b", "True"),
      ("Interval", "__lt__", "a < b", "False"), ("Interval", "__le__", "a <= b", "False"),
      ("Interval", "__gt__", "a > b", "True"), ("Interval", "__ge__", "a >= b", "True")]),
    ("Унарные операции, степень, произведение",
     "a = Interval(5). У Ratio значение безразмерно. Для векторов u = Vector(1, 2) и v = Vector(3, 4).",
     [("Interval", "__pos__", "+a", "Interval(5)"), ("Interval", "__neg__", "-a", "Interval(-5)"),
      ("Interval", "__abs__", "abs(-a)", "Interval(5)"), ("Ratio", "__pow__", "Ratio(1.5) ** 2", "Ratio(2.25)"),
      ("Vector", "__matmul__", "u @ v", "1 × 3 + 2 × 4 = 11")]),
    ("Побитовые операции для маски прибора",
     "a = Mask(6), b = Mask(3). Конструктор сохраняет четыре младших бита: self.bits = bits & 0b1111.",
     [("Mask", "__and__", "a & b", "Mask(2)"), ("Mask", "__or__", "a | b", "Mask(7)"),
      ("Mask", "__xor__", "a ^ b", "Mask(5)"), ("Mask", "__invert__", "~a", "Mask(9)"),
      ("Mask", "__lshift__", "a << 1", "Mask(12)"), ("Mask", "__rshift__", "a >> 1", "Mask(3)")]),
    ("Индекс, принадлежность и изменение серии",
     "Каждая строка начинается с s = Series([10, 20]). Поле values хранит собственную копию списка показаний.",
     [("Series", "__getitem__", "s[0]", "10"), ("Series", "__setitem__", "s[0] = 12", "s.values → [12, 20]"),
      ("Series", "__delitem__", "del s[0]", "s.values → [20]"), ("Series", "__contains__", "20 in s", "True"),
      ("Series", "__len__", "len(s)", "2"), ("Series", "__iadd__", "s += Series([30])", "s.values → [10, 20, 30]")]),
]


def class_setup(filename: str, classes: dict[str, set[str]]) -> list[str]:
    """Извлекает импорты, вспомогательную функцию и начальные определения классов."""
    source = (EXAMPLES / filename).read_text(encoding="utf-8")
    lines = source.splitlines()
    code = []

    def add_function(node: ast.FunctionDef) -> None:
        start = min([node.lineno, *(d.lineno for d in node.decorator_list)]) - 1
        doc = node.body[0]
        code.extend(lines[start:doc.lineno - 1])
        code.extend(lines[doc.end_lineno:node.end_lineno])

    for node in ast.parse(source).body:
        if isinstance(node, ast.ImportFrom):
            code.extend(lines[node.lineno - 1:node.end_lineno])
        elif isinstance(node, ast.FunctionDef) and node.name == "copy_rates":
            code.append("")
            add_function(node)
        elif isinstance(node, ast.ClassDef) and node.name in classes:
            code.extend(["", lines[node.lineno - 1]])
            for method in node.body:
                if isinstance(method, ast.FunctionDef) and method.name in classes[node.name]:
                    add_function(method)
    return code


def setup_page(pdf: Canvas, title: str, lines: list[str], notes: list[tuple[str, list[str]]],
               number: int, total: int) -> None:
    """Показывает исполняемую основу классов до первой таблицы с их вызовами."""
    put(pdf, 34, HEIGHT - 31, "ОСНОВЫ ПРОГРАММИРОВАНИЯ   /   ЛК-12", "Bold", 10, GREEN, 510)
    put(pdf, 34, HEIGHT - 65, title, "Bold", 23, INK, WIDTH - 68)
    leading = min(15, (HEIGHT - 145) / len(lines))
    for index, line in enumerate(lines):
        put(pdf, 34, HEIGHT - 96 - leading * index, line, "Code",
            min(11.5, leading / 1.2), INK, 493)
    y = HEIGHT - 99
    for heading, body in notes:
        put(pdf, 551, y, heading, "Bold", 12, GREEN, 252)
        for line in body:
            y -= 17
            put(pdf, 551, y, line, "Body", 11.5, INK, 252)
        y -= 33
    pdf.setStrokeColor(GREEN)
    pdf.line(34, 33, WIDTH - 34, 33)
    put(pdf, 34, 18, "Определения взяты из файлов flow_model.py и operator_examples.py.", "Body", 9, MUTED, 640)
    put(pdf, WIDTH - 70, 18, f"{number} / {total}", "Bold", 9, GREEN, 40)
    pdf.showPage()


def put(pdf: Canvas, x: float, y: float, text: str, font: str, size: float,
        color: colors.Color, max_width: float) -> None:
    """Выводит одну строку без выхода за границы колонки."""
    actual = min(size, size * max_width / max(1, pdfmetrics.stringWidth(text, font, size)))
    pdf.setFont(font, actual)
    pdf.setFillColor(color)
    pdf.drawString(x, y, text)


def build() -> None:
    """Помещает определения классов перед таблицами реализаций."""
    load_fonts()
    methods = read_methods()
    pdf = Canvas(str(EXAMPLES / "operators.pdf"), pagesize=(WIDTH, HEIGHT))
    pdf.setTitle("ЛК-12. Перегрузка операторов. Реализации и примеры")
    pdf.setAuthor("Основы программирования · ТПУ")
    total = len(PAGES) + 3
    setup_page(pdf, "Как создаётся материальный поток",
               class_setup("flow_model.py", {"Flow": {"__init__", "rates", "rate", "total"}}), [
                   ("1. Проверка исходных данных", ["copy_rates создаёт новый словарь.", "Каждая запись проходит проверку."]),
                   ("2. Создание потока", ['a = Flow({"N2": 30, "Ar": 10})', "В __init__ функция copy_rates", "проверяет и копирует расходы", "в собственный словарь потока."]),
                   ("3. Один экземпляр", ['a.rate("N2") вернёт 30.0 кг/ч.', "a.total() вернёт 40.0 кг/ч."]),
                   ("4. Как читать таблицы", ["Добавьте метод из таблицы внутрь", "указанного класса, затем выполните", "вызов из левой колонки."]),
               ], 1, total)
    setup_page(pdf, "Как создаются объекты для примеров",
               class_setup("operator_examples.py", {name: {"__init__"} for name in
                          ("Interval", "Ratio", "Vector", "Mask", "Series")}), [
                   ("Интервал и коэффициент", ["Interval(5) хранит 5 секунд.", "Ratio(1.5) хранит коэффициент 1.5."]),
                   ("Вектор", ["Vector(1, 2) записывает 1 в x, а 2 в y.", "У второго вектора свои координаты."]),
                   ("Маска", ["Mask(6) сохраняет четыре младших", "бита числа. Для 6 это 0110."]),
                   ("Серия показаний", ["Series([10, 20]) копирует исходный", "список в атрибут values."]),
               ], 2, total)
    for number, (heading, setup, rows) in enumerate(PAGES, 3):
        put(pdf, 34, HEIGHT - 31, "ОСНОВЫ ПРОГРАММИРОВАНИЯ   /   ЛК-12", "Bold", 10, GREEN, 510)
        put(pdf, 34, HEIGHT - 65, heading, "Bold", 23, INK, WIDTH - 68)
        put(pdf, 34, HEIGHT - 90, setup, "Body", 11, INK, WIDTH - 68)
        put(pdf, 34, HEIGHT - 111, "Вызов и результат", "Bold", 11, GREEN, 172)
        put(pdf, 229, HEIGHT - 111, "Метод собственного класса", "Bold", 11, GREEN, 545)
        entries = [methods[cls, name] for cls, name, _, _ in rows]
        height = HEIGHT - 166
        size = min(11.5, (height - len(rows) * 12) / sum(map(len, entries)) / 1.2)
        leading = size * 1.2
        slack = (height - sum(map(len, entries)) * leading) / len(rows)
        y = HEIGHT - 121
        for (cls, _, call, result), code in zip(rows, entries):
            pdf.setStrokeColor(colors.HexColor("#cedbd4"))
            pdf.line(34, y, WIDTH - 34, y)
            put(pdf, 34, y - 14, cls, "Body", 9, MUTED, 179)
            put(pdf, 34, y - 30, call, "Code", 12.5, INK, 179)
            put(pdf, 34, y - 45, result, "Body", 10.5, MUTED, 179)
            for index, line in enumerate(code):
                put(pdf, 229, y - 14 - index * leading, line, "Code", size, INK, WIDTH - 263)
            y -= len(code) * leading + slack
        pdf.setStrokeColor(GREEN)
        pdf.line(34, 33, WIDTH - 34, 33)
        footer = ("Flow: flow_model.py.   Другие классы: operator_examples.py.   "
                  "NotImplemented передаёт Python решение о дальнейшей обработке операции.")
        put(pdf, 34, 18, footer, "Body", 8.6, MUTED, WIDTH - 130)
        put(pdf, WIDTH - 70, 18, f"{number} / {total}", "Bold", 9, GREEN, 40)
        pdf.showPage()
    flow_source = (EXAMPLES / "flow_model.py").read_text(encoding="utf-8")
    split = next(node for node in ast.parse(flow_source).body
                 if isinstance(node, ast.FunctionDef) and node.name == "split_half")
    calculation = flow_source.splitlines()[split.lineno - 1:split.end_lineno]
    calculation.extend([
        "",
        'a = Flow({"N2": 30, "Ar": 10})',
        'b = Flow({"N2": 10, "Ar": 10})',
        "c = a + b",
        "d, e = split_half(c)",
        "for name in c.rates:",
        "    print(name, c.rate(name), d.rate(name), e.rate(name))",
        "",
        "# Вещество   C     D     E   (кг/ч)",
        "# N2       40.0  20.0  20.0",
        "# Ar       20.0  10.0  10.0",
        "",
        "                    ┌── Поток D (30 кг/ч)",
        "A + B → Поток C ────┤",
        "                    └── Поток E (30 кг/ч)",
    ])
    setup_page(pdf, "Дополнительный пример. Смеситель и делитель", calculation, [
        ("Модель потока", ["Класс Flow со страниц 1 и 3 хранит", "массовые расходы веществ в кг/ч.", "У каждого вещества свой ключ."]),
        ("Смеситель", ["При смешении без потерь и накопления", "в C поступает 30 + 10 = 40 кг/ч азота", "и 10 + 10 = 20 кг/ч аргона."]),
        ("Обычный делитель", ["Каждый компонент делится поровну.", "В D и E попадает по 20 кг/ч азота", "и по 10 кг/ч аргона."]),
        ("Проверка баланса", ["Азот      40 = 20 + 20 кг/ч", "Аргон    20 = 10 + 10 кг/ч", "Сумма    60 = 30 + 30 кг/ч"]),
    ], total, total)
    pdf.save()


if __name__ == "__main__":
    build()
