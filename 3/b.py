from common import *

data = parse_data(day=3, env="prod")
grid = parse_grid(data)


def is_tree(marker: Vector2D):
    if (
        marker.x >= len(grid)
        or marker.x < 0
        or marker.y >= len(grid[0])
        or marker.y < 0
    ):
        return False
    return grid[marker.x][marker.y] == "#"


def get_all_trees() -> list[Vector2D]:
    trees = []
    for row, line in enumerate(grid):
        for col, marker in enumerate(line):
            marker = Vector2D(row, col)
            if is_tree(marker):
                trees.append(marker)
    return trees


def find_squares(
    current_tree: Vector2D, remaining_trees: list[Vector2D]
) -> set[tuple[int]]:
    squares: set[Vector2D] = set()

    for other_tree in remaining_trees:
        if current_tree == other_tree:
            continue
        offset = other_tree.sub(current_tree)
        orthos = offset.calc_orthos()

        for ortho in orthos:
            current_candidate = current_tree.add(ortho)
            other_candidate = other_tree.add(ortho)
            if is_tree(current_candidate) and is_tree(other_candidate):
                squares.add(
                    Square(
                        [current_tree, other_tree, current_candidate, other_candidate]
                    )
                )
    return squares


def main():
    all_squares = set()
    all_trees = get_all_trees()
    for i, tree in enumerate(all_trees):
        all_squares.update(find_squares(tree, all_trees[i:]))
    print(len(all_squares))


main()
