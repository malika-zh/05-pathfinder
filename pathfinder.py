import heapq
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Creating a complex winding maze grid
# 0 — free path, 1 — impassable wall
grid = np.array([
    [0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 0],
    [1, 1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 1, 0],
    [0, 1, 1, 1, 1, 0, 1, 0, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 1, 0],
    [1, 1, 1, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
])

start = (0, 0)  # Start position
goal = (8, 9)  # Goal position


# Step 2: Heuristic function (Manhattan distance compass)
def heuristic(a, b):
  return abs(a[0] - b[0]) + abs(a[1] - b[1])


# Step 3: A* Pathfinding Algorithm Core
def astar(grid, start, goal):
  neighbors = [(0, 1), (0, -1), (1, 0), (-1, 0)]
  close_set = set()
  came_from = {}
  gscore = {start: 0}
  fscore = {start: heuristic(start, goal)}

  open_set = []
  heapq.heappush(open_set, (fscore[start], start))

  while open_set:
    current = heapq.heappop(open_set)[1]

    if current == goal:
      path = []
      while current in came_from:
        path.append(current)
        current = came_from[current]
      return path[::-1]  # Return reconstructed path

    close_set.add(current)

    for i, j in neighbors:
      neighbor = (current[0] + i, current[1] + j)

      if (
          0 <= neighbor[0] < grid.shape[0]
          and 0 <= neighbor[1] < grid.shape[1]
      ):
        if grid[neighbor[0]][neighbor[1]] == 1:
          continue  # Wall, skip
        if neighbor in close_set:
          continue  # Already visited, skip

        tentative_g_score = gscore[current] + 1

        if neighbor not in [i[1] for i in open_set]:
          heapq.heappush(
              open_set, (fscore.get(neighbor, float('inf')), neighbor)
          )
        elif tentative_g_score >= gscore.get(neighbor, float('inf')):
          continue

        came_from[neighbor] = current
        gscore[neighbor] = tentative_g_score
        fscore[neighbor] = gscore[neighbor] + heuristic(neighbor, goal)

  return None


# Step 4: Run search and render the visualization in English
path = astar(grid, start, goal)

fig, ax = plt.subplots(figsize=(8, 8))
ax.imshow(grid, cmap='binary')  # Walls are black, paths are white

ax.plot(start[1], start[0], 'go', markersize=12, label='Start')
ax.plot(goal[1], goal[0], 'ro', markersize=12, label='Goal')

if path:
  path_x = [p[1] for p in path]
  path_y = [p[0] for p in path]
  ax.plot(path_x, path_y, color='limegreen', linewidth=4, label='Robot Path')

ax.set_title('A* Pathfinding Algorithm', fontsize=14)
ax.legend()
plt.show()