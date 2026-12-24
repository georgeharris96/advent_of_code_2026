# Advent of code 2026 day 7
from dataclasses import dataclass, field
from collections import defaultdict, deque
from fractions import Fraction


def load_input(file_path: str, test: bool = False) -> list[str]:
    if test:
        instructions = [
            "A is at 10606,13707",
            "B is +17,-161 from A",
            "C is -91,+60 from D",
            "E is at 10379,13888",
            "G is +0,-0 from H",
            "SHOVEL is between F and C",
            "F is at 9960,13817",
            "D is between E and B",
            # Not in the puzzle: a second description of D, which gives H backwards
            "D is +0,+0 from H",
        ]
    else:
        with open(file_path) as file:
            instructions = file.readlines()
    return [instruction.replace("\n", "") for instruction in instructions]


def simplify(value: int | Fraction) -> int | Fraction:
    """Turn whole-number fractions back into ints. Halves stay exact."""
    return int(value) if value == int(value) else value


@dataclass
class Node:
    """One instruction. A location can be described by several of these."""
    name: str
    instruction_type: str
    location: tuple[int, int] | None = None
    offset: tuple[int, int] | None = None
    dependency_names: list[str] = field(default_factory=list)

    @property
    def all_names(self) -> set[str]:
        """Every location this instruction mentions, including its own."""
        return {self.name, *self.dependency_names}


class Graph:
    def __init__(self) -> None:
        self.nodes: list[Node] = []
        # Location name -> positions in self.nodes of the instructions that mention it
        self.mentioned_in: defaultdict[str, list[int]] = defaultdict(list)
        # Location name -> coordinates, once known
        self.locations: dict[str, tuple[int, int]] = {}

    def add_node(self, node: Node) -> None:
        position = len(self.nodes)
        self.nodes.append(node)
        for name in node.all_names:
            self.mentioned_in[name].append(position)

    def calculate_location(self, node: Node, target: str) -> tuple[int, int]:
        """Work out target from an instruction whose other locations are known."""
        if node.instruction_type == "is at":
            return node.location

        if node.instruction_type == "is from":
            dependency = node.dependency_names[0]
            if target == node.name:
                x, y = self.locations[dependency]
                return (x + node.offset[0], y + node.offset[1])
            # Backwards: dependency = name - offset
            x, y = self.locations[node.name]
            return (x - node.offset[0], y - node.offset[1])

        if node.instruction_type == "is between":
            first, second = node.dependency_names
            if target == node.name:
                x1, y1 = self.locations[first]
                x2, y2 = self.locations[second]
                return (
                    simplify(Fraction(x1 + x2) / 2),
                    simplify(Fraction(y1 + y2) / 2),
                )
            # Backwards: one end = 2 * midpoint - other end
            other_end = second if target == first else first
            mid_x, mid_y = self.locations[node.name]
            x, y = self.locations[other_end]
            return (simplify(2 * mid_x - x), simplify(2 * mid_y - y))

        raise ValueError(f"Unknown instruction type: {node}")

    def resolve_locations(self) -> None:
        # How many of each instruction's locations are still unknown
        unknown_counts = [len(node.all_names) for node in self.nodes]
        queue = deque()

        def use_instruction(node: Node) -> None:
            """Solve for the one missing location, or check it if none are missing."""
            missing = [name for name in node.all_names if name not in self.locations]
            target = missing[0] if missing else node.name
            location = self.calculate_location(node, target)
            if missing:
                self.locations[target] = location
                queue.append(target)
            elif self.locations[target] != location:
                raise ValueError(
                    f"{target} is at {self.locations[target]}, "
                    f"but {node} gives {location}"
                )

        # "is at" instructions only mention one location, so are ready straight away
        for node in self.nodes:
            if len(node.all_names) == 1:
                use_instruction(node)

        while queue:
            name = queue.popleft()
            for position in self.mentioned_in[name]:
                unknown_counts[position] -= 1
                if unknown_counts[position] == 1:
                    use_instruction(self.nodes[position])


    def build_equation(self, node: Node) -> tuple[dict[str, Fraction], list[Fraction]]:
        """Write an instruction as: sum of coefficient * unknown = [x total, y total]."""
        coefficients = defaultdict(Fraction)
        totals = [Fraction(0), Fraction(0)]
        if node.instruction_type == "is from":
            # name - dependency = offset
            terms = [(node.name, 1), (node.dependency_names[0], -1)]
            totals = [Fraction(node.offset[0]), Fraction(node.offset[1])]
        else:
            # 2 * midpoint - first end - second end = 0
            terms = [(node.name, 2)] + [(name, -1) for name in node.dependency_names]

        for name, coefficient in terms:
            if name in self.locations:
                # Known, so move it to the right-hand side
                for axis in (0, 1):
                    totals[axis] -= coefficient * self.locations[name][axis]
            else:
                coefficients[name] += coefficient
        return {n: c for n, c in coefficients.items() if c != 0}, totals

    def solve_together(self) -> dict[str, dict[str, Fraction]]:
        """Gaussian elimination on the instructions that are still unsolved.

        Stores every location that can be pinned down. Returns the rows that
        can't be, as {location: the coefficients of its reduced equation}.
        """
        # Pivot location -> its equation. No pivot appears in any other equation.
        rows: dict[str, tuple[dict[str, Fraction], list[Fraction]]] = {}

        def subtract(row, totals, factor, other_row, other_totals) -> None:
            for name, coefficient in other_row.items():
                row[name] = row.get(name, Fraction(0)) - factor * coefficient
                if row[name] == 0:
                    del row[name]
            for axis in (0, 1):
                totals[axis] -= factor * other_totals[axis]

        for node in self.nodes:
            if all(name in self.locations for name in node.all_names):
                continue
            row, totals = self.build_equation(node)

            # Remove the pivots that have already been chosen
            for name in [name for name in row if name in rows]:
                subtract(row, totals, row[name], *rows[name])
            if not row:
                if totals != [0, 0]:
                    raise ValueError(f"Contradicts the other instructions: {node}")
                continue

            # Choose a new pivot, scale it to 1, and remove it from the other rows
            pivot = next(iter(row))
            scale = row[pivot]
            row = {name: coefficient / scale for name, coefficient in row.items()}
            totals = [total / scale for total in totals]
            for other_row, other_totals in rows.values():
                if pivot in other_row:
                    subtract(other_row, other_totals, other_row[pivot], row, totals)
            rows[pivot] = (row, totals)

        unsolved = {}
        for pivot, (row, totals) in rows.items():
            if len(row) > 1:
                unsolved[pivot] = row
            else:
                self.locations[pivot] = (simplify(totals[0]), simplify(totals[1]))
        return unsolved


