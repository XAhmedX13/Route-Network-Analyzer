## HUSS_P — baseline inspection, unfinished

- Rooms fixed: none. Rooms left: all 93 HUSS_P keys listed in J_todo.txt.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. No graph data was changed.
- The classroom cluster around CP66, CP64, CP62 and CP60 has existing route points at or near doorways, and nearby corridor edges already have WALL flags. The floor needs detailed tracing of room tags, door openings and corridor connections before edits can be verified. The 40-room minimum for this turn was not met; continue on HUSS_P.

## HUSS_P — two offices connected, unfinished

- Rooms fixed: HUSS_P_P018, HUSS_P_P019. Rooms left on this floor: 91 of the HUSS_P entries in J_todo.txt (all except those two).
- Reused their existing doorway points and their existing corridor connections. Replaced each room's last approach edge with a direct room-to-door edge, weighted at 0.65 times drawn length. The former approach points remain as connected dead ends to preserve keys and IDs. The two room positions already sit inside their respective offices near their room tags.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 WALL flags were present before the changes. The repeatable script is tools/J_fix_huss_p.py; a second run made no changes.
- The requested 40-room minimum was not met. Many listed rooms already have Door_ points reached through interior approach points; a direct shortcut to some crosses plan features or produces a WALL flag. Check the actual plan and route for each remaining room. Continue on HUSS_P.


## HUSS_P — 34 rooms completed; six further room connections improved

- Rooms fixed this turn: HUSS_P_P009, HUSS_P_P013, HUSS_P_P014, HUSS_P_P015, HUSS_P_P046, HUSS_P_P047, HUSS_P_P048, HUSS_P_P049, HUSS_P_P054, HUSS_P_P074, HUSS_P_P078, HUSS_P_P080, HUSS_P_P108, HUSS_P_P110, HUSS_P_P113, HUSS_P_P114, HUSS_P_P117, HUSS_P_P118, HUSS_P_P121, HUSS_P_P123, HUSS_P_P124, HUSS_P_P125, HUSS_P_P132, HUSS_P_P136, HUSS_P_P137, HUSS_P_P138, HUSS_P_P140, HUSS_P_P145, HUSS_P_P146, HUSS_P_P147, HUSS_P_P148, HUSS_P_P149, HUSS_P_P166, HUSS_P_P167.
- Further partial changes: HUSS_P_P119, HUSS_P_P127, HUSS_P_P127A, HUSS_P_P128, HUSS_P_P130, HUSS_P_P134. Their room points now connect directly to existing doors, but their doors still reach the outer room through intermediate points and need review against the required direct outer-room connection. They are counted as unfinished.
- Rooms left on HUSS_P: 57 — HUSS_P_CP66, HUSS_P_CP64, HUSS_P_CP62, HUSS_P_CP60, HUSS_P_CP65, HUSS_P_CP63, HUSS_P_CP61, HUSS_P_CP59, HUSS_P_CP58, HUSS_P_CP57, HUSS_P_CP56, HUSS_P_P141, HUSS_P_P143, HUSS_P_CP55, HUSS_P_CP53, HUSS_P_CP54, HUSS_P_CP52, HUSS_P_CP68, HUSS_P_CP69, HUSS_P_CP70, HUSS_P_CP71, HUSS_P_CP72, HUSS_P_P156, HUSS_P_P155, HUSS_P_CP67, HUSS_P_P150, HUSS_P_CP50, HUSS_P_CP51, HUSS_P_CP73, HUSS_P_CP74, HUSS_P_CP75, HUSS_P_P142, HUSS_P_P119, HUSS_P_P120, HUSS_P_P122, HUSS_P_P126, HUSS_P_P127B, HUSS_P_P127A, HUSS_P_P127, HUSS_P_P128, HUSS_P_P129, HUSS_P_P130, HUSS_P_P131, HUSS_P_P134, HUSS_P_CP49, HUSS_P_P023, HUSS_P_P025, HUSS_P_P035, HUSS_P_P063, HUSS_P_P170, HUSS_P_P071, HUSS_P_P084, HUSS_P_P112, HUSS_P_P158, HUSS_P_P159, HUSS_P_P000_N, HUSS_P_LOUNGE_P020.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The 21 WALL flags are the same as the baseline.
- Reused existing surveyed Door_ nodes, moved some room points within their rooms near their tags, and replaced the old final approach edges with room-door edges. P080 and P113 doors now also connect directly to their outer room. Weights use 0.65 times drawn length; existing approach nodes remain attached. tools/J_fix_huss_p.py is repeatable and a second run reported no changes.
- The requested 40 fully fixed rooms was not met; six additional rooms were improved but remain incomplete. Continue on HUSS_P.


