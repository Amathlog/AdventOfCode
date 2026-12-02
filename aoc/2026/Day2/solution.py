from collections import defaultdict
import copy
from functools import reduce
from typing import List, Tuple, Dict, Optional, Set
from aoc.common.parse_entry import parse_all
from aoc.common.utils import profile

entries, example_entries = parse_all(__file__, "entry.txt", "example.txt")

waypoints = "roygbv"
num_waypoints = len(waypoints)
lookup_table = {waypoints[i] : {waypoints[(i+j+1) % len(waypoints)] : j+1 for j in range(num_waypoints)} for i in range(num_waypoints)}

def solve(entry: List[str]):
    result = []
    for e in entry:
        tmp = "r" + e
        curr = tmp[:-1]
        next = tmp[1:]
        count = sum(map(lambda x: lookup_table[x[0]][x[1]], zip(curr, next)))

        result.append(count)

    return result
    
@profile
def part_one(entry: List[str]) -> int:
    return solve(entry)

@profile
def part_two(entry: List[str]) -> int:
    result = []
    for e in entry:
        count = defaultdict(int)
        for c in e:
            count[c] += 1

        unique_keys = set(count.keys())
        try:
            unique_keys.remove("r")
        except KeyError:
            pass

        seq = ["r"]
        while len(unique_keys) > 0:
            curr = seq[-1]
            max_dist = -1
            next = None
            for k in unique_keys:
                dist = lookup_table[curr][k]
                if dist > max_dist:
                    max_dist = dist
                    next = k

            assert(next is not None)
            unique_keys.remove(next)
            seq.append(next)

        r = ""
        for k in seq:
            r += k * count[k]

        result.append(r)

    return solve(result)


if __name__ == "__main__":
    print("Part 1 example:", part_one(example_entries))
    print("Part 1 entry:", part_one(entries))

    print("Part 2 example:", part_two(example_entries))
    print("Part 2 entry:", part_two(entries))
