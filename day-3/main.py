def read_input(file_name: str) -> list[str]:
    result = []
    with open(file_name, "r") as file:
        for line in file:
            line = line.removesuffix("\n")
            result.append(line)
    return result


def part1():
    banks = read_input("./input.txt")

    result = 0

    for bank in banks:
        # find the 2 max values
        first = 0
        second = 0
        for i in range(len(bank)):
            x = int(bank[i])
            if x > first and i + 1 < len(bank):
                first = x
                second = 0
                for j in range(i + 1, len(bank)):
                    y = int(bank[j])
                    if y > second:
                        second = y
        max_val = int(str(first) + str(second))
        # print(max_val)
        result += max_val

    print(result)


def part2():
    banks = read_input("./input.txt")
    result = 0

    for bank in banks:
        # find the x max values
        num_of_values = 12
        max_values = [0] * num_of_values
        last_possible_index = num_of_values - 1
        last_largest_index = 0
        for index in range(num_of_values):
            for i in range(last_largest_index, len(bank) - last_possible_index + index):
                x = int(bank[i])
                if x > max_values[index]:
                    max_values[index] = x
                    last_largest_index = i + 1

        max_val = int("".join(list(map(lambda x: str(x), max_values))))
        # print(max_val)
        result += max_val

    print(result)


# part1()
part2()