## HUSS_P — six classrooms and three interior rooms

- Rooms fixed this turn: HUSS_P_CP59, HUSS_P_CP60, HUSS_P_CP61, HUSS_P_CP62, HUSS_P_CP63, HUSS_P_CP64, HUSS_P_P119, HUSS_P_P128, HUSS_P_P134.
- Rooms left on HUSS_P: 48 — HUSS_P_CP66, HUSS_P_CP65, HUSS_P_CP58, HUSS_P_CP57, HUSS_P_CP56, HUSS_P_P141, HUSS_P_P143, HUSS_P_CP55, HUSS_P_CP53, HUSS_P_CP54, HUSS_P_CP52, HUSS_P_CP68, HUSS_P_CP69, HUSS_P_CP70, HUSS_P_CP71, HUSS_P_CP72, HUSS_P_P156, HUSS_P_P155, HUSS_P_CP67, HUSS_P_P150, HUSS_P_CP50, HUSS_P_CP51, HUSS_P_CP73, HUSS_P_CP74, HUSS_P_CP75, HUSS_P_P142, HUSS_P_P120, HUSS_P_P122, HUSS_P_P126, HUSS_P_P127B, HUSS_P_P127A, HUSS_P_P127, HUSS_P_P129, HUSS_P_P130, HUSS_P_P131, HUSS_P_CP49, HUSS_P_P023, HUSS_P_P025, HUSS_P_P035, HUSS_P_P063, HUSS_P_P170, HUSS_P_P071, HUSS_P_P084, HUSS_P_P112, HUSS_P_P158, HUSS_P_P159, HUSS_P_P000_N, HUSS_P_LOUNGE_P020. The earlier partial cases P127, P127A and P130 remain unfinished.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The 21 WALL flags are the same as at the start of the turn. HUSS location IDs remain consecutive.
- Added six classroom Door_ points, moved their room markers into the rooms, and connected the doors to existing or new nearby lobby points. The new lobby points for CP63 and CP59 are short branches from W03 and W06. Connected the existing P119, P128 and P134 doorways directly to their outer-room points, shifting those doorway coordinates slightly inside their openings. All changed weights use the 0.65 Plaza scale; existing keys were preserved.
- tools/J_fix_huss_p.py is repeatable; its second run made no changes. The requested 40-room minimum was not met. The remaining classrooms and nested rooms require additional tracing; continue on HUSS_P.


## HUSS_P — three classrooms and seven other rooms

- Rooms fixed this turn: HUSS_P_CP66, HUSS_P_CP57, HUSS_P_CP56, HUSS_P_P035, HUSS_P_P063, HUSS_P_P170, HUSS_P_P023, HUSS_P_P025, HUSS_P_P158, HUSS_P_P159.
- Rooms left on HUSS_P: 38 — HUSS_P_CP65, HUSS_P_CP58, HUSS_P_P141, HUSS_P_P143, HUSS_P_CP55, HUSS_P_CP53, HUSS_P_CP54, HUSS_P_CP52, HUSS_P_CP68, HUSS_P_CP69, HUSS_P_CP70, HUSS_P_CP71, HUSS_P_CP72, HUSS_P_P156, HUSS_P_P155, HUSS_P_CP67, HUSS_P_P150, HUSS_P_CP50, HUSS_P_CP51, HUSS_P_CP73, HUSS_P_CP74, HUSS_P_CP75, HUSS_P_P142, HUSS_P_P120, HUSS_P_P122, HUSS_P_P126, HUSS_P_P127B, HUSS_P_P127A, HUSS_P_P127, HUSS_P_P129, HUSS_P_P130, HUSS_P_P131, HUSS_P_CP49, HUSS_P_P071, HUSS_P_P084, HUSS_P_P112, HUSS_P_P000_N, HUSS_P_LOUNGE_P020. P127, P127A and P130 remain partially modified and unfinished.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The 21 WALL flags are unchanged from the start of the turn. Location IDs remain consecutive.
- Added doorway points for the three classrooms and moved their markers inside. Reused existing Door_ points for the seven other rooms, moved their markers where needed and replaced the old room-side approach edge with a direct room-door edge. Existing approach nodes remain connected. Computed edge weights use the Plaza scale of 0.65.
- tools/J_fix_huss_p.py is repeatable; its second run made no changes. The requested 40-room minimum was not met. Several remaining classroom markers are routing junctions, and several nested rooms need careful connection through their outer room; continue on HUSS_P.

