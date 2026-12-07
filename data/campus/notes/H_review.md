# H review

## RESID_P — review started, incomplete

- Before: 819 points, 801 same-floor edges; STACK 1 (RESID_P_P002_C11 and RESID_P_EN11). The checker reported no SCALE, CUT, ALONE, OFF, or FAR issues. WALL count is unknown: the wall check failed because Pillow is missing, and no PNG was produced.
- After: unchanged; the same checker results and the same missing wall check. No graph changes were made.
- The two stacked points are the study entrance and the point labelled Reception_P002. Their correct positions and routes need to be checked against the plan. The existing study-wing generation script selected candidate door arcs heuristically, so these routes also need visual review.
- Python lacks Pillow and NumPy; attempting to install them failed because network access is blocked. Restore those dependencies and rerun `python tools/check_paths.py RESID_P --png --max 200`, then inspect the plan and finish the floor review before proceeding to RESID_F1.

## RESID_F1 — review started, incomplete

- Before: 756 points, 740 same-floor edges; WALL 550. No SCALE, CUT, ALONE, OFF, STACK, or FAR issues reported. The wall check and PNG now work.
- The checker image and a zoomed cluster show repeated long, wall-crossing star connections from corridor points to suite doors; stairs and suite corridors also need plan-by-plan inspection. For example, RESID_F1_W01_C7–RESID_F1_D1A6_C7 is flagged at 58 wall cells.
- After: unchanged, WALL 550, all other reported categories zero. No graph changes were made; the review and correction of these routes remain outstanding. Do not treat the wall flags as confirmed openings without checking each against the plan.
- The imaging dependencies have since become available to the checker. RESID_P still needs its wall check and visual review completed as well.

## RESID_P — resumed, still incomplete

- Full checker before changes: WALL 577, STACK 1; SCALE, CUT, ALONE, OFF, and FAR zero. The prior run could not perform its wall check.
- In the original PA suite, added five internal corridor points and replaced the long W01-to-door star edges with a corridor chain and local connections. Moved the suite door points and recalculated their edge weights from plan distances. The repeatable edit is `tools/H_resid_p_suite_a.py`.
- After: 824 points, 806 same-floor edges; WALL 575, STACK 1, all other reported categories zero. Several new or changed PA edges remain flagged and require closer inspection and adjustment; this suite is not yet verified. Other clusters and the study-wing overlap remain outstanding. Do not treat any remaining wall flags as confirmed openings.

## RESID_P — reception position correction, review incomplete

- Before: WALL 575, STACK 1; CUT, ALONE, OFF, SCALE and FAR zero.
- Examined the study wing on the plaza plan and moved RESID_P_P002_C11 to the P002 reception tag, away from RESID_P_EN11. Recalculated its incident same-floor weight; repeatable script: `tools/H_resid_p_reception.py`.
- After: WALL 575, STACK 0; CUT, ALONE, OFF, SCALE and FAR zero. The requested reduction of 25 wall flags was not reached. The worst flagged lines remain the copied PA suite star connections, headed by W01_C10–DPA5_C10. The original PA suite repair also retains several flagged segments; do not copy it to the other clusters without checking and correcting their doorways and corridor routes.

## RESID_P — repeated suites, review incomplete

- Before: WALL 575; CUT, ALONE, OFF, SCALE, STACK and FAR zero.
- Inspected the PA suite plan and the C2 plan crop. Replaced the long W01-to-bedroom/bathroom-door star links in clusters C2–C6 and C9 with suite corridor and lobby points, moved their relevant door points, and recomputed same-floor lengths. Repeatable edit: `tools/H_resid_p_repeated_suites.py`.
- After: WALL 570; CUT, ALONE, OFF, SCALE, STACK and FAR zero. The requested reduction of 25 was not achieved. Several new corridor and doorway segments remain flagged, including H_PA03–H_PA02 and H_PA03–DPA2 in multiple clusters; W01–W02 also remains flagged. These routes require further plan inspection and adjustment, and the work cannot yet be considered verified or complete. C10 and C7, which contain the highest remaining flags, still need their own rotated-plan corrections.

## RESID_P — rotated suites and corridor positions

- Before: 848 points and 830 same-floor edges; WALL 570, and CUT, ALONE, OFF, SCALE, STACK and FAR zero.
- Inspected the rotated C7 and C10 PA suite plans and replaced their long W01-to-bedroom and bathroom-door star connections with internal lobby and corridor routes. Applied the corresponding rotated/translated layout to C13–C15. `tools/H_resid_p_rotated_suites.py` records the edit.
- Adjusted the new and earlier repeated-suite corridor points within the corridor bands to avoid printed plan markings, recalculating affected weights; `tools/H_resid_p_corridor_points.py` records this step. These adjustments reduce checker flags but do not by themselves certify every doorway and line as walkable.
- After: 868 points and 850 same-floor edges; WALL 538, and CUT, ALONE, OFF, SCALE, STACK and FAR zero. RESID_P is not finished: 538 wall flags remain, including WADM1–WADM2, W02_C15–DPB5_C15, and WREC03_C11–WREC04_C11; review these against the plan and continue fixing them. The updated suite routes also still need visual verification.

## RESID_P — review after project-wide wall reroute, incomplete

