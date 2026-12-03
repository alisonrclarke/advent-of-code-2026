import sys

import utils

test_mode = len(sys.argv) > 1
if test_mode:
    suffix = sys.argv[2] if len(sys.argv) > 2 else ""
    input_file = f"day03_test_input{suffix}.txt"
else:
    input_file = "day03_input.txt"

data = utils.input_as_lines(input_file)

width = len(data[0])
height = len(data)
max_size = min(width, height)
n_squares = 0

for j in range(len(data)):
    for i in range(len(data[j])):
        if data[j][i] == "#":
            s = 1  # size of square
            while i + s < width and j + s < height:
                if (
                    data[j][i + s] == "#"
                    and data[j + s][i] == "#"
                    and data[j + s][i + s] == "#"
                ):
                    n_squares += 1

                s += 1

print("Part 1:", n_squares)

# Part 2: include rotated squares
# Assume max size is still the same (manhattan grid distance)
n_squares = 0
for j in range(len(data)):
    for i in range(len(data[j])):
        if data[j][i] == "#":
            s = 1  # size of square
            while s < max_size:
                # Loop over possible diagonal squares where this point is the top
                for k in range(s):
                    if j + s - k < j:
                        continue

                    p1 = (i, j)
                    p2 = (i - k, j + s - k)
                    p3 = (i - k + (s - k), j + s)
                    p4 = (i + s - k, j + k)

                    if any(
                        p[0] < 0 or p[0] >= width or p[1] < 0 or p[1] >= height
                        for p in (p1, p2, p3, p4)
                    ):
                        continue

                    if all(data[p[1]][p[0]] == "#" for p in (p1, p2, p3, p4)):
                        n_squares += 1

                s += 1

print("Part 2:", n_squares)