## HUSS_P — classroom trial reverted; unfinished

- Rooms fixed this turn: none. Rooms left: the same 38 keys listed in the preceding entry; continue on HUSS_P.
- Trial door routes for HUSS_P_CP65 and HUSS_P_CP58 produced three new WALL flags, so both trials were reverted. The actual openings and room-to-door paths need further tracing before these rooms can be marked complete.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The after-check shows the same 21 wall-flagged edges as the baseline. The existing tools/J_fix_huss_p.py reports Already updated on rerun.
- The requested minimum was not met; 38 rooms remain on this floor.

## HUSS_P — eight classroom and office connections

- Rooms fixed this turn: HUSS_P_CP65, HUSS_P_CP58, HUSS_P_P084, HUSS_P_CP51, HUSS_P_CP73, HUSS_P_P127A, HUSS_P_P127, HUSS_P_P127B.
- Rooms left on HUSS_P: 30 — HUSS_P_P141, HUSS_P_P143, HUSS_P_CP55, HUSS_P_CP53, HUSS_P_CP54, HUSS_P_CP52, HUSS_P_CP68, HUSS_P_CP69, HUSS_P_CP70, HUSS_P_CP71, HUSS_P_CP72, HUSS_P_P156, HUSS_P_P155, HUSS_P_CP67, HUSS_P_P150, HUSS_P_CP50, HUSS_P_CP74, HUSS_P_CP75, HUSS_P_P142, HUSS_P_P120, HUSS_P_P122, HUSS_P_P126, HUSS_P_P129, HUSS_P_P130, HUSS_P_P131, HUSS_P_CP49, HUSS_P_P071, HUSS_P_P112, HUSS_P_P000_N, HUSS_P_LOUNGE_P020. P130 is still partially modified. Continue on HUSS_P.
- Added doors for CP65 and CP58 at their vertical classroom openings and connected them to nearby corridor points. Reused doors for P084, CP51 and CP73. Connected P127A and P127 to their outer room P127B, and P127B to P126 through its existing door; shifted the P127B and P126 points within their rooms and recalculated affected weights at 0.65 times drawn length. P126 itself remains unfinished.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 WALL edges were reported. The repeatable tools/J_fix_huss_p.py reports Already updated on a second run. The requested minimum was not met; 30 rooms remain.

## HUSS_P — fourteen rooms connected

- Rooms fixed: HUSS_P_CP55, HUSS_P_CP53, HUSS_P_CP54, HUSS_P_CP52, HUSS_P_CP74, HUSS_P_CP75, HUSS_P_P143, HUSS_P_CP67, HUSS_P_P150, HUSS_P_P122, HUSS_P_P131, HUSS_P_P112, HUSS_P_CP50, HUSS_P_P071.
- Rooms left: 16 — HUSS_P_P141, HUSS_P_CP68, HUSS_P_CP69, HUSS_P_CP70, HUSS_P_CP71, HUSS_P_CP72, HUSS_P_P156, HUSS_P_P155, HUSS_P_P142, HUSS_P_P120, HUSS_P_P126, HUSS_P_P129, HUSS_P_P130, HUSS_P_CP49, HUSS_P_P000_N, HUSS_P_LOUNGE_P020. Continue on HUSS_P; P130 remains partial.
- Added door points for CP55, CP53, CP54, CP52, P143, CP67 and P150, moved room markers inside and connected to adjacent corridor points. Reused existing surveyed door points for CP74, CP75, P122, P131, P112, CP50 and P071, replacing room-side approaches with direct room-door edges. All affected weights use the 0.65 floor scale; former approach points remain connected.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 WALL edges remain. The second run of tools/J_fix_huss_p.py reported Already updated. The requested target was not met; sixteen entries still need tracing. Some remaining classroom markers are junctions, and some existing door points need verification against the plan.

