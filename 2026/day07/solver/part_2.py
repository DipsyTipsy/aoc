from solver import utils
import re
from collections import defaultdict

def increment(from_, amount):
    return (from_[0]+amount[0], from_[1]+amount[1])

def decrement(from_, amount):
    return (from_[0]-amount[0], from_[1]-amount[1])

def between(from_, to_):
    dy,dx = (to_[0]-from_[0], to_[1]-from_[1])
    return (from_[0]+int(dy/2), from_[1]+int(dx/2))

def in_between(from_, to_):
    dy,dx = (to_[0]-from_[0], to_[1]-from_[1])
    print("IN BETWEEN", dy,dx)
    return (from_[0]+int(dy/2), from_[1]+int(dx/2))

def solve(input_file: str, target="X"):
    lines = utils.read_lines(input_file)
    print()

    locations = defaultdict(list)
    for line in lines:
        print(line)
        pos = None
        if vals := re.match(r"^(\S+)\sis between\s(\S+)\sand\s(\S+)$",line):
            cur = vals.group(1)
            operation = between
            args = [vals.group(2), vals.group(3)]
        elif vals := re.match(r"^(\S+)\sis\s(\S+)\sfrom\s(\S+)$",line):
            cur = vals.group(1)
            operation = increment
            args = [tuple([int(x) for x in vals.group(2).split(",")]), vals.group(3)]
        elif vals := re.match(r"^(\S+)\sis at\s(\S+)$",line):
            cur = vals.group(1)
            operation = None
            pos = tuple([int(x) for x in vals.group(2).split(",")])
            args = [pos]
            print(pos)

        locations[cur].append([operation, args])


    new_locations = defaultdict(list)
    for location, points in locations.items():
        # print()
        # print(location, points)
        for func, args in points:
            # print(func, args)
            for arg in args:
                if isinstance(arg, str):
                    if not arg in locations:
                        new_args = [location] + [x for x in args if not x==arg]
                        if func == between:
                            new_locations[arg].append([in_between, new_args])
                        elif func == increment:
                            new_locations[arg].append([decrement, new_args])
                        if arg == "X":
                            print("X", new_args, args)
                else:
                    new_locations[location].append([func, args])

    # for location, points in new_locations.items():
    #     print(location, points)

    print(new_locations["X"])