- Before: 2,373 points, 2,355 same-floor edges; WALL 232; CUT, ALONE, OFF, SCALE, STACK and FAR zero. Inspected the floor overview and enlarged C13 and C14 plan regions.
- In C13, moved RW_3108/RW_3109 and the overlapping RW_3117/RW_3118 onto the open horizontal suite corridor instead of running their long segments along the bedroom wall. Recomputed incident same-floor weights. Repeatable script: `tools/H_resid_p_c13_corridor.py`.
- After: WALL 230; CUT, ALONE, OFF, SCALE, STACK and FAR zero. The remaining 230 flags have not been verified as openings. In particular, W06_C14 is on a wall at the edge of the PC suite, and its generated paths need to be rebuilt through the suite's actual doors and corridor; C13 has other incorrect door positions and generated paths. The entire floor, its Route_Point detours, and room labels still require review. This floor is not finished.

## RESID_P — C14 junction, incomplete

- Before: 2,373 points, 2,355 same-floor edges; WALL 230; CUT, ALONE, OFF, SCALE, STACK and FAR zero.
- Moved W06_C14 from the PC suite wall into the adjacent corridor and recalculated its same-floor edge weights. The repeatable edit is `tools/H_resid_p_c14_hall.py`.
- After: WALL 229; CUT, ALONE, OFF, SCALE, STACK and FAR zero. The floor remains incomplete. In particular W06_C14–RW_3390 and W06_C14–RW_3396 lead to generated branches that go toward the courtyard and need rebuilding through the PB suite's actual entrance, even if the checker no longer flags their first segments. The 229 remaining flags, generated detours and room labels still need review.

## RESID_P — C14 PB6 and PB7, incomplete

- Before: WALL 229; CUT, ALONE, OFF, SCALE, STACK and FAR zero.
- Inspected an enlarged C14 PB suite plan. PB6 is the bathroom and PB7 the bedroom, but their existing points and types were in other rooms. Moved and relabelled the two existing room points and their doors to the plan, replaced their courtyard detours with a route via the PB suite entrance and internal corridor, removed the eight replaced Route_Point vertices after checking that no links use their keys, and renumbered IDs and edges. Scripts: `tools/H_resid_p_c14_pb67.py`, followed by `tools/H_resid_p_c14_pb67_adjust.py`.
- After: 2,369 points, 2,351 same-floor edges; WALL 232; CUT, ALONE, OFF, SCALE, STACK and FAR zero. The count increased by three: the new entry and room-door lines include three checker flags. A plan overlay shows the lines through the PB entrance and room openings; the wall detector also picks up door swings, room-tag text and furnishings on those lines. They need further checking. The other 229 or more wall flags, other generated detours and the other room labels have not been reviewed, so the floor is not complete.

## RESID_P — C13 PB3, incomplete

- Before: 2,369 points, 2,351 same-floor edges; WALL 232; CUT, ALONE, OFF, SCALE, STACK and FAR zero.
- Removed the PB3 generated detour in C13 after checking that no cross-group link used its four route-point keys. Moved its room and door to the plan's PB3 room and right-hand doorway, and connected the door around the end of the bedroom wall to the suite corridor with two new corridor points. Renumbered IDs and computed edge weights from the plan. Repeatable scripts: `tools/H_resid_p_c13_pb3.py` and `tools/H_resid_p_c13_pb3_door.py`.
- After: 2,367 points, 2,349 same-floor edges; WALL 231; CUT, ALONE, OFF, SCALE, STACK and FAR zero. RESID_P remains incomplete: the other flags and Route_Point paths still need individual plan review, and room labels outside the areas already checked remain unverified.

## RESID_P — C3 PA2 doorway, incomplete

- Before: 2,367 points, 2,349 same-floor edges; WALL 231; CUT, ALONE, OFF, SCALE, STACK and FAR zero.
- Inspected the C3 PA suite at enlarged scale. The PA2 edge left the lower corridor through the bedroom's side wall. Moved its door point to the opening above the room and connected it to the suite lobby, recalculating its incident weights; repeatable script: `tools/H_resid_p_c3_pa2.py`.
- After: WALL 231; CUT, ALONE, OFF, SCALE, STACK and FAR zero. H_PA02_C3–DPA2_C3 remains flagged; an overlay places it at the drawn doorway and door-swing arc, which the wall detector also reads as dark linework. The remaining flags and generated detours have not been resolved or explained; the floor and its room labels still require review.

## RESID_P — C10 PB6 and PB7, incomplete

- Before: 2,367 points, 2,349 same-floor edges; WALL 231; CUT, ALONE, OFF, SCALE, STACK and FAR zero.
- Inspected the C10 PB suite plan. PB6 is its bathroom and PB7 its bedroom, but their copied points and types were elsewhere. Replaced the generated courtyard approaches with a route through the suite entrance and interior corridor, moved the existing room and door keys to the corresponding tags and openings, removed 13 replaced Route_Point vertices after checking all links, and renumbered IDs. The C10 wing is shorter than C14, so corrected the locally measured positions after the initial reflected construction. Scripts: `tools/H_resid_p_c10_pb67.py` and `tools/H_resid_p_c10_pb67_positions.py`.
- After: 2,358 points, 2,340 same-floor edges; WALL 235; CUT, ALONE, OFF, SCALE, STACK and FAR zero. A plan overlay shows the new route through the suite entry, corridor, and room openings; several new edges remain flagged and need further inspection of door swings and printed linework. The remaining wall flags and generated routes and other room labels still require review; RESID_P is incomplete.
