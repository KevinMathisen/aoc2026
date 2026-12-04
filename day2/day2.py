def get_delta(next_pos, current_pos):
    if next_pos > current_pos:
        return next_pos - current_pos
    else:
        return next_pos + (6 - current_pos)


def part1():
    # file_name = "sample"
    file_name = "input"
    with open(file_name, "r") as f:
        input = str(f.read())
    program_steps = input.strip()

    map = "roygbv"

    distance_traveled = 0
    relative_pos = 0

    for step in program_steps:
        next_pos = map.index(step)
        distance_traveled += get_delta(next_pos, relative_pos)
        relative_pos = next_pos

    return distance_traveled


def part2():
    # file_name = "sample"
    file_name = "input"
    with open(file_name, "r") as f:
        input = str(f.read())
    program_steps = input.strip()

    map = "roygbv"

    distance_traveled = 0
    relative_pos = 0

    while len(program_steps):
        # find longest delta among possible steps
        highest_delta = 0
        selected_color = ""
        selected_next_pos = 0
        for color in map:
            if color in program_steps:
                next_pos = map.index(color)
                delta = get_delta(next_pos, relative_pos)
                if delta > highest_delta:
                    highest_delta = delta
                    selected_color = color
                    selected_next_pos = next_pos

        distance_traveled += highest_delta
        relative_pos = selected_next_pos
        program_steps = program_steps.replace(selected_color, "", 1)
        print(program_steps)

    return distance_traveled


if __name__ == "__main__":
    print(part1())
    print(part2())
