from solver import utils
import re, math
from itertools import combinations

def run_operation(op, input):
    result = int(op[0](input, op[1]))
    if len(str(result)) > 4:
        return int(input)
    else:
        return result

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

    numbers = set()
    checked = set()

    queue = [(0, op, [op[2]]) for op in operations]
    i = 0
    while len(queue) > 0 and i < 10000000:
        numb, op, path = queue.pop()
        # print(numb, op[2], path, "Queue len", len(queue))
        numb_ = run_operation(op, numb)
        if numb_ in numbers:
            continue

        for op_ in operations:
            queue.append((numb_, op_, []))

        checked.add((numb_, op_[2]))
        numbers.add(numb_)
        
        i += 1

    print(numbers, i)
    print(sum(numbers))
    return sum(numbers)

