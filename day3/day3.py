def tile_in_map_and_tree(x, y, map):
    if x < 0 or x > len(map[0]) - 1:
        return False
    if y < 0 or y > len(map) - 1:
        return False
    return map[y][x] != "."


def squares_from_tile(x, y, map):
    amount = 0

    if map[y][x] == ".":
        return amount

    for x2 in range(x + 1, len(map[0])):
        if map[y][x2] == "#":
            delta = x2 - x
            if tile_in_map_and_tree(x, y + delta, map) and tile_in_map_and_tree(
                x + delta, y + delta, map
            ):
                amount += 1

    return amount


def part1():
    file_name = "sample"
    file_name = "input"
    with open(file_name, "r") as f:
        input = str(f.read())
    map = input.strip().split("\n")

    squares = 0
    for y in range(len(map)):
        for x in range(len(map[0])):
            squares += squares_from_tile(x, y, map)

    return squares


def squares_from_tile_rotate(x, y, map):
    amount = 0

    if map[y][x] == ".":
        return amount

    for y2 in range(y, len(map)):
        for x2 in range(x + 1, len(map[0])):
            if map[y2][x2] == "#":
                dx = x2 - x
                dy = y2 - y

                if not tile_in_map_and_tree(x - dy, y + dx, map):
                    continue
                if not tile_in_map_and_tree(x - dy + dx, y + dx + dy, map):
                    continue
                amount += 1

    return amount


def part2():
    file_name = "sample"
    file_name = "input"
    with open(file_name, "r") as f:
        input = str(f.read())
    map = input.strip().split("\n")

    squares = 0
    for y in range(len(map)):
        for x in range(len(map[0])):
            squares += squares_from_tile_rotate(x, y, map)

    return squares


if __name__ == "__main__":
    print(part1())
    print(part2())
