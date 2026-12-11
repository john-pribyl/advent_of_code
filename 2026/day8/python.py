import math

def part1(input):
    # Nothing fancy, just do what the problem says
    current_string = input[0].split(': ')[1]
    password_start = int(input[1].split(': ')[1]) 
    password_length = int(input[2].split(': ')[1])

    iteration = 1
    while True:
        substring = current_string[(iteration - 1):(2 *iteration)-1]
        reversed_substring = substring[::-1]
        current_string += reversed_substring

        # check condition and return
        if len(current_string) >= password_start + password_length:
            return current_string[password_start-1:password_start+password_length-1]

        iteration += 1

def part2(input): 
    password_increment = 100_000_000_000_000
    seed_string = input[0].split(': ')[1]
    password_start = int(input[1].split(': ')[1]) + password_increment
    password_length = int(input[2].split(': ')[1])

    # The string will get way too large, so need to use math.
    # For a given index, we can trace it back to where it came from in the previous iteration
    # We can repeate the tracing until we arrive at an index in the seed_string

    # The iterations append to the seed_string at lengths which are Triangular Number (like bowling pins)
    # So if we imagine each append like a row of bowling pins, we want to find what row a given index is in
    # The Triangular Root will give that row number. We can then find the value of the row number's Root
    # to get the starting index of the row, compute our row_position, then compute our new row_position in
    # the previous iteration.
    result = ''
    for char_idx in range(password_start - 1, password_start + password_length - 1):
        reduced_char_idx = char_idx
        while reduced_char_idx >= len(seed_string):
            adjusted_idx = reduced_char_idx - len(seed_string) # We don't count the seed_string in the bowling pins
            source_iteration_num = find_triangular_root(adjusted_idx)
            source_iteration_position = adjusted_idx - find_triangular_value(source_iteration_num)
            iteration_window_end = (2 * source_iteration_num) # since each iteration reverses, count back from the end of the previous iteration
            reduced_char_idx = iteration_window_end - source_iteration_position  

        result += seed_string[reduced_char_idx]

    return result                   

# Finds nearest triangular root less than given value (from Wikipedia)
def find_triangular_root(value):
    return int(math.floor((math.sqrt((8 * value) + 1) - 1) / 2))

# Finds value of the i-th Triangular Number (from Wikipedia)
def find_triangular_value(index):
    return int((index * (index + 1)) / 2)

def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day8/example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day8/input.txt', 'r').read().strip().split('\n')

    # Part 1 Example
    result = part1(example_input)
    print(f"Part 1 (example): {result}")

    # Part 1
    part1_result = part1(input)
    print(f"Part 1: {part1_result}")

    # Part 2 Example
    result = part2(example_input)
    print(f"Part 2 (example): {result}")

    # Part 2
    part2_result = part2(input)
    print(f"Part 2: {part2_result}")

main()