import re
from math import floor

from aoc.commons.trees import Node
from aoc.core.puzzle import AOCPuzzle


class InstructionManual:
    lamps_connections: dict[str, set[str]]

    def __init__(self, instructions: list[str]):
        self.lamps_connections = {}
        self.read_diagram(instructions)

    def read_diagram(self, instructions: list[str]):
        for connection in instructions:
            lamps = re.findall(r"[0-9]+", connection)
            main_light = lamps[0]
            other_lights = lamps[1:]
            self.add_connection(main_light, other_lights)
            for lamp in other_lights:
                self.add_connection(lamp, [main_light])

    def add_connection(self, main_light: str, other_lights: list[str]):
        if main_light not in self.lamps_connections:
            self.lamps_connections[main_light] = set(other_lights)
            return

        self.lamps_connections[main_light].update(other_lights)

    def find_shortest_path(self, start: str, goal: str) -> list[str]:
        end_nodes, explored = [Node(start)], [start]
        while True:
            new_nodes = []
            for node in end_nodes:
                connections = self.lamps_connections[node.name]
                if goal in connections:
                    return Node(goal, node).path
                for c in connections:
                    if c in node.path or c in explored:
                        f = f"Node: {node.name}, path: {node.path}"
                        continue
                    explored.append(c)
                    new_nodes.append(Node(c, node))
            end_nodes = new_nodes

    def find_neighbours(self, lamp_a: str, lamp_b: str):
        return self.lamps_connections[lamp_a].intersection(self.lamps_connections[lamp_b])

class Airfield:
    field: list[list[str | None]]
    size: int

    def __init__(self, edges: list[list[str]]):
        self.size = len(edges[0])    
        self.field = [[None] * self.size for _ in range(self.size)]
        self.field[0] = edges[0]  # ty: ignore[invalid-assignment]
        
        for y in range(1, self.size):
            self.field[y][0] = edges[1][y]
    
    @property
    def center(self):
        return floor(self.size / 2)

    def lamp(self, y: int, x: int):
        return self.field[y][x]

    def walk_corners(self, distance: int):
        for y in range(max(0, distance - self.size + 1), min(self.size, distance + 1)):
            x = distance - y
            if y == 0 or x == 0:
                continue
            yield (y, x)

    def solve_cell(self, coords: tuple[int, int], instructions: InstructionManual):
        top_lamp = self.lamp(coords[0] - 1, coords[1])
        left_lamp = self.lamp(coords[0], coords[1] - 1)

        neighbours = instructions.find_neighbours(top_lamp, left_lamp)
        if len(neighbours) != 2:
            raise ValueError
        
        for lamp in neighbours:
            if lamp == self.lamp(coords[0] - 1, coords[1] - 1):
                continue
            self.field[coords[0]][coords[1]] = lamp
            return lamp

        raise ValueError

    def rotate_hologram(self):
        return


class AOC2026Day6(AOCPuzzle):
    manual: InstructionManual
    
    def find_edges(self, corners: dict[str, set]):
        # Map from one corner to the three others, breadth search
        reference_corner = next(iter(corners.keys()))
        airfield_size = None
        edges = []
        for corner in list(corners.keys())[1:]:
            path = self.manual.find_shortest_path(reference_corner, corner)
            # First loop, assume the corner is adjacent
            if airfield_size is None:
                airfield_size = len(path)
                edges = [path]
                continue
            
            # Same length only possible if we found the two adjacent corners, we can stop there
            if len(path) == airfield_size:
                edges.append(path)
                return edges

            # Shorter length ? The first corner was not adjacent, we remove it
            if len(path) < airfield_size:
                airfield_size = len(path)
                edges = [path]

            # Longer length ? We found the opposite corner, ignore it
        
        return edges

    def generate_airfield_hologram(self) -> Airfield:
        self.manual = InstructionManual(self.read_input())
        
        # Find corners
        corners: dict[str, set] = {}
        for lamp, connections in self.manual.lamps_connections.items():
            if len(connections) > 2:
                continue
            corners[lamp] = connections

        # Draw edges by finding the quickest path to two opposite corners
        return Airfield(self.find_edges(corners))