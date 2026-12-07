from solver import utils
from collections import defaultdict

def get_moves(cur, allowed, lights):
    possible_moves = []
    for next_ in lights[cur]:
        if next_ in allowed:
            possible_moves.append(next_)
    return possible_moves

def traverse_to(cur, allowed, lights, to_find, depth=[]):
    # print(cur, depth)
    if cur in to_find and len(depth) > 0:
        depth.append(cur)
        return [(cur, depth)]

    positions = []
    for next_ in lights[cur]:
        if (next_ in allowed or next_ in to_find) and not next_ in depth:
            depth_ = depth.copy()
            depth_.append(cur)
            positions += traverse_to(next_, allowed, lights, to_find, depth_)

    return positions

@utils.performance_timer
def solve(input_file: str):
    lines = utils.read_lines(input_file)

    lights = defaultdict(set)
    for line in lines:
        light,connections = line.split("-")

        for connection in connections.split(","):
            lights[light].add(connection)
            lights[connection].add(light)

    possible = set()
    edges = set()
    corners = set()
    centers = set()
    for k,v in lights.items():
        # print(k,v)
        match len(v):
            case 2:
                corners.add(k)
            case 3:
                edges.add(k)
            case 4:
                possible.add(k)

    # print(possible)
    print("Corners", corners)


    length_of_square = 0
    depth_to_search = 0
    print("Finding center of edges")
    for corner in corners:
        finds = traverse_to(corner, edges, lights, corners)
        for edge, path in finds:
            length_of_square = len(path)
            depth_to_search = int(len(path)/2)
            centers.add(path[int(len(path)/2)])

    print("Centers:", centers, "Length of Square", length_of_square, "Depth:", depth_to_search)

    move_scope = possible.union(centers)
    # print(move_scope)
    
    total_visited = {}
    visited = set()
    for center in centers:
        queue = []
        i = 0
        at_depth = set()

        queue.append((center, [0]))
        while len(queue) > 0 and i < 1000:
            cur, path = queue.pop(0)
            if cur in visited:
                continue
            # print("Current:", cur, "Depth:", len(path), "Path", path)
            # print("From", center, "Depth:", len(path), "Target depth", depth_to_search, "Current:", cur)
            if len(path)-1 == depth_to_search:
                # print("Found", cur, "At depth", depth_to_search)
                at_depth.add(cur)
                continue

            visited.add(cur)
            if len(path)-1 > depth_to_search:
                continue

            next_ = get_moves(cur, move_scope, lights)
            for pos in next_:
                if not pos in path and not pos in visited and len(path) <= depth_to_search:
                    path_ = path.copy()
                    path_.append(cur)
                    queue.append((pos, path_))
        total_visited[center] = at_depth


    center = set.intersection(*total_visited.values())
    return int(list(center)[0])
