def parse_input():
    coordinates = []
    with open("day9-input.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            parts = line.split(",")
            coordinate = (int(parts[0]), int(parts[1]))

            coordinates.append(coordinate)

    return coordinates


def calculate_area(coord_a, coord_b):
    width = abs(coord_a[0] - coord_b[0]) + 1
    height = abs(coord_a[1] - coord_b[1]) + 1

    return width * height


def solution():
    max_area = -1
    coordinates = parse_input()

    for i in range(len(coordinates) - 1):
        for j in range(i + 1, len(coordinates)):
            coord_a = coordinates[i]
            coord_b = coordinates[j]

            area = calculate_area(coord_a, coord_b)

            max_area = max(max_area, area)

    return max_area


print(solution())
