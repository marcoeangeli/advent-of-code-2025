def parse_input():
    grid = []
    with open("day5-input.txt", "r") as f:
        lines = f.readlines()
        ranges = []
        ingredients = []

        range_mode = True
        for line in lines:
            if line.strip() == "":
                range_mode = False
                continue

            if range_mode:
                parts = line.strip().split("-")
                ranges.append((int(parts[0]), int(parts[1])))
            else:
                ingredients.append(int(line.strip()))

    return ranges, ingredients


def is_fresh(ranges, ingredient):
    for r in ranges:
        if r[0] <= ingredient and ingredient <= r[1]:
            return True
    return False


def solution():
    ranges, ingredients = parse_input()

    fresh_ingredients = [i for i in ingredients if is_fresh(ranges, i)]

    return len(fresh_ingredients)


print(solution())
