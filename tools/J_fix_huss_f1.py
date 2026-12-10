"""Replace inspected F1 room approaches by direct edges to surveyed doors."""
from math import hypot
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOC = ROOT / 'data/campus/HUSS_locations.txt'
EDGES = ROOT / 'data/campus/HUSS_edges.txt'
SCALE = 0.65

# Each approach remains connected to the door, preserving its existing key.
ROOMS = {
    'C128': 'C_C128_03', 'C129': 'C_C129_03', 'C130': 'C_C130_03',
    'C135': 'C_C135_03', 'C148': 'C_C148_03', 'C149': 'C_C149_03',
    'C150': 'C_C150_03', '1108': 'C_1108_04', '1109': 'C_1109_04',
    '1113': 'C_1113_03', '1116': 'C_1116_03', '1123': 'C_1123_03',
    '1124': 'C_1124_03', '1131': 'C_1131_04',
}


def main():
    location_lines = LOC.read_text(encoding='utf-8').splitlines()
    rows = [line.split() for line in location_lines if line and not line.startswith('#')]
    by_key = {row[1]: row for row in rows}
    edge_lines = EDGES.read_text(encoding='utf-8').splitlines()
    headers = [line for line in edge_lines if not line or line.startswith('#')]
    edges = [line.split() for line in edge_lines if line and not line.startswith('#')]
    changed = 0
    for suffix, approach_suffix in ROOMS.items():
        room = by_key['HUSS_F1_' + suffix]
        door = by_key['HUSS_F1_D_' + suffix]
        approach = by_key['HUSS_F1_' + approach_suffix]
        old = [e for e in edges if set(e[:2]) == {room[0], approach[0]}]
        direct = [e for e in edges if set(e[:2]) == {room[0], door[0]}]
        if not old and len(direct) == 1:
            continue
        if len(old) != 1 or direct:
            raise ValueError('Unexpected room approach for ' + suffix)
        # Preserve all intermediate nodes and their links to the doorway.
        if not any(approach[0] in e[:2] and room[0] not in e[:2] for e in edges):
            raise ValueError('Approach would become isolated: ' + suffix)
        edges.remove(old[0])
        length = hypot(float(room[8]) - float(door[8]), float(room[9]) - float(door[9]))
        edges.append([room[0], door[0], str(max(1, round(length * SCALE))), 'CORRIDOR', '1'])
        changed += 1
    if changed:
        EDGES.write_text('\n'.join(headers + [' '.join(e) for e in edges]) + '\n', encoding='utf-8')
    print(f'Updated {changed} rooms')


if __name__ == '__main__':
    main()
