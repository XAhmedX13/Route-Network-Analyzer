"""
check_paths.py
Finds problems in the hand-made campus data, floor by floor, so they can be fixed in the building files.
It reads the source files in data/campus (every <NAME>_locations.txt, _edges.txt and _links.txt, not the
merged all_*.txt) and reports for each floor (map ID):

  WALL    a path whose straight line crosses walls on the floor plan picture (it walks through a wall)
  SCALE   an edge whose weight does not match its drawn length (wrong scale, or joined to the wrong place)
  CUT     places that cannot be reached from the campus walkways (a missing or broken link)
  ALONE   a place with no edge at all
  STACK   two named places drawn on the same spot (usually a wrong position or a duplicate)
  OFF     a point outside the floor plan page
  FAR     a room whose nearest link is very long (the room point is probably in the wrong place)

Usage, from the repository root:
  python tools/check_paths.py                 every floor, short summary
  python tools/check_paths.py SSE_F2          one floor (or several), with the details
  python tools/check_paths.py SSE             every floor of a building, with the details
  python tools/check_paths.py SSE_F2 --png    also draws data/campus/check/SSE_F2.png: the plan with the graph,
                                              problems in red (walls), orange (scale, far) and magenta (points)
Needs PyMuPDF (tools/.pylib) for the wall check; without it the other checks still run.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".pylib"))
sys.path.insert(0, HERE)
FOLDER = os.path.join("data", "campus")
OUT = os.path.join(FOLDER, "check")
NAMED = {"ROOM", "CLASSROOM", "RESTROOM", "ELEVATOR", "STAIRS", "ENTRANCE", "CAFE", "RESTAURANT", "VENDOR", "OTHER", "BUILDING"}


def read(path):
    with open(path, encoding="utf-8") as f:
        return [l.split() for l in f.read().splitlines()[1:] if l.strip()]


def load():
    names = sorted(n for n in os.listdir(FOLDER) if n.endswith("_locations.txt") and not n.startswith("all_"))
    loc, edges = {}, []
    for n in names:
        group = n[: -len("_locations.txt")]
        rows = read(os.path.join(FOLDER, n))
        local = {}
        for r in rows:
            loc[r[1]] = {"key": r[1], "label": r[2], "type": r[3], "bldg": r[4], "sheet": r[7], "x": float(r[8]), "y": float(r[9]), "file": n}
            local[r[0]] = r[1]
        ep = os.path.join(FOLDER, group + "_edges.txt")
        if os.path.exists(ep):
            for e in read(ep):
                if e[0] in local and e[1] in local:
                    edges.append((local[e[0]], local[e[1]], float(e[2]), e[3], group + "_edges.txt"))
    for n in sorted(os.listdir(FOLDER)):
        if n.endswith("_links.txt"):
            for e in read(os.path.join(FOLDER, n)):
                if e[0] in loc and e[1] in loc:
                    edges.append((e[0], e[1], float(e[2]), e[3], n))
    return loc, edges


def components(loc, edges):
    parent = {k: k for k in loc}

    def find(k):
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k
    for a, b, *_ in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    groups = {}
    for k in loc:
        groups.setdefault(find(k), []).append(k)
    return groups


def wall_hits(grid, cell, zoom, a, b):
    """how many wall cells the straight line a-b crosses, leaving out a few cells at each end"""
    ax, ay, bx, by = a["x"] / cell * zoom, a["y"] / cell * zoom, b["x"] / cell * zoom, b["y"] / cell * zoom
    n = int(max(abs(ax - bx), abs(ay - by))) + 1
    if n <= 10:
        return 0
    hits = 0
    h, w = grid.shape
    for i in range(4, n - 4):
        t = i / (n - 1)
        x, y = int(ax + (bx - ax) * t), int(ay + (by - ay) * t)
        if 0 <= x < w and 0 <= y < h and grid[y, x]:
            hits += 1
    return hits


def check_sheet(sheet, loc, edges, comp_of, main_comp, want_png, limit):
    pts = {k: v for k, v in loc.items() if v["sheet"] == sheet}
    es = [e for e in edges if e[0] in pts and e[1] in pts]
    issues = []
    size = 100.0
    if pts:
        xs = [p["x"] for p in pts.values()]; ys = [p["y"] for p in pts.values()]
        size = max(max(xs) - min(xs), max(ys) - min(ys), 100.0)

    # OFF: outside the page
    page = None
    try:
        import json
        with open(os.path.join("web", "plans.js"), encoding="utf-8") as f:
            page = json.loads(f.read()[len("window.PLANS = "):].strip().rstrip(";")).get(sheet)
    except Exception:
        page = None
    if page:
        for k, p in pts.items():
            if p["x"] < 0 or p["y"] < 0 or p["x"] > page[0] or p["y"] > page[1]:
                issues.append(("OFF", f"{k} at ({p['x']:.0f},{p['y']:.0f}) is outside the {page[0]:.0f}x{page[1]:.0f} page", [k]))

    # WALL
    grid = None
    if sheet != "CAMPUS":
        try:
            import SSER_reroute as R
            grid, _ = R.wall_grid(sheet)
            cell, zoom = R.CELL, R.ZOOM
        except Exception as ex:
            print(f"  ({sheet}: no wall check, {ex})")
    wall_edges = []
    if grid is not None:
        for a, b, w, t, f in es:
            if t in ("STAIRS", "ELEVATOR"):
                continue
            h = wall_hits(grid, cell, zoom, pts[a], pts[b])
            if h >= 3:
                wall_edges.append((h, a, b, f))
        wall_edges.sort(reverse=True)
        for h, a, b, f in wall_edges:
            issues.append(("WALL", f"{a} - {b} crosses walls ({h} wall cells), in {f}", [a, b]))

    # SCALE: weight per drawn length far from the usual value on this floor
    ratios = []
    for a, b, w, t, f in es:
        L = math.hypot(pts[a]["x"] - pts[b]["x"], pts[a]["y"] - pts[b]["y"])
        if t not in ("STAIRS", "ELEVATOR") and L > 4:
            ratios.append((w / L, a, b, w, L, f))
    if ratios:
        med = sorted(r[0] for r in ratios)[len(ratios) // 2]
        for r, a, b, w, L, f in ratios:
            if r > 2.2 * med or r < med / 2.2:
                issues.append(("SCALE", f"{a} - {b} weight {w:.0f} but drawn length {L:.0f} (usual weight per length {med:.2f}), in {f}", [a, b]))

    # ALONE, CUT, FAR, STACK
    degree = {k: 0 for k in pts}
    nearest_link = {k: 1e9 for k in pts}
    for a, b, w, t, f in edges:
        for x, y in ((a, b), (b, a)):
            if x in degree:
                degree[x] += 1
                if y in pts:
                    nearest_link[x] = min(nearest_link[x], math.hypot(pts[x]["x"] - pts[y]["x"], pts[x]["y"] - pts[y]["y"]))
    for k, p in pts.items():
        if degree[k] == 0:
            issues.append(("ALONE", f"{k} ({p['label']}) has no edge, in {p['file']}", [k]))
        elif comp_of[k] != main_comp:
            issues.append(("CUT", f"{k} ({p['label']}) cannot be reached from the campus walkways, in {p['file']}", [k]))
        if p["type"] in NAMED and nearest_link[k] < 1e9 and nearest_link[k] > 0.06 * size:
            issues.append(("FAR", f"{k} ({p['label']}) is {nearest_link[k]:.0f} from its nearest link (floor size {size:.0f})", [k]))
    named = [k for k, p in pts.items() if p["type"] in NAMED]
    cellsz = max(2.0, size * 0.002)
    seen = {}
    for k in named:
        c = (round(pts[k]["x"] / cellsz), round(pts[k]["y"] / cellsz))
        if c in seen:
            issues.append(("STACK", f"{k} and {seen[c]} are drawn on the same spot", [k, seen[c]]))
        else:
            seen[c] = k

    counts = {}
    for kind, *_ in issues:
        counts[kind] = counts.get(kind, 0) + 1
    print(f"{sheet:10s} {len(pts):5d} points {len(es):5d} edges   " +
          ("  ".join(f"{k} {counts[k]}" for k in ("WALL", "SCALE", "CUT", "ALONE", "STACK", "OFF", "FAR") if k in counts) or "no problems found"))
    if limit:
        for kind, text, _ in issues[:limit]:
            print(f"    {kind:5s} {text}")
        if len(issues) > limit:
            print(f"    ... {len(issues) - limit} more (use --max N to see more)")
    if want_png:
        draw(sheet, pts, es, issues)
    return counts


def draw(sheet, pts, es, issues):
    try:
        import fitz
        from PIL import Image, ImageDraw
        from make_web_plans import find_pdf
    except Exception as ex:
        print(f"    (no picture: {ex})")
        return
    os.makedirs(OUT, exist_ok=True)
    page = fitz.open(find_pdf(sheet))[0]
    z = 2600 / max(page.rect.width, page.rect.height)
    pix = page.get_pixmap(matrix=fitz.Matrix(z, z))
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    im = Image.blend(im, Image.new("RGB", im.size, "white"), 0.35)
    d = ImageDraw.Draw(im)
    P = lambda k: (pts[k]["x"] * z, pts[k]["y"] * z)
    bad_edge = {}
    bad_point = set()
    for kind, _, keys in issues:
        if len(keys) == 2 and kind in ("WALL", "SCALE"):
            bad_edge[(keys[0], keys[1])] = kind
        else:
            bad_point.update(keys)
    for a, b, w, t, f in es:
        kind = bad_edge.get((a, b)) or bad_edge.get((b, a))
        color = (220, 0, 0) if kind == "WALL" else (255, 140, 0) if kind == "SCALE" else (40, 90, 200)
        d.line([P(a), P(b)], fill=color, width=4 if kind else 2)
    for k, p in pts.items():
        x, y = P(k)
        r = 7 if k in bad_point else 3
        color = (220, 0, 220) if k in bad_point else (20, 20, 20)
        d.ellipse([x - r, y - r, x + r, y + r], fill=color)
        if k in bad_point or p["type"] in NAMED:
            d.text((x + 5, y - 6), k.split("_", 2)[-1], fill=(0, 0, 0))
    path = os.path.join(OUT, sheet + ".png")
    im.save(path)
    print(f"    picture: {path}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    want_png = "--png" in sys.argv
    limit = 40
    if "--max" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--max") + 1])
        args = [a for a in args if a != str(limit)]
    loc, edges = load()
    comps = components(loc, edges)
    comp_of = {}
    main_comp = None
    for root, members in comps.items():
        for k in members:
            comp_of[k] = root
        if any(loc[k]["sheet"] == "CAMPUS" for k in members) and (main_comp is None or len(members) > len(comps[main_comp])):
            main_comp = root
    sheets = sorted({p["sheet"] for p in loc.values()})
    if args:
        chosen = [s for s in sheets if s in args or s.split("_")[0] in args]
        if not chosen:
            sys.exit(f"No floor matches {args}. Floors: {' '.join(sheets)}")
    else:
        chosen = sheets
    total = {}
    for s in chosen:
        c = check_sheet(s, loc, edges, comp_of, main_comp, want_png, limit if args else 0)
        for k, v in c.items():
            total[k] = total.get(k, 0) + v
    print("Total: " + ("  ".join(f"{k} {v}" for k, v in sorted(total.items())) or "no problems found"))


if __name__ == "__main__":
    main()
