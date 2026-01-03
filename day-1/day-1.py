import math

def read_input(file_name: str):
    result = []
    with open(file_name, 'r') as file:
        for line in file:
            line = line.removesuffix('\n')
            result.append(line)
    
    return result

MAX_POSITION = 99
MIN_POSITION = 0

def part1():
    instruction_list = read_input('./day-1-input.txt')

    zeros = 0
    position = 50
    for entry in instruction_list:
        direction = entry[:1]
        amount = int(entry[1:])
        if direction == "L":
            position -= amount
        if direction == "R":
            position += amount
        

        num_of_rotations = 0
        if position > MAX_POSITION:
            num_of_rotations = math.floor(position / 100)
            position = position % 100
        elif position <= 0:
            # number of turns is result position / 100 + 1 only if we didnt started on 0, if we started on 0 then we would have to pass it to get to negative numbers
            num_of_rotations = math.floor(abs(position) / 100) + (1 if amount != abs(position) else 0)
            position = position % 100

        # print(entry, position, num_of_rotations)
       
        zeros += num_of_rotations


    print(zeros)


part1()
# part2()