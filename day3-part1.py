def get_parsed_input():
    parsed_input = []

    with open("day3-input.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            parsed_line = [int(x) for x in list(line.strip())]
            parsed_input.append(parsed_line)

    return parsed_input


def solution():
    parsed_input = get_parsed_input()
    joltages = []
    for bank in parsed_input:
        first_num = max(bank[:-1])
        first_num_index = bank.index(first_num)
        second_num = max(bank[first_num_index + 1 :])

        joltage = first_num * 10 + second_num
        joltages.append(joltage)

    return sum(joltages)


print(solution())
