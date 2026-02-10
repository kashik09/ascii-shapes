#!/usr/bin/env python3
# Inverted (equilateral) triangle
stars = [4, 3, 2, 1]
for i, count in enumerate(stars):
    print("  " + " " * i, end="")
    print("* " * count)
