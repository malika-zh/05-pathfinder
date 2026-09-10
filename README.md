# Interactive Pathfinding Visualizer (A* Algorithm)

A high-performance, real-time interactive pathfinding visualizer built with Python and Pygame, demonstrating optimal graph traversal using the **A* (A-star) algorithm** with heuristic optimization and dynamic grid generation.

![Preview](preview.gif)

## Core Mechanics
- **Optimal Route Finding:** Implements the A* search algorithm utilizing Manhattan distance heuristic (`h(n)`) and priority queues (`heapq`) to guarantee the shortest path computation.
- **Dynamic Grid Management:** Allows real-time wall drawing (left-click) and clearing (right-click) with instantaneous path recalculation.
- **Wavefront Exploration:** Visualizes the graph exploration process, tracking visited nodes alongside the final optimal path.

## Technology Stack & Architecture
- **Language:** Python 3.x
- **Graphics & UI:** Pygame (60+ FPS rendering loop)
- **Data Structures & Algorithms:** NumPy (grid representation), Heapq (efficient priority queue for open set management), Graph Theory (heuristic search).

## How to Run

1. **Install dependencies:**
   ```bash
   pip install pygame numpy
Run the visualizer:
python app.py
Controls
Draw Walls: Click and hold Left Mouse Button (LKM).

Erase Walls: Click and hold Right Mouse Button (PKM).

Dynamic Updates: The A* algorithm automatically recalculates and updates the optimal path as soon as the mouse button is released.