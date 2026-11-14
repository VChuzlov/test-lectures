# -*- coding: utf-8 -*-
"""
Декоративная картинка для лекции 10: прибор, в который вставляют функцию.

Шестая в серии, продолжение make_knobs.py (лекция 9). Функция -- прибор
с табличкой и табло. В лекции 10 прибор apply_all() принимает не пробу,
а другую функцию: сверху у него гнездо для картриджа. Питон держит над
гнездом картридж celsius_to_kelvin, ещё два картриджа
(fahrenheit_to_kelvin и lambda t: t) стоят на приборе. Табло показывает
результат apply_all(celsius_to_kelvin, temps) для
temps = [0, 25, 100]. Мысль картинки: функцию можно передать в другую
функцию так же, как пробу -- в прибор.

Цвета берутся из токенов темы (--s1 … --s8, --surface) и currentColor,
поэтому картинка сама переключается вместе со светлой/тёмной темой. Цвета
глаз и табло зафиксированы: табло -- тёмное стекло с зелёными цифрами
в любой теме. Весь текст нарисован контурами.

Запуск:  python make_cartridge.py
Пишет:   pics/py_cartridge.svg  и  components/FigCartridge.vue
"""
from pathlib import Path

SAY = "apply_all(celsius_to_kelvin, temps)"   # облачко; SAY = "" убирает облачко
SAY_SIZE = 20                      # кегль облачка

NAME = "apply_all"                 # табличка на приборе -- имя функции
SHOW = "273.15 298.15 373.15"      # табло -- то, что вернул return
SHOW_SIZE = 19

W, H = 860, 340

GREEN      = "var(--s3)"      # тело питона
GREEN_DARK = "var(--s6)"      # узор на теле
TONGUE     = "var(--s8)"      # язык
SCLERA     = "#fdfdfb"        # белок глаза  (фиксированный)
PUPIL      = "#17301f"        # зрачок       (фиксированный)
GLASS      = "#1b2521"        # стекло табло (фиксированное)
DIGITS     = "#8fe3a9"        # цифры табло  (фиксированные)
HELD       = ("celsius_to_kelvin", "var(--s7)")             # картридж в кольце питона
SPARE      = [("fahrenheit_to_kelvin", "var(--s2)"),          # картриджи на приборе
              ("lambda t: t", "var(--s5)")]

# ---------------------------------------------------------------- геометрия
X_L, X_R = 70, 450                    # края корпуса прибора
Y_TOP, Y_BASE = 200, 290              # верх и низ корпуса
HELD_CX = 360                         # ось картриджа в кольце: над гнездом
CW, CH = 62, 112                      # картридж в руках: ширина и высота
HELD_TOP = 64                         # верх картриджа в руках
SW, SH = 54, 84                       # картриджи на приборе
SPARE_X = (136, 248)                  # их оси


def bez(p0, p1, p2, p3, t):
    """Точка на кубической кривой Безье."""
    u = 1 - t
    return (u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1])


# тело: задняя часть (уходит за картридж) и передняя (обвивает его спереди)
BACK = [((728, 268), (660, 318), (566, 296), (528, 226)),
        ((528, 226), (494, 164), (430, 84), (338, 94))]
FRONT = [((338, 94), (312, 116), (348, 140), (392, 124)),
         ((392, 124), (432, 110), (452, 82), (482, 62))]


def curve(segs):
    d = f"M {segs[0][0][0]} {segs[0][0][1]}"
    for _, c1, c2, p in segs:
        d += f" C {c1[0]} {c1[1]}, {c2[0]} {c2[1]}, {p[0]} {p[1]}"
    return d


def body(segs, width):
    return (f'<path d="{curve(segs)}" fill="none" stroke="{GREEN}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def scales(segs, ts, r=4.2, opacity=0.30):
    out = []
    for seg, tt in ts:
        p0, c1, c2, p3 = segs[seg]
        for t in tt:
            x, y = bez(p0, c1, c2, p3, t)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" '
                       f'fill="{GREEN_DARK}" opacity="{opacity}"/>')
    return "\n  ".join(out)


