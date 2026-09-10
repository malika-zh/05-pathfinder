import sys
import pygame
from pathfinder_core import PathfinderGrid

WIDTH, HEIGHT = 1200, 800
ROWS, COLS = 40, 60
CELL_W = WIDTH // COLS
CELL_H = HEIGHT // ROWS

BG_COLOR = (15, 15, 20)
GRID_COLOR = (30, 30, 45)
WALL_COLOR = (40, 48, 60)
START_COLOR = (0, 230, 118)
END_COLOR = (255, 23, 68)
PATH_COLOR = (0, 176, 255)
VISITED_COLOR = (24, 255, 255, 50)


def main():
  pygame.init()
  screen = pygame.display.set_mode((WIDTH, HEIGHT))
  pygame.display.set_caption(
      'Interactive Pathfinding Visualizer (A* Algorithm)'
  )
  clock = pygame.time.Clock()

  pf = PathfinderGrid(rows=ROWS, cols=COLS)

  # Начальная и конечная точки
  start = (2, 2)
  end = (ROWS - 3, COLS - 3)

  path, visited = pf.solve_astar(start, end)

  drawing = False
  clearing = False

  while True:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        sys.exit()

      elif event.type == pygame.MOUSEBUTTONDOWN:
        if event.button == 1:  # ЛКМ — рисуем стены
          drawing = True
        elif event.button == 3:  # ПКМ — стираем стены
          clearing = True

      elif event.type == pygame.MOUSEBUTTONUP:
        if event.button == 1:
          drawing = False
        elif event.button == 3:
          clearing = False
        # Пересчитываем путь сразу как отпустили мышь (без зависаний во время рисования)
        path, visited = pf.solve_astar(start, end)

      elif event.type == pygame.MOUSEMOTION:
        if drawing or clearing:
          mx, my = pygame.mouse.get_pos()
          c = mx // CELL_W
          r = my // CELL_H
          if 0 <= r < ROWS and 0 <= c < COLS:
            if (r, c) != start and (r, c) != end:
              pf.grid[r, c] = 1 if drawing else 0

    # Отрисовка
    screen.fill(BG_COLOR)

    # Рисуем сетку и стены
    for r in range(ROWS):
      for c in range(COLS):
        rect = pygame.Rect(c * CELL_W, r * CELL_H, CELL_W - 1, CELL_H - 1)
        if pf.grid[r, c] == 1:
          pygame.draw.rect(screen, WALL_COLOR, rect)
        else:
          pygame.draw.rect(screen, GRID_COLOR, rect)

    # Рисуем посещенные клетки
    for r, c in visited:
      if (r, c) != start and (r, c) != end:
        rect = pygame.Rect(
            c * CELL_W + 4, r * CELL_H + 4, CELL_W - 9, CELL_H - 9
        )
        pygame.draw.rect(screen, (30, 80, 120), rect, border_radius=2)

    # Рисуем найденный оптимальный путь
    for r, c in path:
      if (r, c) != start and (r, c) != end:
        rect = pygame.Rect(
            c * CELL_W + 6, r * CELL_H + 6, CELL_W - 13, CELL_H - 13
        )
        pygame.draw.rect(screen, PATH_COLOR, rect, border_radius=4)

    # Стартовая и конечная точки
    start_rect = pygame.Rect(
        start[1] * CELL_W, start[0] * CELL_H, CELL_W - 1, CELL_H - 1
    )
    end_rect = pygame.Rect(end[1] * CELL_W, end[0] * CELL_H, CELL_W - 1, CELL_H - 1)
    pygame.draw.rect(screen, START_COLOR, start_rect, border_radius=4)
    pygame.draw.rect(screen, END_COLOR, end_rect, border_radius=4)

    pygame.display.flip()
    clock.tick(60)


if __name__ == '__main__':
  main()