from pathlib import Path

import time

from aoc_util import get_input

"""
PART 1: CALCULATING ROBOT PROGRAM DISTANCE
"""
# PART 1 input_program = "roygbv"  # 11
# input_program = "vbgyor"

colors = "roygbv"
cycle_length = len(colors)


def calculate_program_distance(robot_program):
    total_distance = 0
    current_pos = 0

    for instr in robot_program:
        target_pos = colors.index(instr)
        distance = (target_pos - current_pos) % cycle_length or cycle_length
        total_distance += distance
        current_pos = target_pos

    return total_distance


# print(calculate_program_distance("vbgyor"))
#
"""
PART 2: REORDERING ROBOT PROGRAM FOR MAXIMUM DISTANCE
"""

# PART 2

# input_program = "rybryb"  # op: rrbbyy total:32
#input_program = "vrvbvg"  # op: rvvvbg total:33

# input_program = "groovyyoyo" #op: 55
# input_program = "roygbvroygbvroygbv" #op: 103


input_program = get_input(2026, 2)


# greedy local search
def arrange_furthest_distance(robot_program):

    robot_program = list(robot_program)
    curr_pos = 0
    curr_instr = robot_program[curr_pos]

    # robot always start from r waypoint
    if curr_instr != "r":
        target_pos, _ = best_waypoint(robot_program, "r", curr_pos)
        robot_program = swap_positions(robot_program, curr_pos, target_pos)
        curr_instr = robot_program[curr_pos]

    while curr_pos < len(robot_program) - 1:
        print("*" * 50)
        print(f"Loop {curr_pos}")
        print("curr instr", curr_instr, "current_pos", curr_pos)
        target_pos, target_instr = best_waypoint(robot_program, curr_instr, curr_pos)
        curr_pos += 1
        robot_program = swap_positions(robot_program, curr_pos, target_pos)
        curr_instr = robot_program[curr_pos]

    return calculate_program_distance("".join(robot_program))


def best_waypoint(robot_program, curr_instr, curr_pos):
    best_distance_mapper = create_distance_mapper(curr_instr)
    for instr, distance in best_distance_mapper:
        try:
            target_pos = robot_program.index(instr, curr_pos + 1)
        except:
            target_pos = -1

        if target_pos != -1:
            print(f"target_pos {target_pos} target instr {robot_program[target_pos]}")
            target_instr = robot_program[target_pos]
            return target_pos, target_instr


DISTANCE_MAPPER_CACHE = {}


def create_distance_mapper(curr_instr):
    if curr_instr in DISTANCE_MAPPER_CACHE:
        return DISTANCE_MAPPER_CACHE[curr_instr]

    distance_mapper = {}
    for instr in colors:
        distance = (
            colors.index(instr) - colors.index(curr_instr)
        ) % cycle_length or cycle_length

        distance_mapper[instr] = distance

    result = sorted(distance_mapper.items(), key=lambda x: x[1], reverse=True)
    DISTANCE_MAPPER_CACHE[curr_instr] = result
    return result


def swap_positions(chars, pos1, pos2):
    chars[pos1], chars[pos2] = chars[pos2], chars[pos1]
    return chars


start = time.perf_counter()

# Your code here
print(arrange_furthest_distance(input_program))

end = time.perf_counter()

elapsed = end - start

print(f"Execution time: {elapsed:.6f} seconds")
print(f"Execution time: {elapsed * 1000:.3f} ms")
