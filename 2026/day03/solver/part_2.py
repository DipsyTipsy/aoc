from solver import utils
from collections import defaultdict
import math

def calc_distance(corner, check):
    return round(math.sqrt(pow(corner[0]-check[0], 2)+pow(corner[1]-check[1], 2)))

def solve(input_file: str):
    print()
    lines = [[ y for y in x] for x in utils.read_lines(input_file)]
    for line in lines:
        print(line)

    corners = []
    grid_size = len(lines)
    for y, line in enumerate(lines):
        for x, sym in enumerate(line):
            if sym == "#":
                corners.append((y,x))

    print(corners)
    squares = list()
    for corner in corners:
        print("\nChecking", corner)
        offsets = defaultdict(list)
        for check in corners:
            if check[0] >= corner[0] and (check[0] > corner[0] or check[1] > corner[1]):
                distance = calc_distance(corner, check)
                offsets[distance].append(check)
        for k,v in offsets.items():
            if len(v) == 2:
                print("Found possible edges, checking for forth", v)
                forth = round(math.sqrt(2 * math.pow(k, 2)))
                print(forth, offsets)
                if forth in offsets:
                    print("FOund forth in offsets")
                    for pos in offsets[forth]:
                        print("Checking", pos, v)
                        # if calc_distance(pos, v[0]) == calc_distance(pos, v[1]) and calc_distance(corner, pos) == calc_distance(v[0], v[1]):
                        if calc_distance(pos, v[0]) == calc_distance(pos, v[1]):
                            square = (corner, v[0], v[1], pos)
                            sorted_square = sorted(square, key=lambda coord: (coord[0], coord[1]))
                            squares.append(tuple(sorted_square))

                            print("Square found")
                            for y in range(len(lines)):
                                for x in range(len(lines)):
                                    if (y,x) in square:
                                        print("#", end="")
                                    else:
                                        print(".", end="")
                                print()


    for square in squares:
        print(square)

    print(len(squares))
    # return len(squares)

