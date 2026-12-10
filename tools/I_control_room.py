"""Move the G042 point clear of the control-room furniture and update its edge lengths."""
from pathlib import Path
import math
base = Path('data/campus')
loc_path, edge_path = base/'CORE_locations.txt', base/'CORE_edges.txt'
loc_lines = loc_path.read_text().splitlines()
edge_lines = edge_path.read_text().splitlines()
rows = [line.split() for line in loc_lines[1:] if line.strip()]
assert all(int(r[0]) == i for i, r in enumerate(rows))
room = next(r for r in rows if r[1] == 'CORE_G_G042')
assert room[8:10] in (['2125', '1745'], ['2140', '1760'])
room[8:10] = ['2140', '1760']
edges = [line.split() for line in edge_lines[1:] if line.strip()]
scale = (.9 / .0706) / 40
for edge in edges:
    a, b = map(int, edge[:2])
    if int(room[0]) in (a, b) and rows[a][7] == rows[b][7]:
        x, y = map(float, rows[a][8:10]); u, v = map(float, rows[b][8:10])
        edge[2] = str(max(1, round(math.hypot(x-u, y-v) * scale)))
loc_path.write_text(loc_lines[0]+'\n'+'\n'.join(' '.join(r) for r in rows)+'\n')
edge_path.write_text(edge_lines[0]+'\n'+'\n'.join(' '.join(e) for e in edges)+'\n')
