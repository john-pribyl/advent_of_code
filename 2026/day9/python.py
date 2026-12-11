from collections import deque

DIRECTIONS = ['up', 'down', 'left', 'right']
OFFSETS = {
    'up': (-1,0),
    'down': (1,0),
    'left': (0,-1),
    'right': (0,1)
}
JUNCTION_PIECES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7, 
    'L': 11,
    'J': 13, 
}


def part1(input):
    # Parse grid to sparse map
    # Kind of like a Prereqs problem. any time a junction is placed, it may unlock neighboring nodes.
    # Put "unlocked" nodes into a queue, process them, and unlock neighbors
    position_map, determinable_nodes, initial_print_time = parse_grid(input)
    node_queue = deque(determinable_nodes)

    position_map, additional_print_time, node_queue = process_queue(position_map, input, node_queue)

    return initial_print_time + additional_print_time


# First pass through the input, parse all positions into a map.
# Take note of already-placed junctions,
# Take note of spots where a junction can be deduce
def parse_grid(input):
    determinable_nodes = []
    position_map = {}
    running_print_time = 0
    for row_idx, row in enumerate(input):
        for col_idx, col in enumerate(row):
            char = input[row_idx][col_idx]
            if char != '.':
                position_map[(row_idx, col_idx)] = char
                running_print_time += calc_print_time(char, row_idx, col_idx)
            else:
                is_determinable, junction, position_map = can_determine_node(row_idx, col_idx, input, position_map)
                if is_determinable:
                    determinable_nodes.append(((row_idx, col_idx), junction))

    return position_map, determinable_nodes, running_print_time

# Takes a queue of unlocked nodes and places junctions, potentially unlocking more nodes
def process_queue(position_map, grid, node_queue):
    running_print_time = 0
    while len(node_queue) > 0:
        node_position, junction = node_queue.popleft()

        # Check if we've already placed a junction here
        if node_position in position_map and position_map[node_position] in JUNCTION_PIECES:
            continue

        # Place junction and increment result
        position_map[node_position] = junction
        running_print_time += calc_print_time(junction, node_position[0], node_position[1])

        # Check if neighbors are unlocked
        for direction in DIRECTIONS:
            neighbor_row_idx, neighbor_col_idx = node_position[0] + OFFSETS[direction][0], node_position[1] + OFFSETS[direction][1]
            if (neighbor_row_idx, neighbor_col_idx) in position_map:
                continue

            is_determinable, junction, position_map = can_determine_node(neighbor_row_idx, neighbor_col_idx, grid, position_map)
            if is_determinable:
                # print(f"({neighbor_row_idx}, {neighbor_col_idx}) is unlocked and should be '{junction}'")
                node_queue.append(((neighbor_row_idx, neighbor_col_idx), junction))

    return position_map, running_print_time, node_queue


def can_determine_node(row_idx, col_idx, grid, position_map):
    height = len(grid)
    width = len(grid[0])    
    allowed_neighbor_junctions = {
        'up': set(['F', '7', '|', '.']),
        'down': set(['L', 'J', '|', '.']),
        'left': set(['F', 'L', '-', '.']),
        'right': set(['J', '7', '-', '.'])
    }
    # Nodes start with 4 possible connections. If we can rule out 2 of them, we can deduce the junction
    possible_connections = []
    neighboring_juctions = 0
    for direction in DIRECTIONS:
        neighbor_coords = row_idx + OFFSETS[direction][0], col_idx + OFFSETS[direction][1]

        if not is_inbounds(neighbor_coords[0], neighbor_coords[1], width, height):
            continue

        neighbor_char = position_map[neighbor_coords] if neighbor_coords in position_map else grid[neighbor_coords[0]][neighbor_coords[1]]
        if neighbor_char in allowed_neighbor_junctions[direction]:
            possible_connections.append((direction, neighbor_char))
            if neighbor_char in JUNCTION_PIECES:
                neighboring_juctions += 1

    # May have 3 open neighbors, but 2 of them are known junctions, in which case the '.' neighbors can be ignored
    if len(possible_connections) > 2 and neighboring_juctions == 2:
        trimmed_connections = []
        for direction, junction in possible_connections:
            if junction != '.':
                trimmed_connections.append((direction, junction))
        possible_connections = trimmed_connections

    possible_connections = set([direction for direction, _ in possible_connections])
    if len(possible_connections) == 2:
        junction_to_place = None
        if 'up' in possible_connections and 'left' in possible_connections:
            junction_to_place = 'J'
        if 'up' in possible_connections and 'right' in possible_connections:
            junction_to_place = 'L'
        if 'down' in possible_connections and 'left' in possible_connections:
            junction_to_place = '7'
        if 'down' in possible_connections and 'right' in possible_connections:
            junction_to_place = 'F'
        if 'left' in possible_connections and 'right' in possible_connections:
            junction_to_place = '-'
        if 'up' in possible_connections and 'down' in possible_connections:
            junction_to_place = '|'
        return (True, junction_to_place, position_map)
    
    return (False, None, position_map)

def is_inbounds(row, col, width, height):
    return row >= 0 and row < height and col >= 0 and col < width

def calc_print_time(junction, row_idx, col_idx):
    if junction not in JUNCTION_PIECES:
        return 0
    
    base_print_time = JUNCTION_PIECES[junction]
    row_factor = row_idx
    column_factor = 1000 * col_idx
    position_factor = 1 + row_factor + column_factor
    return base_print_time * position_factor

def print_grid(position_map, height, width):
    for row_idx in range(height):
        row = ['.'] * width
        for col_idx in range(width):
            if (row_idx, col_idx) in position_map:
                row[col_idx] = position_map[(row_idx, col_idx)]
        print(row)

def part2(input): 
    # Like part 1: parse input to map, take note of initial junctions and their print times, take note of "unlocked" nodes
    total_print_time = 0
    position_map, determinable_nodes, initial_print_time = parse_grid(input)
    node_queue = deque(determinable_nodes) 
    total_print_time += initial_print_time

    current_coords = (0,0)
    visited_nodes_in_circuit = ()
    while True:
        # Run Part 1 to get the board as filled in as possible
        position_map, additional_print_time, node_queue = process_queue(position_map, input, node_queue)
        total_print_time += additional_print_time

        # Pick a direction (first in DIRECTION_OFFSETS that is available)
        for direction in DIRECTIONS:
            neighor_coords = current_coords[0] + direction[0], current_coords[1] + direction[1]


        # - Follow the circuit, making sure not to revist nodes in visited_nodes, until reaching a '.'
        # 	- If we land back on (0,0), and we've visited all available nodes, success!
        # 	- If we are forced back onto any other visited node, We failed. Backtrack to the most recent assumption.
        # - Determine what junctions are available
        # 	- If no junctions will fit, an assumption was wrong. Backtrack to the most recent assumption
        # - Make an assumption from remaining options and place a junction
           

def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day9/example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day9/input.txt', 'r').read().strip().split('\n')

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