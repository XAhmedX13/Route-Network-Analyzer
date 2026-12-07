## JAMEEL_P — Phase 1 review (incomplete)

Before: 245 points, 247 same-floor edges; WALL 140, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 11. The normal `--png` run could not check walls or produce an overlay because Pillow is unavailable. The WALL count was obtained by running the same checker with a temporary in-memory `make_web_plans.find_pdf` substitute; the wall-grid implementation was unchanged.

After: unchanged: WALL 140, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 11. No graph changes were made. The floor still requires a doorway-by-doorway corridor reconstruction and visual verification; none of the wall findings has been classified as a false positive.

## JAMEEL_F1 — Phase 1 review (incomplete)

Before: 220 points, 222 same-floor edges; WALL 139, SCALE 0, CUT 0, ALONE 0, STACK 1, OFF 0, FAR 7. The first `--png` run lacked Pillow, so WALL was obtained using the same checker with a temporary in-memory PDF lookup substitute. Pillow became available later and the standard checker produced the same wall count and an overlay.

After: unchanged: WALL 139, SCALE 0, CUT 0, ALONE 0, STACK 1, OFF 0, FAR 7. No graph changes were made. Rooms 1031 and 1034 and their existing door points overlap; the plan confirms the location is near room 1031, but room 1034 and its doorway were not established. The floor still needs doorway-by-doorway corridor reconstruction and verification. No wall findings have been classified as false positives.

## JAMEEL_P — Phase 1 continued (incomplete)

Before: 245 points, 247 same-floor edges; WALL 140, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 11. After: 253 points, 255 same-floor edges; WALL 137, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 7. Both counts used `PYTHONPATH=tools/.pylib` and the standard checker.

Replaced the CP10, CP11 and CP12 star connections with points at their visible doorways and along the adjoining exterior passage, connected toward EN02; room points were moved inside near the doors, and new edge weights were computed at 2.6 per plan unit. The repeatable change is in `tools/F_fix_jameel_p.py`. Existing keys and cross-floor edges were preserved. Location IDs and edge endpoints were checked.

This floor is not finished: 137 WALL findings remain, including EN02–W13, the current onward connection from the rebuilt passage. Routes via this section therefore cannot yet be considered walkable end to end. The other corridor stars and room-door connections require plan-by-plan reconstruction; remaining WALL findings are not claimed to be false positives.

## JAMEEL_P — Phase 1 continued: lower wing

Before: 253 points, 255 same-floor edges; WALL 137, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 7. After: 276 points, 278 same-floor edges; WALL 112, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 7. Both runs used the standard checker with `PYTHONPATH=tools/.pylib`; the WALL reduction is 25.

Replaced a group of W10/W08/W09/W19 star connections with a corridor along the lower office wing, door connections and room positions for P029–P035, P037–P038, P041–P043, P046–P049, P051–P057 and P100 where changed. Existing keys remain; new edge weights use 2.6 times plan length. The repeatable changes are in `tools/F_fix_jameel_p_lower.py`; its idempotence, sequential IDs, unique keys and edge endpoints were checked. Some named rooms in the listed range were not changed (notably P036, P039, P040, P044, P045 and P050).

Review remains incomplete: 112 WALL findings remain. In particular the lower wing still connects to the existing campus graph via W10–W1912, which the checker flags, so the new section is not yet verified as walkable end to end. Other existing corridor stars and door positions still require reconstruction and plan verification; no remaining WALL finding is being classified as a false positive.

## JAMEEL_P — review after shared reroute (incomplete)

Before: 676 points, 678 same-floor edges; WALL 48, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 1. After: 677 points, 680 edges; WALL 47, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 1. Both runs used the standard checker with `PYTHONPATH=tools/.pylib`.

Replaced RW_0918–RW_0919, which cut through rooms P030/P033, by joining both ends through the existing lower-wing corridor and the P025 doorway. Moved RW_0918 to the doorway, added C_REVIEW01, and recomputed the changed edge weights at 2.6 per plan unit. The repeatable helper is `tools/F_review_jameel_p_route.py`; checked sequential IDs, unique keys, edge endpoints and helper idempotence.

The floor is not clean or fully reviewed. The remaining 47 WALL findings have not been classified as openings or fixed. STX5 is still FAR and has a flagged connection; the stair landing and route need verification. The overview shows additional route-point chains through occupied spaces, including the RW_1409–RW_1411 chain through lecture areas. All route chains and room labels still need individual inspection; the absence of a WALL flag is not evidence that a route avoids another room or furniture.

## JAMEEL_P — continued review, P015 (incomplete)

Before: 677 points, 680 same-floor edges; WALL 47, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 1. After: 678 points, 681 same-floor edges; WALL 47, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 1. The normal checker with `PYTHONPATH=tools/.pylib` produced the overlay before and after.

Moved the existing P015 room and W2303 doorway points to the plan's office and door, added C_P015 in the adjacent corridor, and connected it to RW_0063 instead of the old coincident W17 point. Computed changed weights at 2.6 per drawn plan unit. `tools/F_review_jameel_p_p015.py` repeats the change; sequential IDs, keys, endpoints and idempotence were checked.

This is a local improvement, not a finished floor or an end-to-end walkable route: RW_0063 still connects through the flagged W17 branch. All 47 remaining WALL edges are unresolved, not certified openings. STX5 remains FAR and has a wall-crossing connection. Several rerouted chains cross lecture rooms (including RW_1409–RW_1411), and room-label and whole-floor path review remain incomplete.

## JAMEEL_P — continued review, W17 (incomplete)

Before: 678 points, 681 same-floor edges; WALL 47, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 1. After: 678 points, 681 same-floor edges; WALL 43, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 1. The standard checker and overlay were run with `PYTHONPATH=tools/.pylib` before and after.

Moved W17 from inside the P015 office to the corridor in front of that office, and recalculated its same-floor edge weights at 2.6 per drawn plan unit. Four W17-to-route-point wall flags cleared. The repeatable helper is `tools/F_review_jameel_p_w17.py`; checked IDs, unique keys, edge endpoints and helper idempotence.

The floor remains unfinished. In particular, moving W17 exposed worse crossings on its other two connections: W17–RW_0665 now intersects 15 wall cells (previously 3) and RW_0062–W17 intersects 13 (previously 4). These paths pass across the office row and must be rebuilt around actual doors and corridors. The remaining 43 WALL findings are unresolved, not certified openings; STX5 remains FAR with a wall-crossing connection. Route-point chains and room labels still need whole-floor verification.

## JAMEEL_P — continued review, STX5 and CP01 (incomplete)

Before: 678 points, 681 same-floor edges; WALL 43, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 1. After: 682 points, 685 same-floor edges; WALL 41, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0, FAR 0. The standard checker and overlay were run with `PYTHONPATH=tools/.pylib` before and after.

Moved STX5 from the flight to its landing, placed a point at the visible stairwell door and added points along the exterior passage around CP01 to RW_0540. Removed the former STX5–RW_0166 connection through the lecture room. Repositioned the CP01 room, door and local route point at its doorway to avoid the flagged wall crossing. New and changed same-floor weights use 2.6 per plan unit. `tools/F_review_jameel_p_stx5.py` repeats the work; sequential IDs, keys, edge endpoints, idempotence and the STX5–JAMEEL_F1_STX5 STAIRS/0 edge were checked.

The floor remains incomplete: 41 WALL findings are unresolved and have not been certified as openings. W17–RW_0665 and RW_0062–W17 still cut across the office row, including the two connections worsened in the previous review. Other rerouted chains, room labels and end-to-end route geometry require further inspection; no checker result establishes walkability of the whole floor.
