def get_parsed_input():
    parsed_input = []

    with open("day3-input.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            parsed_line = [int(x) for x in list(line.strip())]
            parsed_input.append(parsed_line)

    return parsed_input


def get_max_joltage(bank, size):
    if size == 1:
        return max(bank)

    first_num = max(bank[: -(size - 1)])

    first_num_index = bank.index(first_num)
    other_batteries = bank[first_num_index + 1 :]

    rest = get_max_joltage(other_batteries, size - 1)

    joltage = (first_num * (10 ** (size - 1))) + rest

    return joltage


def solution():
    parsed_input = get_parsed_input()
    joltages = []
    for bank in parsed_input:
        joltage = get_max_joltage(bank, 12)
        joltages.append(joltage)

    return sum(joltages)


print(solution())
