"""Connect surveyed HUSS_P rooms to verified existing doorway points.

The former approach nodes retain their connections as dead ends, preserving
keys and IDs. Coordinates were checked on the rotated Plaza plan.
"""
from math import hypot
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOC = ROOT / 'data/campus/HUSS_locations.txt'
EDGES = ROOT / 'data/campus/HUSS_edges.txt'
SCALE = 0.65

# Room key suffix: (room x, room y, prior room-side approach key suffix).
ROOMS = {
    'P140': (2079.52, 1795.7, 'C_P140_05'),
    'P145': (2198.18, 2185.3, 'C_P145_05'),
    'P146': (2125.72, 1556.58, 'C_P146_07'),
    'P147': (2272.88, 1551.1, 'C_P147_06'),
    'P148': (2051.64, 1584.42, 'C_P148_09'),
    'P149': (2053.64, 1547.18, 'C_P149_04'),
    'P117': (1266.1, 1612.52, 'C_P117_05'),
    'P118': (1288.02, 1518.52, 'C_P118_04'),
    'P119': (1202.26, 1633.6, 'C_P119_04'),
    'P121': (1233.64, 1431.82, 'C_P121_06'),
    'P123': (1191.46, 1141.78, 'C_P123_04'),
    'P124': (1368.73, 1087.45, 'C_P124_05'),
    'P125': (1539.09, 1077.88, 'C_P125_04'),
    'P127A': (1687.42, 1078.08, 'C_P127A_05'),
    'P127': (1716.26, 1003.74, 'C_P127_05'),
    'P128': (1787.26, 1167.56, 'C_P128_04'),
    'P130': (1789.3, 1238.42, 'C_P130_06'),
    'P132': (1772.3, 1477.66, 'C_P132_05'),
    'P134': (1725.46, 1473.7, 'C_P134_04'),
    'P136': (1630.42, 1570.78, 'C_P136_04'),
    'P137': (1602.58, 1467.72, 'C_P137_05'),
    'P166': (1405.36, 1602.73, 'C_P166_05'),
    'P138': (1571.0, 1574.0, 'C_P138_05'),
    'P009': (1738.0, 2066.0, 'C_P009_03'),
    'P013': (1612.0, 2088.0, 'C_P013_04'),
    'P014': (1549.0, 2092.0, 'C_P014_03'),
    'P015': (1495.0, 2092.0, 'C_P015_03'),
    'P046': (555.0, 1879.0, 'C_P046_04'),
    'P047': (557.0, 1822.0, 'C_P047_04'),
    'P048': (559.0, 1766.0, 'C_P048_04'),
    'P049': (560.0, 1705.0, 'C_P049_03'),
    'P054': (562.0, 1535.0, 'C_P054_04'),
    'P074': (787.0, 917.0, 'C_P074_03'),
    'P078': (765.0, 676.0, 'C_P078_04'),
    'P080': (779.0, 750.0, 'C_P080_05'),
    'P108': (1693.0, 521.0, 'C_P108_03'),
    'P110': (1747.0, 559.0, 'C_P110_04'),
    'P113': (1740.0, 505.0, 'C_P113_05'),
    'P114': (1740.0, 815.0, 'C_P114_04'),
    'P167': (1248.0, 858.0, 'C_P167_03'),
    'P035': (896.0, 2041.0, 'C_P035_04'),
    'P063': (811.0, 1381.0, 'C_P063_04'),
    'P170': (724.0, 1374.0, 'C_P170_04'),
    'P023': (1239.0, 1962.0, 'C_P023_04'),
    'P025': (1236.0, 1883.0, 'C_P025_04'),
    'P158': (1238.0, 803.0, 'C_P158_04'),
    'P159': (1229.0, 712.0, 'C_P159_04'),
    'P018': (1296.0, 2184.0, 'C_P018_03'),
    'P019': (1236.0, 2185.0, 'C_P019_03'),
    'P084': (804.0, 507.0, 'C_P084_04'),
    'CP51': (2646.0, 2148.0, 'C_CP51_07'),
    'CP73': (2519.0, 278.0, 'C_CP73_04'),
    'CP74': (2435.0, 340.0, 'C_CP74_06'),
    'CP75': (2305.0, 465.0, 'C_CP75_08'),
    'P122': (1218.0, 1248.0, 'C_P122_06'),
    'P131': (1705.0, 1340.0, 'C_P131_05'),
    'P112': (1750.0, 655.0, 'C_P112_04'),
    'CP50': (2710.0, 1950.0, 'C_CP50_06'),
    'P071': (750.0, 1220.0, 'C_P071_05'),
    'P000_N': (1885.0, 455.0, 'C_P000_N_05'),
    'CP49': (2710.0, 2105.0, 'C_CP49_08'),
}

