from collections import deque


class Button:
    def __init__(self, operation, val1=None, val2=None):
        self.operation = operation
        self.val1 = val1
        self.val2 = val2

def part1(input, max_depth=3, max_value=None):
    buttons = parse_input(input)
    queue = deque()
    for button in buttons:
        queue.append((0, button, 1)) # current_value, button, depth

    # BFS of all button presses to depth of 3
    seen_values = set([0])
    while len(queue) > 0:
        current_value, button, depth = queue.popleft()

        # Apply button press
        next_value = press_button(button, current_value)
        
        # Part 2: skip values that are too high
        if max_value and next_value > max_value:
            continue

        if next_value not in seen_values:
            seen_values.add(next_value)

            # Queue up all other button presses (check depth first)
            if depth < max_depth:
                for button in buttons:
                    queue.append((next_value, button, depth + 1))

    return sum(seen_values)

def part2(input):
    return part1(input, 100_000, 9999)

def press_button(button, starting_value):
    if button.operation == 'append':
        return (starting_value * 10) + button.val1
    elif button.operation == 'multiply':
        return starting_value * button.val1
    elif button.operation == 'divide':
        return int(starting_value / button.val1)
    elif button.operation == 'replace':
        return int(str(starting_value).replace(str(button.val1), str(button.val2)))
    elif button.operation == 'base8':
        return int(format(starting_value, 'o'))
    elif button.operation == 'backspace':
        return int(starting_value / 10)
    else:
        return starting_value
    
def parse_input(input):
    buttons = []
    for line in input.split(' '):
        inner = line[1:len(line) - 1]

        if '*' in inner:
            val1 = int(inner[1:])
            buttons.append(Button('multiply', val1))
        elif '/' in inner:
            val1 = int(inner[1:])
            buttons.append(Button('divide', val1))
        elif '->' in inner:
            vals = inner.split('->')
            val1, val2 = int(vals[0]), int(vals[1])
            buttons.append(Button('replace', val1, val2))
        elif inner == 'oct':
            buttons.append(Button('base8'))
        elif inner == 'bksp':
            buttons.append(Button('backspace'))
        else:
            val1 = int(inner)
            buttons.append(Button('append', val1))

    return buttons


def main():
    example_input = open('/home/john/Documents/Projects/advent_of_code/2026/day5/example.txt', 'r').read().strip().split('\n')
    input = open('/home/john/Documents/Projects/advent_of_code/2026/day5/input.txt', 'r').read().strip().split('\n')

    # Part 1 Example
    result = part1(example_input[0])
    print(f"Part 1 (example): {result}")

    # Part 1
    result = part1(input[0])
    print(f"Part 1: {result}")

    # Part 2 Example
    result = part2(example_input[0])
    print(f"Part 2 (example): {result}")

    # Part 2
    result = part2(input[0])
    print(f"Part 2: {result}")

main()