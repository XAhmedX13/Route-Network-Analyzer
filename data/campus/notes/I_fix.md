## 2026-12-10 — CORE_G theater control-room island (unresolved)

Baseline: `CORE_G`: 482 points, 480 edges; WALL 32, CUT 12, FAR 2, and no reported SCALE, ALONE, STACK, or OFF. `CORE_P`: 319 points, 319 edges; WALL 14 and no reported CUT, SCALE, ALONE, STACK, or OFF. Generated and inspected the checker images and Garden and Plaza plan crops.

The Garden page depicts G041 (Howard Cafe dimmer room) opening into G042 (control room), and G042 opening into a stair enclosure. The stair is marked UP and DN, so the stair itself is real. However, this enclosure is drawn apart from the main Garden footprint, next to an area marked Library Building. The Plaza page has no corresponding enclosure at its page coordinates. The Garden and Plaza main plans have an east stair near the theater; the existing provisional CORE_G_STX2 to CORE_P_STX2 link already models that stair, but the supplied drawings do not establish that this stair and the detached enclosure are the same shaft or show a walkable connection between them. A connection based solely on visual proximity or the two drawings' separate page coordinates would be speculative.

No graph points or edges were changed. Therefore the baseline counts remain the after counts; the 12 CUT points remain, including CORE_G_STX5. Existing WALL 32 on Garden and WALL 14 on Plaza are not resolved by this investigation. The plan does show a possible route by stair, but its landing or physical correspondence needs a verified architectural drawing, stair identifier, or site confirmation. I_V2_DONE.txt was not written because neither a verified connection nor proof that no route exists was established.

## 2026-12-10 — CORE_G continued: control room geometry

Before: CORE_G WALL 32, CUT 12, FAR 2, with no reported SCALE, ALONE, STACK, or OFF. CORE_P WALL 14, with no reported CUT, SCALE, ALONE, STACK, or OFF. Inspected the CORE_G overlay, enlarged Garden stair and room drawing, CORE_P plan, and the separately supplied Library Garden and Plaza plans. The Library plans did not identify the detached enclosure's landing. CORE_G_STX2 is already joined to CORE_P_STX2, but no shaft identifier or alignment in the supplied plans establishes that it is the isolated CORE_G_STX5 stair. No external connection was invented.

Moved CORE_G_G042 from (2125, 1745) to (2140, 1760), still inside the control room and clear of the furniture drawn near the former position. Recalculated both incident same-floor edge weights using the existing factor (.9/.0706)/40. The checker no longer reports the G042 to RW_0696 WALL. Repeatable change: tools/I_control_room.py. All keys and IDs retained.

After: CORE_G WALL 31, CUT 12, FAR 2, with no reported SCALE, ALONE, STACK, or OFF; CORE_P WALL 14 and no reported CUT, SCALE, ALONE, STACK, or OFF. The island is still unreachable and the Garden and Plaza plans do not prove its stair landing. A floor plan that identifies the stair or site verification is needed before a usable connection can be made. I_V2_DONE.txt remains unwritten: neither a verified connection nor proof that no route exists has been established.

## 2026-12-10 — CORE_G continued: additional stair investigation

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2, no reported SCALE, ALONE, STACK or OFF; CORE_P 319 points / 319 edges, WALL 14 and no reported CUT, SCALE, ALONE, STACK or OFF. Ran both requested checkers before and after; no graph data changed.

Additionally inspected the campus site plan and CORE First and Second floor drawings. The campus plan locates CORE by the Library but does not identify the G041/G042 stair or its landing. The upper CORE plans show other stairways but do not identify the control-room shaft. On the Garden plan the detached stair drawing has door swings at its upper landing opening toward undrawn areas; the drawing does not show where those openings lead, or where the stair joins the remaining campus graph. The Plaza drawing also does not establish a corresponding landing for this enclosure. Existing CORE_G_STX2 is connected to CORE_P_STX2 but equating it with STX5 would be an unsupported guess. The checker cannot validate a proposed vertical connection because it does not establish architectural shaft identity.

The island remains unresolved. Need a drawing showing the G041/G042 stair in context on both levels, or site confirmation identifying its landing and access. No I_V2_DONE.txt: these drawings show possible exits, not sufficient proof that there is no route.

## 2026-12-10 — CORE_G continued: drawing inventory

Before and after checkers: CORE_G WALL 31, CUT 12, FAR 2 (482 points, 480 edges); CORE_P WALL 14 (319 points, 319 edges). No reported SCALE, ALONE, STACK or OFF on either floor, and no CUT on CORE_P. No graph edits.

Inventoried all supplied building PDF drawings and searched their extractable text for HOWARD; only the CORE Garden drawing contained it. This text search is not proof that no other drawing depicts the stair, since labels can be vector outlines or absent. Prior visual examination of the CORE Garden, Plaza, First and Second plans, Library Garden and Plaza plans, and site plan has not established a matching landing or path from the detached enclosure. The Garden detail includes a stair and doorways facing blank/undrawn space, so neither an existing access route nor the absence of one can be established from these sheets. The island still has CUT 12. A drawing placing the G041/G042 stair in its surroundings on both levels or site verification identifying where its landing leads is required. No I_V2_DONE.txt was written.

