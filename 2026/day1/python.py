def part1(input, sort_descending=True):
    # build and sort map of ids with their counts
    id_counts = {}
    for line in input:
        id_counts[int(line)] = 1 if int(line) not in id_counts else id_counts[int(line)] + 1

    sorted_counts = sorted(id_counts.items(), key=lambda item: item[1], reverse=sort_descending)

    # multiply first three entries in the map    
    running_total = 1
    for idx in range(3):
        running_total *= sorted_counts[idx][0]

    return running_total

def part2(input):
    return part1(input, sort_descending=False)


def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day1/example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day1/input.txt', 'r').read().strip().split('\n')

    # Part 1 Example
    result = part1(example_input)
    print(f"Part 1 (example): {result}")

    # Part 1
    result = part1(input)
    print(f"Part 1: {result}")

    # Part 2 Example
    result = part2(example_input)
    print(f"Part 2 (example): {result}")

    # Part 2
    result = part2(input)
    print(f"Part 2: {result}")

main()