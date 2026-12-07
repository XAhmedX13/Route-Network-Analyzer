"""
reroute_walls.py
Replaces every edge of a building that walks through a wall with a path that goes around the walls on the floor
plan picture (through door gaps and along open corridor space). This is the same method as SSER_reroute.py, made
for any building, and it writes straight into that building's own files:

  <G>_edges.txt     an edge that crosses walls is replaced by a chain of edges
  <G>_links.txt     the same for links whose two ends are on one floor
  <G>_locations.txt the chain's bend points are added at the end (HALLWAY, label Route_Point, key <MAPID>_RW_nnnn)

The weight of each new edge is its drawn length times the weight per length of the edge it replaces, so the floor's
scale is kept. Stairs and elevator edges are never touched. Git keeps the old files if a change has to be undone.

Usage, from the repository root:
  python tools/reroute_walls.py JAMEEL            every floor of JAMEEL
  python tools/reroute_walls.py JAMEEL JAMEEL_P   one floor
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".pylib"))
sys.path.insert(0, HERE)
import SSER_reroute as R          # noqa: E402  (wall_grid, astar, rdp, CELL, ZOOM)
from check_paths import wall_hits  # noqa: E402

F = os.path.join("data", "campus")


def read(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    return lines[0], [l.split() for l in lines[1:] if l.strip()]


def write(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(header + "\n")
        for r in rows:
            f.write(" ".join(str(x) for x in r) + "\n")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    group = sys.argv[1]
    only = set(sys.argv[2:])
    loc_path = os.path.join(F, group + "_locations.txt")
    edge_path = os.path.join(F, group + "_edges.txt")
    link_path = os.path.join(F, group + "_links.txt")
    loc_head, locs = read(loc_path)
    edge_head, edges = read(edge_path)
    link_head, links = read(link_path) if os.path.exists(link_path) else (None, [])

    # every point of every file, so links to other groups can be placed
    where = {}
    for n in os.listdir(F):
        if n.endswith("_locations.txt") and not n.startswith("all_"):
            for r in read(os.path.join(F, n))[1]:
                where[r[1]] = {"x": float(r[8]), "y": float(r[9]), "sheet": r[7]}
    key_of = {r[0]: r[1] for r in locs}
    id_of = {r[1]: r[0] for r in locs}
    used = sum(1 for r in locs if "_RW_" in r[1])

    sheets = sorted({r[7] for r in locs if r[7] != "CAMPUS" and (not only or r[7] in only)})
    walls = {}
    for s in sheets:
        walls[s] = R.wall_grid(s)
        print(f"{s}: plan read")

    def cells(k):
        return (where[k]["x"] / R.CELL * R.ZOOM, where[k]["y"] / R.CELL * R.ZOOM)

    def reroute(ka, kb, weight):
        """chain of keys from ka to kb around the walls, or None"""
        s = where[ka]["sheet"]
        wall, near = walls[s]
        path = R.astar(wall, near, cells(ka), cells(kb), pad=90)
        if path is None:
            return None
        pts = R.rdp(path, 2.5)
        L = math.hypot(where[ka]["x"] - where[kb]["x"], where[ka]["y"] - where[kb]["y"])
        scale = float(weight) / L if L > 0 else 1.0
        chain = [ka]
        nonlocal used
        for cx, cy in pts[1:-1]:
            used += 1
            key = f"{s}_RW_{used:04d}"
            while key in where:                    # never reuse a key of any file (groups can share a floor)
                used += 1
                key = f"{s}_RW_{used:04d}"
            x, y = round(cx * R.CELL / R.ZOOM, 1), round(cy * R.CELL / R.ZOOM, 1)
            src = next(r for r in locs if r[1] == ka) if ka in id_of else next(r for r in locs if r[7] == s)
            new_id = str(len(locs))
            locs.append([new_id, key, "Route_Point", "HALLWAY", src[4], src[5], src[6], s, x, y])
            id_of[key] = new_id; key_of[new_id] = key
            where[key] = {"x": x, "y": y, "sheet": s}
            chain.append(key)
        chain.append(kb)
        out = []
        for p, q in zip(chain, chain[1:]):
            d = math.hypot(where[p]["x"] - where[q]["x"], where[p]["y"] - where[q]["y"])
            out.append((p, q, max(1, int(round(d * scale)))))
        return out

    def crossing(ka, kb, etype):
        if etype in ("STAIRS", "ELEVATOR") or ka not in where or kb not in where:
            return False
        s = where[ka]["sheet"]
        if s != where[kb]["sheet"] or s not in walls:
            return False
        return wall_hits(walls[s][0], R.CELL, R.ZOOM, where[ka], where[kb]) >= 3

    before = after = fixed = failed = 0
    new_edges = []
    for e in edges:
        ka, kb = key_of[e[0]], key_of[e[1]]
        if not crossing(ka, kb, e[3]):
            new_edges.append(e)
            continue
        before += 1
        chain = reroute(ka, kb, e[2])
        if chain is None:
            failed += 1; new_edges.append(e); continue
        fixed += 1
        for p, q, w in chain:
            new_edges.append([id_of[p], id_of[q], w, e[3], e[4]])
    new_links = []
    for e in links:
        if not crossing(e[0], e[1], e[3]):
            new_links.append(e)
            continue
        before += 1
        chain = reroute(e[0], e[1], e[2])
        if chain is None:
            failed += 1; new_links.append(e); continue
        fixed += 1
        for p, q, w in chain:
            if p in id_of and q in id_of:          # both ends in this group: an ordinary edge
                new_edges.append([id_of[p], id_of[q], w, e[3], e[4]])
            else:
                new_links.append([p, q, w, e[3], e[4]])

    # count what still crosses walls after the change
    for e in new_edges:
        if crossing(key_of[str(e[0])], key_of[str(e[1])], e[3]):
            after += 1
    for e in new_links:
        if crossing(e[0], e[1], e[3]):
            after += 1

    write(loc_path, loc_head, locs)
    write(edge_path, edge_head, new_edges)
    if link_head:
        write(link_path, link_head, new_links)
    print(f"{group}: {before} edges crossed walls, {fixed} rerouted, {failed} without a way round; "
          f"{after} short pieces still touch a wall line (doors drawn closed, furniture); "
          f"{len(locs)} points now")


if __name__ == "__main__":
    main()
