def parse_input():
    grid = []
    with open("day7-input.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            split = list(line[:-1])
            grid.append(split)
    return grid


def pretty_print_grid(grid):
    for row in grid:
        for item in row:
            to_p = str(item)
            print(f"{to_p}", end="")  # Format with width 2
        print()  # New line after each row

    print("----------")


def increase_realities(grid, i, j, realities):
    value = grid[i][j]
    new_value = value

    if value == ".":
        new_value = realities
    if isinstance(value, int):
        new_value = value + realities

    grid[i][j] = new_value


def solution():
    grid = parse_input()
    count = 0

    for i in range(1, len(grid)):
        for j in range(len(grid[i])):
            current = grid[i][j]
            above = grid[i - 1][j]
            realities = None
            if above == "S":
                realities = 1
            if isinstance(above, int):
                realities = above

            if realities is not None:
                if current == "." or isinstance(current, int):
                    increase_realities(grid, i, j, realities)
                if current == "^":
                    increase_realities(grid, i, j - 1, realities)
                    increase_realities(grid, i, j + 1, realities)

    return sum(filter(lambda x: isinstance(x, int), grid[-1]))


print(solution())