## 2026-12-10 — CORE_G continued: stair provenance

Before and after checker: CORE_G 482 points, 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points, 319 edges, WALL 14. No reported SCALE, ALONE, STACK or OFF, and no CORE_P CUT. No graph edits.

Checked the original CORE shaft construction scripts as additional evidence. `A_CORE_shafts.py` describes its stair matches as provisional and connects CORE_G_STX2 to CORE_P_STX2 by assumed position, while `A_CORE_garden_control_stair.py` independently created STX5 at the detached control-room stair and expressly left it disconnected. Those scripts do not identify a shared shaft, so they cannot support connecting STX5 to STX2 or its Plaza landing. The Garden drawing shows the stair and doors but does not show their destinations; the supplied plans do not resolve the landing. CORE_G remains CUT 12 and I_V2_DONE.txt was not written. An architectural stair/landing identification or site confirmation is needed to proceed without inventing a route.

## 2026-12-10 — CORE_G and CORE_P overlay recheck

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14, CUT 0. Neither checker reported SCALE, ALONE, STACK or OFF. No graph files were changed, so these are also the after counts.

Rechecked both checker overlays. The Garden sheet draws the G041/G042 rooms and their stair as a detached detail; the stair has an upper landing and doors, but their destinations are not drawn in context. The Plaza sheet depicts stairs by the theater and Library terrace, but does not identify either as the landing of this detached stair. The drawings do not establish a walkable connection to the campus graph or establish that none exists. No edge was added and I_V2_DONE.txt was not written: identifying the landing requires a drawing that relates the detail to the other floor or site confirmation. The 12 CUT points remain.

## 2026-12-10 — CORE_G control-room stair recheck and public evidence

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14 and CUT 0. Neither reported SCALE, ALONE, STACK or OFF. Ran both checkers before and after; no graph changes.

Enlarged the Garden control-room detail: G041 opens into G042, which opens to a real stair enclosure. The other stair landing has door openings into areas not depicted on this detail. The Plaza overlay does not identify a matching landing. AUC's public theater description (https://huss.aucegypt.edu/academics/departments/arts/facilities) confirms the theater is near the Plaza but does not locate or identify this stair or the control-room access. That does not justify connecting it to an arbitrary Plaza stair. No verified route or proof of absence of a route was found; the 12 CUT points remain and I_V2_DONE.txt was not written. A plan identifying the stair landing or site confirmation is needed.

## 2026-12-10 — CORE_G original connection provenance recheck

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14, CUT 0. No SCALE, ALONE, STACK or OFF reported on either. Both checkers were run before and after; no graph data changed.

Checked the original Garden room script and A.md. The original G041/G042 edges to STX2 were provisional; A.md records that they were removed because the separate enclosure is elsewhere on the Garden sheet and their walkable connection was not established. This provenance does not identify the STX5 landing. As recorded above, the stair and its doors are visible but their destinations are not shown in context. No supported connection or proof of no route has been found, so the 12 CUT points remain and I_V2_DONE.txt was not written. A drawing identifying the landing, or site confirmation, is needed.

## 2026-12-10 — CORE_G source-file check

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14, CUT 0. No SCALE, ALONE, STACK or OFF reported. Ran both checkers before and after; no graph edits.

Checked for additional CAD model files in the repository (DWG, DXF, RVT, IFC, DWF): none found. Each of the four supplied CORE floor-plan PDFs has one page, so there are no additional pages in those files to identify the G041/G042 stair landing. Previous examination of the drawings and sources remains inconclusive: the Garden plan shows the stair and doors but not their destinations. No justified joining edge or proof of no route was found. CUT 12 remains; I_V2_DONE.txt was not written. A drawing showing the landing in context or site confirmation is required.

## 2026-12-10 — CORE_G cross-building link check

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14, CUT 0. Neither floor reported SCALE, ALONE, STACK or OFF. Both checkers ran before and after; no graph data changed.

Searched the campus *_links.txt files for all twelve island keys. None was referenced, so the current cross-building link files provide no evidence of a landing or route from the enclosure. The previously examined Garden plan shows a real stair, but does not show where its doors lead; the Plaza and other examined drawings do not establish a matching landing. No supported connection or proof that there is no route was found. CUT 12 remains and I_V2_DONE.txt was not written. A plan identifying the landing or site confirmation is required.
## 2026-12-10 — CORE_G overlay review

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14 and CUT 0. Neither checker reported SCALE, ALONE, STACK or OFF. Both checkers were run before and after; no graph data changed.

Reviewed the Garden checker overlay and the prior plan investigations. G041 and G042 are in a detached drawing with a stair, whose doors open toward areas not shown in context. The supplied Plaza drawing has not identified the other landing. No connection can be established from the depicted geometry, and the missing context does not prove that no physical route exists. No speculative edge or completion marker was written. A drawing identifying the landing or site confirmation is needed; the twelve CUT points remain.

