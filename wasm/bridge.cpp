/*
 * bridge.cpp
 * Lets the website and the Android app call the C++ modules of this project.
 * It is compiled with Emscripten to WebAssembly (see wasm/build.sh).
 * There is no algorithm here: every function calls the module that does the work.
 *   loading   CampusData + Graph
 *   search    BST
 *   routes    ShortestPath (Dijkstra + MinHeap)
 * Results stay in arrays owned by this file, JavaScript reads them through a pointer.
 */

#include "Graph.h"
#include "CampusData.h"
#include "BST.h"
#include "MinHeap.h"
#include "ShortestPath.h"
#include <climits>

static Graph* graph = nullptr;
static BST* keys = nullptr;      // location key -> vertex id
static int* path = nullptr;      // last route, or the last list of nearest places
static int* distances = nullptr; // last Dijkstra distances
static int* previous = nullptr;
static int pathLength = 0;
static int totalDistance = 0;

extern "C" {

// Reads the two data files into the graph and fills the BST. False if a line is wrong
bool campusLoad(const char* locationFile, const char* edgeFile, int capacity){
    delete graph;
    delete keys;
    delete[] path;
    delete[] distances;
    delete[] previous;
    graph = new Graph(capacity);
    keys = new BST();
    path = new int[capacity + 1];
    distances = new int[capacity + 1];
    previous = new int[capacity + 1];
    if(!loadCampusData(locationFile, edgeFile, *graph)) return false;
    for(int id = 0; id < graph->getNumVertices(); id++){
        if(!keys->insert(graph->getVertexInfo(id)->key, id)) return false;
    }
    return true;
}

int campusVertices(){ return graph->getNumVertices(); }
int campusEdges(){ return graph->getNumEdges(); }

// Vertex id of a key, -1 if it does not exist (BST)
int campusFind(const char* key){ return keys->search(key); }

// Shortest route, read it with campusPath, campusPathLength and campusTotal
bool campusRoute(int from, int to, bool accessibleOnly){
    return findShortestPath(*graph, from, to, path, pathLength, totalDistance, accessibleOnly);
}
const int* campusPath(){ return path; }
int campusPathLength(){ return pathLength; }
int campusTotal(){ return totalDistance; }

// Distances from one vertex to all the others, INT_MAX means unreachable
const int* campusDistances(int from, bool accessibleOnly){
    if(!dijkstra(*graph, from, distances, previous, accessibleOnly)) return nullptr;
    return distances;
}

// The closest places of some types, nearest first. Bit t of typeMask means type number t.
// Returns how many were found, read them with campusPath and campusDistanceTo
int campusNearest(int from, int typeMask, bool accessibleOnly, int limit){
    pathLength = 0;
    if(!dijkstra(*graph, from, distances, previous, accessibleOnly)) return 0;
    MinHeap heap(64);
    for(int id = 0; id < graph->getNumVertices(); id++){
        int type = static_cast<int>(graph->getVertexInfo(id)->type);
        if(id != from && (typeMask >> type & 1) && distances[id] != INT_MAX) heap.insert(id, distances[id]);
    }
    HeapNode next;
    while(pathLength < limit && heap.extractMin(next)) path[pathLength++] = next.vertexID;
    return pathLength;
}
int campusDistanceTo(int id){ return distances[id]; }

// Details of the edge between two neighbours
int campusEdgeWeight(int u, int v){ return graph->getWeight(u, v); }
int campusEdgeType(int u, int v){ return static_cast<int>(graph->getEdgeType(u, v)); }
bool campusEdgeAccessible(int u, int v){ return graph->isAccessible(u, v); }

}
