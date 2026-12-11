def part1(input):
    result = 0
    for line in input:
        # Count distinct chars. Minimum sequence must have at least that length
        num_distinct_chars = len(set(line.replace('?', '')))

        if num_distinct_chars <= 1:
            result += 1
        else:
            sequence_length = num_distinct_chars
            while sequence_length <= len(line):
                # To check if length is valid, move all known chars to their index mod length
                # If there is overlap on any index, the length is not valid. Otherwise, it is
                if not has_modular_overlap(line, sequence_length):
                    result += sequence_length
                    break
                sequence_length += 1
                                
    return result

def part2(input):
    full_barcode = ''.join(line for line in input)
    return part1([full_barcode])

def has_modular_overlap(string, modulus):
    # For each modular idx, find all known chars mapped to it
    for modular_idx in range(modulus):
        char_at_modular_idx = ''
        for jump in range(int(len(string) / modulus) + 1):
            target_idx = modulus * jump + modular_idx

            # boundary check, last cycle may not be complete
            if target_idx >= len(string):
                continue

            # Check if char at index is a wildcard
            char_at_idx = string[modulus * jump + modular_idx]
            if char_at_idx != '?':
                if not char_at_modular_idx:
                    # First char to be mapped to this modular index
                    char_at_modular_idx = char_at_idx
                elif char_at_idx != char_at_modular_idx:
                    # Another distinct char was already mapped to this modular index
                    return True

    # No overlap found
    return False

def main():
    part1_example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day4/part1_example.txt', 'r').read().strip().split('\n')
    part2_example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day4/part2_example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day4/input.txt', 'r').read().strip().split('\n')

    # Part 1 Example
    result = part1(part1_example_input)
    print(f"Part 1 (example): {result}")

    # Part 1
    result = part1(input)
    print(f"Part 1: {result}")

    # Part 2 Example
    result = part2(part2_example_input)
    print(f"Part 2 (example): {result}")

    # Part 2
    result = part2(input)
    print(f"Part 2: {result}")

main()