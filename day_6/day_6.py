# Advent of code 2026 day 6
import re
from collections import deque

def load_input(file_path: str, test: bool = False):
    if test:
        lights = [
            "7-8",
            "6-9,8",
            "1-4,6",
            "5-7,6,2",
            "9-2,4",
            "3-1",
            "8-3",
        ]

    else:
        with open(file_path) as file:
            lights = file.readlines()
    return [light.replace("\n", "") for light in lights]


class LightGrid():
    def __init__(self, instruction_manual) -> None:
        self.instruction_manual = instruction_manual
        self.connections = dict()
        self.light_coordinates = dict()
        self._construct_light_grid()
        


    def _get_light_number_and_connections(self, instruction):
        match = re.match(r"(\d+)-(.+)", instruction)
        light = match.group(1)
        connections = match.group(2).split(",")
        return light, connections


    def _construct_light_grid(self):
        for instruction in self.instruction_manual:
            light, connections = self._get_light_number_and_connections(instruction)

            if light not in self.connections.keys(): 
                self.connections[light] = connections 

            else: 
                self.connections[light] = self.connections[light] + connections

            for connection in connections: 
                if connection not in self.connections:   
                    self.connections[connection] = [light]  
                else: 
                    self.connections[connection].append(light)


    def find_centre(self):
        connections = self.connections
        while len(connections.keys()) > 1:
            lights_to_remove = [key for key in connections.keys() if len(connections[key]) < 4]

            for light in lights_to_remove:
                connections.pop(light)

                for key in connections.keys():
                    if light in connections[key]:
                        connections[key].remove(light)

        print(f"The light at the centre of the grid is {list(connections.keys())[0]}")


    def find_corner_lights(self):
        return [light for light in self.connections.keys() if len(self.connections[light]) == 2]


    def _get_distances_from(self, start):
        distances = {start: 0}
        queue = deque([start])
        while queue:
            light = queue.popleft()
            for connection in self.connections[light]:
                if connection not in distances:
                    distances[connection] = distances[light] + 1
                    queue.append(connection)
        return distances


    def _get_untangled_coordinates(self):
        corners = self.find_corner_lights()
        origin = corners[0]
        from_origin = self._get_distances_from(origin)

        neighbour = min(corners[1:], key=lambda corner: from_origin[corner])
        side = from_origin[neighbour]
        from_neighbour = self._get_distances_from(neighbour)

        coordinates = dict()
        for light in self.connections:
            y = (from_origin[light] + from_neighbour[light] - side) // 2
            x = from_origin[light] - y
            coordinates[light] = (x, y)
        return coordinates


    def orientate(self, seed_coords):
        untangled = self._get_untangled_coordinates()
        anchor = next(iter(seed_coords))
        anchor_x, anchor_y = untangled[anchor]
        target_x, target_y = seed_coords[anchor]

        # Each (a, b, c, d) maps (x, y) to (ax + by, cx + dy)
        orientations = [
            (1, 0, 0, 1), (-1, 0, 0, 1), (1, 0, 0, -1), (-1, 0, 0, -1),
            (0, 1, 1, 0), (0, -1, 1, 0), (0, 1, -1, 0), (0, -1, -1, 0),
        ]
        for a, b, c, d in orientations:
            coordinates = dict()
            for light, (x, y) in untangled.items():
                dx, dy = x - anchor_x, y - anchor_y
                coordinates[light] = (target_x + a * dx + b * dy, target_y + c * dx + d * dy)

            if all(coordinates[light] == coords for light, coords in seed_coords.items()):
                self.light_coordinates = coordinates
                return

        raise ValueError("No orientation of the grid matches the seed coordinates")


def day_6_part_1():
    instruction_manual = load_input("day_6/input.txt", test=False)
    print("Loaded instruction manual")

    light_grid = LightGrid(instruction_manual)
    print("Loaded and created light grid")
    print("Trying to find centre")
    light_grid.find_centre()


def day_6_part_2(test=False):
    instruction_manual = load_input("day_6/input.txt", test)
    print("Loaded instruction manual")

    if test:
        seed_coords = {
            "1": (11, 20),
            "2": (10, 22),
            "3": (12, 20)
        }
        target_light = "7"

    else:
        seed_coords = {
            "1": (47, 30),
            "2": (29, 59),
            "3": (56, 35)
        }
        target_light = "2026"

    light_grid = LightGrid(instruction_manual)
    print("Loaded and created light grid")
    print("Orientating grid")
    light_grid.orientate(seed_coords)

    x, y = light_grid.light_coordinates[target_light]
    print(f"Light {target_light} is at coordinates {x},{y}")


day_6_part_1()
day_6_part_2()