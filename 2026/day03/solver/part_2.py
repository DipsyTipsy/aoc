from solver import utils
from collections import defaultdict
import math
from itertools import combinations

lines = []
def calc_distance(corner, check):
    return math.sqrt(pow(corner[0]-check[0], 2)+pow(corner[1]-check[1], 2))


def display_square(points):
    print()
    print(points)
    for y in range(len(lines)):
        for x in range(len(lines)):
            if (y,x) in points:
                print("#", end="")
            else:
                print(".", end="")
        print()

def check_square(points):
    distances = defaultdict(int)
    for point in points:
        for check in points:
            distance = calc_distance(point, check)
            distances[distance] += 1
    
    if list(distances.values()) == [4,8,4]:
        return True
    else:
        return False

def check_futher(x,y):
    if y[0] > x[0] or y[1]  > x[1]:
        return True
    return False

def solve(input_file: str):
    print()
    global lines
    lines = [[ y for y in x] for x in utils.read_lines(input_file)]
    for line in lines:
        print(line)

    corners = []
    grid_size = len(lines)
    for y, line in enumerate(lines):
        for x, sym in enumerate(line):
            if sym == "#":
                corners.append((y,x))

    squares = 0
    distances = defaultdict(lambda: defaultdict(set))
    for corner in corners:
        for check in corners:
            distances[corner][calc_distance(corner, check)].add(check)
    
    checked = set()
    squares = 0
    for corner in corners:
        for k,v in distances[corner].items():
            v = [x for x in v if check_futher(corner, x)]
            if len(v)> 1:
                comb = combinations(v, 2)
                for x,y in comb:
                    foo = distances[x][k].intersection(distances[y][k])
                    # print("Intersect", foo)
                    for point in foo:
                        square = (corner, y ,x,point)
                        sorted_square = tuple(sorted(square, key=lambda coord: (coord[0], coord[1])))
                        if not sorted_square in checked:
                            if check_square(sorted_square):
                                checked.add(sorted_square)
                                squares += 1

    return squares