## HUSS_P — eleven rooms connected

- Rooms fixed: HUSS_P_CP68, HUSS_P_CP69, HUSS_P_CP70, HUSS_P_CP71, HUSS_P_CP72, HUSS_P_P141, HUSS_P_P142, HUSS_P_P155, HUSS_P_P156, HUSS_P_CP49, HUSS_P_P000_N.
- Rooms left: 5 — HUSS_P_P120, HUSS_P_P126, HUSS_P_P129, HUSS_P_P130, HUSS_P_LOUNGE_P020. Continue on HUSS_P; P130 is partial. P129 and P130 are reached through an irregular outer office, P120 needs a verified opening, and P020 appears to be an open seating area rather than a room with an obvious door.
- Added or reused doorway points and moved room markers into their spaces. Replaced the north classrooms as routing junctions, retaining east and west approach chains on their respective sides. Rerouted P141 and P142 through their shared vestibule; preserved the P156A approach by joining its corridor point to W44. Recalculated affected weights at the 0.65 Plaza scale.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 WALL edges remain. The second run of tools/J_fix_huss_p.py reported Already updated. The requested target was not met; five entries still need tracing.

## HUSS_P — P120 doorway corrected; unfinished

- Room fixed: HUSS_P_P120. Rooms left: 4 — HUSS_P_P126, HUSS_P_P129, HUSS_P_P130, HUSS_P_LOUNGE_P020. Continue on HUSS_P.
- Moved the existing D_P120 point from the solid wall to the opening west of it, joined the restroom point to the door and the corridor point just outside, and reconnected the retained approach points along the corridor. Weights use 0.65 times drawn length. The P126/P129/P130 cluster needs further tracing around the office furniture and storage partition; the plan labels P020 as an open seating area, so a physical doorway is not apparent.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 WALL edges remain. tools/J_fix_huss_p.py ran a second time with no changes. The requested target was not met; four entries remain.

## HUSS_P — office cluster inspection; unfinished

- Rooms fixed this turn: none. Rooms left: HUSS_P_P126, HUSS_P_P129, HUSS_P_P130, HUSS_P_LOUNGE_P020.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 wall-flagged edges remain.
- Inspected rotated plan and graph crops. A direct P126-to-door trial caused a new WALL flag and was reverted; the old approach edge was restored. P129 and P130 require tracing through the irregular outer office, and P020 is labelled as an open seating area without an obvious door. No room is claimed fixed. The existing tools/J_fix_huss_p.py reports Already updated on rerun.
- The floor is not finished and the requested minimum was not met. Continue on HUSS_P.

## HUSS_P — P129 storage approach improved; unfinished

- Rooms fully fixed this turn: none. Rooms left: HUSS_P_P126, HUSS_P_P129, HUSS_P_P130, HUSS_P_LOUNGE_P020.
- Partial improvement: HUSS_P_P129 now has a direct edge from its room point near its R.NO. tag to its existing doorway point, shifted to (1730, 1224) at the north end of the storage partition. Its previous approach points remain connected, and affected weights were recalculated at 0.65 times plan length. The door still reaches the outer office through intermediate points, so P129 is not counted as complete under the requested direct outer-room connection. A straight edge to the current P126 point crosses office features and adds a WALL flag.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The 21 WALL edges are unchanged. The repeatable tools/J_fix_huss_p.py reports Already updated on a second run.
- Continue on HUSS_P. P126 and P130 require further tracing through the shared office; P020 is an open seating area with no obvious physical doorway. The requested target was not met.

## HUSS_P — P020 open seating destination

- Entry addressed: HUSS_P_LOUNGE_P020. The plan shows P020 as an open-air seating area, with no physical doorway, so it is recorded as an open-area exception to the room-door rule. Moved the destination near its seating-area tag to (2480, 540) and connected it directly to HUSS_P_C_EAST_SEATING_APPROACH_07 through the open area; the former approach and misnamed door keys remain in the graph. The edge weight was calculated using the 0.65 Plaza scale.
- Rooms left: HUSS_P_P126, HUSS_P_P129, HUSS_P_P130. P129 remains partially improved as described in the previous entry; their shared office needs further tracing. HUSS_P is not finished.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 wall-flagged edges remain. The script tools/J_fix_huss_p.py reports Already updated on a second run. Only one entry was addressed this turn; the requested target was not met.

