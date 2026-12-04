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
