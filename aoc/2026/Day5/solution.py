from collections import defaultdict
import copy
from typing import List, Tuple, Dict, Optional, Set
from aoc.common.parse_entry import parse_all
from aoc.common.utils import profile

entries, example_entries = parse_all(__file__, "entry.txt", "example.txt")

class Button:
    def __init__(self):
        pass

    def update(self, curr: int) -> int:
        pass

class IntButton(Button):
    def __init__(self, value: int):
        super().__init__()
        self.value = value

class AddButton(IntButton):
    def update(self, curr: int) -> int:
        return curr * 10 + self.value

    def __repr__(self):
        return f"[{self.value}]"

class MulButton(IntButton):
    def update(self, curr: int) -> int:
        return curr * self.value

    def __repr__(self):
        return f"[*{self.value}]"

class DivButton(IntButton):
    def update(self, curr: int) -> int:
        return curr // self.value

    def __repr__(self):
        return f"[/{self.value}]"

class ReplaceButton(Button):
    def __init__(self, v1: int, v2: int):
        super().__init__()
        self.v1 = str(v1)
        self.v2 = str(v2)

    def update(self, curr: int) -> int:
        return int(str(curr).replace(self.v1, self.v2))

    def __repr__(self):
        return f"[{self.v1}->{self.v2}]"

class OctButton(Button):
    def update(self, curr: int) -> int:
        return int(oct(curr)[2:])

    def __repr__(self):
        return "[oct]"

class BKSPButton(Button):
    def update(self, curr: int) -> int:
        return curr // 10

    def __repr__(self):
        return "[bksp]"

def create_button(e: str) -> Button:
    e = e[1:-1]
    if e[0] == "*":
        return MulButton(int(e[1]))
    if e[0] == "/":
        return DivButton(int(e[1]))
    if len(e) == 1:
        return AddButton(int(e))
    if e == "oct":
        return OctButton()
    if e == "bksp":
        return BKSPButton()
    return ReplaceButton(int(e[0]), int(e[-1]))

def get_all_buttons(e: str) -> List[Button]:
    res = []
    for b in e.split(" "):
        res.append(create_button(b))

    return res

def apply_sequence(seq: List[Button]) -> int:
    res = 0
    for b in seq:
        res = b.update(res)
    return res

@profile
def part_one(entry: List[str]) -> int:
    all_buttons = get_all_buttons(entry[0])

    all_res = set()
    all_seq = []
    for b1 in all_buttons:
        all_seq.append([b1])
        for b2 in all_buttons:
            all_seq.append([b1, b2])
            for b3 in all_buttons:
                all_seq.append([b1, b2, b3])

    for seq in all_seq:
        all_res.add(apply_sequence(seq))

    return sum(all_res)

@profile
def part_two(entry: List[str]) -> int:
    all_buttons = get_all_buttons(entry[0])
    seen_numbers = set([0])
    new_numbers = set([0])
    while len(new_numbers) > 0:
        possible_new_numbers = set()
        for n in new_numbers:
            for b in all_buttons:
                res = b.update(n)
                if res >= 10000:
                    res = n
                possible_new_numbers.add(res)

        new_numbers = possible_new_numbers.difference(seen_numbers)
        seen_numbers.update(possible_new_numbers)

    return sum(seen_numbers)


if __name__ == "__main__":
    print("Part 1 example:", part_one(example_entries))
    print("Part 1 entry:", part_one(entries))

    print("Part 2 example:", part_two(example_entries))
    print("Part 2 entry:", part_two(entries))