# ---------------------------------------------------------------- надпись
# Текст рисуется КОНТУРАМИ, а не элементом <text>: размер <text> зависит
# от того, какой шрифт нашёлся в системе, и надпись может не влезть.
def text_to_path(s, size, font="DejaVu Sans Mono"):
    """Возвращает (d, ширина, высота, смещение_базовой_линии) для строки."""
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), s, size=size, prop=FontProperties(family=font))
    v, c = tp.vertices, tp.codes
    out, i = [], 0
    while i < len(v):
        code = c[i]
        if code == 1:                                   # MOVETO
            out.append(f"M {v[i][0]:.1f} {-v[i][1]:.1f}"); i += 1
        elif code == 2:                                 # LINETO
            out.append(f"L {v[i][0]:.1f} {-v[i][1]:.1f}"); i += 1
        elif code == 3:                                 # CURVE3
            out.append(f"Q {v[i][0]:.1f} {-v[i][1]:.1f} {v[i+1][0]:.1f} {-v[i+1][1]:.1f}"); i += 2
        elif code == 4:                                 # CURVE4
            out.append(f"C {v[i][0]:.1f} {-v[i][1]:.1f} {v[i+1][0]:.1f} {-v[i+1][1]:.1f} "
                       f"{v[i+2][0]:.1f} {-v[i+2][1]:.1f}"); i += 3
        else:                                           # CLOSEPOLY
            out.append("Z"); i += 1
    x0, y0, x1, y1 = tp.get_extents().extents
    return " ".join(out), x1 - x0, y1 - y0, y0


def outlined(text, size, x, y_mid, color="currentColor", anchor="start"):
    """Надпись контурами; x -- левый край (или центр при anchor='middle'),
    y_mid -- середина строки по высоте."""
    try:
        d, tw, th, ybot = text_to_path(text, size)
    except Exception:
        return (f'<text x="{x}" y="{y_mid + size * 0.35:.1f}" font-family="monospace" '
                f'text-anchor="{anchor}" style="font-size:{size}px" fill="{color}">{text}</text>')
    x0 = x - tw / 2 if anchor == "middle" else x
    return (f'<path transform="translate({x0:.1f} {y_mid + th / 2 + ybot:.1f})" '
            f'd="{d}" fill="{color}"/>')


def cartridge(cx, top, w, h, color, opaque=False):
    """Картридж: корпус со скошенным углом, цветная полоса сверху,
    контакты снизу. Этикетка -- отдельно, plate()."""
    x0, x1, y1 = cx - w / 2, cx + w / 2, top + h
    cut = 12                                        # скошенный правый верхний угол
    shape = (f"M {x0+5:.1f} {top} L {x1-cut:.1f} {top} L {x1:.1f} {top+cut} "
             f"L {x1:.1f} {y1-5} Q {x1:.1f} {y1} {x1-5:.1f} {y1} "
             f"L {x0+5:.1f} {y1} Q {x0:.1f} {y1} {x0:.1f} {y1-5} "
             f"L {x0:.1f} {top+5} Q {x0:.1f} {top} {x0+5:.1f} {top} Z")
    out = []
    if opaque:
        out.append(f'<path d="{shape}" fill="var(--surface, #fcfcfb)"/>')
    out.append(f'<path d="{shape}" fill="currentColor" opacity="0.10"/>')
    # цветная полоса сверху (под скошенным углом)
    out.append(f'<rect x="{x0+5:.1f}" y="{top+6}" width="{w-cut-8:.1f}" height="9" rx="2" '
               f'fill="{color}" opacity="0.85"/>')
    # контакты снизу
    n = 5
    step = (w - 16) / n
    for i in range(n):
        out.append(f'<rect x="{x0 + 8 + i * step + 1.5:.1f}" y="{y1-12}" width="{step-3:.1f}" '
                   'height="9" rx="1" fill="currentColor" opacity="0.35"/>')
    out.append(f'<path d="{shape}" fill="none" stroke="currentColor" stroke-width="2.5" '
               'stroke-linejoin="round" opacity="0.55"/>')
    return "\n  ".join(out)


def plate(cx, y0, w, text, size=12.5):
    """Этикетка картриджа: белая плашка с надписью контурами.
    Длинное имя функции не помещается на корпусе: плашка шире картриджа."""
    try:
        tw = text_to_path(text, size)[1]
    except Exception:
        tw = 0.6 * size * len(text)
    lw, lh = max(w - 10, tw + 12), 22
    return "\n  ".join([
        f'<rect x="{cx-lw/2:.1f}" y="{y0}" width="{lw}" height="{lh}" rx="3" '
        'fill="var(--surface, #fcfcfb)" stroke="currentColor" stroke-width="1.2" opacity="0.95"/>',
        outlined(text, size, cx, y0 + lh / 2, anchor="middle")])


# ------------------------------------------------------------------- сборка
p = ["@SVG@"]
# мягкая тень: фиксированный тёмный цвет, на тёмной теме она просто исчезает
p.append(f'  <ellipse cx="{(X_L+X_R)//2}" cy="{Y_BASE+14}" rx="215" ry="8" '
         'fill="#1a1a19" opacity="0.07"/>')

