#!/usr/bin/env python3
# Christmas tree
rows = 5
for i in range(1, rows + 1):
    for j in range(rows - i):
        print("  ", end="")
    for j in range(2 * i - 1):
        print("* ", end="")
    print()
# trunk
for i in range(2):
    for j in range(rows - 2):
        print("  ", end="")
    print("* * *")
