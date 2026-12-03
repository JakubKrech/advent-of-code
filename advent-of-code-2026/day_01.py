from heapq import heappush, heappop
from collections import defaultdict

def part1(data):
    counts = defaultdict(int)
    min_heap = []

    for x in data:
        counts[x] += 1

    for number, count in counts.items():
        heappush(min_heap, (-count, number))

    result = 1
    for x in range(3):
        result *= int(heappop(min_heap)[1])

    print("Part 1: ", result)

def part2(data):
    counts = defaultdict(int)
    min_heap = []

    for x in data:
        counts[x] += 1

    for number, count in counts.items():
        heappush(min_heap, (-count, number))

    result = 1
    for x in range(3):
        result *= int(heappop(min_heap)[1])

    print("Part 2: ", result)

with open("input/day_01.txt", 'r') as file:
	data = file.read().splitlines()
	part1(data)
	part2(data)