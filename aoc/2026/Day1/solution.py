import copy
from typing import List, Tuple, Dict, Optional, Set
from aoc.common.parse_entry import parse_all
from aoc.common.utils import profile
from collections import defaultdict
from functools import reduce
import operator

entries, example_entries = parse_all(__file__, "entry.txt", "example.txt")

@profile
def part_one_and_two(entry: List[str]) -> int:
    counter = defaultdict(int)
    for n in entry:
        counter[int(n)] += 1

    result = sorted([(i, j) for i,j in counter.items()], key=lambda x: x[1], reverse=True)
    # Reduce by multiplying elements together, starting with 1, and iterating on a slice of result, 
    # while getting the first element on the tuple for each element of the slice
    part_1 = reduce(operator.mul, map(operator.itemgetter(0), result[0:3]), 1)
    part_2 = reduce(operator.mul, map(operator.itemgetter(0), result[-1:-4:-1]), 1)
    return (part_1, part_2)


if __name__ == "__main__":
    print("Part 1 and 2 example:", part_one_and_two(example_entries))
    print("Part 1 and 2 entry:", part_one_and_two(entries))
