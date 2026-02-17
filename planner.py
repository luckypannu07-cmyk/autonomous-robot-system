from heapq import heappush, heappop
from mapping import COLS, ROWS

def astar(start, goal, grid):

    open_set = []
    heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}

    while open_set:
        _, current = heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        neighbors = [
            (current[0]+1, current[1]),
            (current[0]-1, current[1]),
            (current[0], current[1]+1),
            (current[0], current[1]-1)
        ]

        for n in neighbors:
            if 0 <= n[0] < ROWS and 0 <= n[1] < COLS:
                if grid[n[0]][n[1]] == 1:
                    continue

                tentative = g_score[current] + 1

                if n not in g_score or tentative < g_score[n]:
                    g_score[n] = tentative
                    priority = tentative + abs(goal[0]-n[0]) + abs(goal[1]-n[1])
                    heappush(open_set, (priority, n))
                    came_from[n] = current
    return []
