def parse_input():
    grid = []
    with open("day4-input.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            row = [x for x in list(line.strip())]
            grid.append(row)

    return grid


def is_accessible(x, y, grid):
    rolls = 0

    for x_d in range(-1, 2):
        for y_d in range(-1, 2):
            if x_d == 0 and y_d == 0:
                continue

            x_t = x + x_d
            y_t = y + y_d

            if x_t < 0:
                continue

            if len(grid) - 1 < x_t:
                continue

            if y_t < 0:
                continue

            if len(grid[x]) - 1 < y_t:
                continue

            if grid[x_t][y_t] == "@":
                rolls += 1

    return rolls < 4


def solution():
    grid = parse_input()

    accessible_rolls = []

    for x in range(len(grid)):
        for y in range(len(grid[x])):
            if grid[x][y] != "@":
                continue

            accessible = is_accessible(x, y, grid)

            if accessible:
                accessible_rolls.append((x, y))

    return len(accessible_rolls)


print(solution())
