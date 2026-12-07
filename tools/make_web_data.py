"""
make_web_data.py
Turns the merged campus graph (data/campus/all_locations.txt and all_edges.txt)
into web/data.js, the data file of the web page in web/.
Building positions on the campus map are the average of that building's door
nodes (CAMPUS_O_D_<BLDG>_<SIDE>) of the outdoor network.
"geo" turns GPS into campus map units, fitted to the five campus gates.
Run from the repository root:  python tools/make_web_data.py
"""

import json
import math
import os

LOCATIONS = os.path.join("data", "campus", "all_locations.txt")
EDGES = os.path.join("data", "campus", "all_edges.txt")
OUTPUT = os.path.join("web", "data.js")

TYPES = ["ENTRANCE", "HALLWAY", "ROOM", "CLASSROOM", "RESTROOM", "ELEVATOR", "STAIRS",
         "OUTDOOR", "BUILDING", "CAFE", "RESTAURANT", "VENDOR", "OTHER"]
EDGE_TYPES = ["WALKWAY", "CORRIDOR", "STAIRS", "ELEVATOR", "RAMP", "OTHER"]
BUILDING_NAMES = {
    "SSE": "School of Sciences and Engineering",
    "HUSS": "Prince Alwaleed Bin Talal Hall",
    "PVA": "Center for the Arts",
    "CORE": "Core Academic Center",
    "ADMIN": "Administration Building",
    "LIB": "Library",
    "CC": "Campus Center",
    "JAMEEL": "Abdul Latif Jameel Hall",
    "SPORTS": "Sports Complex",
    "RESID": "University Residences",
    "PP": "Physical Plant",
    "CAMPUS": "Campus walkways",
}

# GPS (latitude, longitude) of the five campus gates, from OpenStreetMap
# (c) OpenStreetMap contributors. Each one is the average of that gate's OSM nodes.
GATE_GPS = {
    "CAMPUS_O_GATE_1": (30.024075, 31.499652),
    "CAMPUS_O_GATE_2": (30.022499, 31.502257),
    "CAMPUS_O_GATE_3": (30.014707, 31.505423),
    "CAMPUS_O_GATE_4": (30.016457, 31.500125),
    "CAMPUS_O_GATE_5": (30.021612, 31.496814),
}


def gps_fit(rows):
    """Best turn, scale and shift that put the gates' GPS on their campus map points.
    Returns [lat0, lon0, x0, y0, dx/dlat, dx/dlon, dy/dlat, dy/dlon, metres per map unit],
    so the page can do x = x0 + dx/dlat*(lat-lat0) + dx/dlon*(lon-lon0), and the same for y."""
    pos = {r[1]: (float(r[8]), float(r[9])) for r in rows if r[1] in GATE_GPS}
    keys = sorted(pos)
    lat0 = sum(GATE_GPS[k][0] for k in keys) / len(keys)
    lon0 = sum(GATE_GPS[k][1] for k in keys) / len(keys)
    kx = 111320 * math.cos(math.radians(lat0))   # metres per degree of longitude here
    ky = 110574                                  # metres per degree of latitude
    # complex numbers: world w = east + i*north in metres, map p = x - i*y (map y grows downwards)
    w = [complex((GATE_GPS[k][1] - lon0) * kx, (GATE_GPS[k][0] - lat0) * ky) for k in keys]
    p = [complex(pos[k][0], -pos[k][1]) for k in keys]
    wm, pm = sum(w) / len(w), sum(p) / len(p)
    a = sum((wi - wm) * (pi - pm).conjugate() for wi, pi in zip(w, p)) / sum(abs(pi - pm) ** 2 for pi in p)
    b = wm - a * pm                              # least squares fit of w = a*p + b
    c = 1 / a                                    # so p = c*(w - b)
    p0 = -c * b
    return [lat0, lon0, p0.real, -p0.imag,
            -c.imag * ky, c.real * kx, -c.real * ky, -c.imag * kx, abs(a)]


def main():
    rows = [l.split() for l in open(LOCATIONS, encoding="utf-8").read().splitlines()[1:] if l.strip()]
    edges = [l.split() for l in open(EDGES, encoding="utf-8").read().splitlines()[1:] if l.strip()]

    buildings = sorted({r[4] for r in rows})
    sheets = []                  # [mapID, building index, floorIndex, floorName]
    sheet_index = {}
    for r in rows:
        if r[7] not in sheet_index:
            sheet_index[r[7]] = len(sheets)
            sheets.append([r[7], buildings.index(r[4]), int(r[5]), r[6]])

    anchors = {}
    for b in buildings:
        doors = [(float(r[8]), float(r[9])) for r in rows
                 if r[7] == "CAMPUS" and r[1].startswith(f"CAMPUS_O_D_{b}_")]
        if doors:
            anchors[b] = [round(sum(p[0] for p in doors) / len(doors), 1),
                          round(sum(p[1] for p in doors) / len(doors), 1)]

    data = {
        "buildings": [[b, BUILDING_NAMES.get(b, b)] for b in buildings],
        "sheets": sheets,
        "types": TYPES,
        "edgeTypes": EDGE_TYPES,
        "anchors": anchors,
        "geo": gps_fit(rows),    # GPS to campus map, for the "my location" button
        "keys": [r[1] for r in rows],
        "labels": [r[2] for r in rows],
        "type": [TYPES.index(r[3]) for r in rows],
        "sheet": [sheet_index[r[7]] for r in rows],
        "x": [round(float(r[8]), 1) for r in rows],
        "y": [round(float(r[9]), 1) for r in rows],
        "ea": [int(e[0]) for e in edges],
        "eb": [int(e[1]) for e in edges],
        "ew": [int(e[2]) for e in edges],
        "et": [EDGE_TYPES.index(e[3]) for e in edges],
        "eacc": [int(e[4]) for e in edges],
    }
    os.makedirs("web", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("window.CAMPUS = ")
        json.dump(data, f, separators=(",", ":"))
        f.write(";\n")
    print(f"Wrote {OUTPUT}: {len(rows)} vertices, {len(edges)} edges, {len(sheets)} sheets, "
          f"{os.path.getsize(OUTPUT) // 1024} KB")


if __name__ == "__main__":
    main()
