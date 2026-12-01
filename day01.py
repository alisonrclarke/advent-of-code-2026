import sys
from collections import defaultdict

import utils

test_mode = len(sys.argv) > 1
if test_mode:
    suffix = sys.argv[2] if len(sys.argv) > 2 else ''
    input_file = f'day01_test_input{suffix}.txt'
else:
    input_file = f'day01_input.txt'

data = utils.input_as_ints(input_file)

counts = defaultdict(int)
for n in data:
    counts[n] += 1

sorted_counts = sorted(counts.items(), key=lambda x: x[1])

part1 = sorted_counts[-1][0] * sorted_counts[-2][0] * sorted_counts[-3][0]
print("Part 1: ", part1)

part2 = sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0]
print("Part 2: ", part2)

