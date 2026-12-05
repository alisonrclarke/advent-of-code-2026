import itertools
import re
import sys
from functools import cache

import utils

test_mode = len(sys.argv) > 1
if test_mode:
    suffix = sys.argv[2] if len(sys.argv) > 2 else ""
    input_file = f"day05_test_input{suffix}.txt"
else:
    input_file = "day05_input.txt"

data = utils.input_as_string(input_file)

# Part 1


@cache
def run_instruction(instr: str, input: int):
    inner_instr = instr.strip("[]")
    if re.match(r"^\d+$", inner_instr):
        if input == 0:
            return int(inner_instr)
        else:
            return int(str(input) + inner_instr)
    elif inner_instr.startswith("*"):
        multiplier = int(inner_instr[1:])
        return input * multiplier
    elif inner_instr.startswith("/"):
        divisor = int(inner_instr[1:])
        return input // divisor
    elif m := re.match(r"(\d+)->(\d+)", inner_instr):
        s1 = m.group(1)
        s2 = m.group(2)
        return int(str(input).replace(s1, s2))
    elif inner_instr == "oct":
        oct_val = oct(input)
        return int(oct_val[2:])
    elif inner_instr == "bksp":
        if input < 10:
            return 0
        else:
            return int(str(input)[:-1])

    raise ValueError(f"Unknown instruction {instr}")


instructions = data.split()
outputs = {0}

for i in range(1, 4):
    for combination in itertools.combinations_with_replacement(instructions, i):
        for buttons in itertools.permutations(combination):
            value = 0
            for b in buttons:
                value = run_instruction(b, value)
            outputs.add(value)

print("Part 1:", sum(outputs))


@cache
def run_instruction_v2(instr: str, input: int):
    inner_instr = instr.strip("[]")
    output = None
    if re.match(r"^\d+$", inner_instr):
        if input == 0:
            output = int(inner_instr)
        else:
            output = int(str(input) + inner_instr)
    elif inner_instr.startswith("*"):
        multiplier = int(inner_instr[1:])
        output = input * multiplier
    elif inner_instr.startswith("/"):
        divisor = int(inner_instr[1:])
        output = input // divisor
    elif m := re.match(r"(\d+)->(\d+)", inner_instr):
        s1 = m.group(1)
        s2 = m.group(2)
        output = int(str(input).replace(s1, s2))
    elif inner_instr == "oct":
        oct_val = oct(input)
        output = int(oct_val[2:])
    elif inner_instr == "bksp":
        if input < 10:
            output = 0
        else:
            output = int(str(input)[:-1])

    if output is None:
        raise ValueError(f"Unknown instruction {instr}")

    if output > 9999:
        return input
    else:
        return output


@cache
def run_instructions(instr_tuple, inputs):
    outputs = {run_instruction_v2(instr_tuple[0], v) for v in inputs}

    if len(instr_tuple) == 1:
        return outputs
    else:
        instr_outputs = run_instructions(instr_tuple[1:], tuple(outputs))
        outputs = outputs.union(instr_outputs)
        return outputs


instructions = data.split()
outputs = {0}
current_size = len(outputs)
i = 1

while True:
    # Find all combinations of buttons of length i
    # Would probably be faster instead to just work with all button presses from the starting points each time,
    # but this does the trick
    for combination in itertools.combinations_with_replacement(instructions, i):
        for buttons in itertools.permutations(combination):
            button_outputs = run_instructions(buttons, tuple(outputs))
            outputs = outputs.union(button_outputs)

    if len(outputs) == current_size:
        break

    i += 1
    current_size = len(outputs)

print("Part 2:", sum(outputs))