## HUSS_P — P130 connected to its outer office

- Room fixed: HUSS_P_P130. Its room point remains near its R.NO. tag and directly connected to D_P130. Shifted the door point within its opening to (1762, 1257) and the outer P126 point slightly to (1708, 1154), then replaced the old indirect outer-office approach with an edge from P126 to D_P130. The route clears the storage partition and office furniture on the plan. Former approach points remain connected. Recalculated all affected weights using the 0.65 Plaza scale.
- Rooms left: HUSS_P_P126, HUSS_P_P129. P129 still reaches its outer office through intermediate points, and P126 still uses its interior approach rather than a direct room-to-door edge. Continue on HUSS_P.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 WALL edges remain. The repeatable tools/J_fix_huss_p.py reports Already updated on a second run. One room was fixed; the requested target was not met.

## HUSS_P — P126 doorway connected

- Room fixed: HUSS_P_P126. Moved the office destination to (1713, 1166), on clear floor near its R.NO. tag, and its existing west door to (1660, 1192) in the opening. Replaced the room's indirect approach with a direct room-door edge; the door remains connected to the courtyard corridor. Moved the retained interior approach off a chair and shifted the P127B threshold within its opening so the previously completed inner-office connections remain valid. Recomputed every affected edge weight at the 0.65 Plaza scale.
- Room left: HUSS_P_P129. Its room-to-door edge exists, but the door still reaches its outer room via intermediate points; a straight connection from its opening to P126 crosses the furniture around the storage partition. Continue on HUSS_P.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 WALL edges remain. The repeatable tools/J_fix_huss_p.py reports Already updated on a second run. One room was fixed; the requested target was not met.

## HUSS_P — P129 inspection; unfinished

- Rooms fixed this turn: none. Room left: HUSS_P_P129. Its direct doorway-to-outer-room connection remains unverified, and the location of the existing doorway point needs closer inspection against the storage partition and opening.
- Inspected the checker picture and an enlarged rotated Plaza plan around P126 and P129. Office furniture and the storage partition obstruct a straightforward connection from the current P126 point; no graph changes were made because a walkable direct route was not established. Continue on HUSS_P.
- Checker counts before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The repeatable tools/J_fix_huss_p.py reported Already updated. The remaining room was not completed.

## HUSS_P — P129 direct-route trial; unfinished

- Rooms fixed: none. Room left: HUSS_P_P129. Its existing outer-office route still uses an intermediate approach; its threshold location also needs confirmation.
- Examined an enlarged rotated plan with the existing connections overlaid. A trial moved P126 to (1737,1171) and connected it directly to the P129 threshold; it caused new WALL flags on the connections to P127B and P130 and was reverted. A grid search of nearby P126 positions and threshold candidates did not find a position accepted by the checker for all five direct connections; this numerical search does not establish physical walkability. No room is claimed complete.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 21 WALL flags remain. The existing tools/J_fix_huss_p.py reports Already updated. Continue on HUSS_P.

## HUSS_P — P129 approach moved into aisle; unfinished

- Rooms fully fixed: none. Room left: HUSS_P_P129. Its doorway still connects to P126 through an intermediate point rather than the requested direct outer-room edge; the threshold location also needs confirmation.
- Moved HUSS_P_C_P129_02 from (1747.58,1206.36), on the edge of the neighboring office wall, to (1738,1208), in the open aisle between that wall and the office furniture. Recomputed both incident edge weights using the 0.65 floor scale. The remaining bend avoids the furniture visible on the enlarged plan; it is not claimed to satisfy the direct-edge requirement.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The 21 WALL flags are unchanged. The updated tools/J_fix_huss_p.py reported Already updated on its second run. Continue on HUSS_P.

## HUSS_P — P129 open-storage plan review; unfinished

