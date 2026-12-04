def part1(data):
    square_count = 0
    rows, cols = len(data), len(data[0])

    for row in range(rows - 1):
        for col in range(cols - 1):
            if data[row][col] != "#":
                continue

            for d in range(1, min(rows - row, cols - col)):
                if data[row + d][col] == "#" and data[row][col + d] == "#" and data[row + d][col + d] == "#":
                    square_count += 1
                
    print("Part 1: ", square_count)

def part2(data):
    square_count = 0

    print("Part 2: ", square_count)

with open("input/day_03.txt", 'r') as file:
# with open("input_test/day_03.txt", 'r') as file:
    data = file.read().splitlines()
    part1(data)
    part2(data)