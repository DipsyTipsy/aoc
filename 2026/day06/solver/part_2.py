from solver import utils
from collections import defaultdict
import math

def get_moves(cur, allowed, lights):
    possible_moves = []
    for next_ in lights[cur]:
        if next_ in allowed:
            possible_moves.append(next_)
    return possible_moves

def calc_distance(corner, check):
    return abs(corner[0]-check[0]) + abs(corner[1]-check[1])
    # return math.sqrt(pow(corner[0]-check[0], 2) + pow(corner[1]-check[1], 2))

def inc_point(a,b):
    return (a[0]+b[0], a[1]+b[1])

def create_grid(lights):
    possible = set()
    edges = set()
    corners = set()
    for k,v in lights.items():
        # print(k,v)
        match len(v):
            case 2:
                corners.add(k)
            case 3:
                edges.add(k)
            case 4:
                possible.add(k)

    assumed_size = int(math.sqrt(len(lights)))
    grid = [[0 for x in range(assumed_size)] for y in range(assumed_size)]

    starting_point = list(corners)[0]
    current = starting_point

    i = 0
    visited = set([starting_point])
    pos = (0,0)
    delta = (0,1)

    print("Current", current, lights[current])
    grid[pos[0]][pos[1]] = current
    pos = inc_point(pos, delta)

    queue = [list(lights[starting_point])[0]]

    while len(queue) > 0 and i < 10:
        current = queue.pop(0)
        if current in visited:
            continue
        print()
        print("Current", current, lights[current], queue)
        visited.add(current)

        possible = [x for x in lights[current] if x not in visited]
        for next_ in possible:
            possible_ = [x for x in lights[next_] if x not in visited]
            print(next_, possible_)
            if next_ not in visited and len(possible_) < 3:
                # print("Next", next_)
                queue.append(next_)

        if len(possible) == 1:
            # print(len(visited), len(lights))
            match delta:
                case (0,1):
                    delta = (1,0)
                case (1,0):
                    delta = (0,-1)
                case (0,-1):
                    delta = (-1,0)
                case (1,0):
                    delta = (0,1)
            print("Corner", current)
        grid[pos[0]][pos[1]] = current
        pos = inc_point(pos, delta)
            
        i += 1

    return grid

def display_grid(grid):
    for y, line in enumerate(grid):
        for y, val in enumerate(line):
            print(f"{val:<10}", end="")
        print()



@utils.performance_timer
def solve(input_file: str, target, bearings):
    print()
    lines = utils.read_lines(input_file)

    lights = defaultdict(set)
    for line in lines:
        light,connections = line.split("-")

        for connection in connections.split(","):
            lights[int(light)].add(int(connection))
            lights[int(connection)].add(int(light))

    print("Target", target, lights[target])
    print("Bearings", bearings)

    # grid = create_grid(lights)
    # display_grid(grid)
    edges = set()
    corners = set()
    for k,v in lights.items():
        # print(k,v)
        match len(v):
            case 2:
                corners.add(k)
            case 3:
                edges.add(k)
    queue = []
    visited = set()
    to_find = {}
    queue.append((target, []))
    while len(queue) > 0:
        cur, path = queue.pop(0)
        if cur in visited:
            continue
        # print("Current:", cur, "Depth:", len(path), "Path", path)
        if cur == "2060":
            print("Found 2026", len(path))

        if cur in bearings or cur in edges:
            to_find[cur] = path
            if all(x in to_find for x in bearings):
                print("Found all points")
                break

        visited.add(cur)

        next_ = get_moves(cur, lights, lights)
        for pos in next_:
            if not pos in visited:
                path_ = path.copy()
                path_.append(cur)
                queue.append((pos, path_))

    print("From", target)
    for k,v in to_find.items():
        print("ID", k, "POS", bearings.get(k, "edge"), "Distance:", len(v))


    def find_point(bearings, to_find, lights):
        best = ((0,0), 1000000000000)
        # Usig mean square error to assume a point and check if that fits
        grid_size = int(math.sqrt(len(lights))+59)
        possible = []
        for y in range(grid_size):
            for x in range(grid_size):
                mse = 0
                pos = (y, x)
                checks = []
                for bearing in bearings:
                    calced = calc_distance(pos, bearings[bearing])
                    distance = len(to_find[bearing])
                    checks.append(distance==calced)

                if all(checks):
                    possible.append(pos)
                    # print(pos)
                    # return (pos,)
        return possible

    best = find_point(bearings, to_find, lights)
    # Since a lot of points will have the same manhattan distance we get a lot of possibilities
    print("#", len(best),"Possible solutions:", best)
    print()
    for point, pos in bearings.items():
        print(point, pos, lights[point])
    return best[0]

    # NOT 21,40|22,44|22,43|44,22|46,59|29,42|30,43|31,44|32,45|33,46|34,47|35,48|36,49|37,50|38,51|39,52
    
    # 18 Possible solutions: [(29, 42), (30, 43), (31, 44), (32, 45), (33, 46), (34, 47), (35, 48), (36, 49), (37, 50), 
    # (38, 51), 
    # (39, 52), 
    # (40, 53), 
    # (41, 54), 
    # (42, 55), 

    # (43, 56), 
    # (44, 57), WINNERR WINNER 
    # (45, 58), (46, 59)]
