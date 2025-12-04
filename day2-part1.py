def within(value, x, y):
    return x <= value and value <= y


def even_length(value):
    return len(value) % 2 == 0


def invalid_id(value):
    if len(value) % 2 != 0:
        return False

    midpoint = len(value) // 2

    return value[:midpoint] == value[midpoint:]


def get_half(value):
    return value[: len(value) // 2]


def next_invalid_id(value):
    if not even_length(value):
        half = "1" + ("0" * (len(value) // 2))
        return half + half
    else:
        half = value[: len(value) // 2]
        candidate = half + half
        if int(value) <= int(candidate):
            return candidate

        half = str(int(half) + 1)

        return half + half


def previous_invalid_id(value):
    if not even_length(value):
        half = "9" * (len(value) // 2)
        return half + half
    else:
        half = value[: len(value) // 2]
        candidate = half + half
        if int(candidate) <= int(value):
            return candidate

        half = str(int(half) - 1)

        return half + half


def generate_invalid_ids_for_range(start, end):
    next_id = next_invalid_id(start)
    previous_id = previous_invalid_id(end)

    if int(previous_id) < int(next_id):
        return []

    if previous_id == next_id:
        return [int(previous_id)]

    half_start = get_half(next_id)
    half_end = get_half(previous_id)

    result = []
    for half in range(int(half_start), int(half_end) + 1):
        result.append(int(str(half) + str(half)))

    return result


def test_next_invalid_id():
    for value, expected in [
        ("123123", "123123"),
        ("123", "1010"),
        ("1110", "1111"),
        ("1234", "1313"),
    ]:
        result = next_invalid_id(value)
        assert result == expected


def test_previous_invalid_id():
    for value, expected in [
        ("123123", "123123"),
        ("1011", "1010"),
        ("1009", "99"),
        ("1110", "1010"),
    ]:
        result = previous_invalid_id(value)
        assert result == expected


input = "492410748-492568208,246-390,49-90,16-33,142410-276301,54304-107961,12792-24543,3434259704-3434457648,848156-886303,152-223,1303-1870,8400386-8519049,89742532-89811632,535853-567216,6608885-6724046,1985013826-1985207678,585591-731454,1-13,12067202-12233567,6533-10235,6259999-6321337,908315-972306,831-1296,406-824,769293-785465,3862-5652,26439-45395,95-136,747698990-747770821,984992-1022864,34-47,360832-469125,277865-333851,2281-3344,2841977-2953689,29330524-29523460"
ranges = input.split(",")

result = []

for r in ranges:
    split = r.split("-")
    start = split[0]
    end = split[1]

    result += generate_invalid_ids_for_range(start, end)

print(sum(result))
