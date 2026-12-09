possible_values = set()


def base10_to_oct(base_10):
    if base_10 == 0:
        return 0
    base_8_numbers = []
    while base_10 > 0:
        base_8_numbers.append(str(base_10 % 8))
        base_10 //= 8
    return int("".join(reversed(base_8_numbers)))


def get_value_from_button(current_value, button):
    if button == "null":
        return current_value
    elif button.startswith("*"):
        return current_value * int(button[1:])
    elif button.startswith("/"):
        return int(current_value / float(button[1:]))
    elif "->" in button:
        numbers = list(str(current_value))
        numbers = [number if number != button[0] else button[-1] for number in numbers]
        return int("".join(numbers))
    elif "oct" in button:
        return base10_to_oct(current_value)
    elif "bksp" in button:
        numbers = str(current_value)
        if len(numbers) == 1:
            return 0
        return int(numbers[:-1])

    # if only number
    return int(str(current_value) + button)


def sum_of_possible_numbers(buttons, remaining_presses, current_value):
    if remaining_presses == 0:  # Only return unique values
        if current_value in possible_values:
            return
        possible_values.add(current_value)
        return

    for button in buttons:
        new_value = get_value_from_button(current_value, button)
        sum_of_possible_numbers(buttons, remaining_presses - 1, new_value)


def part1():
    file_name = "sample"
    file_name = "input"
    with open(file_name, "r") as f:
        input = str(f.read())
    buttons = [button[1:-1] for button in input.strip().split(" ")]

    sum_of_possible_numbers(buttons, 3, 0)

    return sum(possible_values)


def part2():
    file_name = "sample"
    file_name = "input"
    with open(file_name, "r") as f:
        input = str(f.read())
    buttons = [button[1:-1] for button in input.strip().split(" ")]

    possible_values_2 = set()
    numbers_to_check = set()
    numbers_to_check.add(0)

    while numbers_to_check:
        cur_value = numbers_to_check.pop()

        # add this number to the ones we can create
        possible_values_2.add(cur_value)

        for button in buttons:
            new_value = get_value_from_button(cur_value, button)
            if new_value > 9999:
                continue
            # If this value is checked, we can return
            if new_value in possible_values_2:
                continue
            numbers_to_check.add(new_value)

    return sum(possible_values_2)


if __name__ == "__main__":
    print(part1())
    print(part2())
