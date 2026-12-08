def is_valid_instructions_for_barcode(init_instructions, barcode):
    instructions = list(init_instructions)
    # check if each instruction matches barcode
    # if barcode is ?, always pass. If instruction is ? and barcode is color, set this instruction to that color. If no match, return false
    for i in range(len(barcode)):
        instruction = instructions[i % len(instructions)]
        if barcode[i] == instruction or barcode[i] == "?":
            continue
        if barcode[i] != "?" and instruction == "?":
            instructions[i % len(instructions)] = barcode[i]
            continue
        return False
    return True


def get_min_required_instructions_for_barcode(barcode):
    for i in range(len(barcode)):
        if is_valid_instructions_for_barcode(barcode[: i + 1], barcode):
            return i + 1


def part1():
    file_name = "sample"
    file_name = "input"
    with open(file_name, "r") as f:
        input = str(f.read())
    barcodes = input.strip().split("\n")

    required_instructions = 0
    for barcode in barcodes:
        required_instructions += get_min_required_instructions_for_barcode(barcode)

    return required_instructions


def part2():
    file_name = "sample"
    file_name = "input"
    with open(file_name, "r") as f:
        input = str(f.read())
    barcode = "".join(input.strip().split("\n"))

    return get_min_required_instructions_for_barcode(barcode)


if __name__ == "__main__":
    print(part1())
    print(part2())
