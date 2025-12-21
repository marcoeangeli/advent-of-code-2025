def parse_input():
    with open("day6-input.txt", "r") as f:
        grid = []
        lines = f.readlines()
        for line in lines:
            grid.append(line.split())

    return grid


def operate(x, y, operator):
    if operator == "+":
        return int(x) + int(y)
    if operator == "*":
        return int(x) * int(y)

    raise ValueError(f"Incorrect operator: {operator}")


def solution():
    grid = parse_input()
    width = len(grid[0])
    height = len(grid)

    solution = [None] * width
    for i in range(height - 1):
        for j in range(width):
            if solution[j] is None:
                solution[j] = grid[i][j]
            else:
                operator = grid[height - 1][j]
                solution[j] = operate(grid[i][j], solution[j], operator)

    return sum(solution)


print(solution())
