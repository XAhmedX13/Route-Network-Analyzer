#!/bin/sh
# Compiles the project's C++ to web/backend.js, used by the website and the Android app.
# Needs Emscripten. Run from the repository root:  EMSCRIPTEN=/path/to/emscripten sh wasm/build.sh
set -e
EMXX="${EMSCRIPTEN:+$EMSCRIPTEN/}em++"
"$EMXX" -std=c++11 -O2 -Wall -Wextra -Iinclude \
  wasm/bridge.cpp src/Graph.cpp src/CampusData.cpp src/BST.cpp src/MinHeap.cpp src/ShortestPath.cpp \
  -o web/backend.js \
  -sMODULARIZE=1 -sEXPORT_NAME=CampusBackend -sSINGLE_FILE=1 -sENVIRONMENT=web,node \
  -sALLOW_MEMORY_GROWTH=1 -sFORCE_FILESYSTEM=1 \
  -sEXPORTED_RUNTIME_METHODS=ccall,FS,HEAP32 \
  -sEXPORTED_FUNCTIONS=_campusLoad,_campusVertices,_campusEdges,_campusFind,_campusRoute,_campusPath,_campusPathLength,_campusTotal,_campusDistances,_campusNearest,_campusDistanceTo,_campusEdgeWeight,_campusEdgeType,_campusEdgeAccessible
echo "Wrote web/backend.js"
