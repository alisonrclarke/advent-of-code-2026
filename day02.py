import operator
import sys
from collections import Counter
from functools import cache

import utils

test_mode = len(sys.argv) > 1
if test_mode:
    suffix = sys.argv[2] if len(sys.argv) > 2 else ""
    input_file = f"day02_test_input{suffix}.txt"
else:
    input_file = "day02_input.txt"

data = utils.input_as_string(input_file)

colours = "roygbv"
waypoints = {c: i for i, c in enumerate(colours)}

current_pos = waypoints["r"]
total = 0

for c in data:
    next_pos = waypoints[c]
    step = (next_pos - current_pos) % 6
    if step == 0:
        step = 6

    total += step
    current_pos = next_pos

print("Part 1:", total)

# Part 2: rearrange the instructions to get max distance


# Cache the distance calculation
@cache
def get_dist(c1, c2):
    step = (waypoints[c2] - waypoints[c1]) % 6
    if step == 0:
        step = 6

    return step


waypoint_list = list(colours)
colour_counts = Counter(list(data))
current_pos = "r"
total = 0

while colour_counts:
    step_distances = {c: get_dist(current_pos, c) for c in colour_counts}
    best_colour, best_dist = max(step_distances.items(), key=operator.itemgetter(1))
    total += best_dist
    current_pos = best_colour
    colour_counts.subtract(current_pos)
    if colour_counts[current_pos] == 0:
        del colour_counts[current_pos]

print("Part 2:", total)
