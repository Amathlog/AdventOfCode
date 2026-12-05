import copy
from typing import Generator, List, Tuple, Dict, Optional, Set
from aoc.common.parse_entry import parse_all
from aoc.common.utils import profile
from aoc.common.grid import Grid, Point
import matplotlib.pyplot as plt

entries, example_entries = parse_all(__file__, "entry.txt", "example.txt")

PreprocessedGrid = List[List[int]]

# Preprocess the input for each row give the position of all the trees on it
def preprocess(grid: Grid) -> PreprocessedGrid:
    res = []
    for i in range(grid.max_x):
        t = []
        for j in range(grid.max_y):
            if grid.get(i,j) == "#":
                t.append(j)
        res.append(t)

    return res


def generate_all_valid_sizes(grid: Grid, preprocessed_grid: PreprocessedGrid) -> Generator[Tuple[Point, int]]:
    for x in range(len(preprocessed_grid)):
        for i, y in enumerate(preprocessed_grid[x]):
            max_x = grid.max_x - 1 - x
            max_y = grid.max_y - 1 - y

            max_size = min(max_x, max_y)
            if max_size == 0:
                break

            top_left = Point(x, y)
            for k in preprocessed_grid[x][i+1:]:
                size = k - top_left.y

                if size > max_size:
                    break

                yield (top_left, size)

def verify_all_squares_no_rotation(grid, preprocessed_grid) -> int:
    count = 0
    for top_left, size in generate_all_valid_sizes(grid, preprocessed_grid):
        bot_left = top_left + Point(size, 0)
        bot_right = top_left + Point(size, size)

        if is_square(grid, bot_left, bot_right):
            count += 1

    return count


def verify_all_squares_with_rotation(grid: Grid, preprocessed_grid: PreprocessedGrid) -> int:
    count = 0
    for x in range(len(preprocessed_grid)):
        for y in preprocessed_grid[x]:
        # For each tree on a given row, find all the trees that are below
            for x_2 in range(x+1, len(preprocessed_grid)):
                for y_2 in preprocessed_grid[x_2]:

                    # We only care about < 90deg rotation from the top left corner(as a higher rotation would be caught by another top left corner)
                    # It means, that the top right corner should not be to the left, or exactly below the top left corner.
                    if y_2 <= y:
                        continue

                    # To get bot right (P3), we do a 90 rot of top left corner (P1) relative to top right corner (P2). Rot matrix is [[0, -1], [1, 0]]
                    # Formula is R * (P1 - P2) + P2. (P1 - P2) put P1 in P2 referential, and + P2 to come back to "world" coordinates
                    tentative_bot_right = Point(y_2 - y + x_2, x - x_2 + y_2)

                    # Similar for bot left, but -90 rot of top right corner relative to top left corner.
                    tentative_bot_left = Point(y_2 - y + x, x - x_2 + y)

                    if grid.is_valid(tentative_bot_right) and grid.is_valid(tentative_bot_left) and is_square(grid, tentative_bot_left, tentative_bot_right):
                            count += 1

    return count


# Top right was already validated, so only check bottom left and bottom right
def is_square(grid: Grid, bot_left: Point, bot_right: Point) -> bool:
    return grid[bot_left] == "#" and grid[bot_right] == "#"


@profile
def part_one(entry: List[str]) -> int:
    grid = Grid(entry)
    preprocessed_grid = preprocess(grid)
    return verify_all_squares_no_rotation(grid, preprocessed_grid)

@profile
def part_two(entry: List[str]) -> int:
    grid = Grid(entry)
    preprocessed_grid = preprocess(grid)

    return verify_all_squares_no_rotation(grid, preprocessed_grid) + verify_all_squares_with_rotation(grid, preprocessed_grid)


if __name__ == "__main__":
    print("Part 1 example:", part_one(example_entries))
    print("Part 1 entry:", part_one(entries))

    print("Part 2 example:", part_two(example_entries))
    print("Part 2 entry:", part_two(entries))
