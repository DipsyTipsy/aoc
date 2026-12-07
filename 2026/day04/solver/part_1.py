from solver import utils
from itertools import product
import re

def instruction_permutations(instruction, chars, pattern):
    to_test = []
    if "?" in instruction:
        for i, c in enumerate(instruction):
            cur = ""
            if c == "?":
                cur = pattern[i%len(pattern)] 
            else:
                cur = c

            if cur != pattern[i%len(pattern)]:
                return []

            to_test.append(cur)

        to_test = product(*to_test)
    else:
        to_test.append(instruction)

    return to_test

def check_instructions(instruction, pattern, chars):
    subbed = ""
    to_test = instruction_permutations(instruction, chars, pattern)
    if not to_test:
        return instruction, pattern

    for instruction_ in to_test:
        # print("Trying, pattern:", pattern_, "full_line:", instruction_)
        subbed = "".join(instruction_)
        if not subbed.startswith(pattern):
            continue
        i = 0
        while subbed.startswith(pattern) and i < 10000:
            subbed = subbed.replace(pattern, "", 1)
            # print("Removing more", subbed, n_subbed)
            i +=1


        if len(subbed) < len(pattern):
            for i in range(1, len(subbed)+1):
                # print("Running end check", pattern_[:i])
                subbed_ = re.sub(rf"^{pattern[:i]}", "", subbed)
                if len(subbed_) == 0:
                    return subbed_, pattern

        if len(subbed) == 0:
            return subbed, pattern
    return subbed, pattern
def find_shortest(line):
    chars = set((x for x in line if x != "?"))
    if len(chars) == 0:
        chars = {"r"}
    # print(chars)

    for i in range(len(chars), len(line)+1):
        perm = product(chars, repeat=i)
        for p in perm:
            if not all(x in p for x in chars):
                continue
            subbed, pattern_ = check_instructions(line, "".join(p), chars)
            # print(subbed, pattern_)

            if len(subbed) == 0:
                # print("Shortest:", pattern_, i)
                return pattern_

def solve(input_file: str):
    lines = utils.read_lines(input_file)
    print()

    required_instructions = []
    for line in lines:
        # print()
        # print(line)

        required_instructions.append(find_shortest(line))

    total = 0 
    for i, inst in enumerate(required_instructions):
        # print(len(inst), lines[i], inst, total)
        total += len(inst)
    # print(len(lines))
    return total