- Rooms fixed: none. Room left: HUSS_P_P129. No graph data changed this turn.
- Re-rendered and inspected the plan at high resolution with the actual P126–C_P129_02–D_P129–P129 route drawn on it. The P129 storage area appears open around the end of the shelving, without a drawn physical door. The existing path bends through that open space. A straight connection to the P126 marker crosses the office furniture; retaining the bend conflicts with the explicit request for a direct edge to the outer-room point. Confirmation of an exception is needed before this is counted complete.
- Checker before and after: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The 21 WALL flags are unchanged. tools/J_fix_huss_p.py reports Already updated. Continue on HUSS_P.

## HUSS_P — P007 lobby corridor corrected; P129 unfinished

- Rooms fully fixed this turn: none. Room left: HUSS_P_P129. Its open-storage threshold and direct outer-room edge remain unresolved as described above.
- Corrected a separate pre-existing WALL issue on the same floor: moved HUSS_P_W38 and HUSS_P_W39 from x=2620 to x=2614, placing both inside the P007 lobby, clear of the classroom wall. The W39 connection passes through the CP70 doorway. Recomputed their incident edge weights at the 0.65 Plaza scale. No keys or IDs changed.
- Checker before: WALL 21; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. After: WALL 20; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. W38–W39 is no longer flagged and no new issues appeared. The repeatable tools/J_fix_huss_p.py reports Already updated on a second run. Continue on HUSS_P.

## HUSS_P — P129 plan reinspection; unfinished

- Rooms fixed this turn: none. Room left: HUSS_P_P129 (the only remaining HUSS_P entry).
- Inspected the checker image and a 2x rotated PDF crop. P129 is an open storage area behind shelving; no door swing is drawn at its entrance. The straight line from the existing P126 room marker to the P129 threshold passes through the shelving. The existing route bends around it. A direct outer-room connection was therefore not substituted, and no graph data was changed. The room remains unfinished under the requested direct-edge rule.
- Checker before and after: WALL 20; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. Existing tools/J_fix_huss_p.py reported Already updated. Continue on HUSS_P.

## HUSS_P — P129 alternative threshold trial; unfinished

- Rooms fixed this turn: none. Room left: HUSS_P_P129, the only remaining HUSS_P entry.
- Inspected the rotated plan and the existing routes through P126. Tried moving the P129 threshold from (1730, 1224) to (1736, 1217) near the shelving end and connecting it directly to P126. The checker reported new WALL flags on both P126–D_P129 and P129–D_P129, so the trial and script change were reverted. The existing bent route remains; the requested direct outer-room edge is still unresolved.
- Checker before and after restoration: WALL 20; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The intermediate trial had WALL 22. The repeatable tools/J_fix_huss_p.py reports Already updated. Continue on HUSS_P.

## HUSS_P — P129 completed; listed rooms finished

- Room fixed this turn: HUSS_P_P129. Rooms left on HUSS_P: none of the 93 keys in J_todo.txt.
- Shifted P129 slightly to (1703, 1254), still near its room tag, and moved its existing Door_ point to (1738, 1214), at the open end of the storage shelving. Replaced P126–C_P129_02 with a direct P126–D_P129 edge; the room connects directly to that threshold. Preserved the old approach key and its connection to the threshold. Recomputed affected weights at the 0.65 floor scale. The opening has no drawn door swing, so its threshold is a graph point in the open passage.
- Checker before and after: WALL 20; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 20 existing WALL flags remain. Inspected the rotated plan with the new route overlaid and the checker image. tools/J_fix_huss_p.py reports Already updated on a second run.
- The next floor in the job order is HUSS_F1, to be started on a subsequent turn.


## HUSS_F1 — 14 existing doorway connections corrected; unfinished

