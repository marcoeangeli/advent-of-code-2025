with open("day1-input.txt", "r") as f:
    instructions = []
    lines = f.readlines()
    for line in lines:
        value = int(line[1:])
        if "L" in line:
            value *= -1

        instructions.append(value)


current_value = 50
count = 0

for instruction in instructions:
    current_value = (current_value + instruction) % 100

    if current_value == 0:
        count += 1

print(count)
