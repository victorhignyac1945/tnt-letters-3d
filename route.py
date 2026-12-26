# -*- coding: utf-8 -*-
"""Автоподбор ортогональной траектории трассы (как в CAD для трубопроводов).

wire(name, start, end, color) строит tube-линию строго В ОДНОЙ плоскости y:
- если start и end совпадают по x - прямая вертикаль (0 изгибов);
- иначе Z-маршрут: вертикаль -> горизонталь -> вертикаль (2 узла).
Разные y у двух линий = пересечение трасс; одна y = гарантированно не пересекаются.
"""

Y = 30.0  # единая плоскость трасс для всей серии


def route(start, end, y=Y):
    (x0, _, z0), (x1, _, z1) = start, end
    if abs(x0 - x1) < 1e-6:
        return [(x0, y, z0), (x1, y, z1)]
    zm = (z0 + z1) / 2.0
    return [(x0, y, z0), (x0, y, zm), (x1, y, zm), (x1, y, z1)]


def wire(name, start, end, color, r=1.8, y=Y):
    pts = route(start, end, y)
    body = ",".join("(%g,%g,%g)" % p for p in pts)
    return '%s=tube([%s],r=%g)|mat("%s",color=%s)\n' % (name, body, r, name, color)


if __name__ == "__main__":
    # демонстрация: Т-левый, Н, Т-правый
    print(wire("wpT1", (-380, 0, 20), (-380, 0, -70), (0.75, 0.1, 0.1)))
    print(wire("wmT1", (-364, 0, 20), (-364, 0, -70), (0.08, 0.08, 0.08)))