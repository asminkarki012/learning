from collections import Counter
from math import prod
from pathlib import Path

input_path = Path(__file__).parent / "input_part1.txt"
with open(input_path, "r") as file:
    container_ids = [int(line.strip()) for line in file if line.strip()]


counts = Counter(container_ids)
three_most_common_ids = counts.most_common(3)
result_1 = prod(id for id, _ in three_most_common_ids)
print(result_1)
