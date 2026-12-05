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


# print(calculate_program_distance("vbgyor"))

# PART 2

input_program = "rybryb"  # op: rrbbyy total:32
#input_program = "vrvbvg"  # op: rvvvbg total:33


# greedy local search
def arrange_furthest_distance(robot_program):
    # robot always start from r waypoint
    curr_pos = 0
    curr_instr = "r"

    while curr_pos < len(robot_program) - 1:
        print("*" * 50)
        print(f"Loop {curr_pos}")
        print("curr instr", curr_instr, "current_pos", curr_pos)
        distance_mapper = create_distance_mapper(curr_instr)
        print(f"current program", robot_program)
        for instr, distance in distance_mapper:
            target_pos = robot_program.find(instr, curr_pos + 1)
            if target_pos != -1:
                print(
                    f"target_pos {target_pos} target instr {robot_program[target_pos]}"
                )
                target_instr = robot_program[target_pos]
                break

        robot_program = swap_positions(robot_program, curr_pos, target_pos)
        print("swapped", robot_program)
        curr_instr = robot_program[curr_pos]
        curr_pos += 1
        print(
            f"last curr_instr  {curr_instr} curr_pos {curr_pos} program: {robot_program}"
        )

    print(robot_program)
    print(calculate_program_distance(robot_program))


def create_distance_mapper(curr_instr):
    distance_mapper = {}
    for instr in colors:
        distance = (colors.index(instr) - colors.index(curr_instr)) % cycle_length
        if distance == 0:
            distance = cycle_length
        distance_mapper[instr] = distance

    return sorted(distance_mapper.items(), key=lambda x: x[1], reverse=True)

    # construct for each curr_instr its character order each time and use


def swap_positions(text, pos1, pos2):
    chars = list(text)
    chars[pos1], chars[pos2] = chars[pos2], chars[pos1]
    return "".join(chars)


# print(create_distance_mapper("r"))


arrange_furthest_distance(input_program)
