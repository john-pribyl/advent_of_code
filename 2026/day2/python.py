from collections import Counter, deque

def part1(input):
    char_map = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }
    current_index = 0
    distance_travelled = 0

    # Lookup next char's position and calculate distance
    for char in input:
        target_index = char_map[char]
        distance_travelled += 6 if target_index == current_index else (target_index - current_index) % 6
        current_index = target_index

    return distance_travelled
        

def part2(input):
    # Turn color pattern into a ring for easy rotations
    char_ring = deque()
    for char in 'roygbv':
        char_ring.append(char)

    # Turn input into a map of chars and their counts
    input_char_map = dict(Counter(input))

    distance_travelled = 0
    for _ in range(6):
        # If necessary, rotate the ring until landing on a char that's in the input
        rotations_required = 0
        while char_ring[0] not in input_char_map:
            char_ring.rotate(1)
            rotations_required += 1

        # First time on the char counts the rotations required. Subsequent occurence of a char are worth 6 rotations
        distance_travelled += (6 - rotations_required) + (6 * (input_char_map[char_ring[0]] - 1))
        # Once the char has been exhausted, remove from the map
        del(input_char_map[char_ring[0]])

        # Not all 6 roygbv chars may be in the input, so may terminate outer for loop early
        if not input_char_map:
            break

    return distance_travelled


def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day2/example.txt', 'r').read().strip()
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day2/input.txt', 'r').read().strip()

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