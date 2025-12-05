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


def solution():
    ranges, ingredients = parse_input()

    fresh_ingredients = 0

    sorted_ranges = sorted(ranges, key=lambda x: x[0])
    max_included = -1

    for r in sorted_ranges:
        start = max(r[0], max_included + 1)
        end = r[1]

        new_fresh_incredients = end - start + 1
        if new_fresh_incredients > 0:
            fresh_ingredients += new_fresh_incredients

        max_included = max(end, max_included)
    return fresh_ingredients


print(solution())