## 2026-12-10 — CORE_G landing investigation continued

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14, CUT 0. Neither checker reported SCALE, ALONE, STACK or OFF. No graph data changed.

Reviewed the Plaza checker overlay and searched for public information identifying the Howard Theatre control-room stair. The Plaza drawing has stairs by the east offices and Library terrace but does not identify either as the detached Garden enclosure's stair. AUC's facilities page describes the theater as near the Plaza but does not identify this landing. The Garden detail shows stair doors leading into areas not drawn in context. There is insufficient evidence to connect a particular landing, and insufficient evidence to conclude that no physical access exists. The 12 CUT points remain; no completion marker was written. A plan relating the stair to its landing or site confirmation is required.

## 2026-12-10 — CORE_G stair reference search

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14 and CUT 0. Neither checker reported SCALE, ALONE, STACK or OFF. No graph files changed.

Searched project data, notes and tools for the room and stair identifiers and control-room descriptions. The original CORE notes confirm that the old long links to STX2 were removed as unsupported and do not identify the other landing. Other hits concern different buildings or repeat the incomplete CORE inventory. The Garden plan shows the enclosure and stair but leaves the destinations beyond its doors undrawn. A matching landing or verified access route is still needed; no connection or completion marker was fabricated, and all 12 CUT points remain.

## 2026-12-10 — CORE_G follow-up

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14, CUT 0. Neither checker reported SCALE, ALONE, STACK or OFF. No graph files changed.

Checked the supplied map directory for recently modified files; none had a modification date after the start of 2026-12-10. This timestamp check alone does not establish the provenance or completeness of the drawings. The prior review remains unresolved: the Garden drawing depicts the stair enclosure but does not identify where its doors lead, and the Plaza drawing has no identified matching landing. A plan connecting the enclosure to its landing, or on-site confirmation, is needed. No completion marker was written.

## 2026-12-10 — CORE_G follow-up check

Before and after: CORE_G 482 points / 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points / 319 edges, WALL 14 and CUT 0. Neither checker reported SCALE, ALONE, STACK or OFF. No graph changes were made. The CORE graph files have modification times earlier than the preceding note; timestamps alone do not prove contents unchanged, but the checker counts match.

The previously inspected Garden plan shows the control-room stair enclosure without its doors' destinations; the Plaza landing remains unidentified. No new evidence establishing a walkable connection or proving no physical access was supplied. The twelve CUT points remain and no completion marker was written. A drawing connecting the stair to its landing or site confirmation is required.

## 2026-12-10 — CORE_G current check

Before and after: CORE_G 482 points, 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points, 319 edges, WALL 14 and CUT 0. Neither floor reported SCALE, ALONE, STACK or OFF. No graph data was changed, so the initial checker counts are also the after counts.

Reviewed the current CORE_G checker overlay alongside the earlier Garden and Plaza plan investigations. G041 and G042 are shown in a detached detail with a stair enclosure; the doors at the stair lead toward areas whose destinations are not drawn. The Plaza plan has no identified matching landing. The drawings do not establish a walkable connection to the campus graph or prove that no physical access exists. The 12 points therefore remain disconnected. No completion marker was written; a plan showing the landing in context or on-site identification is needed.

## 2026-12-10 — CORE_G landing comparison

Ran both requested checkers before and after review. CORE_G remained 482 points, 480 edges, WALL 31, CUT 12 and FAR 2. CORE_P remained 319 points, 319 edges, WALL 14 and CUT 0. Neither reported SCALE, ALONE, STACK or OFF. No graph changes were made.

Compared the current Plaza overlay with the prior Garden detail: Plaza shows a stair beside the east offices and a separate stair at the Library terrace, but neither drawing identifies either as the G041/G042 enclosure stair. The Garden detail shows doors and a stair without their destinations in context. A page-position or visual-similarity match alone does not establish a walkable route. The island remains disconnected, and there is insufficient evidence to claim no physical route exists. No I_V2_DONE.txt was written. A drawing identifying the stair landing or an on-site identification is needed.

## 2026-12-10 — CORE_G stair detail and Library plans

Before and after checker runs: CORE_G 482 points, 480 edges, WALL 31, CUT 12, FAR 2; CORE_P 319 points, 319 edges, WALL 14, CUT 0. Neither reported SCALE, ALONE, STACK or OFF. No graph data changed.

Rendered an enlarged crop directly from the Garden PDF and reviewed the Library Garden and Plaza plan images. The detail shows the dimmer room opening into the control room and that room opening onto a stair enclosure; the upper stair landing has doors opening toward areas not drawn in context. The detail refers to Plaza floor plan 02.2.01 for door types, but that note does not identify a landing. The Library drawings show multiple stairs without identifying one as this control-room shaft. No supported campus connection or proof that no physical route exists was found. CUT 12 remains and I_V2_DONE.txt was not written. A plan identifying the landing or on-site confirmation is still required.
