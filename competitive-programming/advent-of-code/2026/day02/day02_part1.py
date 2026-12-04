from pathlib import Path

input_path = Path(__file__).parent / "input.txt"
with open(input_path, "r") as file:
    robot_program = file.read().strip()

# robot_program = "roygbv"  # 11
# robot_program = "vbgyor"

colors = "roygbv"
cycle_length = len(colors)

total_distance = 0
current_pos = 0

for instr in robot_program:
    target_pos = colors.index(instr)
    distance = (target_pos - current_pos) % cycle_length
    if distance == 0:
        distance = cycle_length

    total_distance += distance
    current_pos = target_pos

print(total_distance)
