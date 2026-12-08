from solver import utils
import re


@utils.performance_timer
def solve(input_file: str):
    lines = utils.read_lines(input_file)
    seed = ""
    start = 0
    length = 0
    for line in lines:
        # print(line)
        if match := re.match(r"Seed: (\S+)", line):
            seed = match.group(1)
        elif match := re.match(r"Password start: (\S+)", line):
            start = int(match.group(1))
        elif match := re.match(r"Password length: (\S+)", line):
            length = int(match.group(1))

    print("Seed", seed, "start", start, "length", length,)
    start += 100000000000000

    pw = seed
    i = 0
    offset = 0
    while len(pw)+i < start+length and i < 10000:
        # print()
        # print(i, pw)
        print(i, len(pw))

        to_add = pw[:(i)+1][::-1]
        # print("Adding", to_add)
        pw = pw[1:] + to_add
        # print(pw)
        i += 1


    print()
    print(pw, i, len(pw)+i, "Remaining", (start+length)-(len(pw)+i))
    return pw[start-1-i:start+length-1-i]


