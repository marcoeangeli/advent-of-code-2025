import math


def parse_input():
    coordinates = []
    circuits = []
    with open("day8-input.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            parts = line.split(",")
            coordinate = (int(parts[0]), int(parts[1]), int(parts[2][:-1]))

            coordinates.append(coordinate)
            circuits.append(set([coordinate]))

    return coordinates, circuits


def calculate_distance(coord_a, coord_b):
    return math.sqrt(
        (coord_a[0] - coord_b[0]) ** 2
        + (coord_a[1] - coord_b[1]) ** 2
        + (coord_a[2] - coord_b[2]) ** 2
    )


def calculate_distances(coordinates):
    num_of_coords = len(coordinates)
    coordinates_to_distance = {}
    for i in range(num_of_coords):
        coord_a = coordinates[i]
        for j in range(i + 1, num_of_coords):
            coord_b = coordinates[j]

            distance = calculate_distance(coord_a, coord_b)

            coordinates_to_distance[(coord_a, coord_b)] = distance

    return coordinates_to_distance


def find_circuit(coord, circuits):
    return [i for i, x in enumerate(circuits) if coord in x][0]


def connect(coord_a, coord_b, circuits: list[str]):
    circuit_a_i = find_circuit(coord_a, circuits)
    circuit_a = circuits[circuit_a_i]

    circuits.pop(circuit_a_i)

    if coord_b not in circuit_a:
        circuit_b_i = find_circuit(coord_b, circuits)
        circuit_b = circuits[circuit_b_i]

        circuits.pop(circuit_b_i)

        new_circuit = circuit_a.union(circuit_b)
    else:
        new_circuit = circuit_a

    circuits.append(new_circuit)


def solution():
    coordinates, circuits = parse_input()
    coordinates_to_distance = calculate_distances(coordinates)
    sorted_coordinates_to_distance = sorted(
        coordinates_to_distance.keys(), key=lambda x: coordinates_to_distance[x]
    )

    for coord_a, coord_b in sorted_coordinates_to_distance:
        connect(coord_a, coord_b, circuits)

        if len(circuits) == 1:
            return coord_a[0] * coord_b[0]

    raise ValueError("Something went wrong!")


print(solution())
