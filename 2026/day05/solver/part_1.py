from solver import utils
import re, math
from itertools import combinations

def run_operation(op, input):
    return int(op[0](input, op[1]))

def increment(input, inc_by):
    return str(input)+str(inc_by)

def multiply(input, inc_by):
    return int(input)*int(inc_by)

def divide(input, inc_by):
    return math.floor(int(input)/int(inc_by))

def repl(input, inc_by):
    return str(input).replace(str(inc_by[0]), str(inc_by[1]))

def to_oct(input, inc_by):
    return oct(int(input)).replace("0o", "")

def bksp(input, inc_by):
    return str(input)[:-1] if len(str(input)) > 1 else 0

def go_deeper(numb, operation, depth, limit, ops):
    # print(numb, depth, operation[2])
    numb_ = run_operation(operation, numb)
    if len(depth) >= limit:
        print("Found", numb_, depth)
        return [numb_]

    numbs = []
    for op in ops:
        depth_ = depth.copy()
        depth_.append(op[2])
        numbs += go_deeper(numb_, op, depth_, limit, ops)

    return numbs

def start_dive(limit, ops):
    numbs = []
    for op in ops:
        numbs += go_deeper(0, op, [op[2]], limit, ops)

    return numbs

@utils.performance_timer
def solve(input_file: str):
    lines = utils.read_lines(input_file)[0]

    operations = []

    for op in lines.split():
        if inc := re.match(r"\[(\d+)\]", op):
            operations.append((increment, inc.group(1), op))
        elif inc := re.match(r"\[\*(\d+)\]", op):
            inc_by = inc.group(1)
            operations.append((multiply, inc.group(1), op))
        elif inc := re.match(r"\[\/(\d+)\]", op):
            inc_by = inc.group(1)
            operations.append((divide, inc_by, op))
        elif inc := re.match(r"\[(\d+)->(\d+)\]", op):
            operations.append((repl, (inc.group(1), inc.group(2)), op))
        elif inc := re.match(r"\[oct\]", op):
            operations.append((to_oct, None, op))
        elif inc := re.match(r"\[bksp\]", op):
            operations.append((bksp, None, op))

    numbers = set(start_dive(3, operations))
    print(numbers)
    print(sum(numbers))
    return sum(numbers)