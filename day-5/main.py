#!/usr/bin/env python3.9

from typing import Tuple, List


def read_input(file_name: str) -> Tuple[List[str], List[str]]:
    result = ([], [])
    idx = 0
    with open(file_name, "r") as file:
        for line in file:
            line = line.removesuffix("\n")
            if line == "":
                idx = idx + 1
                continue
            # Default: append each raw line string to the first list.
            result[idx].append(line)
    return result


def findIfInRange(item: str, itemRanges: List[Tuple[str, str]]):
    for (min, max) in itemRanges:
        if int(item) <= int(max) and int(item) >= int(min):
            return True
    return False


def part1():
    (ranges, ingredientsIds) = read_input('./input.txt')
    # print(ranges, ingredientsIds)
    ranges = list(map(lambda x: tuple(x.split("-")), ranges))

    count = 0
    for id in ingredientsIds:
        isInRange = findIfInRange(id, ranges)
        if isInRange:
            count = count + 1


def countElementsInRange(rangeIds):
    return int(rangeIds[1]) - int(rangeIds[0]) + 1


def part2():
    (ranges, ingredientsIds) = read_input('./input.txt')
    # print(ranges, ingredientsIds)
    ranges = list(map(lambda x: tuple(x.split("-")), ranges))

    collapsedRanges = []

    def tryInsertAtIndex(idRange, index):
        if index < 0:
            collapsedRanges.insert(0, idRange)
            return

        lastRange = collapsedRanges[index]
        if int(idRange[0]) > int(lastRange[1]):
            collapsedRanges.insert(index + 1, idRange)
            return
        if int(idRange[1]) < int(lastRange[0]):
            tryInsertAtIndex(idRange, index - 1)
            return
        if int(idRange[0]) <= int(lastRange[0]) and int(idRange[1]) >= int(lastRange[1]):
            collapsedRanges.pop(index)
            tryInsertAtIndex(idRange, index - 1)
            return
        if int(lastRange[0]) <= int(idRange[0]) <= int(lastRange[1]) or int(lastRange[0]) <= int(idRange[1]) <= int(lastRange[1]):
            # join the ranges
            collapsedRanges.pop(index)
            mergedRange = (min(idRange[0], lastRange[0]), 
                           max(idRange[1], lastRange[1]))
            tryInsertAtIndex(mergedRange, index - 1)
            return
        

    for idRange in ranges:
        index = len(collapsedRanges) - 1
        tryInsertAtIndex(idRange, index)
        # print(collapsedRanges)

    # print(collapsedRanges)

    count = 0
    for r in collapsedRanges:
        counted = countElementsInRange(r)
        print("+", counted)
        count = count + counted
    print(count)


# part1()
part2()
