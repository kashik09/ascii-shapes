#!/usr/bin/env python3
# Diamond
rows = 5
# upper half
for i in range(1, rows + 1):
    for j in range(rows - i):
        print("  ", end="")
    for j in range(2 * i - 1):
        print("* ", end="")
    print()
# lower half
for i in range(rows - 1, 0, -1):
    for j in range(rows - i):
        print("  ", end="")
    for j in range(2 * i - 1):
        print("* ", end="")
    print()
