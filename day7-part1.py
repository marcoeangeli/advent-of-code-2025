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
        print(row)

    print("----------")


def solution():
    grid = parse_input()
    count = 0

    for i in range(1, len(grid)):
        for j in range(len(grid[i])):
            current = grid[i][j]
            above = grid[i - 1][j]
            beam = above == "S" or above == "|"

            if beam:
                if current == ".":
                    grid[i][j] = "|"
                if current == "^":
                    grid[i][j - 1] = "|"
                    grid[i][j + 1] = "|"
                    count += 1

    return count


print(solution())
