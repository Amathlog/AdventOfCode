import copy
from typing import List, Tuple, Dict, Optional, Set
from collections import defaultdict
from aoc.common.parse_entry import parse_all_multiple_parts, default_separator
from aoc.common.utils import profile

entries, example_entries = parse_all_multiple_parts(__file__, default_separator, 3, "entry.txt", "example.txt")

class Node:
    def __init__(self, label:str):
        self.label = label
        self.is_fruit = label == "@"
        self.children: List[Node] = []

Fruit = Node("@")

class Tree:
    def __init__(self, branches: List[str]):
        self.root = Node("RR")
        self.all_nodes: Dict[str, Node] = {"RR": self.root}

        for line in branches:
            self.add_node(line)

    def add_node(self, entry: str):
        node, children = entry.split(":")

        # Discard bugs and ants
        if node == "BUG" or node == "ANT":
            return
        
        if node not in self.all_nodes:
            self.all_nodes[node] = Node(node)

        node = self.all_nodes[node]
        for child in children.split(","):
            if child == "@":
                node.children.append(Fruit)
                continue

            # Discard bugs and ants
            if child == "BUG" or child == "ANT":
                continue

            if child not in self.all_nodes:
                self.all_nodes[child] = Node(child)

            child = self.all_nodes[child]
            node.children.append(child)

    def find_unique_path(self):
        stack: List[Tuple[Node, str]] = [(self.root, [])]
        paths: Dict[int, List[List[Node]]] = {}
        already_seen_depths = set()
        while len(stack) > 0:
            curr, path = stack.pop()
            new_path = list(path)
            new_path.append(curr)
            depth = len(new_path)
            if curr.is_fruit:
                if depth not in paths:
                    paths[depth] = [new_path]
                else:
                    already_seen_depths.add(depth)
            else:
                stack.extend(((n, new_path) for n in curr.children))

        unique_length = set(paths.keys()).difference(already_seen_depths)
        return paths[unique_length.pop()][0]
    
    def find_unique_path_full(self):
        path = self.find_unique_path()
        return "".join((n.label for n in path))
    
    def find_unique_path_compressed(self):
        path = self.find_unique_path()
        return "".join((n.label[0] for n in path))


@profile
def part_one(entry: List[str]) -> int:
    tree = Tree(entry)
    return tree.find_unique_path_full()

@profile
def part_two(entry: List[str]) -> int:
    tree = Tree(entry)
    return tree.find_unique_path_compressed()

@profile
def part_three(entry: List[str]) -> int:
    tree = Tree(entry)
    return tree.find_unique_path_compressed()


if __name__ == "__main__":
    print("Part 1 example:", part_one(example_entries[0]))
    print("Part 1 entry:", part_one(entries[0]))

    print("Part 2 example:", part_two(example_entries[1]))
    print("Part 2 entry:", part_two(entries[1]))

    print("Part 3 example:", part_three(example_entries[2]))
    print("Part 3 entry:", part_three(entries[2]))
