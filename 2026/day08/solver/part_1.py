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

    pw = seed
    i = 0
    while len(pw) < start+length and i < 100:
        print()
        print(i, pw)

        to_add = pw[i:(i+i)+1][::-1]
        print("Adding", to_add)
        pw += to_add

        i += 1

    print(pw)
    return pw[start-1:start+length-1]
