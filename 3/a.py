from common import *

data = parse_data(day=3, env="prod")
grid = parse_grid(data)
inv_grid = inverse_grid(grid)


def count_squares(c_row: int, c_col: int) -> list[tuple[tuple[int]]]:
    found_squares = []

    row_neighbours = []
    col_neighbours = []

    for p_col, marker in enumerate(grid[c_row]):
        if p_col <= c_col:
            continue
        if marker == "#":
            row_neighbours.append((c_row, p_col))
    for p_row, marker in enumerate(inv_grid[c_col]):
        if p_row <= c_row:
            continue
        if marker == "#":
            col_neighbours.append((p_row, c_col))

    for (row_r, row_c), (col_r, col_c) in [
        (x, y) for x in row_neighbours for y in col_neighbours
    ]:
        if grid[col_r][row_c] == "#" and (c_col - row_c == c_row - col_r):
            found_squares.append(
                ((c_row, c_col), (row_r, row_c), (col_r, col_c), (col_r, row_c))
            )
    return found_squares


def main():
    all_squares = []
    for r_i, row in enumerate(grid):
        for c_i, marker in enumerate(row):
            if marker == "#":
                all_squares += count_squares(r_i, c_i)
    print(len(all_squares))


main()
