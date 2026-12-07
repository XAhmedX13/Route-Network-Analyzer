# Job G — Phase 1 review

## LIB_G — incomplete

Before (177 points, 177 same-floor edges): WALL 113, FAR 11; SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0. The system Python lacked Pillow; the checker was rerun with C:\odoo\myenv\Scripts\python.exe, which has the required dependencies.

Changes: replaced ten direct G064-to-carrel-door star edges with a chain of ten aisle points, repositioned the corresponding door points to the north side of the carrels and W10 into the aisle, and recalculated affected same-floor edge weights at 1.6 times plan distance. Reproducible change: tools/G_lib_g_carrels.py.

After (187 points, 187 same-floor edges): WALL 106, FAR 11; SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0. This floor is NOT reviewed or safe to consider complete. Many long links still cross rooms, walls or shelving; in particular W10-W11, W08-W10, G064-W10, the western office stars, the south room stars, and provisional shaft connections need plan-based reconstruction. Some carrel room-to-door connections also remain checker-flagged and must be inspected. Do not advance to LIB_P until LIB_G is completed. The checker overlay is data/campus/check/LIB_G.png.

## LIB_P — incomplete

Before: 161 points, 160 same-floor edges; WALL 106, FAR 15, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0.

Changed the north office aisle for P044, P046, P048 and P050: moved room and door points, replaced four long star edges with five aisle points and short door connections, and recalculated affected same-floor weights using the existing 1.6 scale. Change script: tools/G_lib_p_north.py.

After: 166 points, 165 same-floor edges; WALL 99, FAR 15, SCALE 0, CUT 0, ALONE 0, STACK 0, OFF 0. The newly added C_NORTH05–W01 connection is flagged (4 cells) and needs doorway inspection. Numerous other paths still cross walls, including W06–W26, W01–W200, W11–W1103, W14–W15, and western office and southern room star connections. The floor is not complete or verified for walking; do not treat it as reviewed. LIB_G also remains incomplete.

## LIB_G — continued review

Before: WALL 106, FAR 11; CUT 0, ALONE 0, OFF 0, SCALE 0, STACK 0 (187 points, 187 same-floor edges).

Replaced shelf-crossing connections with an aisle beside the shelving, rebuilt the southern access corridor and several room door links, and replaced the G029 western office star with short aisle and doorway links. Repositioned affected room, door and hallway points and recalculated changed same-floor weights at 1.6 times plan distance. Scripts, in order: tools/G_lib_g_shelves.py, tools/G_lib_g_south.py, tools/G_lib_g_south_adjust.py, tools/G_lib_g_west.py, tools/G_lib_g_reading.py, tools/G_lib_g_g060.py.

After: WALL 81, FAR 10; CUT 0, ALONE 0, OFF 0, SCALE 0, STACK 0 (214 points, 216 same-floor edges). All library location IDs remain consecutive, keys unique and edge endpoints valid. LIB_G remains incomplete: 81 WALL candidates require further plan-based repair, including W22–W1204, W18–W12, W17–W1009 and W22–W1202. The W116–G062 connection modified here remains checker-flagged and needs further inspection. A zero checker flag alone does not verify that a path is walkable. Continue with LIB_G next turn.

## LIB_G — post-reroute review, incomplete

Before: 425 points and 427 same-floor edges; WALL 28, FAR 1, CUT 0, ALONE 0, OFF 0, SCALE 0, STACK 0. After: 432 points and 434 same-floor edges; WALL 21, FAR 0, CUT 0, ALONE 0, OFF 0, SCALE 0, STACK 0. Consecutive LIB IDs, unique keys and valid edge endpoints were checked.

Adjusted G045 and G008 room/door access; added a point in the shelving aisle; routed the north reading area around furniture and through its double-door opening; moved G055 to its west doorway and adjusted its approach; adjusted the G039 office approach. Recomputed changed weights at the 1.6 floor scale. Reproduction scripts in order: tools/G_lib_g_postreroute.py, tools/G_lib_g_north_aisle.py, tools/G_lib_g_reading_door.py, tools/G_lib_g_g055.py, tools/G_lib_g_g039.py.

The remaining 21 WALL reports are unresolved, not accepted as safe: W22–RW_1049, RW_0438–W101, RW_0165–RW_0166, RW_0155–W01, RW_0135–RW_0136, W05–C_G039_01, RW_1009–RW_1010, RW_0448–RW_0449, RW_0149–RW_0150, W603–RW_0765, W602–G027, W16–RW_0464, W106–RW_0450, W06–W106, W06–RW_0110, W05–RW_0442, ST04–W13, RW_1052–W1202, RW_0456–RW_0457, RW_0147–W14 and ET02–RW_0165. W05–C_G039_01 runs along the corridor over the L-035 text but its doorway approach still needs closer inspection. Other segments have not been established as real openings and must be repaired or individually verified.

The plan also shows RW_1050–RW_1051 crossing G048 to reach G047 even though that edge is not checker-flagged; RW_1052–W1202 also crosses the G047 north boundary. A walkable access to G047 needs to be established without crossing another room. This edge is a bridge in the current full graph, so removing it alone would disconnect its destinations. The whole-floor Route_Point and R.NO. audits are not complete. Do not treat LIB_G as verified or advance to the next floor yet.

## LIB_G — continued post-reroute review

Before: WALL 21, FAR 0, CUT 0, ALONE 0, OFF 0, SCALE 0, STACK 0 (432 points, 434 same-floor edges). After: WALL 16, FAR 0, CUT 0, ALONE 0, OFF 0, SCALE 0, STACK 0 (437 points, 440 same-floor edges).

Moved the G070 corridor and doorway approach out of the neighbouring restroom; routed the north stair-lobby connection through the opening; adjusted the path within G041 around its printed tag; repositioned G027 near its doorway; and moved ST04 to its landing, with a west-door connection to the south corridor. The open G063 route now uses its southern doorway. Changed same-floor weights use the 1.6 scale, and the ST04–LIB_P_ST04 stairs edge retains Accessible 0. Scripts: tools/G_lib_g_lobby041.py, tools/G_lib_g_g070.py, tools/G_lib_g_eaststair.py. IDs, keys and endpoints were validated.

Remaining WALL reports: W22–RW_1049; RW_0438–W101; RW_0165–RW_0166; W05–C_G039_01; RW_1009–RW_1010; RW_0149–RW_0150; W603–RW_0765; W16–RW_0464; W106–RW_0450; W06–W106; W06–RW_0110; W05–RW_0442; RW_1052–W1202; RW_0456–RW_0457; RW_0147–W14; ET02–RW_0165. W05–C_G039_01 follows the corridor across the printed L-035 symbol, and RW_1009–RW_1010 follows the west stair-side corridor across the L-021 symbol; these markings cause checker hits. The others remain unresolved and must not be assumed to be real openings.

In particular, the G047 branch RW_1050–RW_1051 traverses G048 and RW_1052–W1202 crosses the G047 boundary. The plan does not yet establish a safe corridor-only replacement, and the branch is currently the only graph connection to G047. The elevator ET02 approach and the whole-floor Route_Point and R.NO. audits also remain incomplete. LIB_G is not verified for walking; continue it before advancing.
