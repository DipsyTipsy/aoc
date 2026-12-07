from solver import solve_1, solve_2


def test_part_1():
    print("\n# Part 1:")
    output = solve_1("./task_input/test_1.txt")

    if output is None:
        return False

    assert output == 6

    output_1 = solve_1("./task_input/input.txt")
    print("# Part 1 solution:", output_1)


def test_part_2():
    print("\n# Part 2:")
    output = solve_2("./task_input/test_2.txt", 7, {1:(11,20),2:(10,22),3:(12,20)})

    if output is None:
        return True

    assert output == (12,22)
    # return

    output_2 = solve_2("./task_input/input.txt", 2026, {1:(47,30),2:(29,59),3:(56,35)})
    # output_2 = solve_2("./task_input/input.txt", 1298, {1:(47,30),2:(29,59),3:(56,35)})
    # output_2 = solve_2("./task_input/input.txt", 3, {1:(47,30),2:(29,59),3:(56,35)})
    # output_2 = solve_2("./task_input/input.txt", 1, {1:(47,30),2:(29,59),3:(56,35)})
    print("# Part 2 solution:", output_2)