def convert_instruction_to_node(instruction: str) -> Node:
    split_instruction = instruction.split(" ")
    name = split_instruction[0]
    if "is at" in instruction:
        location = tuple(int(number) for number in split_instruction[-1].split(","))
        return Node(name=name, instruction_type="is at", location=location)

    elif "is between" in instruction:
        dependency_names = [split_instruction[-3], split_instruction[-1]]
        return Node(
            name=name,
            instruction_type="is between",
            dependency_names=dependency_names,
        )

    elif "from" in instruction:
        offset = tuple(int(number) for number in split_instruction[-3].split(","))
        return Node(
            name=name,
            instruction_type="is from",
            offset=offset,
            dependency_names=[split_instruction[-1]],
        )

    else:
        raise ValueError(f"Unrecognised instruction: {instruction!r}")


def day_7_part_1(test: bool = False) -> None:
    instructions = load_input("day_7/input.txt", test=test)
    graph = Graph()
    for instruction in instructions:
        graph.add_node(convert_instruction_to_node(instruction))
    graph.resolve_locations()

    if "SHOVEL" not in graph.locations:
        print("The shovel's location could not be worked out")
        return
    x, y = graph.locations["SHOVEL"]
    print(f"The shovel can be found at {x},{y}")

def day_7_part_2(test: bool = False) -> None:
    instructions = load_input("day_7/input.txt", test=test)
    graph = Graph()
    for instruction in instructions:
        graph.add_node(convert_instruction_to_node(instruction))
    graph.resolve_locations()

    if "X" not in graph.locations:
        known_before = len(graph.locations)
        unsolved = graph.solve_together()
        print(f"Elimination found {len(graph.locations) - known_before} more locations")
        fractional = [
            name for name, location in graph.locations.items()
            if any(isinstance(value, Fraction) for value in location)
        ]
        print(f"{len(fractional)} locations are not at whole coordinates")

    if "X" not in graph.locations:
        print("The instructions don't pin down X. The reduced equations with X in are:")
        for row in unsolved.values():
            if "X" in row:
                print({name: str(coefficient) for name, coefficient in row.items()})
        return
    x, y = graph.locations["X"]
    print(f"The X can be found at {x},{y}")


day_7_part_1()
day_7_part_2()