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

    if instruction < 0:
        rotation_value = (100 - current_value) % 100
    else:
        rotation_value = current_value

    new_count = (rotation_value + abs(instruction)) // 100
    count += new_count

    current_value = (current_value + instruction) % 100


print(count)
