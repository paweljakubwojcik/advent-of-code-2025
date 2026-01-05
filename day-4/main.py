def read_input(file_name: str) -> list[str]:
    result = []
    with open(file_name, "r") as file:
        for line in file:
            line = line.removesuffix("\n")
            result.append(list(line))
    return result



def part1():
    matrix = read_input('./input.txt')
    
    valid_positions = []
    for y in range(len(matrix)):
        row = matrix[y]
        for x in range(len(row)):
            el = row[x]
            if el != '@':
                continue
            # check all adjacent positions
            count = 0
            for i in range(max(0, x - 1), min(x + 2, len(row))):
                for j in range(max(0, y - 1), min(y + 2, len(matrix))):
                    if i == x and j == y:
                        continue
                    adj = matrix[j][i]
                    if adj == "@":
                        count += 1
            if count < 4:
                valid_positions.append((x, y))

    for (x,y) in valid_positions:
        matrix[y][x] = "x"

    for row in matrix:
        print("".join(row))

    print(len(valid_positions))


def part2():
    matrix = read_input('./input.txt')
    
    total_removed = 0

    while True:
        valid_positions = []

        for y in range(len(matrix)):
            row = matrix[y]
            for x in range(len(row)):
                el = row[x]
                if el != '@':
                    continue
                # check all adjacent positions
                count = 0
                for i in range(max(0, x - 1), min(x + 2, len(row))):
                    for j in range(max(0, y - 1), min(y + 2, len(matrix))):
                        if i == x and j == y:
                            continue
                        adj = matrix[j][i]
                        if adj == "@":
                            count += 1
                if count < 4:
                    valid_positions.append((x, y))

        if len(valid_positions) == 0:
            break

        for (x,y) in valid_positions:
            matrix[y][x] = "."
        total_removed += len(valid_positions)

    print(total_removed)




# part1()
part2()