from common import *
from math import floor


def evaluate_button(current_value: int, button) -> int:
    if button == "bksp":
        if current_value >= 0 and current_value < 10:
            return 0
        return int(str(current_value)[:-1])
    if button == "oct":
        return int(str(oct(current_value))[2:])
    if button[1:3] == "->":
        return int(str(current_value).replace(button[0], button[-1]))
    if button[0] == "/":
        return floor(current_value / int(button[1]))
    if button[0] == "*":
        return current_value * int(button[1])
    if current_value == 0:
        return int(button)
    return int(str(current_value) + button)


def main():
    data = parse_data(day=5, env="prod")
    buttons = [button[1:-1] for button in data[0].split(" ")]
    possible_times = set()
    for first in buttons:
        time_first = evaluate_button(0, first)
        for second in buttons:
            time_second = evaluate_button(time_first, second)
            for third in buttons:
                possible_times.add(evaluate_button(time_second, third))
    print(sum(list(possible_times)))


main()
