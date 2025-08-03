
class MazeAgent():
    def reset(self):
        self.visited = set()
        self.walls = set()
        self.parent_map = {}
        self.path = []
        self.last_position = None
        self.last_attempted = None

    def get_neighbors(self, pos):
        x, y = pos
        directions = [("L", (x - 1, y)), ("R", (x + 1, y)), ("U", (x, y + 1)), ("D", (x, y - 1))]
        return directions

    def bfs(self, start, goal):
        from collections import deque

        Q = deque([start])
        visited = set([start])
        parent = {}

        while Q:
            curr = Q.popleft()
            if curr == goal:
                break
            for dir, N in self.get_neighbors(curr):
                if N in visited or N in self.walls:
                    continue
                visited.add(N)
                parent[N] = curr
                Q.append(N)

        path = []
        curr = goal
        while curr != start:
            if curr not in parent:
                return []
            path.append(curr)
            curr = parent[curr]
        path.reverse()
        return path


    def get_next_move(self, x, y):
        # if last move failed, it was a wall
        if self.last_position is not None and self.last_position == (x, y):
            self.walls.add(self.last_attempted)
        self.last_position= (x,y)

        self.last_position = (x, y)  # Update the last position
        if not self.path or (x, y) != self.path[0]:
            self.path = self.bfs((x, y), (0, 0))
        if self.path:
            next_pos = self.path.pop(0)
            dx, dy = next_pos[0] - x, next_pos[1] - y
            self.last_attempted = next_pos
            if dx == -1: return "L"
            if dx == 1: return "R"
            if dy == 1: return "U"
            if dy == -1: return "D"
        self.last_position = (x - 1, y)
        return "L"

