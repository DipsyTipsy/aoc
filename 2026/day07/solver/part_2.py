from solver import utils
import re


def increment(from_, amount):
    return (from_[0]+amount[0], from_[1]+amount[1])

def between(from_, to_):
    dy,dx = (to_[0]-from_[0], to_[1]-from_[1])
    return (from_[0]+int(dy/2), from_[1]+int(dx/2))

def solve(input_file: str):
    lines = utils.read_lines(input_file)
    print()

    locations = {}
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

        locations[cur] = [operation, args]



    print(locations)
    print()
    print("Finding value of X")


    for i in range(1000):
        print()
        print("## NEW loop", i)
        for k,v in locations.items():
            print(k,v)

        new_locations = {}
        for location in locations:
            if not location in locations:
                continue
            op, args = locations[location]
            if not op:
                continue
            print()
            print("Loc", location, "Op", op, "Args", args)
            if all(isinstance(x, tuple) for x in args):
                print("Everything is ready")

                new_args = [op(*args)]
                op = None
                print(new_args)
            else:
                new_args = []
                for arg in args:
                    if isinstance(arg, str):
                        if not arg in locations:
                            new_args.append(arg)
                            new_locations[arg] = [None, ["Whut"]]
                            continue
                        elif val := locations[arg]:
                            print(val)
                            if not val[0]:
                                print("Value", val[1][0])
                                new_args.append(val[1][0])
                            else:
                                new_args.append(arg)
                            # if isinstance(val, tuple):
                            #     print("THIS WORKS", val)
                            #     new_args.append(val)
                            # else:
                            #     new_args.append(arg)
                        else:
                            new_args.append(arg)

                        # new_val = locations[arg]
                        # if not new_val[0]:
                        #     new_args.append(new_val[1][0])
                        # else:
                        #     new_args.append(new_val)
                        # print(arg, "->", new_val)
                    else:
                        new_args.append(arg)

            print("New args", new_args)
            new_locations[location] = [op, new_args]

        locations = new_locations
        

        print("SHOVEL:", locations["X"])
        if not locations["X"][0]:
            print("FOUND X", i) 
            break

    print(locations["HVQP"])
    print(locations["JVC"])

    return locations["X"][1][0]

