from collections import deque

DIRECTION_OFFSETS = [(-1,0), (1,0), (0,-1), (0,1)]

class Region:
    def __init__(self, start_row_idx, height, width):
        self.start_row_idx = start_row_idx
        self.height = height
        self.width = width

def part1(input):
    # Identify the regions in the input
    regions = []
    current_region = Region(0, None, len(input[0]))
    for row_idx, row in enumerate(input):
        if not row:
            current_region.height = row_idx - current_region.start_row_idx
            regions.append(current_region)
            current_region = Region(row_idx + 1, None, len(input[row_idx+1]))

    current_region.height = row_idx - current_region.start_row_idx + 1
    regions.append(current_region)


    result = 1
    # Go through each region and walk its robots to their shelters
    for region in regions:
        # parse region to a map, take note of robot start positions
        position_map = {}
        robot_start_positions = []
        for row_idx in range(region.start_row_idx, region.start_row_idx + region.height):
            for col_idx in range(region.width):
                char = input[row_idx][col_idx]
                position_map[(row_idx, col_idx)] = char
                if char == '@':
                    robot_start_positions.append((row_idx, col_idx))

        # have each robot find its shelter
        region_total_distance = 0
        for robot in robot_start_positions:
            distance = find_nearest_shelter(robot, position_map)
            region_total_distance += distance

        result *= region_total_distance

    return result

def find_nearest_shelter(robot_coords, region_map):
    # BFS to find nearest shelter
    queue = deque()
    queue.append((robot_coords, 0)) # coordinates, distance_from_start
    seen = set()
    path_chars = set(['.', 'S'])
    while len(queue) > 0:
        current_coords, current_distance = queue.popleft()
        # Check if we've been here
        if current_coords in seen:
            continue
        seen.add(current_coords)

        # Check if we're at a shelter
        if region_map[current_coords] == 'S':
            return current_distance

        # Look at neighbors for path
        row_idx, col_idx = current_coords
        for row_offset, col_offset in DIRECTION_OFFSETS:
            neighbor_coords = (row_idx + row_offset, col_idx + col_offset)
            if neighbor_coords in region_map and region_map[neighbor_coords] in path_chars:
                queue.append((neighbor_coords, current_distance + 1))

    # Couldn't reach a shelter
    print(f"Robot at position {robot_coords}: could not find shelter")
    return None, 0

def part2(input): 
    return 1         

def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day10/example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day10/input.txt', 'r').read().strip().split('\n')

    # Part 1 Example
    result = part1(example_input)
    print(f"Part 1 (example): {result}")

    # Part 1
    part1_result = part1(input)
    print(f"Part 1: {part1_result}")

    # # Part 2 Example
    # result = part2(example_input)
    # print(f"Part 2 (example): {result}")

    # # Part 2
    # part2_result = part2(input)
    # print(f"Part 2: {part2_result}")

main()