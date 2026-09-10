import heapq
import numpy as np


class PathfinderGrid:

  def __init__(self, rows=40, cols=60):
    self.rows = rows
    self.cols = cols
    
    self.grid = np.zeros((rows, cols), dtype=int)

  def heuristic(self, a, b):
   
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

  def get_neighbors(self, node):
    r, c = node
    neighbors = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
      nr, nc = r + dr, c + dc
      if 0 <= nr < self.rows and 0 <= nc < self.cols:
        if self.grid[nr, nc] != 1:  
          neighbors.append((nr, nc))
    return neighbors

  def solve_astar(self, start, end):
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {start: 0}
    f_score = {start: self.heuristic(start, end)}

    open_set_hash = {start}
    visited_order = []

    while open_set:
      current = heapq.heappop(open_set)[1]
      open_set_hash.remove(current)

      if current not in visited_order:
        visited_order.append(current)

      if current == end:
       
        path = []
        while current in came_from:
          path.append(current)
          current = came_from[current]
        path.reverse()
        return path, visited_order

      for neighbor in self.get_neighbors(current):
        tentative_g_score = g_score[current] + 1

        if (
            neighbor not in g_score
            or tentative_g_score < g_score[neighbor]
        ):
          came_from[neighbor] = current
          g_score[neighbor] = tentative_g_score
          f_score[neighbor] = tentative_g_score + self.heuristic(
              neighbor, end
          )
          if neighbor not in open_set_hash:
            heapq.heappush(open_set, (f_score[neighbor], neighbor))
            open_set_hash.add(neighbor)

    return [], visited_order