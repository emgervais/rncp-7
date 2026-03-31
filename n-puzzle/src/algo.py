from heapq import heappush, heappop
from src.logs import play
from src.utils import generate_spiral_goal, find_pos
from src.algo_heuristics import find_heuristic

class Node:
    def __init__(self, state, cost, value, sequence):
        self.state = tuple(tuple(row) for row in state)
        self.cost = cost
        self.value = value
        self.sequence = sequence
    
    def __lt__(self, other):
        return self.value < other.value

class algo:
    def __init__(self, start: list, heuristic: str):
        self.start = tuple(tuple(row) for row in start)
        self.goal = generate_spiral_goal(len(start))
        self.heuristic = find_heuristic(heuristic)
        self.closed = set(self.start)
        self.to_explore = []
        heappush(self.to_explore, Node(self.start, 0, self.heuristic(self.start, self.goal), []))

    def generate_children(self, node: Node):
        x, y = find_pos(0, node.state)
        children = []

        for i, j in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            if 0 <= x + i < len(node.state) and 0 <= y + j < len(node.state):
                new_state = [list(row) for row in node.state]
                new_state[x][y], new_state[x + i][y + j] = new_state[x + i][y + j], new_state[x][y]
                new_state_tuple = tuple(tuple(row) for row in new_state)
                if not new_state_tuple == node.state:
                    children.append(
                    Node(
                            new_state_tuple,
                            node.cost + 1,
                            self.heuristic(new_state_tuple, self.goal) + node.cost + 1,
                            node.sequence + [(x + i, y + j)]
                        )
                    )

        return children

    def dfs_with_bound(self, node, bound, visited):
        f = node.value
        if f > bound:
            return f, None, visited

        if node.state == self.goal:
            return f, node, visited

        if node.state in self.closed:
            return float('inf'), None, visited

        self.closed.add(node.state)
        min_bound = float('inf')
        visited += 1

        for child in self.generate_children(node):
            next_bound, found_node, visited = self.dfs_with_bound(child, bound, visited)
            if found_node is not None:
                return next_bound, found_node, visited
            min_bound = min(min_bound, next_bound)
        self.closed.remove(node.state)
        return min_bound, None, visited

    def solve_ida(self):
        if self.start == self.goal:
            return 1, 1, 0

        visited = 0
        max_size = 0
        node = Node(self.start, 0, self.heuristic(self.start, self.goal), [])
        bound = node.value

        while True:
            self.closed = set()
            next_bound, found_node, visited = self.dfs_with_bound(node, bound, visited)
            max_size = max(max_size, len(self.closed))
            if found_node is not None:
                play(self.start, found_node.sequence)
                return visited, max_size, len(found_node.sequence)
            bound = next_bound
            print(f"New bound: {bound}, Visited: {visited}")
    
    def solve_a(self):
        if self.start == self.goal:
            return 1, 1, 0

        visited = 0
        numStates = len(self.to_explore)
        while True:
            visited += 1
            node = heappop(self.to_explore)

            if node.state == self.goal:
                play(self.start, node.sequence)
                return visited, numStates, len(node.sequence)
            
            if node.state in self.closed:
                continue
            self.closed.add(node.state)


            new_nodes = self.generate_children(node)
            numStates += len(new_nodes)
            for n in new_nodes:
                if n.state not in self.closed:
                    heappush(self.to_explore, n)