# --- 1. тело за картриджем ------------------------------------------------
p.append('  <!-- хвост -->')
p.append(f'  <path d="M 728 268 c 30 14 48 -4 36 -22 c -8 -11 -22 -8 -24 2" '
         f'fill="none" stroke="{GREEN}" stroke-width="15" stroke-linecap="round"/>')
p.append('  ' + body(BACK, 26))
p.append('  ' + scales(BACK, [(0, (0.2, 0.48, 0.76)), (1, (0.2, 0.48, 0.76))]))

# --- 2. прибор -------------------------------------------------------------
p.append('  <!-- прибор: корпус -->')
p.append(f'  <rect x="{X_L}" y="{Y_TOP}" width="{X_R-X_L}" height="{Y_BASE-Y_TOP}" rx="12" '
         'fill="currentColor" opacity="0.07"/>')
p.append(f'  <rect x="{X_L}" y="{Y_TOP}" width="{X_R-X_L}" height="{Y_BASE-Y_TOP}" rx="12" '
         'fill="none" stroke="currentColor" stroke-width="2.5" opacity="0.5"/>')
for xf in (X_L + 26, X_R - 56):            # ножки
    p.append(f'  <rect x="{xf}" y="{Y_BASE}" width="30" height="10" rx="3" '
             'fill="currentColor" opacity="0.42"/>')

# гнездо для картриджа: выступ на крышке с тёмной прорезью
gx, gw, gh = HELD_CX, 92, 14
p.append('  <!-- гнездо -->')
p.append(f'  <rect x="{gx-gw/2}" y="{Y_TOP-gh}" width="{gw}" height="{gh+4}" rx="4" '
         'fill="currentColor" opacity="0.12"/>')
p.append(f'  <rect x="{gx-gw/2}" y="{Y_TOP-gh}" width="{gw}" height="{gh+4}" rx="4" '
         'fill="none" stroke="currentColor" stroke-width="2.2" opacity="0.5"/>')
p.append(f'  <rect x="{gx-CW/2-3}" y="{Y_TOP-gh+4}" width="{CW+6}" height="6" rx="2" '
         f'fill="{GLASS}" opacity="0.85"/>')

# картриджи на крышке прибора
p.append('  <!-- запасные картриджи -->')
for sx, (txt, col) in zip(SPARE_X, SPARE):
    p.append('  ' + cartridge(sx, Y_TOP - SH, SW, SH, col))
    p.append('  ' + plate(sx, Y_TOP - SH + 24, SW, txt, size=10))

# табличка с именем функции
px0, py0, pw, ph = X_L + 22, Y_TOP + 12, 130, 26
p.append('  <!-- табличка с именем -->')
p.append(f'  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="4" '
         'fill="var(--surface, #fcfcfb)" stroke="currentColor" stroke-width="1.2" opacity="0.95"/>')
p.append('  ' + outlined(NAME, 15, px0 + pw / 2, py0 + ph / 2, anchor="middle"))

# табло с результатом
dx0, dy0, dw, dh = X_L + 22, Y_TOP + 46, X_R - X_L - 44, 34
p.append('  <!-- табло -->')
p.append(f'  <rect x="{dx0}" y="{dy0}" width="{dw}" height="{dh}" rx="6" fill="{GLASS}" '
         'stroke="currentColor" stroke-width="1.5" stroke-opacity="0.35"/>')
try:
    _, sw_, _, _ = text_to_path(SHOW, SHOW_SIZE)
except Exception:
    sw_ = 11.5 * len(SHOW)
p.append('  ' + outlined(SHOW, SHOW_SIZE, dx0 + dw - 14 - sw_, dy0 + dh / 2, color=DIGITS))

# индикатор «вход» справа от таблички: значения temps
lx, ly = px0 + pw + 22, Y_TOP + 25
p.append(f'  <circle cx="{lx}" cy="{ly}" r="5" fill="{DIGITS}"/>')
p.append(f'  <circle cx="{lx}" cy="{ly}" r="5" fill="none" stroke="currentColor" '
         'stroke-width="1.2" opacity="0.5"/>')
p.append('  ' + outlined("temps = [0, 25, 100]", 12, lx + 10, ly))

# --- 3. картридж в кольце питона и тело перед ним --------------------------
p.append('  <!-- картридж над гнездом -->')
p.append('  ' + cartridge(HELD_CX, HELD_TOP, CW, CH, HELD[1], opaque=True))
p.append('  <!-- виток вокруг картриджа -->')
p.append('  ' + body(FRONT, 26))
p.append('  ' + scales(FRONT, [(0, (0.3, 0.64)), (1, (0.3, 0.66))]))
p.append('  <!-- этикетка картриджа: поверх витка, у контактов -->')
p.append('  ' + plate(HELD_CX, HELD_TOP + CH - 40, CW, HELD[0]))