def read(path):
    lines = path.read_text(encoding='utf-8').splitlines()
    return lines[0], [line.split() for line in lines[1:] if line.strip()]

def main():
    loc_header, rows = read(LOC)
    edge_header, edges = read(EDGES)
    by_key = {r[1]: r for r in rows}
    by_id = {r[0]: r for r in rows}
    moved = set()
    changed = False
    for suffix, (x, y, old_suffix) in ROOMS.items():
        room = by_key['HUSS_P_' + suffix]
        door = by_key['HUSS_P_D_' + suffix]
        old = by_key['HUSS_P_' + old_suffix]
        new_pair, old_pair = {room[0], door[0]}, {room[0], old[0]}
        existing = [e for e in edges if {e[0], e[1]} == new_pair]
        obsolete = [e for e in edges if {e[0], e[1]} == old_pair]
        if existing:
            if len(existing) != 1 or obsolete or (float(room[8]), float(room[9])) != (x, y):
                raise ValueError('Unexpected existing state for ' + suffix)
            continue
        if len(obsolete) != 1 or not any(door[0] in (e[0], e[1]) for e in edges):
            raise ValueError('Missing expected old route or door for ' + suffix)
        edges.remove(obsolete[0])
        edges.append([room[0], door[0], '0', 'CORRIDOR', '1'])
        if (float(room[8]), float(room[9])) != (x, y):
            room[8], room[9] = str(x), str(y)
            moved.add(room[0])
        changed = True
    # These interior rooms open into another named room. Connect each
    # doorway to that outer room, preserving the old approach nodes.
    for inner, outer, remove_a, remove_b in (
        ('P080', 'P078', 'P078', 'C_P080_02'),
        ('P113', 'P110', 'D_P113', 'C_P110_04'),
    ):
        door = by_key['HUSS_P_D_' + inner]
        outside = by_key['HUSS_P_' + outer]
        old_pair = {by_key['HUSS_P_' + remove_a][0], by_key['HUSS_P_' + remove_b][0]}
        new_pair = {door[0], outside[0]}
        old_edges = [e for e in edges if {e[0], e[1]} == old_pair]
        new_edges = [e for e in edges if {e[0], e[1]} == new_pair]
        if new_edges:
            if old_edges or len(new_edges) != 1:
                raise ValueError('Unexpected outer-room state: ' + inner)
            continue
        if len(old_edges) != 1:
            raise ValueError('Missing outer-room approach: ' + inner)
        edges.remove(old_edges[0])
        length = hypot(float(door[8]) - float(outside[8]), float(door[9]) - float(outside[9]))
        edges.append([door[0], outside[0], str(max(1, round(length * SCALE))), 'CORRIDOR', '1'])
        changed = True
    # Direct connections from interior-room doors to their outer rooms.
    # The doorway shifts stay within the plan openings.
    for inner, outer, old_suffix, x, y in (
        ('P119', 'P117', 'C_P119_02', 1252.03, 1627.58),
        ('P128', 'P126', 'C_P128_02', 1755.64, 1177.48),
        ('P134', 'P132', 'C_P134_02', 1741.3, 1459.91),
    ):
        door = by_key['HUSS_P_D_' + inner]
        outside = by_key['HUSS_P_' + outer]
        old = by_key['HUSS_P_' + old_suffix]
        old_pair = {outside[0], old[0]}
        new_pair = {outside[0], door[0]}
        prior = [e for e in edges if {e[0], e[1]} == old_pair]
        direct_edges = [e for e in edges if {e[0], e[1]} == new_pair]
        if direct_edges:
            if len(direct_edges) != 1 or prior or (float(door[8]), float(door[9])) != (x, y):
                raise ValueError('Unexpected inner-room state for ' + inner)
            continue
        if len(prior) != 1:
            raise ValueError('Missing outer-room approach for ' + inner)
        edges.remove(prior[0])
        door[8], door[9] = str(x), str(y)
        moved.add(door[0])
        edges.append([door[0], outside[0], '0', 'CORRIDOR', '1'])
        changed = True

    # Classroom markers originally lay at the thresholds.
    for suffix, x, y, dx, dy, corridor in (
        ('CP62', 2089, 1297, 2105, 1350, 'W04'),
        ('CP61', 2280, 1301, 2260, 1351, 'W06'),
    ):
        room = by_key['HUSS_P_' + suffix]
        corridor_node = by_key['HUSS_P_' + corridor]
        door_key = 'HUSS_P_D_' + suffix
        if door_key in by_key:
            door = by_key[door_key]
            if (float(room[8]), float(room[9]), float(door[8]), float(door[9])) != (x, y, dx, dy):
                raise ValueError('Unexpected classroom state for ' + suffix)
            if not all(any({e[0], e[1]} == pair for e in edges) for pair in ({room[0], door[0]}, {door[0], corridor_node[0]})):
                raise ValueError('Missing classroom connections for ' + suffix)
            continue
        old = [e for e in edges if {e[0], e[1]} == {room[0], corridor_node[0]}]
        if len(old) != 1:
            raise ValueError('Missing classroom approach for ' + suffix)
        edges.remove(old[0])
        door = [str(len(rows)), door_key, 'Door_' + room[2], 'HALLWAY', 'HUSS', '0', 'Plaza', 'HUSS_P', str(dx), str(dy)]
        rows.append(door)
        by_key[door_key] = door
        by_id[door[0]] = door
        room[8], room[9] = str(x), str(y)
        moved.add(room[0])
        edges.extend(([room[0], door[0], '0', 'CORRIDOR', '1'], [door[0], corridor_node[0], str(max(1, round(hypot(dx-float(corridor_node[8]), dy-float(corridor_node[9]))*SCALE))), 'CORRIDOR', '1']))
        changed = True
    # Additional classroom doors and their adjacent lobby points.
    for suffix, x, y, dx, dy, old_key, corr_key, branch, cx, cy in (
        ('CP66', 2088, 1030, 2104, 1070, 'RW_0010', 'W01', None, None, None),
        ('CP57', 2115, 1970, 2150, 1940, 'W11', 'W11', None, None, None),
        ('CP56', 2120, 2110, 2150, 2085, 'W12', 'W12', None, None, None),
        ('CP64', 2088, 1126, 2107, 1092, 'RW_0011', 'RW_0011', None, None, None),
        ('CP60', 2087, 1430, 2107, 1381, 'RW_0014', 'RW_0013', None, None, None),
        ('CP63', 2285, 1125, 2260, 1096, 'W03', 'J_C_CP63', 'W03', 2240, 1094),
        ('CP59', 2285, 1413, 2259, 1386, 'W06', 'J_C_CP59', 'W06', 2240, 1385),
    ):
        room = by_key['HUSS_P_' + suffix]
        door_key, corridor_key = 'HUSS_P_D_' + suffix, 'HUSS_P_' + corr_key
        if door_key in by_key:
            door, corridor = by_key[door_key], by_key[corridor_key]
            if (float(room[8]), float(room[9]), float(door[8]), float(door[9])) != (x, y, dx, dy):
                raise ValueError('Unexpected classroom state for ' + suffix)
            if not all(any({e[0], e[1]} == pair for e in edges) for pair in ({room[0], door[0]}, {door[0], corridor[0]})):
                raise ValueError('Missing classroom route for ' + suffix)
            continue
        old = by_key['HUSS_P_' + old_key]
        prior = [e for e in edges if {e[0], e[1]} == {room[0], old[0]}]
        if len(prior) != 1:
            raise ValueError('Missing classroom approach for ' + suffix)
        edges.remove(prior[0])
        if branch is None:
            corridor = by_key[corridor_key]
        else:
            corridor = [str(len(rows)), corridor_key, 'Corridor_' + suffix, 'HALLWAY', 'HUSS', '0', 'Plaza', 'HUSS_P', str(cx), str(cy)]
            rows.append(corridor)
            by_key[corridor_key] = corridor
            by_id[corridor[0]] = corridor
            junction = by_key['HUSS_P_' + branch]
            weight = hypot(cx-float(junction[8]), cy-float(junction[9])) * SCALE
            edges.append([junction[0], corridor[0], str(max(1, round(weight))), 'CORRIDOR', '1'])
        door = [str(len(rows)), door_key, 'Door_' + room[2], 'HALLWAY', 'HUSS', '0', 'Plaza', 'HUSS_P', str(dx), str(dy)]
        rows.append(door)
        by_key[door_key] = door
        by_id[door[0]] = door
        room[8], room[9] = str(x), str(y)
        moved.add(room[0])
        weight = hypot(dx-float(corridor[8]), dy-float(corridor[9])) * SCALE
        edges.extend(([room[0], door[0], '0', 'CORRIDOR', '1'], [door[0], corridor[0], str(max(1, round(weight))), 'CORRIDOR', '1']))
        changed = True
    # The P120 opening is west of the former D_P120 marker, which sat on
    # the solid wall. Keep the older approach keys as corridor branches.
    wc = by_key['HUSS_P_P120']
    wc_door = by_key['HUSS_P_D_P120']
    wc_02 = by_key['HUSS_P_C_P120_02']
    wc_04 = by_key['HUSS_P_C_P120_04']
    wc_05 = by_key['HUSS_P_C_P120_05']
    wc_06 = by_key['HUSS_P_C_P120_06']
    if (float(wc_door[8]), float(wc_door[9])) != (1190, 1549):
        for aa, bb in ((wc, wc_06), (wc_door, wc_02), (wc_door, wc_04), (wc_04, wc_05)):
            old = [e for e in edges if {e[0], e[1]} == {aa[0], bb[0]}]
            if len(old) != 1:
                raise ValueError('Unexpected P120 approach')
            edges.remove(old[0])
        wc_door[8:10] = ['1190', '1549']
        moved.add(wc_door[0])
        for aa, bb in ((wc, wc_door), (wc_door, wc_05), (wc_05, wc_02), (wc_02, wc_04)):
            length = hypot(float(aa[8])-float(bb[8]), float(aa[9])-float(bb[9]))
            edges.append([aa[0], bb[0], str(max(1, round(length*SCALE))), 'CORRIDOR', '1'])
        changed = True
    elif not all(any({e[0], e[1]} == {aa[0], bb[0]} for e in edges) for aa, bb in ((wc, wc_door), (wc_door, wc_05), (wc_05, wc_02), (wc_02, wc_04))):
        raise ValueError('Missing P120 route')
    # P155/P156 have opposite doors off the same corridor. P156 also
    # used to carry the route to P156A, so preserve that corridor junction.
    for suffix, x, y, dx, dy, corridor_suffix in (
        ('P155', 2425, 705, 2430, 660, 'W44'),
        ('P156', 2345, 605, 2370, 660, 'RW_0403'),
    ):
        room = by_key['HUSS_P_' + suffix]
        junction = by_key['HUSS_P_W44']
        corridor = by_key['HUSS_P_' + corridor_suffix]
        door_key = 'HUSS_P_D_' + suffix
        if door_key in by_key:
            door = by_key[door_key]
            if (float(room[8]), float(room[9]), float(door[8]), float(door[9])) != (x, y, dx, dy):
                raise ValueError('Unexpected toilet coordinates: ' + suffix)
            if not all(any({e[0], e[1]} == pair for e in edges) for pair in ({room[0], door[0]}, {door[0], corridor[0]})):
                raise ValueError('Missing toilet route: ' + suffix)
            continue
        old_neighbors = [junction] if suffix == 'P155' else [junction, corridor]
        for old in old_neighbors:
            prior = [e for e in edges if {e[0], e[1]} == {room[0], old[0]}]
            if len(prior) != 1:
                raise ValueError('Missing old toilet approach: ' + suffix)
            edges.remove(prior[0])
        if suffix == 'P156':
            edges.append([junction[0], corridor[0], str(max(1, round(hypot(float(junction[8])-float(corridor[8]), float(junction[9])-float(corridor[9])) * SCALE))), 'CORRIDOR', '1'])
        door = [str(len(rows)), door_key, 'Door_' + room[2], 'HALLWAY', 'HUSS', '0', 'Plaza', 'HUSS_P', str(dx), str(dy)]
        rows.append(door)
        by_key[door_key] = door
        by_id[door[0]] = door
        room[8], room[9] = str(x), str(y)
        moved.update((room[0], door[0]))
        edges.extend(([room[0], door[0], '0', 'CORRIDOR', '1'], [door[0], corridor[0], '0', 'CORRIDOR', '1']))
        changed = True
    # P141 and P142 enter from a shared vestibule off W13.  The old
    # P141-W15 line crossed the solid south wall of the restroom.
    restroom = by_key['HUSS_P_P141']
    inner = by_key['HUSS_P_P142']
    inner_door = by_key['HUSS_P_D_P142']
    vestibule = by_key['HUSS_P_C_P142_02']
    entrance = by_key['HUSS_P_W13']
    bathroom_door_key = 'HUSS_P_D_P141'
    if bathroom_door_key not in by_key:
        for aa, bb in ((restroom, by_key['HUSS_P_W15']), (restroom, vestibule),
                       (inner, by_key['HUSS_P_C_P142_04'])):
            prior = [e for e in edges if {e[0], e[1]} == {aa[0], bb[0]}]
            if len(prior) != 1:
                raise ValueError('Missing old restroom approach')
            edges.remove(prior[0])
        restroom[8:10] = ['2275', '1878']
        vestibule[8:10] = ['2224', '1893']
        moved.update((restroom[0], vestibule[0]))
        bathroom_door = [str(len(rows)), bathroom_door_key, 'Door_' + restroom[2], 'HALLWAY', 'HUSS', '0', 'Plaza', 'HUSS_P', '2248', '1890']
        rows.append(bathroom_door)
        by_key[bathroom_door_key] = bathroom_door
        by_id[bathroom_door[0]] = bathroom_door
        moved.add(bathroom_door[0])
        for aa, bb in ((restroom, bathroom_door), (bathroom_door, vestibule),
                       (vestibule, entrance), (inner, inner_door)):
            edges.append([aa[0], bb[0], '0', 'CORRIDOR', '1'])
        # P142 did not move, so its new short edge needs a weight explicitly.
        edges[-1][2] = str(max(1, round(hypot(float(inner[8])-float(inner_door[8]), float(inner[9])-float(inner_door[9])) * SCALE)))
        changed = True
    else:
        bathroom_door = by_key[bathroom_door_key]
        if (float(restroom[8]), float(restroom[9]), float(vestibule[8]), float(vestibule[9])) != (2275, 1878, 2224, 1893):
            raise ValueError('Unexpected restroom coordinates')
        for aa, bb in ((restroom, bathroom_door), (bathroom_door, vestibule), (vestibule, entrance), (inner, inner_door)):
            if not any({e[0], e[1]} == {aa[0], bb[0]} for e in edges):
                raise ValueError('Missing restroom route')
    # These old classroom markers also joined east and west approaches.
    # Leave the east-side approach chains attached to the east arcade;
    # entering a classroom must not provide a through route across a wall.
    north_rooms = (
        ('CP69', 2685, 730, 2626, 710, 'RW_0373', ('W38', 'RW_0373')),
        ('CP70', 2700, 645, 2625, 670, 'W39', ('W39', 'RW_0378')),
        ('CP71', 2670, 505, 2625, 526, 'W40', ('W40', 'RW_0381')),
        ('CP72', 2680, 365, 2625, 383, 'RW_0346', ('RW_0348', 'RW_0390')),
    )
    for suffix, x, y, dx, dy, corridor_suffix, old_suffixes in north_rooms:
        room = by_key['HUSS_P_' + suffix]
        corridor = by_key['HUSS_P_' + corridor_suffix]
        door_key = 'HUSS_P_D_' + suffix
        if door_key in by_key:
            door = by_key[door_key]
            if (float(room[8]), float(room[9]), float(door[8]), float(door[9])) != (x, y, dx, dy):
                raise ValueError('Unexpected north classroom coordinates: ' + suffix)
            if not all(any({e[0], e[1]} == pair for e in edges) for pair in ({room[0], door[0]}, {door[0], corridor[0]})):
                raise ValueError('Missing north classroom route: ' + suffix)
            continue
        for old_suffix in old_suffixes:
            old = by_key['HUSS_P_' + old_suffix]
            prior = [e for e in edges if {e[0], e[1]} == {room[0], old[0]}]
            if len(prior) != 1:
                raise ValueError('Missing old north classroom edge: ' + suffix)
            edges.remove(prior[0])
        if suffix == 'CP69':
            # Reuse the former near-threshold point in the west lobby.
            east = by_key['HUSS_P_RW_0372']
            prior = [e for e in edges if {e[0], e[1]} == {corridor[0], east[0]}]
            if len(prior) != 1:
                raise ValueError('Missing old CP69 through-wall edge')
            edges.remove(prior[0])
            corridor[8], corridor[9] = '2615', '712'
            moved.add(corridor[0])
            west = by_key['HUSS_P_RW_0335']
            edges.append([corridor[0], west[0], '0', 'CORRIDOR', '1'])
        door = [str(len(rows)), door_key, 'Door_' + room[2], 'HALLWAY', 'HUSS', '0', 'Plaza', 'HUSS_P', str(dx), str(dy)]
        rows.append(door)
        by_key[door_key] = door
        by_id[door[0]] = door
        room[8], room[9] = str(x), str(y)
        moved.add(room[0])
        edges.extend(([room[0], door[0], '0', 'CORRIDOR', '1'],
                      [door[0], corridor[0], '0', 'CORRIDOR', '1']))
        moved.add(door[0])
        changed = True
    # Centre the CP68 point within the arcade opening if an earlier run
    # placed it at the left jamb.
    cp68_door = by_key.get('HUSS_P_D_CP68')
    cp68_room = by_key['HUSS_P_CP68']
    if cp68_door and (float(cp68_door[8]), float(cp68_door[9])) == (2588, 860):
        cp68_door[8] = '2593'
        moved.add(cp68_door[0])
        changed = True
    if cp68_door and (float(cp68_room[8]), float(cp68_room[9])) == (2570, 810):
        cp68_room[8], cp68_room[9] = '2567', '815'
        moved.add(cp68_room[0])
        changed = True
    # South classroom doors open on to the adjoining lobby/corridor.
    for suffix, x, y, dx, dy, old_suffix, corridor_suffix in (
        ('CP55', 2340, 2130, 2360, 2105, 'RW_0038', 'RW_0038'),
        ('CP53', 2415, 2150, 2400, 2105, 'W21', 'W21'),
        ('CP54', 2440, 1918, 2505, 1935, 'RW_0051', 'W23'),
        ('CP52', 2595, 1910, 2642, 1935, 'W24', 'W24'),
        ('P143', 2337, 1877, 2337, 1910, 'W16', 'W16'),
        ('CP67', 2124, 842, 2140, 895, 'W51', 'W51'),
        ('P150', 2080, 910, 2120, 930, 'RW_0392', 'RW_0392'),
        ('CP68', 2567, 815, 2593, 860, 'W37', 'RW_0331'),
    ):
        room = by_key['HUSS_P_' + suffix]
        old = by_key['HUSS_P_' + old_suffix]
        corridor = by_key['HUSS_P_' + corridor_suffix]
        door_key = 'HUSS_P_D_' + suffix
        if door_key in by_key:
            door = by_key[door_key]
            if (float(room[8]), float(room[9]), float(door[8]), float(door[9])) != (x, y, dx, dy):
                raise ValueError('Unexpected classroom coordinates: ' + suffix)
            if not all(any({e[0], e[1]} == pair for e in edges) for pair in ({room[0], door[0]}, {door[0], corridor[0]})):
                raise ValueError('Missing classroom route: ' + suffix)
            continue
        prior = [e for e in edges if {e[0], e[1]} == {room[0], old[0]}]
        if len(prior) != 1:
            raise ValueError('Missing classroom approach: ' + suffix)
        edges.remove(prior[0])
        door = [str(len(rows)), door_key, 'Door_' + room[2], 'HALLWAY', 'HUSS', '0', 'Plaza', 'HUSS_P', str(dx), str(dy)]
        rows.append(door)
        by_key[door_key] = door
        by_id[door[0]] = door
        room[8], room[9] = str(x), str(y)
        moved.add(room[0])
        edges.extend(([room[0], door[0], '0', 'CORRIDOR', '1'],
                      [door[0], corridor[0], str(max(1, round(hypot(dx-float(corridor[8]), dy-float(corridor[9]))*SCALE))), 'CORRIDOR', '1']))
        changed = True
    # P127 and P127A open into P127B, which opens into P126.  The
    # existing intermediate approach points remain connected to their doors.
    b = by_key['HUSS_P_P127B']
    outer = by_key['HUSS_P_P126']
    direct_pairs = [('D_P127A', 'P127B', 'P127B', 'C_P127A_02'),
                    ('D_P127', 'P127B', 'P127B', 'C_P127_02'),
                    ('D_P127B', 'P127B', 'P127B', 'C_P127B_04'),
                    ('D_P127B', 'P126', 'P126', 'C_P127B_02')]
    if not any({e[0], e[1]} == {b[0], by_key['HUSS_P_D_P127B'][0]} for e in edges):
        for room, xy in ((b, (1710, 1060)), (outer, (1707, 1156))):
            room[8], room[9] = map(str, xy)
            moved.add(room[0])
        for left, right, old_left, old_right in direct_pairs:
            aa, bb, oa, ob = (by_key['HUSS_P_' + s] for s in (left, right, old_left, old_right))
            prior = [e for e in edges if {e[0], e[1]} == {oa[0], ob[0]}]
            if len(prior) != 1:
                raise ValueError('Missing nested-room approach: ' + left)
            edges.remove(prior[0])
            edges.append([aa[0], bb[0], '0', 'CORRIDOR', '1'])
        changed = True
    else:
        for left, right, old_left, old_right in direct_pairs:
            aa, bb, oa, ob = (by_key['HUSS_P_' + s] for s in (left, right, old_left, old_right))
            if not any({e[0], e[1]} == {aa[0], bb[0]} for e in edges) or any({e[0], e[1]} == {oa[0], ob[0]} for e in edges):
                raise ValueError('Unexpected nested-room route: ' + left)
        if (float(b[8]), float(b[9])) != (1710, 1060) or (float(outer[8]), float(outer[9])) not in ((1707, 1156), (1708, 1154), (1713, 1166)):
            raise ValueError('Unexpected nested-room coordinates')
    # Thresholds are on the vertical door openings, not the nearby
    # horizontal partitions between adjacent classrooms.
    for suffix, x, y, dx, dy, old_suffix, corridor_suffix in (
        ('CP65', 2338, 1035, 2255, 1068, 'W03', 'W03'),
        ('CP58', 2095, 1880, 2155, 1908, 'RW_0029', 'W10'),
    ):
        room = by_key['HUSS_P_' + suffix]
        old = by_key['HUSS_P_' + old_suffix]
        corridor = by_key['HUSS_P_' + corridor_suffix]
        door_key = 'HUSS_P_D_' + suffix
        if door_key in by_key:
            door = by_key[door_key]
            if (float(room[8]), float(room[9]), float(door[8]), float(door[9])) != (x, y, dx, dy):
                raise ValueError('Unexpected classroom coordinates: ' + suffix)
            if not all(any({e[0], e[1]} == pair for e in edges) for pair in ({room[0], door[0]}, {door[0], corridor[0]})):
                raise ValueError('Missing classroom route: ' + suffix)
            continue
        prior = [e for e in edges if {e[0], e[1]} == {room[0], old[0]}]
        if len(prior) != 1:
            raise ValueError('Missing classroom approach: ' + suffix)
        edges.remove(prior[0])
        door = [str(len(rows)), door_key, 'Door_' + room[2], 'HALLWAY', 'HUSS', '0', 'Plaza', 'HUSS_P', str(dx), str(dy)]
        rows.append(door)
        by_key[door_key] = door
        by_id[door[0]] = door
        room[8], room[9] = str(x), str(y)
        moved.add(room[0])
        edges.extend(([room[0], door[0], '0', 'CORRIDOR', '1'],
                      [door[0], corridor[0], str(max(1, round(hypot(dx-float(corridor[8]), dy-float(corridor[9]))*SCALE))), 'CORRIDOR', '1']))
        changed = True
    # P130 opens into P126. The small shifts keep the direct route clear of
    # the office furniture and put the threshold within the door opening.
    outer = by_key['HUSS_P_P126']
    door = by_key['HUSS_P_D_P130']
    old_approach = by_key['HUSS_P_C_P130_02']
    direct_p130 = [e for e in edges if {e[0], e[1]} == {outer[0], door[0]}]
    old_p130 = [e for e in edges if {e[0], e[1]} == {outer[0], old_approach[0]}]
    if not direct_p130:
        if len(old_p130) != 1 or (float(outer[8]), float(outer[9])) != (1707, 1156) or (float(door[8]), float(door[9])) != (1756.67, 1256.06):
            raise ValueError('Unexpected P130 outer-office approach')
        outer[8], outer[9] = '1708', '1154'
        door[8], door[9] = '1762', '1257'
        moved.update((outer[0], door[0]))
        edges.remove(old_p130[0])
        edges.append([outer[0], door[0], '0', 'CORRIDOR', '1'])
        changed = True
    elif len(direct_p130) != 1 or old_p130 or (float(outer[8]), float(outer[9])) not in ((1708, 1154), (1713, 1166)) or (float(door[8]), float(door[9])) != (1762, 1257):
        raise ValueError('Unexpected P130 outer-office route')
    # P126's old approach touched an office chair. Move the room marker to
    # clear floor near its tag, and connect it directly to the west doorway.
    room = by_key['HUSS_P_P126']
    door = by_key['HUSS_P_D_P126']
    inner_door = by_key['HUSS_P_D_P127B']
    approach = by_key['HUSS_P_C_P126_04']
    direct_p126 = [e for e in edges if {e[0], e[1]} == {room[0], door[0]}]
    old_p126 = [e for e in edges if {e[0], e[1]} == {room[0], approach[0]}]
    if not direct_p126:
        if len(old_p126) != 1 or (float(room[8]), float(room[9])) != (1708, 1154) or (float(door[8]), float(door[9])) != (1655.45, 1194.24) or (float(inner_door[8]), float(inner_door[9])) != (1737.88, 1108.79):
            raise ValueError('Unexpected P126 approach')
        room[8], room[9] = '1713', '1166'
        door[8], door[9] = '1660', '1192'
        inner_door[8], inner_door[9] = '1737', '1111'
        approach[8], approach[9] = '1710', '1172'
        moved.update((room[0], door[0], inner_door[0], approach[0]))
        edges.remove(old_p126[0])
        edges.append([room[0], door[0], '0', 'CORRIDOR', '1'])
        changed = True
    elif len(direct_p126) != 1 or old_p126 or (float(room[8]), float(room[9]), float(door[8]), float(door[9]), float(inner_door[8]), float(inner_door[9]), float(approach[8]), float(approach[9])) != (1713, 1166, 1660, 1192, 1737, 1111, 1710, 1172):
        raise ValueError('Unexpected P126 direct route')
    # The P129 storage room opens at the north end of its east partition.
    # Keep the outer-office approaches while connecting the room to the
    # existing threshold directly.  The outer-office route is not yet direct.
    room = by_key['HUSS_P_P129']
    door = by_key['HUSS_P_D_P129']
    approach = by_key['HUSS_P_C_P129_06']
    direct = [e for e in edges if {e[0], e[1]} == {room[0], door[0]}]
    old = [e for e in edges if {e[0], e[1]} == {room[0], approach[0]}]
    if not direct:
        if len(old) != 1 or (float(door[8]), float(door[9])) != (1733.03, 1217.27):
            raise ValueError('Unexpected P129 approach')
        door[8], door[9] = '1730', '1224'
        moved.add(door[0])
        edges.remove(old[0])
        edges.append([room[0], door[0], '0', 'CORRIDOR', '1'])
        changed = True
    elif len(direct) != 1 or old or (float(door[8]), float(door[9])) not in ((1730, 1224), (1738, 1214)):
        raise ValueError('Unexpected P129 route')
    # The P129 outer approach previously lay on the neighboring office wall.
    # Place it in the clear aisle between that wall and the office furniture.
    storage_approach = by_key['HUSS_P_C_P129_02']
    position = (float(storage_approach[8]), float(storage_approach[9]))
    if position == (1747.58, 1206.36):
        storage_approach[8], storage_approach[9] = '1738', '1208'
        moved.add(storage_approach[0])
        changed = True
    elif position != (1738, 1208):
        raise ValueError('Unexpected P129 outer approach position')
    # The storage area has an open entrance around the end of its shelving.
    # Put its threshold in that opening and connect it to the outer office.
    outer = by_key['HUSS_P_P126']
    room = by_key['HUSS_P_P129']
    door = by_key['HUSS_P_D_P129']
    old = [e for e in edges if {e[0], e[1]} == {outer[0], storage_approach[0]}]
    direct = [e for e in edges if {e[0], e[1]} == {outer[0], door[0]}]
    if len(old) == 1 and not direct:
        if (float(room[8]), float(room[9]), float(door[8]), float(door[9])) != (1702.3, 1257.18, 1730, 1224):
            raise ValueError('Unexpected P129 storage position')
        room[8], room[9] = '1703', '1254'
        door[8], door[9] = '1738', '1214'
        moved.update((room[0], door[0]))
        edges.remove(old[0])
        edges.append([outer[0], door[0], '0', 'CORRIDOR', '1'])
        changed = True
    elif old or len(direct) != 1 or (float(room[8]), float(room[9]), float(door[8]), float(door[9])) != (1703, 1254, 1738, 1214):
        raise ValueError('Unexpected P129 direct storage connection')
    # W38 and W39 belong in the P007 lobby, clear of the classroom wall.
    for suffix, y in (('W38', 700), ('W39', 675)):
        point = by_key['HUSS_P_' + suffix]
        position = (float(point[8]), float(point[9]))
        if position == (2620, y):
            point[8] = '2614'
            moved.add(point[0])
            changed = True
        elif position != (2614, y):
            raise ValueError('Unexpected lobby corridor position for ' + suffix)
    # P020 is an open-air seating area, not a room with a physical door.
    # Place its destination by the plan label and use the adjacent open
    # approach. Preserve the old, misnamed door and approach keys.
    seating = by_key['HUSS_P_LOUNGE_P020']
    approach = by_key['HUSS_P_C_EAST_SEATING_APPROACH_07']
    former = by_key['HUSS_P_C_LOUNGE_P020_03']
    direct = [e for e in edges if {e[0], e[1]} == {seating[0], approach[0]}]
    old = [e for e in edges if {e[0], e[1]} == {seating[0], former[0]}]
    if not direct:
        if len(old) != 1 or (float(seating[8]), float(seating[9])) != (2430, 524):
            raise ValueError('Unexpected P020 seating approach')
        seating[8], seating[9] = '2480', '540'
        moved.add(seating[0])
        edges.remove(old[0])
        edges.append([seating[0], approach[0], '0', 'CORRIDOR', '1'])
        changed = True
    elif len(direct) == 1 and not old and (float(seating[8]), float(seating[9])) == (2470, 535):
        seating[8], seating[9] = '2480', '540'
        moved.add(seating[0])
        changed = True
    elif len(direct) != 1 or old or (float(seating[8]), float(seating[9])) != (2480, 540):
        raise ValueError('Unexpected P020 seating route')
    if not changed:
        print('Already updated')
        return
    # Recalculate every edge touching a moved room and every new room-door edge.
    direct = {frozenset((by_key['HUSS_P_' + s][0], by_key['HUSS_P_D_' + s][0])) for s in ROOMS}
    for e in edges:
        if e[0] not in moved and e[1] not in moved and frozenset(e[:2]) not in direct:
            continue
        a, b = by_id[e[0]], by_id[e[1]]
        if a[7] != 'HUSS_P' or b[7] != 'HUSS_P' or e[3] in ('STAIRS', 'ELEVATOR'):
            raise ValueError('Unexpected non-floor edge at moved room')
        e[2] = str(max(1, round(hypot(float(a[8])-float(b[8]), float(a[9])-float(b[9])) * SCALE)))
    LOC.write_text(loc_header + '\n' + ''.join(' '.join(r) + '\n' for r in rows), encoding='utf-8')
    EDGES.write_text(edge_header + '\n' + ''.join(' '.join(e) + '\n' for e in edges), encoding='utf-8')
    print('Updated', len(ROOMS), 'specified rooms')

if __name__ == '__main__':
    main()
