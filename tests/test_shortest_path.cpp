// test_shortest_path.cpp
// Tests for dijkstra, reconstructPath, findShortestPath and findNearestLocation.
// The expected numbers were worked out by hand (data/test/ANSWERS.md).
// Build: make build/test_shortest_path

#include "ShortestPath.h"
#include <climits>
#include <iostream>
#include <string>
using namespace std;

static int passed = 0;
static int failed = 0;

// Small helper that records and prints the result of one check.
void check(bool condition, const string& description) {
    if (condition) {
        passed++;
        cout << "[PASS] " << description << "\n";
    } else {
        failed++;
        cout << "[FAIL] " << description << "\n";
    }
}

// Fills g with the hand checked graph of data/test/tiny_edges.txt
void buildTinyGraph(Graph& g) {
    const string names[] = {"A", "B", "C", "D", "E", "F"};
    for (int i = 0; i < 6; i++) g.addVertex(names[i]);
    g.addEdge("A", "B", 4);
    g.addEdge("A", "C", 2);
    g.addEdge("B", "C", 1);
    g.addEdge("B", "D", 5);
    g.addEdge("C", "D", 8);
    g.addEdge("C", "E", 10);
    g.addEdge("D", "E", 2);
    g.addEdge("D", "F", 6);
}

void testDijkstra() {
    cout << "\n--- dijkstra ---\n";
    Graph g(6);
    buildTinyGraph(g);
    int dist[6], prev[6];
    check(dijkstra(g, 0, dist, prev), "dijkstra runs from A");
    const int expected[] = {0, 3, 2, 8, 10, 14};
    bool same = true;
    for (int i = 0; i < 6; i++) if (dist[i] != expected[i]) same = false;
    check(same, "distances are 0 3 2 8 10 14");
    check(prev[0] == -1, "the source has no previous vertex");
    check(!dijkstra(g, 9, dist, prev), "a bad source is rejected");
    check(!dijkstra(g, 0, nullptr, prev), "a null array is rejected");
}

void testRoute() {
    cout << "\n--- findShortestPath ---\n";
    Graph g(6);
    buildTinyGraph(g);
    int path[6], length = 0, total = 0;
    check(findShortestPath(g, 0, 5, path, length, total), "a route from A to F is found");
    check(total == 14 && length == 5, "it costs 14 and has 5 stops");
    check(path[0] == 0 && path[1] == 2 && path[2] == 1 && path[3] == 3 && path[4] == 5, "the route is A C B D F");
    check(findShortestPath(g, 2, 2, path, length, total) && total == 0 && length == 1, "a route to the same place costs 0");
    check(!findShortestPath(g, 0, -1, path, length, total), "a bad destination is rejected");
}

void testUnreachable() {
    cout << "\n--- Unreachable ---\n";
    Graph g(3);
    g.addVertex("A");
    g.addVertex("B");
    g.addVertex("Alone");
    g.addEdge("A", "B", 5);
    int path[3], length = 7, total = 7, dist[3], prev[3];
    check(!findShortestPath(g, 0, 2, path, length, total), "no route to a cut off vertex");
    check(length == 0, "the path length is set to 0");
    dijkstra(g, 0, dist, prev);
    check(dist[2] == INT_MAX, "its distance stays INT_MAX");
}

// Two ways up: stairs cost 5 but are not accessible, the elevator costs 20
void testAccessible() {
    cout << "\n--- Accessible routes and nearest place ---\n";
    Graph g(4);
    g.addVertex("Hall");
    g.addVertex("Upstairs");
    LocationInfo wc;
    wc.key = wc.label = "WC";
    wc.type = LocationType::RESTROOM;
    wc.floorIndex = 1;
    wc.x = wc.y = 0;
    g.addVertex(wc);
    g.addVertex("Lift");
    g.addEdge(0, 1, 5, EdgeType::STAIRS, false);
    g.addEdge(0, 3, 10, EdgeType::CORRIDOR, true);
    g.addEdge(3, 1, 10, EdgeType::ELEVATOR, true);
    g.addEdge(1, 2, 3, EdgeType::CORRIDOR, true);
    int path[4], length = 0, total = 0, target = -1;
    check(findShortestPath(g, 0, 1, path, length, total) && total == 5, "the normal route takes the stairs (5)");
    check(findShortestPath(g, 0, 1, path, length, total, true) && total == 20, "the accessible route takes the elevator (20)");
    check(findNearestLocation(g, 0, LocationType::RESTROOM, target, path, length, total) && target == 2 && total == 8, "the nearest restroom costs 8");
    check(findNearestLocation(g, 0, LocationType::RESTROOM, target, path, length, total, true) && total == 23, "without stairs it costs 23");
    check(!findNearestLocation(g, 0, LocationType::CAFE, target, path, length, total) && target == -1, "no cafe exists, so none is found");
}

void testReconstruct() {
    cout << "\n--- reconstructPath ---\n";
    const int prev[] = {-1, 0, 1, -1};
    int path[4], length = 0;
    check(reconstructPath(0, 2, prev, 4, path, length) && length == 3 && path[1] == 1, "0 1 2 is rebuilt in order");
    check(!reconstructPath(0, 3, prev, 4, path, length) && length == 0, "a vertex without a path gives false");
}

int main() {
    testDijkstra();
    testRoute();
    testUnreachable();
    testAccessible();
    testReconstruct();

    cout << "\n==== " << passed << " passed, " << failed << " failed ====\n";
    return failed == 0 ? 0 : 1;
}
