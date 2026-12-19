// test_prim.cpp
// Tests for Prim's minimum spanning tree on a graph checked by hand.
// Build: make build/test_prim

#include "Prim.h"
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

void testTinyTree() {
    cout << "\n--- Tiny graph ---\n";
    Graph g(6);
    buildTinyGraph(g);
    MSTEdge tree[6];
    int count = 0, total = 0;
    check(primMST(g, 0, tree, count, total), "a tree is found");
    check(count == 5, "6 vertices need 5 edges");
    check(total == 16, "the total weight is 16");
    int sum = 0;
    bool real = true;
    for (int i = 0; i < count; i++) {
        sum += tree[i].weight;
        if (g.getWeight(tree[i].fromID, tree[i].toID) != tree[i].weight) real = false;
    }
    check(sum == total, "the edge weights add up to the total");
    check(real, "every tree edge is a real edge of the graph");
    bool same = true;
    for (int start = 0; start < 6; start++) {
        if (!primMST(g, start, tree, count, total) || total != 16) same = false;
    }
    check(same, "every start vertex gives the same total");
    check(!primMST(g, 6, tree, count, total), "a bad start vertex is rejected");
}

void testDisconnected() {
    cout << "\n--- Disconnected and small graphs ---\n";
    Graph g(3);
    g.addVertex("A");
    g.addVertex("B");
    MSTEdge tree[3];
    int count = 9, total = 9;
    check(!primMST(g, 0, tree, count, total) && count == 0 && total == 0, "a disconnected graph has no tree");
    Graph one(1);
    one.addVertex("A");
    check(primMST(one, 0, tree, count, total) && count == 0 && total == 0, "one vertex gives an empty tree");
    Graph none(1);
    check(!primMST(none, 0, tree, count, total), "an empty graph is rejected");
    check(!primMST(one, 0, nullptr, count, total), "a null array is rejected");
}

int main() {
    testTinyTree();
    testDisconnected();

    cout << "\n==== " << passed << " passed, " << failed << " failed ====\n";
    return failed == 0 ? 0 : 1;
}
