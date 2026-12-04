from solver import utils

def solve(input_file: str):
    print()
    lines = [[ y for y in x] for x in utils.read_lines(input_file)]
    # for line in lines:
    #     print(line)

    corners = []
    grid_size = len(lines)
    for y, line in enumerate(lines):
        for x, sym in enumerate(line):
            if sym == "#":
                corners.append((y,x))


    # print(corners)
    squares = []
    for corner in corners:
        to_check = []
        for i in range(corner[1]+1, grid_size+1):
            possible = (corner[0], i)
            if possible in corners:
                to_check.append(i-corner[1])

        for off in to_check:
            square = [
                corner,
                (corner[0]+off, corner[1]),
                (corner[0], corner[1]+off),
                (corner[0]+off, corner[1]+off),
            ]
            if all(point in corners for point in square):
                squares.append(square)


    # print("Found", len(squares), squares)
    return len(squares)