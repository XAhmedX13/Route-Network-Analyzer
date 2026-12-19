// test_kruskal.cpp
// Tests for Kruskal's minimum spanning tree and its helpers.
// Build: make build/test_kruskal

#include "Kruskal.h"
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

void testHelpers() {
    cout << "\n--- collectEdges, sortEdges, calculateMSTWeight ---\n";
    Graph g(6);
    buildTinyGraph(g);
    MSTEdge edges[8];
    check(collectEdges(g, edges, 8) == 8, "each of the 8 edges is collected once");
    check(collectEdges(g, edges, 7) == -1, "an array that is too small gives -1");
    collectEdges(g, edges, 8);
    sortEdges(edges, 8);
    bool sorted = true;
    for (int i = 1; i < 8; i++) if (edges[i].weight < edges[i - 1].weight) sorted = false;
    check(sorted, "the edges are sorted from light to heavy");
    check(calculateMSTWeight(edges, 8) == 38, "all 8 weights add up to 38");
    check(calculateMSTWeight(nullptr, 3) == 0, "a null array weighs 0");
}

void testTinyTree() {
    cout << "\n--- Tiny graph ---\n";
    Graph g(6);
    buildTinyGraph(g);
    MSTEdge tree[6];
    int count = 0, total = 0;
    check(kruskalMST(g, tree, count, total), "a tree is found");
    check(count == 5, "6 vertices need 5 edges");
    check(total == 16, "the total weight is 16, the same as Prim");
    check(tree[0].weight == 1, "the lightest edge is taken first");
    bool skipped = true; // A-B (4) would close the cycle A C B
    for (int i = 0; i < count; i++) if (tree[i].weight == 4) skipped = false;
    check(skipped, "the edge that makes a cycle is skipped");
}

void testDisconnected() {
    cout << "\n--- Disconnected and small graphs ---\n";
    Graph g(3);
    g.addVertex("A");
    g.addVertex("B");
    MSTEdge tree[3];
    int count = 9, total = 9;
    check(!kruskalMST(g, tree, count, total) && count == 0 && total == 0, "a disconnected graph has no tree");
    Graph one(1);
    one.addVertex("A");
    check(kruskalMST(one, tree, count, total) && count == 0 && total == 0, "one vertex gives an empty tree");
    Graph none(1);
    check(!kruskalMST(none, tree, count, total), "an empty graph is rejected");
    check(!kruskalMST(one, nullptr, count, total), "a null array is rejected");
}

int main() {
    testHelpers();
    testTinyTree();
    testDisconnected();

    cout << "\n==== " << passed << " passed, " << failed << " failed ====\n";
    return failed == 0 ? 0 : 1;
}
