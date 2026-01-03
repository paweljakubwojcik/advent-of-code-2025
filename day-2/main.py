# reads the ids
def read_input(file_name: str):
    result = []
    with open(file_name, "r") as file:
        for line in file:
            line = line.removesuffix("\n")
            for id in line.split(","):
                result.append(id)
    return result


def part1():

    def is_valid_id(id: int) -> bool:
        id = str(id)
        firstpart, secondpart = id[: len(id) // 2], id[len(id) // 2 :]
        if firstpart == secondpart:
            return False
        return True

    ids = read_input("./input.txt")
    all_invalid_ids = []

    for id_range in ids:
        all_ids_in_range = []
        start, end = id_range.split("-")
        for id in range(int(start), int(end) + 1):
            all_ids_in_range.append(id)
            if not is_valid_id(id):
                all_invalid_ids.append(id)

    result = 0
    for id in all_invalid_ids:
        result += id

    print(result)


def part2():
    def is_valid_id(id: int) -> bool:
        id = str(id)
        id_len = len(id)
        min_len = 1
        max_len = int(id_len / 2)
        is_valid = True

        for length in range(min_len, max_len + 1):
            sequence = id[:length]
            start = 0
            end = length
            is_sequence_repeating = True
            while start < id_len:
                next_part = id[start:end]
                if sequence != next_part: 
                    is_sequence_repeating = False
                    break
                start += length
                end += length
            if is_sequence_repeating:
                is_valid = False
                break
        
        return is_valid

    ids = read_input("./input.txt")
    all_invalid_ids = []

    for id_range in ids:
        all_ids_in_range = []
        start, end = id_range.split("-")
        for id in range(int(start), int(end) + 1):
            all_ids_in_range.append(id)
            if not is_valid_id(id):
                all_invalid_ids.append(id)

    result = 0
    print(all_invalid_ids)
    for id in all_invalid_ids:
        result += id

    print(result)


# part1()
part2()
