from collections import deque
import numpy as np
from scipy.sparse import dok_matrix
from scipy.sparse.linalg import lsqr

class Instruction:
    def __init__(self, node, operation, coordinates=None, ref_node_1=None, ref_node_2=None):
        self.node = node
        self.operation = operation
        self.coordinates = coordinates
        self.ref_node_1 = ref_node_1
        self.ref_node_2 = ref_node_2

def part1(input):
    dependency_graph = {}
    prereqs_count_map = {}
    node_instructions_map = {}
    queue = deque()

    for line in input:
        # Parse line
        node, info = line.split(' is ')
        if info.startswith('at'):
            # Direct node location (no dependencies)
            coord_string = info[3:]
            x_coord, y_coord = coord_string.split(',')
            x_coord, y_coord = int(x_coord), int(y_coord)
            node_instructions_map[node] = Instruction(node, 'location', coordinates=(x_coord, y_coord))
            queue.append(node)
        elif info.startswith('between'):
            # Node between two other nodes (two dependencies)
            between_string = info[8:]
            ref_node_1, ref_node_2 = between_string.split(' and ')
            node_instructions_map[node] = Instruction(node, 'between', ref_node_1=ref_node_1, ref_node_2=ref_node_2)
            if node not in prereqs_count_map:
                prereqs_count_map[node] = 0
            prereqs_count_map[node] += 2
            for ref_node in [ref_node_1, ref_node_2]:
                if ref_node not in dependency_graph:
                    dependency_graph[ref_node] = set()
                dependency_graph[ref_node].add(node)
        else:
            # Node at set distance from another node (one dependency)
            offsets, ref_node = info.split(' from ')
            x_offset, y_offset = offsets.split(',')
            x_offset, y_offset = int(x_offset), int(y_offset)
            node_instructions_map[node] = Instruction(node, 'fixed_distance', coordinates=(x_offset, y_offset), ref_node_1=ref_node)
            if node not in prereqs_count_map:
                prereqs_count_map[node] = 0
            prereqs_count_map[node] += 1
            if ref_node not in dependency_graph:
                dependency_graph[ref_node] = set()
            dependency_graph[ref_node].add(node)


    # Process nodes as they unloack
    node_locations_map = {}
    while(len(queue) > 0):
        current_node = queue.popleft()
        if current_node == 'BH' or current_node == 'QDFJQ' or current_node == 'CFBNGG':
           print(f"Processing node {current_node}")
        instruction = node_instructions_map[current_node]
        if instruction.operation == 'location':
            node_locations_map[current_node] = instruction.coordinates
        elif instruction.operation == 'between':
            if instruction.ref_node_1 not in node_locations_map or instruction.ref_node_2 not in node_locations_map:
                continue
            ref_node_1_coords = node_locations_map[instruction.ref_node_1]
            ref_node_2_coords = node_locations_map[instruction.ref_node_2]
            node_x_coord = ref_node_1_coords[0] + int((ref_node_2_coords[0] - ref_node_1_coords[0]) / 2)
            node_y_coord = ref_node_1_coords[1] + int((ref_node_2_coords[1] - ref_node_1_coords[1]) / 2)
            node_locations_map[current_node] = (node_x_coord, node_y_coord)
        elif instruction.operation == 'fixed_distance':
            if instruction.ref_node_1 not in node_locations_map:
                continue
            ref_node_x, ref_node_y = node_locations_map[instruction.ref_node_1]
            x_offset, y_offset = instruction.coordinates
            node_locations_map[current_node] = (ref_node_x + x_offset, ref_node_y + y_offset)
        else:
            continue

        # Unlock dependents of node
        if current_node in dependency_graph:
            dependents = dependency_graph[current_node]
            # print(f"{current_node} satisfies prereqs of {dependents}")
            for dependent in dependents:
                prereqs_count_map[dependent] -= 1
                if prereqs_count_map[dependent] == 0:
                    # print(f"All prereqs of {dependent} satisfied")
                    queue.append(dependent)
        
    return node_locations_map['SHOVEL']

def part2(input): 
    # input is a system of equations. transform it into a giant list
    # of equations and use scipy to solve it (I ain't doin' that crap)
    
    coordinates = []
    # solve one axis at a time
    for axis_index in range(2): # axis_index: 0 for x axis, 1 for y axis
        linear_equations, distinct_nodes = parse_linear_equations(input, axis_index)
        
        # Determine dimensions of massive matrix
        height = len(input)
        width = len(distinct_nodes)

        # sort nodes so we can reliably map them to a column index in the giant matrix
        sorted_nodes = sorted(distinct_nodes)
        column_map = {name: idx for idx, name in enumerate(sorted_nodes)} # map of node to column index

        # create matrix full of 0s. one line for each input
        matrix = dok_matrix((height, width), dtype=np.int64)
        right_hand_side = np.zeros(height, dtype=np.int64)

        # loop through the equations and fill in the matrix
        for row_idx, (coefficients, constant) in enumerate(linear_equations):
            right_hand_side[row_idx] = constant
            for node_name, coeff in coefficients.items():
                matrix[row_idx, column_map[node_name]] = coeff

        # solve with scipy
        solution, *_ = lsqr(
            matrix.tocsr(),
            right_hand_side,
            # need very tight tolerances or scipy will give up too soon
            atol=.00000001,
            btol=.00000001,
        )
        coordinates.append(round(solution[column_map['X']]))
        
    return coordinates


def parse_linear_equations(input, axis_index): # axis_index: 0 for x axis, 1 for y_axis
    equations = [] # elements will be ({ node: 1, ... }, coordinate)
    distinct_nodes = set()

    # only work for one coordinate value at a time: x or y
    for line in input:
        node, info = line.split(' is ')
        if info.startswith('at'):
            # Direct node location
            coord_string = info[3:]
            x_coord, y_coord = coord_string.split(',')
            axis_coord_value = (int(x_coord), int(y_coord))[axis_index]
            equations.append(({ node: 1}, axis_coord_value))
            distinct_nodes.add(node)
        elif info.startswith('between'):
            # Node between two other nodes
            between_string = info[8:]
            ref_node_1, ref_node_2 = between_string.split(' and ')
            equations.append(({ node: 2, ref_node_1: -1, ref_node_2: -1}, 0))
            distinct_nodes.add(node)
            distinct_nodes.add(ref_node_1)
            distinct_nodes.add(ref_node_2)
        else:
            # Node at set distance from another node
            offsets, ref_node = info.split(' from ')
            x_offset, y_offset = offsets.split(',')
            axis_coord_value = (int(x_offset), int(y_offset))[axis_index]
            equations.append(({ node: 1, ref_node: -1}, axis_coord_value))
            distinct_nodes.add(node)
            distinct_nodes.add(ref_node)

    return equations, list(distinct_nodes)

def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day7/example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day7/input.txt', 'r').read().strip().split('\n')

    # Part 1 Example
    result = part1(example_input)
    print(f"Part 1 (example): {result}")

    # Part 1
    part1_result = part1(input)
    print(f"Part 1: {part1_result}")

    # Part 2
    part2_result = part2(input)
    print(f"Part 2: {part2_result}")

main()