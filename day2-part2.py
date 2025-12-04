def even_length(value, factor):
    return len(value) % factor == 0


def get_half(value, factor):
    return value[: len(value) // factor]


def next_invalid_id(value, factor):
    if not even_length(value, factor):
        half = "1" + ("0" * (len(value) // factor))
    else:
        half = value[: len(value) // factor]
        candidate = half * factor
        if int(value) <= int(candidate):
            return candidate

        half = str(int(half) + 1)

    return half * factor


def previous_invalid_id(value, factor):
    if not even_length(value, factor):
        half = "9" * (len(value) // factor)
    else:
        half = value[: len(value) // factor]
        candidate = half * factor
        if int(candidate) <= int(value):
            return candidate

        half = str(int(half) - 1)

    return half * factor


def generate_invalid_ids_for_range(start, end, factor):
    next_id = next_invalid_id(start, factor)
    previous_id = previous_invalid_id(end, factor)

    if int(previous_id) < int(next_id):
        return []

    if previous_id == next_id:
        return [int(previous_id)]

    half_start = get_half(next_id, factor)
    half_end = get_half(previous_id, factor)

    result = set()
    for half in range(int(half_start), int(half_end) + 1):
        result.add(int(str(half) * factor))

    return result


input = "492410748-492568208,246-390,49-90,16-33,142410-276301,54304-107961,12792-24543,3434259704-3434457648,848156-886303,152-223,1303-1870,8400386-8519049,89742532-89811632,535853-567216,6608885-6724046,1985013826-1985207678,585591-731454,1-13,12067202-12233567,6533-10235,6259999-6321337,908315-972306,831-1296,406-824,769293-785465,3862-5652,26439-45395,95-136,747698990-747770821,984992-1022864,34-47,360832-469125,277865-333851,2281-3344,2841977-2953689,29330524-29523460"

ranges = input.split(",")

result = set()

for r in ranges:
    split = r.split("-")
    start = split[0]
    end = split[1]

    for factor in range(2, len(end) + 1):
        result_for_factor = generate_invalid_ids_for_range(start, end, factor)
        result = result.union(result_for_factor)


print(sum(result))
