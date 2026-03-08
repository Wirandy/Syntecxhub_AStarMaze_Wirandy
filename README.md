# Syntecxhub A* Maze Solver

This project implements the **A\* (A-Star) Pathfinding Algorithm** to find the shortest path in a maze grid.  
The maze is generated and visualized using the **pyamaze** Python library.

This project was developed as part of the **Syntecxhub Internship Program**.

---

## Project Overview

The goal of this project is to demonstrate how the **A\* search algorithm** works in solving pathfinding problems.

The program:
- Generates a maze grid
- Treats each cell as a node
- Uses the **A\* algorithm with Manhattan heuristic**
- Finds the shortest path from the start cell to the goal cell
- Visualizes the result using an agent moving through the maze

---

## Algorithm Used

### A* (A-Star) Search Algorithm

A\* is a popular pathfinding algorithm used in:
- Robotics
- Game AI
- Navigation systems

The evaluation function used in A\*:


Where:
- **g(n)** = cost from start node to current node
- **h(n)** = heuristic estimate from current node to goal

---

## Heuristic Function

This project uses **Manhattan Distance** as the heuristic function.


This heuristic is commonly used in grid-based pathfinding where movement is restricted to four directions.

---

## Features

- Maze generation using **pyamaze**
- Implementation of **A\* Search Algorithm**
- Shortest path calculation
- Visualization of path using an agent
- Display of path length
- Handling unreachable goal cases

---

## Project Structure
Syntecxhub_AStarMaze_Wirandy
│
├── aStar.py
├── README.md

---

## Requirements

Make sure you have Python installed.

Install the required library:

```bash
pip install pyamaze

