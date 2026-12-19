from collections import Counter
from pathlib import Path

PATTERN = "roygbv"
COLOR_TO_INDEX = {color: idx for idx, color in enumerate(PATTERN)}
PATTERN_LEN = len(PATTERN)


def step_distance(from_pos: int, to_pos: int) -> int:
    # Calculate the distance in steps from one position to another in a circular pattern
    step = (to_pos - from_pos) % PATTERN_LEN
    return PATTERN_LEN if step == 0 else step


def total_distance(program: str, start_color: str = "r") -> int:
    # Initialize the starting position and total distance
    pos = COLOR_TO_INDEX[start_color]
    distance = 0

    # Iterate through each instruction in the program and calculate the distance
    for instruction in program:
        target = COLOR_TO_INDEX[instruction]
        distance += step_distance(pos, target)
        pos = target

    return distance


def max_rearranged_distance(program: str, start_color: str = "r") -> tuple[int, str]:
    # Count the occurrences of each color in the program
    counts = Counter(program)
    pos = COLOR_TO_INDEX[start_color]
    distance = 0
    rearranged = []

    # Calculate the total number of steps in the program
    total_steps = len(program)

    # Iterate through the total number of steps and rearrange the program to maximize distance
    for _ in range(total_steps):
        best_color = None
        best_step = -1

        for color, count in counts.items():
            if count == 0:
                continue
            step = step_distance(pos, COLOR_TO_INDEX[color])
            # Update the best color and step if the current step is greater than the best step found so far
            if step > best_step:
                best_step = step
                best_color = color
        # Update the counts, distance, position, and rearranged list with the best color found
        counts[best_color] -= 1
        distance += best_step
        pos = COLOR_TO_INDEX[best_color]
        rearranged.append(best_color)

    return distance, "".join(rearranged)


if __name__ == "__main__":
    # Load the dataset and compute the total distance for Part 1 Problem Statement
    program = "".join(Path("Day 2/dataset.txt").read_text(encoding="utf-8").split())
    print("Part 1 distance:", total_distance(program))

    # Compute the maximum rearranged distance for Part 2 Problem Statement
    part2_dist, rearranged_program = max_rearranged_distance(program)
    print("Part 2 distance:", part2_dist)