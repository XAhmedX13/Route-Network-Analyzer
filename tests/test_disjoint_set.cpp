// test_disjoint_set.cpp
// Tests for the DisjointSet class: find, unite, connected, the number of
// groups, and the checks that reject bad ids.
// Build: make build/test_disjoint_set

#include "DisjointSet.h"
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

void testStart() {
    cout << "\n--- New set ---\n";
    DisjointSet s(5);
    check(s.getSize() == 5, "size is 5");
    check(s.getNumSets() == 5, "every element starts in its own group");
    check(s.find(3) == 3, "an element is its own root at the start");
    check(!s.connected(0, 1), "0 and 1 are not connected yet");
}

void testUnite() {
    cout << "\n--- unite ---\n";
    DisjointSet s(5);
    check(s.unite(0, 1), "uniting two groups returns true");
    check(s.unite(1, 2), "2 joins the same group");
    check(s.connected(0, 2), "0 and 2 are connected through 1");
    check(s.find(0) == s.find(2), "connected elements have the same root");
    check(!s.unite(0, 2), "uniting the same group returns false (it would make a cycle)");
    check(s.getNumSets() == 3, "3 groups are left");
    check(!s.connected(0, 4), "4 is still alone");
}

void testBadIds() {
    cout << "\n--- Bad ids ---\n";
    DisjointSet s(3);
    check(s.find(-1) == -1 && s.find(3) == -1, "find returns -1 for a bad id");
    check(!s.unite(0, 3), "unite rejects a bad id");
    check(!s.connected(-1, 0), "connected is false for a bad id");
    check(s.getNumSets() == 3, "bad calls change nothing");
    DisjointSet empty(-2);
    check(empty.getSize() == 0, "a negative size becomes 0");
}

void testLongChain() {
    cout << "\n--- Many elements ---\n";
    const int n = 1000;
    DisjointSet s(n);
    for (int i = 0; i + 1 < n; i++) s.unite(i, i + 1);
    check(s.getNumSets() == 1, "1000 elements end in one group");
    check(s.connected(0, n - 1), "the first and the last are connected");
}

int main() {
    testStart();
    testUnite();
    testBadIds();
    testLongChain();

    cout << "\n==== " << passed << " passed, " << failed << " failed ====\n";
    return failed == 0 ? 0 : 1;
}
