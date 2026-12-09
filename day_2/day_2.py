# Advent of code 2026 day 2
from itertools import cycle
from collections import Counter
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "input.txt"


def load_input(file_path: str, test: bool = False):
    if test:
        program = ["obbvb"]
    else:
        with open(file_path) as file:
            program = file.readlines()
    return list(program[0])


class Robot():
    def __init__(self, program) -> None:
        self.program = program
        self.program_loc = 0
        self.pattern = cycle("roygbv")
        self.current_location = next(self.pattern)
        self.total_distance_travelled = 0
        self.collected_distances = []


    def _move_to_next_location(self, waypoint_to_find: str) -> None:
        distance_travelled_to_next_waypoint = 0

        if waypoint_to_find == self.current_location:
            self.current_location = next(self.pattern)
            distance_travelled_to_next_waypoint +=1

        while waypoint_to_find != self.current_location:
            self.current_location = next(self.pattern)
            distance_travelled_to_next_waypoint += 1

        self.total_distance_travelled += distance_travelled_to_next_waypoint
        self.collected_distances.append(distance_travelled_to_next_waypoint)


    def _calculate_distance_to_other_waypoints(self) -> dict:
        distances = dict()
        pattern = self.pattern
        distance = 0
        for _ in range(6):
            distance += 1
            distances[next(pattern)] = distance
        return distances


    def _count_waypoint_locations_in_program(self) -> dict:
        waypoint_counts = Counter(self.program)
        for waypoint in "roygbv":
            waypoint_counts[waypoint] = waypoint_counts[waypoint]
        return waypoint_counts


    def _create_longest_program(self):
        aggregated_program = self._count_waypoint_locations_in_program()
        longest_program = ""

        for _ in range(len(self.program)):
            distances_to_waypoints = self._calculate_distance_to_other_waypoints()

            for k in [k for k in distances_to_waypoints if aggregated_program.get(k) == 0]:
                del distances_to_waypoints[k]

            max_distance_key = max(distances_to_waypoints, key=distances_to_waypoints.get)
            longest_program += max_distance_key

            aggregated_program[max_distance_key] -= 1

            while self.current_location != max_distance_key:
                self.current_location = next(self.pattern)
        self.program = longest_program


    def run_program(self):
        for waypoint in self.program:
            self._move_to_next_location(waypoint)
        return self.total_distance_travelled


    def run_longest_program(self):
        self._create_longest_program()
        self.pattern = cycle("roygbv")
        self.current_location = next(self.pattern)
        return self.run_program()


def day_2_part_1():
    robot_program = load_input(INPUT_PATH, test=False)
    robot = Robot(program=robot_program)
    print(f"The distance travelled over the program: {robot.run_program()}")


def day_2_part_2():
    robot_program = load_input(INPUT_PATH, test=False)
    robot = Robot(program=robot_program)
    print(f"The furtherest possible distance travelled: {robot.run_longest_program()}")


day_2_part_1()
day_2_part_2()