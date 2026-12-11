from collections import deque

def part1(input):
    # Parse input and convert to full adjacency map
    adjacency_map = parse_adjacency_map(input)

    # Identify edges, they have 2 or 3 connections
    edges = [id for (id, connections) in adjacency_map.items() if len(connections) < 4]

    # BFS from edges until finding the node furthest away
    visited_nodes = set()
    max_depth = 0
    max_depth_id = None
    queue = deque()
    for edge_id in edges:
        queue.append((edge_id, 0)) # id, connections, distance from edge

    while len(queue) > 0:
        node_id, node_depth = queue.popleft()

        # Check if we've been here before
        if node_id in visited_nodes:
            continue

        visited_nodes.add(node_id)

        # Update max depth reached
        if node_depth > max_depth:
            max_depth = node_depth
            max_depth_id = node_id

        # Visit neighbors
        for neighbor in adjacency_map[node_id]:
            if neighbor not in visited_nodes:
                queue.append((neighbor, node_depth + 1))

    return max_depth_id

def parse_adjacency_map(input):
    adjacency_map = {}
    for line in input:
        left_val, connected_vals = line.split('-')
        left_val = int(left_val)
        connected_vals = [int(val) for val in connected_vals.split(',')]
        for val in connected_vals:
            if left_val not in adjacency_map:
                adjacency_map[left_val] = set([val])
            else:
                adjacency_map[left_val].add(val)

            if val not in adjacency_map:
                adjacency_map[val] = set([left_val])
            else:
                adjacency_map[val].add(left_val)

    return adjacency_map

# Part two was a messy trainwreck, but got the star
def part2(input, val_to_find, is_example=False):
    adjacency_map = parse_adjacency_map(input)
    grid = parse_map_to_grid(adjacency_map)

    # Flip and rotate grid until is matches the given coordinates
    for flip_rotation_idx in range(8):
        is_oriented, translation = known_coordinate_values_correct(grid, is_example)
        if is_oriented:
            break

        # rotate grid
        grid = list(zip(*grid[::-1]))
        if flip_rotation_idx == 4:
            # flip grid
            grid = [row[::-1] for row in grid]


    # Find the required value in the oriented grid
    for row_idx in range(len(grid)):
        for col_idx in range(len(grid[0])):
            if grid[row_idx][col_idx] == val_to_find:
                return col_idx + 1 + translation[0], len(grid) - row_idx + translation[1]

    return 'Not Found'



def parse_map_to_grid(adjacency_map):
    remaining_items = len(adjacency_map.items())
    
    # Convert adjacency map to a grid.
    # Pick a corner and BFS to the next corner to make first row
    # Remove connections as we go, so the only remaining neighbor is down
    grid = []
    corners = set([id for (id, connections) in adjacency_map.items() if len(connections) == 2])
    current_node = corners.pop()
    first_row = [current_node]
    next_row = []
    while True:
        start_node = current_node
        neighbors = adjacency_map[current_node]
        if len(adjacency_map[start_node]) == 1:
            below_value = adjacency_map[start_node].pop()
            next_row.append(below_value)
            adjacency_map[below_value].remove(start_node)
            break

        for neighbor in neighbors:
            if len(adjacency_map[neighbor]) < 4:
                first_row.append(neighbor)
                current_node = neighbor
                break
        # Break link, so we don't traverse again
        adjacency_map[start_node].remove(current_node)
        adjacency_map[current_node].remove(start_node)
        if len(adjacency_map[start_node]) == 1:
            below_value = adjacency_map[start_node].pop()
            next_row.append(below_value)
            adjacency_map[below_value].remove(start_node)

    grid.append(first_row)
    remaining_items -= len(first_row)

    # With top row fixed, iterate to fill in the rest
    while remaining_items > 0: 
        current_row = next_row
        next_row = []
        for idx, current_node in enumerate(current_row):
            next_node = current_row[idx + 1] if idx < len(current_row) - 1 else None
            if next_node:
                adjacency_map[current_node].remove(next_node)
                adjacency_map[next_node].remove(current_node)
            if len(adjacency_map[current_node]) == 1:
                below_value = adjacency_map[current_node].pop()
                next_row.append(below_value)
                adjacency_map[below_value].remove(current_node)
        grid.append(current_row)
        remaining_items -= len(current_row)

    return grid

def known_coordinate_values_correct(grid, is_example):
    # Example check
    desired_ids_map = { 1: (11, 20), 2: (10, 22), 3: (12, 20)}
    if not is_example:
        desired_ids_map = { 1: (47, 30), 2: (29, 59), 3: (56, 35)}

    # convert current first id positions from matrix indexing to cartesian coordinates
    first_ids_map = {}
    for row_idx in range(len(grid)):
        for col_idx in range(len(grid[0])):
            if 1 <= grid[row_idx][col_idx] <= 3:
                first_ids_map[grid[row_idx][col_idx]] = (row_idx, col_idx)
    first_ids_cartesian = {
        1: (first_ids_map[1][1] + 1, len(grid) - first_ids_map[1][0]),
        2: (first_ids_map[2][1] + 1, len(grid) - first_ids_map[2][0]),
        3: (first_ids_map[3][1] + 1, len(grid) - first_ids_map[3][0])
    }

    # Figure out offsets needed to move the 1 node into the desired position
    pos_1_x_translation = desired_ids_map[1][0] - first_ids_cartesian[1][0]
    pos_1_y_translation = desired_ids_map[1][1] - first_ids_cartesian[1][1]

    # Apply that same translation to the 2 and 3 nodes and see if they land in the desired spots
    is_oriented = tuple(a + b for a, b in zip(first_ids_cartesian[2], (pos_1_x_translation, pos_1_y_translation))) == desired_ids_map[2] \
        and tuple(a + b for a, b in zip(first_ids_cartesian[3], (pos_1_x_translation, pos_1_y_translation))) == desired_ids_map[3]
    translation = (pos_1_x_translation, pos_1_y_translation)
    return is_oriented, translation


def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day6/example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day6/input.txt', 'r').read().strip().split('\n')

    # Part 1 Example
    result = part1(example_input)
    print(f"Part 1 (example): {result}")

    # Part 1
    result = part1(input)
    print(f"Part 1: {result}")

    # Part 2 Example
    result = part2(example_input, 7, True)
    print(f"Part 2 (example): {result}")

    # Part 2
    result = part2(input, 2026, False)
    print(f"Part 2: {result}")

main()