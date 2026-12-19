# AUC Route Network Analyzer

## Project Description

The AUC Route Network Analyzer is a C++ application designed to represent and analyze the network of buildings and walking paths across the AUC campus.

The application represents buildings and important locations as vertices in a weighted, undirected graph, with edges representing the paths connecting them.

The project uses graph algorithms such as BFS, DFS, Dijkstra's shortest-path algorithm, and Minimum Spanning Tree algorithms to explore the network, find shortest routes, and analyze connectivity.

## Team Members

| Name | Student ID |
|---|---|
| Ahmed Mostafa | 900248352 |
| Moaz Youssef | 900241972 |
| Ammar Taha | 900248491 |
| Ahmed Kamel | 900244173 |
| Omar Ali | 900252715 |

## Features

- List every searchable location, or show one location's details and connections
- Shortest route between two locations (Dijkstra)
- Accessible route that skips stairs and any path marked inaccessible
- Nearest amenity (restroom, elevator, cafe, ...) from where you are
- BFS / DFS exploration from any location
- Network statistics: connected components, isolated locations, most connected locations
- Minimum spanning tree with Prim and with Kruskal
- Website and Android app that show the routes on a map and run the same C++ code

## Building and Running

Requirements: `g++` with C++11 and `make`. On Windows, use Git Bash or WSL.

Run every command from the repository root (the folder with this README):

```bash
make app          # build the program -> build/campus_app
make run          # build and start it
make test         # build and run all tests
make clean        # delete the build folder
```

Start it directly with `./build/campus_app`. To load a different dataset:

```bash
./build/campus_app path/to/locations.txt path/to/edges.txt
```

The whole university (30,341 locations and 34,793 connections, 11 buildings joined by the campus walkways) is in `data/campus/`:

```bash
./build/campus_app data/campus/all_locations.txt data/campus/all_edges.txt
```

Loading it takes about 3 seconds. `data/campus/all_*.txt` is built from the per-building files by `python tools/merge_campus.py`.

## Using the Program

```
===== AUC ROUTE NETWORK ANALYZER =====
1. List locations        2. Location details
3. Shortest route        4. Accessible route (no stairs)
5. Nearest amenity       6. BFS / DFS exploration
7. Network statistics    8. Prim MST
9. Kruskal MST           0. Exit
```

Locations are chosen by their **search key** (for example `SSE_F1_1214`). Option 1 lists every key. Keys are case-sensitive.

Example: shortest route

```
Enter choice: 3
From (location key): SSE_P_ST03
To (location key): SSE_F1_1214
Route (4 stops, total cost 284):
  1. Stairs_03  [SSE, Plaza]
       take the stairs from Plaza to First
  2. Stairs_03  [SSE, First]
  3. Corridor_West  [SSE, First]
  4. Lab_Organic_1214  [SSE, First]
```

## Input Format

Both files use a **space** between fields and start with a header line. No field may contain a space, so write `Room_101`, not `Room 101`.

`data/locations.txt`: one location per line, IDs 0, 1, 2, ... in order:

```
ID Key Label Type Building FloorIndex FloorName MapID X Y
0 SSE_P_ST03 Stairs_03 STAIRS SSE 0 Plaza SSE_P 270 225
```

- **Key**: unique, no spaces; this is what users type to search
- **Label**: the name shown to users; use `x` for an unnamed waypoint (kept for routing, hidden from lists and search)
- **Type**: ENTRANCE, HALLWAY, ROOM, CLASSROOM, RESTROOM, ELEVATOR, STAIRS, OUTDOOR, BUILDING, CAFE, RESTAURANT, VENDOR, OTHER

`data/edges.txt`: one undirected connection per line, listed once:

```
FromID ToID Weight EdgeType Accessible
1 2 40 CORRIDOR 1
```

- **Weight**: positive integer (0 is rejected), in estimated units of about 7 cm (PDF points of the 1:200 floor plans), not verified meters
- **EdgeType**: WALKWAY, CORRIDOR, STAIRS, ELEVATOR, RAMP, OTHER
- **Accessible**: 1 or 0; stairs are always 0

## Project Structure

```
include/   headers          src/    implementations + main.cpp
tests/     one test per module      data/   locations.txt, edges.txt
docs/      DESIGN.md (architecture, algorithms, complexity), final report
web/       website            android/   Android app (release/ has the APK)
wasm/      builds the C++ code for the website and the app
tools/     Python scripts that prepare the campus data
```

## Limitations

- The default dataset is a small part of the SSE building; the full campus is in `data/campus/`. Weights in both are estimates from the floor plans.
- On the full campus, 12 points near the Core theater are not connected to the rest, so Prim and Kruskal report that no spanning tree exists.
- Search needs the exact key (case-sensitive). There are no suggestions for misspelled names.
- Accessibility flags must be verified on site before the route can be relied on.
- The BST is not self-balancing, so a key file sorted alphabetically makes searches O(V).