# --- 4. голова --------------------------------------------------------------
hx, hy = 512, 44                       # центр головы
p.append('  <!-- голова -->')
p.append(f'  <ellipse cx="{hx}" cy="{hy}" rx="37" ry="29" fill="{GREEN}" '
         f'transform="rotate(-12 {hx} {hy})"/>')
p.append(f'  <ellipse cx="{hx-12}" cy="{hy-9}" rx="9" ry="10" fill="{SCLERA}"/>')
p.append(f'  <ellipse cx="{hx+17}" cy="{hy-5}" rx="9" ry="10" fill="{SCLERA}"/>')
p.append(f'  <circle cx="{hx-9.5}" cy="{hy-7.5}" r="4.6" fill="{PUPIL}"/>')
p.append(f'  <circle cx="{hx+19.5}" cy="{hy-3.5}" r="4.6" fill="{PUPIL}"/>')
p.append(f'  <circle cx="{hx-8}" cy="{hy-10}" r="1.7" fill="{SCLERA}"/>')
p.append(f'  <circle cx="{hx+21}" cy="{hy-6}" r="1.7" fill="{SCLERA}"/>')
p.append(f'  <circle cx="{hx-1}" cy="{hy+9}" r="1.8" fill="{PUPIL}" opacity="0.55"/>')
p.append(f'  <circle cx="{hx+9}" cy="{hy+10.5}" r="1.8" fill="{PUPIL}" opacity="0.55"/>')
p.append(f'  <path d="M {hx-4} {hy+18} q 9 7 18 1" fill="none" stroke="{PUPIL}" '
         'stroke-width="2.4" stroke-linecap="round" opacity="0.55"/>')
# язык
p.append(f'  <path d="M {hx+15} {hy+24} C {hx+32} {hy+40}, {hx+54} {hy+38}, {hx+66} {hy+28}" '
         f'fill="none" stroke="{TONGUE}" stroke-width="4" stroke-linecap="round"/>')
p.append(f'  <path d="M {hx+66} {hy+28} l 15 -3 M {hx+66} {hy+28} l 10 10" fill="none" '
         f'stroke="{TONGUE}" stroke-width="4" stroke-linecap="round"/>')

# --- 5. реплика ---------------------------------------------------------------
if SAY:
    try:
        d, tw, th, ybot = text_to_path(SAY, SAY_SIZE)
    except Exception as e:                  # matplotlib не найден: рисуем <text>
        print("! контуры не получились (%s), надпись останется текстом" % e)
        d, tw, th, ybot = None, 0.6 * SAY_SIZE * len(SAY), 20, -20
    bx, by = 628, 8                        # левый верхний угол облачка
    padx, pady = 22, 16
    bw = tw + 2 * padx
    bh = 2 * pady + SAY_SIZE * 0.8
    W = int(bx + bw + 16)                  # холст растягиваем под облачко
    p.append('  <!-- реплика -->')
    p.append(f'  <path d="M {bx+2} {by+18} l -24 14 l 24 12 Z" '
             'fill="var(--surface, #fcfcfb)" stroke="currentColor" stroke-width="2" '
             'stroke-linejoin="round" opacity="0.9"/>')
    p.append(f'  <rect x="{bx}" y="{by}" width="{bw:.0f}" height="{bh:.0f}" rx="14" '
             'fill="var(--surface, #fcfcfb)" stroke="currentColor" stroke-width="2" '
             'opacity="0.9"/>')
    tx, ty = bx + padx, by + pady + SAY_SIZE * 0.78
    if d:
        p.append(f'  <path transform="translate({tx:.1f} {ty:.1f})" d="{d}" fill="currentColor"/>')
    else:
        p.append(f'  <text x="{tx:.0f}" y="{ty:.0f}" font-family="monospace" '
                 f'style="font-size:{SAY_SIZE}px" fill="currentColor">{SAY}</text>')

p.append('</svg>')
p[0] = f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
svg = "\n".join(p) + "\n"

root = Path(__file__).resolve().parent
(root / "pics").mkdir(exist_ok=True)
(root / "components").mkdir(exist_ok=True)
(root / "pics" / "py_cartridge.svg").write_text(svg, encoding="utf-8")
(root / "components" / "FigCartridge.vue").write_text(
    "<!-- Сгенерировано make_cartridge.py: не редактировать вручную -->\n"
    "<template>\n" + svg + "</template>\n", encoding="utf-8")
print("pics/py_cartridge.svg  +  components/FigCartridge.vue")
