import copy
from typing import List, Tuple, Dict, Optional, Set
from aoc.common.parse_entry import parse_all
from aoc.common.utils import profile

entries, example_entries, example_entries2 = parse_all(__file__, "entry.txt", "example.txt", "example_2.txt")

def is_valid_inst(inst: str, pattern: str) -> bool:
    inst_len = len(inst)
    pattern_len = len(pattern)

    updated_pattern = [c for c in pattern]

    num_tests = (inst_len + pattern_len - 1) // pattern_len
    for i in range(num_tests):
        curr = inst[pattern_len*i:pattern_len*(i+1)]
        for i in range(len(curr)):
            if curr[i] == updated_pattern[i] or curr[i] == "?":
                continue
            if updated_pattern[i] == "?":
                updated_pattern[i] = curr[i]
                continue
            return False

    return True

def find_min_instruction_count(e: str) -> int:
    count_wildcard = sum(map(lambda c: c=="?", e))

    # All wildcards or single letter only need 1 instruction
    if count_wildcard >= len(e) - 1:
        return 1

    for i in range(1, len(e)):
        if is_valid_inst(e, e[:i]):
            return i
    return len(e)

@profile
def part_one(entry: List[str]) -> int:
    return sum(map(find_min_instruction_count, entry))

@profile
def part_two(entry: List[str]) -> int:
    return find_min_instruction_count("".join(entry))

if __name__ == "__main__":
    print("Part 1 example:", part_one(example_entries))
    print("Part 1 entry:", part_one(entries))

    print("Part 2 example:", part_two(example_entries2))
    print("Part 2 entry:", part_two(entries))
