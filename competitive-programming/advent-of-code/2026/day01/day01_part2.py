from collections import Counter
from math import prod
from pathlib import Path

input_path = Path(__file__).parent / "input_part2.txt"
with open(input_path, "r") as file:
    container_ids = [int(line.strip()) for line in file if line.strip()]


counts = Counter(container_ids)

three_least_common_ids = counts.most_common()[-3:]
result_2 = prod(id for id, _ in three_least_common_ids)
print(result_2)
