import itertools
import sys
from functools import cache

import utils

test_mode = len(sys.argv) > 1
if test_mode:
    suffix = sys.argv[2] if len(sys.argv) > 2 else ""
    input_file = f"day04_test_input{suffix}.txt"
else:
    input_file = "day04_input.txt"

data = utils.input_as_lines(input_file)


# Part 1
# Original, slow, method, written for part 1 where it was just about plausible to run on short strings
@cache
def matches(barcode, pattern):
    return all(
        c == "?" or c == pattern[i % len(pattern)] for i, c in enumerate(barcode)
    )


total = 0

for barcode in data:
    chars = set(barcode)
    chars.discard("?")

    # No chars other than ?, can just use single instruction
    if len(chars) == 0:
        total += 1
        continue

    min_len = len(chars)
    if "?" not in barcode[:min_len]:
        start_pattern = barcode[:min_len]

        if matches(barcode, start_pattern):
            total += min_len
            continue

    # Try permutations starting at min_len
    found = False
    n_extra_chars = 0
    chars_list = list(chars)
    while not found and len(chars) + n_extra_chars <= len(barcode):
        permutation_chars: list = chars_list
        for c in itertools.combinations_with_replacement(
            chars, len(chars) + n_extra_chars
        ):
            # Only check combinations including all chars
            if set(c) < chars:
                continue

            for p in itertools.permutations(c):
                pattern = "".join(p)
                if matches(barcode, pattern):
                    total += len(pattern)
                    found = True
                    break

            if found:
                break

        n_extra_chars += 1

print("Part 1:", total)


# Part 2: one long barcode
# We don't need to know the pattern, just whether every nth value is the same or '?', so look for cycles
barcode = "".join(data)
n_chars = 1
found = False

while n_chars <= len(barcode) and not found:
    indices = range(0, len(barcode), n_chars)
    n_chars_ok = True

    for i in range(n_chars):
        index_chars = {barcode[j + i] for j in indices if j + i < len(barcode)}
        if len(index_chars) > 2 or (len(index_chars) == 2 and "?" not in index_chars):
            n_chars_ok = False
            break

    if n_chars_ok:
        found = True

    if not found:
        n_chars += 1


print("Part 2:", n_chars)
