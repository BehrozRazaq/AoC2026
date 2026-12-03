from common import *

data = parse_data(day=2, env="test")[0]
# roygbv


def calc_distance(left, right) -> int:
    offsets = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    if left == right:
        return 6
    left, right = offsets[left], offsets[right]
    if left > right:
        return 6 - left + right
    return right - left


def count_occurances(instructions: str) -> dict[str, int]:
    count_map = {}
    for letter in "roygbv":
        count_map[letter] = instructions.count(letter)
    return count_map


def re_map(instructions: str) -> str:
    count_map = count_occurances(instructions)
    new_instruction = ""
    for letter in "rvbgyo":
        n = count_map[letter]
        new_instruction += letter * n
    print(new_instruction)
    return new_instruction


current = "r"
distance = 0
for inst in re_map(data):
    distance += calc_distance(current, inst)
    current = inst

print(distance)
