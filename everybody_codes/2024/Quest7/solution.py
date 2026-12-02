import copy
from typing import List, Tuple, Dict, Optional, Set
from aoc.common.parse_entry import parse_all_multiple_parts, default_separator
from aoc.common.utils import profile
from aoc.common.grid import Point, Grid
from itertools import permutations
from pathlib import Path
import multiprocessing as mp

entries, example_entries = parse_all_multiple_parts(__file__, default_separator, 3, "entry.txt", "example.txt")
all_possibilities = parse_all_multiple_parts(__file__, default_separator, 1, "all_possibilities.txt")[0][0]

simple_track = \
"""S+===
-   +
=+=-+"""

track = \
"""S-=++=-==++=++=-=+=-=+=+=--=-=++=-==++=-+=-=+=-=+=+=++=-+==++=++=-=-=--
-                                                                     -
=                                                                     =
+                                                                     +
=                                                                     +
+                                                                     =
=                                                                     =
-                                                                     -
--==++++==+=+++-=+=-=+=-+-=+-=+-=+=-=+=--=+++=++=+++==++==--=+=++==+++-"""

complex_track = \
"""S+= +=-== +=++=     =+=+=--=    =-= ++=     +=-  =+=++=-+==+ =++=-=-=--
- + +   + =   =     =      =   == = - -     - =  =         =-=        -
= + + +-- =-= ==-==-= --++ +  == == = +     - =  =    ==++=    =++=-=++
+ + + =     +         =  + + == == ++ =     = =  ==   =   = =++=       
= = + + +== +==     =++ == =+=  =  +  +==-=++ =   =++ --= + =          
+ ==- = + =   = =+= =   =       ++--          +     =   = = =--= ==++==
=     ==- ==+-- = = = ++= +=--      ==+ ==--= +--+=-= ==- ==   =+=    =
-               = = = =   +  +  ==+ = = +   =        ++    =          -
-               = + + =   +  -  = + = = +   =        +     =          -
--==++++==+=+++-= =-= =-+-=  =+-= =-= =--   +=++=+++==     -=+=++==+++-"""

# def unravel_track(track: str):
#     lines = track.split("\n")
#     result = lines[0][1:]
#     track_length = len(lines[0])
#     track_width = len(lines)
#     for i in range(1, track_width-1):
#         result += lines[i][track_length-1]
#     result += lines[-1][::-1]
#     for i in range(2, track_width+1):
#         result += lines[-i][0]

#     return result

def unravel_track(track: str):
    curr_pos = Point(0, 1)
    previous_pos = Point(0, 0)
    grid = Grid(track.split("\n"))

    result = ""
    while grid[curr_pos] != "S":
        result += grid[curr_pos]
        for dir in [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)]:
            new_pos = curr_pos + dir
            if grid.is_valid(new_pos) and new_pos != previous_pos and grid[new_pos] != " ":
                previous_pos = curr_pos
                curr_pos = new_pos
                break

    return result + "S"


simple_track = unravel_track(simple_track)
track = unravel_track(track)
complex_track = unravel_track(complex_track)

class Player:
    def __init__(self, name: str, initial_power: int = 10):
        self.name = name
        self.power = initial_power
        self.essence_gathered = 0

    def update_power(self, inst: str):
        if inst == "+":
            self.power += 1
        elif inst == "-":
            self.power = max(self.power - 1, 0)

    def step(self):
        self.essence_gathered += self.power

    def __repr__(self):
        return f"{self.name}: [p={self.power}, e={self.essence_gathered}]"
        
class Race:
    def __init__(self, players: List[str], track: Optional[str] = None):
        self.players = [Player(name) for name in players]
        self.track = track

    def update_power(self, insts: List[str], step: int):
        for player, inst in zip(self.players, insts):
            if self.track:
                track_inst = self.track[step % len(self.track)]
                if track_inst in ["+", "-"]:
                    player.update_power(track_inst)
                    continue
                    
            player.update_power(inst)

    def step(self):
        for player in self.players:
            player.step()

    def ranking(self):
        ranked_players = sorted(self.players, key=lambda p: p.essence_gathered, reverse=True)
        return "".join((p.name for p in ranked_players))
    
    def __repr__(self):
        return ";".join((str(p) for p in self.players))
    
