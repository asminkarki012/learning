from pathlib import Path

# input_path = Path(__file__).parent / "input.txt"
# with open(input_path, "r") as file:
#     input_program = file.read().strip()

# PART 1
# input_program = "roygbv"  # 11
# input_program = "vbgyor"

colors = "roygbv"
cycle_length = len(colors)

def calculate_program_distance(robot_program):
    total_distance = 0
    current_pos = 0

    for instr in robot_program:
        target_pos = colors.index(instr)
        distance = (target_pos - current_pos) % cycle_length
        if distance == 0:
            distance = cycle_length

        total_distance += distance
        current_pos = target_pos

    return total_distance

#print(calculate_program_distance("vbgyor"))

# PART 2

input_program = "rybryb" #op: rrbbyy total:32

#input_program = "vrvbvg" #op: rvvvbg total:33

# greedy local search
def arrange_furthest_distance(robot_program):

    temp = robot_program.copy()
    rearranged = ""
    for instr in robot_program:
        temp.replace()






arrange_furthest_distance(input_program)


