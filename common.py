from __future__ import annotations

MAXINT = 2**63 - 1


def parse_data(day: int, env: str) -> list[str]:
    with open(f"inputs/test/{day}.txt") as f:
        test = [line.strip() for line in f.readlines()]

    with open(f"inputs/prod/{day}.txt") as f:
        prod = [line.strip() for line in f.readlines()]

    return test if env == "test" else prod


def parse_grid(grid_shaped_data: list[str], sep="") -> list[list]:
    grid = []
    for row in grid_shaped_data:
        new_row = []
        for value in row:
            new_row.append(row)
        grid.append(row)
    return grid


def inverse_grid(grid: list[list]) -> list[list]:
    new_grid = [[] for _ in grid[0]]
    for line in grid:
        for c, value in enumerate(line):
            new_grid[c].append(value)
    return new_grid


def mul(ls: list[int, float]) -> int | float:
    product = 1
    for n in ls:
        product *= n
    return product


class Vector2D:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def add(self, other: Vector2D):
        return Vector2D(self.x + other.x, self.y + other.y)

    def sub(self, other: Vector2D):
        return Vector2D(self.x - other.x, self.y - other.y)

    def __eq__(self, other: Vector2D):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"({self.x}, {self.y})"

    def calc_orthos(self):
        return [Vector2D(-self.y, self.x), Vector2D(self.y, -self.x)]

    def square_add(self):
        return self.x**2 + self.y**2


class Square:
    def __init__(self, points: list[Vector2D]):
        if len(points) != 4:
            raise ValueError("Square requires exactly for Vector2D points as input")
        self.points = sorted(points, key=lambda point: (point.x, point.y))

    def __eq__(self, other: Square):
        return all([left == right for left, right in zip(self.points, other.points)])

    def __hash__(self):
        return hash(sum([point.square_add() for point in self.points]))

    def __repr__(self):
        return f"{self.points[0]}, {self.points[1]}, {self.points[2]}, {self.points[3]}"