def extract_players_insts(entry):
    players = []
    all_insts = []
    for line in entry:
        player, insts = line.split(":")
        players.append(player)
        all_insts.append(insts.split(","))

    return players, all_insts

@profile
def part_one(entry: List[str]) -> int:
    players, all_insts = extract_players_insts(entry)
    race = Race(players)
    nb_turns = 10
    for i in range(nb_turns):
        insts = [inst[i % len(inst)] for inst in all_insts]
        race.update_power(insts, i)
        race.step()

    return race.ranking()

@profile
def part_two(entry: List[str], track: str) -> int:
    players, all_insts = extract_players_insts(entry)
    race = Race(players, track)
    nb_loop = 10
    nb_turns = nb_loop * len(track)
    for i in range(nb_turns):
        insts = [inst[i % len(inst)] for inst in all_insts]
        race.update_power(insts, i)
        race.step()

    return race.ranking()

def run(start_idx:int, count: int, result_queue):
    nb_loop = 2024
    track_length = len(track)
    nb_turns = nb_loop * track_length

    players, all_insts = extract_players_insts(entries[2])
    rival_insts = all_insts[0]

    # Rival score
    race = Race(players, complex_track)

    for i in range(nb_turns):
        insts = [inst[i % len(inst)] for inst in all_insts]
        race.update_power(insts, i)
        race.step()

    rival_score = race.players[0].essence_gathered

    win = 0

    for j in range(count):
        p = all_possibilities[start_idx + j]
        race = Race(players, complex_track)

        for i in range(nb_turns):
            insts = [p[i % 11]]
            race.update_power(insts, i)
            race.step()

        if race.players[0].essence_gathered > rival_score:
            win += 1

    result_queue.put(win)

@profile
def part_three(entry: List[str]) -> int:
    nb_loop = 2024
    track_length = len(track)
    nb_turns = nb_loop * track_length

    # For each inst, see how many times it is actually applied (and not overridden by the track)
    # applied_inst = [0] * 11
    # for i in range(nb_turns):
    #     curr_track = i % len(track)
    #     if complex_track[curr_track] not in ["+", "-"]:
    #         applied_inst[i % 11] += 1

    # Empirically, it gave that each instruction is applied exactly the same number of times
    # [14904, 14904, 14904, 14904, 14904, 14904, 14904, 14904, 14904, 14904, 14904]

    # possibilities = "+" * 5 + "-" * 3 + "=" * 3
    # seen_possibilities = set()
    # for p in permutations(possibilities, 11):
    #     insts = "".join(p) + "\n"
    #     if insts in seen_possibilities:
    #         continue

    #     seen_possibilities.add(insts)

    # root = Path(os.path.abspath(__file__)).parent

    # with (root / "all_possibilities.txt").open("w") as f:
    #     f.writelines(seen_possibilities)

    nb_process = 16
    mp.set_start_method('spawn')
    q = mp.Queue()
    p = []
    num_possibilities = len(all_possibilities)
    incr = num_possibilities // nb_process + 1
    for i in range(nb_process):
        start = incr * i
        count = min(incr, num_possibilities - start)
        p.append(mp.Process(target=run, args=(start,count,q)))
        p[-1].start()

    for _ in p:
        _.join()

    result = 0
    for _ in range(nb_process):
        result += q.get()

    return result


if __name__ == "__main__":
    print("Part 1 example:", part_one(example_entries[0]))
    print("Part 1 entry:", part_one(entries[0]))

    print("Part 2 example:", part_two(example_entries[1], simple_track))
    print("Part 2 entry:", part_two(entries[1], track))

    #print("Part 3 example:", part_three(example_entries[2]))
    print("Part 3 entry:", part_three(entries[2]))