- Rooms fixed: HUSS_F1_C128, HUSS_F1_C129, HUSS_F1_C130, HUSS_F1_C135, HUSS_F1_C148, HUSS_F1_C149, HUSS_F1_C150, HUSS_F1_1108, HUSS_F1_1109, HUSS_F1_1113, HUSS_F1_1116, HUSS_F1_1123, HUSS_F1_1124, HUSS_F1_1131.
- Rooms left on HUSS_F1: 140 — HUSS_F1_C143, HUSS_F1_C141, HUSS_F1_C139, HUSS_F1_C137, HUSS_F1_1121, HUSS_F1_1120, HUSS_F1_1119, HUSS_F1_C144, HUSS_F1_C142, HUSS_F1_C140, HUSS_F1_C138, HUSS_F1_1104, HUSS_F1_1102, HUSS_F1_1098, HUSS_F1_1096, HUSS_F1_1095, HUSS_F1_1094, HUSS_F1_1093, HUSS_F1_1092, HUSS_F1_1091, HUSS_F1_1090, HUSS_F1_1089, HUSS_F1_1088, HUSS_F1_1077, HUSS_F1_1079, HUSS_F1_1078, HUSS_F1_1086, HUSS_F1_1085, HUSS_F1_1084, HUSS_F1_1083, HUSS_F1_1082, HUSS_F1_1081, HUSS_F1_1106, HUSS_F1_1122, HUSS_F1_1080, HUSS_F1_1074, HUSS_F1_1076, HUSS_F1_1073, HUSS_F1_1072, HUSS_F1_1075, HUSS_F1_1067, HUSS_F1_1067A, HUSS_F1_1068, HUSS_F1_1070A, HUSS_F1_1069, HUSS_F1_1066, HUSS_F1_1065, HUSS_F1_1063, HUSS_F1_1064, HUSS_F1_1062, HUSS_F1_1061, HUSS_F1_1059, HUSS_F1_1060, HUSS_F1_1057, HUSS_F1_1056, HUSS_F1_1048, HUSS_F1_1047, HUSS_F1_1046, HUSS_F1_1045, HUSS_F1_1044, HUSS_F1_1043, HUSS_F1_1041, HUSS_F1_1042, HUSS_F1_1037, HUSS_F1_1040, HUSS_F1_1038, HUSS_F1_1036, HUSS_F1_1039, HUSS_F1_1055, HUSS_F1_1054, HUSS_F1_1053, HUSS_F1_1052, HUSS_F1_1051, HUSS_F1_1050, HUSS_F1_1030, HUSS_F1_1031, HUSS_F1_1032, HUSS_F1_1033, HUSS_F1_1034, HUSS_F1_1035, HUSS_F1_1029, HUSS_F1_1027, HUSS_F1_1028, HUSS_F1_1025, HUSS_F1_1026, HUSS_F1_1024, HUSS_F1_1023, HUSS_F1_1022, HUSS_F1_1021, HUSS_F1_1020, HUSS_F1_1019, HUSS_F1_1018, HUSS_F1_1011, HUSS_F1_1012, HUSS_F1_1133, HUSS_F1_1137, HUSS_F1_1136, HUSS_F1_1135, HUSS_F1_1015, HUSS_F1_1017, HUSS_F1_1049, HUSS_F1_1009, HUSS_F1_1010, HUSS_F1_1007, HUSS_F1_1003, HUSS_F1_1002, HUSS_F1_1001, HUSS_F1_C127, HUSS_F1_C131, HUSS_F1_C132, HUSS_F1_C133, HUSS_F1_C134, HUSS_F1_C136, HUSS_F1_C145, HUSS_F1_C146, HUSS_F1_C147, HUSS_F1_C151, HUSS_F1_C152, HUSS_F1_C153, HUSS_F1_1058, HUSS_F1_1087, HUSS_F1_1097, HUSS_F1_1099, HUSS_F1_1100, HUSS_F1_1101, HUSS_F1_1103, HUSS_F1_1105, HUSS_F1_1107, HUSS_F1_1110, HUSS_F1_1112, HUSS_F1_1114, HUSS_F1_1118, HUSS_F1_1126, HUSS_F1_1128, HUSS_F1_1129, HUSS_F1_1130, HUSS_F1_1132, HUSS_F1_1000, HUSS_F1_LOUNGE_166, HUSS_F1_LOBBY_164.
- Reused existing doorway and nearby corridor nodes and replaced each inspected room’s interior approach edge with a direct room-to-door edge; preserved approach nodes and other connections. Weights use 0.65 times the drawn distance. Positions were retained where inspection showed them inside the rooms.
- Checker before and after: WALL 32; SCALE 0; CUT 0; ALONE 0; STACK 0; OFF 0; FAR 0. The same 32 WALL flags remain. Inspected the checker picture and rotated plan crops; tools/J_fix_huss_f1.py updated zero rooms on a second run.
- The requested minimum of 40 rooms was not met. Continue on HUSS_F1; remaining rooms require doorway and room-position inspection.
