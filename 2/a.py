from common import *

data = parse_data(day=2, env="prod")[0]
# roygbv


def calc_distance(left, right) -> int:
    offsets = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    if left == right:
        return 6
    left, right = offsets[left], offsets[right]
    if left > right:
        return 6 - left + right
    return right - left


current = "r"
distance = 0
for inst in data:
    distance += calc_distance(current, inst)
    current = inst
print(distance)
