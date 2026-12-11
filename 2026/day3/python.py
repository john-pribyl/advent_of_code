def part1(input, include_rotations = False):
    num_squares = 0
    height = len(input)
    width = len(input[0])
    for row_idx, row in enumerate(input):
        for col_idx, char in enumerate(row):
            # Check for top-left corner tree
            if char == '#':
                max_square_dimension = min(len(input) - row_idx, len(input[0]) - col_idx)
                for square_dimension in range(1, max_square_dimension):
                    # Check for other three corners at this dimension
                    if input[row_idx][col_idx + square_dimension] == '#' \
                        and input[row_idx + square_dimension][col_idx] == '#' \
                        and input[row_idx + square_dimension][col_idx + square_dimension] == '#':
                        num_squares += 1

                # Check for rotations if prompted
                if include_rotations:
                    # The max square dimension would be the Manhattan distance between this spot
                    # and the bottom-right corner
                    max_square_dimension = (height - row_idx) + (width - col_idx)
                    for square_dimension in range(1, max_square_dimension):
                        for rotation_idx in range(1, square_dimension):
                            top_right_x, top_right_y = (row_idx + rotation_idx, col_idx + square_dimension - rotation_idx)
                            bottom_right_x, bottom_right_y = (row_idx + square_dimension, col_idx + square_dimension - (2 * rotation_idx))
                            bottom_left_x, bottom_left_y = (row_idx + square_dimension - rotation_idx, col_idx - rotation_idx)
                            if is_inbounds(top_right_x, top_right_y, height, width) and input[top_right_x][top_right_y] == '#' \
                                and is_inbounds(bottom_right_x, bottom_right_y, height, width) and input[bottom_right_x][bottom_right_y] == '#' \
                                and is_inbounds(bottom_left_x, bottom_left_y, height, width) and input[bottom_left_x][bottom_left_y] == '#':
                                # print(f"{square_dimension}, {rotation_idx}: {(row_idx, col_idx)}, {(top_right_x, top_right_y)}, {(bottom_right_x, bottom_right_y)}, {(bottom_left_x, bottom_left_y)}")
                                num_squares += 1

    return num_squares

def part2(input):
    return part1(input, True)

def is_inbounds(row, col, width, height):
    return row >= 0 and row < height and col >= 0 and col < width


def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day3/example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day3/input.txt', 'r').read().strip().split('\n')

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