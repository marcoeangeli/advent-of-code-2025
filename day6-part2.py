import re


def parse_input():
    with open("day6-input.txt", "r") as f:
        rows = []
        lines = f.readlines()

        for line in lines[:-1]:
            rows.append(line[:-1])  # remove newline

    return rows, lines[-1].split()


def operate(x, y, operator):
    if operator == "+":
        return int(x) + int(y)
    if operator == "*":
        return int(x) * int(y)

    raise ValueError(f"Incorrect operator: {operator}")


def operate_on_row(numbers, operator):
    result = None
    for num in numbers:
        if result is None:
            result = int(num)
        else:
            result = operate(result, num, operator)
    return result


def pretty_print_rows(rows):
    for row in rows:
        print(row)
    print("----------")


def solution():
    rows, operators = parse_input()
    width = len(rows[0])

    outer_numbers = []
    inner_numbers = []

    for i in range(width):
        number = ""
        for row in rows:
            ch = row[i]
            if ch != " ":
                number += ch

        if number != "":
            inner_numbers.append(number)
        else:
            outer_numbers.append(inner_numbers)
            inner_numbers = []

    outer_numbers.append(inner_numbers)

    results = []
    for i in range(len(outer_numbers)):
        numbers = outer_numbers[i]
        operator = operators[i]

        results.append(operate_on_row(numbers, operator))

    return sum(results)


print(solution())
