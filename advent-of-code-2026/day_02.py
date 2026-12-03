from heapq import heappush, heappop
from collections import defaultdict

def part1(path, program):
    total_distance = 0
    index = 1

    for letter in program:
        while path[index] != letter:
            index = 0 if index + 1 >= len(path) else index + 1
            total_distance += 1

        index = 0 if index + 1 >= len(path) else index + 1
        total_distance += 1

    print("Part 1: ", total_distance)

def part2(path, program):
    letter_counts = defaultdict(int)

    for letter in program:
        letter_counts[letter] += 1

    index = 0
    total_distance = 0

    while letter_counts:
        possible_distances_heap = []

        for letter in letter_counts.keys():
            distance = 1
            curr_index = 0 if index + 1 >= len(path) else index + 1

            while path[curr_index] != letter:
                distance += 1
                curr_index = 0 if curr_index + 1 >= len(path) else curr_index + 1

            heappush(possible_distances_heap, (-distance, letter, curr_index))

        selected = heappop(possible_distances_heap)
        chosen_letter, chosen_distance, new_index = selected[1], -selected[0], selected[2]

        index = new_index
        total_distance += chosen_distance
        
        if letter_counts[chosen_letter] == 1:
            del letter_counts[chosen_letter]
        else:
            letter_counts[chosen_letter] -= 1

        # print(chosen_letter, end="")
    # print("")

    print("Part 2: ", total_distance)

with open("input/day_02.txt", 'r') as file:
    data = file.read().splitlines()
    path = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

    for program in data:
        # print(program)
        part1(path, program)
        part2(path, program)