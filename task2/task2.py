import sys
from decimal import Decimal, getcontext

getcontext().prec = 100

ellipse_file = sys.argv[1]
points_file = sys.argv[2]

lines = []
with open(ellipse_file, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line != "":
            lines.append(line)

center = lines[0].split()
x0 = Decimal(center[0])
y0 = Decimal(center[1])

radii = lines[1].split()
a = Decimal(radii[0])
b = Decimal(radii[1])

right = a * a * b * b

with open(points_file, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue

        coords = line.split()
        x = Decimal(coords[0])
        y = Decimal(coords[1])

        dx = x - x0
        dy = y - y0
        left = (dx * dx) * (b * b) + (dy * dy) * (a * a)

        if left == right:
            print(0)
        elif left < right:
            print(1)
        else:
            print(2)
