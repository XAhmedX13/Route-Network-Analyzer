# H room extraction

## RESID_P — plaza inventory and additions complete

The room survey used the plaza PDF's PyMuPDF text layer and zoomed plan crops. Numbers in the `R.NO.` balloons are used below. The smaller `P-xxx` description tags repeat across clusters, and some bathroom description tags are outside the room with a leader pointing back to it.

### Plan inventory and existing coverage

| Plan area | Rooms and destinations on the plan | Coverage before this pass |
| --- | --- | --- |
| C1–C7, C9 and C13, suite PA | PA1 living room, PA2/PA4/PA5/PA7 bedrooms, PA3/PA6 bathrooms and PA8 kitchenette. | All eight per cluster had room keys. |
| C1–C7, C9 and C13, suite PB | PB1 kitchenette, PB2 living room, PB3/PB5/PB6/PB8 bedrooms and PB4/PB7 bathrooms. | All eight per cluster had room keys. Some kitchenette points sit in the open-plan living area. |
| C10 and C14, suite PB | PB1 living room, PB2/PB4/PB5/PB7 bedrooms, PB3/PB6 bathrooms and PB8 kitchenette. | Existing points covered PB1, PB2, PB4, PB6 and PB7. Added PB3, PB5 and PB8 in each cluster. Corrected the copied bedroom labels for PB2 and PB4. |
| C15, suite PB | PB1 living room, PB3/PB5/PB6/PB8 bedrooms, PB4/PB7 bathrooms and PB9 kitchenette. | The living room and bedrooms had points. The two bathroom points were outside their room footprints. Moved those points and added PB9. |
| C1–C7, C9–C10 and C13–C15, suite PC and shared rooms | PC1/PC2/PC3 double bedrooms, PC4 bathroom, P001 group study, P002/P003/P004 electrical or stair-side service space, housekeeping storage, and lounge/kitchenette. Two stair locations per cluster. C7, C10 and C14 mark the lounge P002 and electrical space P004. C9 marks the electrical space P003 and housekeeping P002. | The rooms and stairs had graph keys. The C9 and C15 P004 lounge points were outside the detached lounges. Moved them to the walkable side of the lounge/kitchenette entrance. The legacy service and stair routes remain a Phase 1 issue. |
| C8, administration | P001 men's washroom, P002 men's laundry, P003 furniture store, P004 men's trunk store, P005 housekeeper, P006 trash/recycling, P007 standby room, P008 kitchenette, P009 storage workroom, P010 conference room, P011 administration entry, P012 student housing affairs coordinator, P013 director office, P014/P015 building service offices, P017 reception, P019 toilet, a separate P017 entry tower, a lift, and the interior, laundry-side and arcade stairs. | Administration rooms through P019 had points, including reception. The separate tower, lift and three stair landings were missing. |
| C11, study and service wing | P002 reception, P003 computer room, P004/P005/P006 group study, P007 storage, P008 women's toilet, P009 men's toilet, P010 housekeeper office, P011 store, P012 electrical panels, P012A FCR, P013 women's trunk store, P014 women's laundry, P015 custodial store, P016 custodial lockers and the wing stair. | Existing room keys covered P002–P006 and P008–P016 apart from P012A. Added P007 storage and the stair landing. |
| C12, rotated residence | PA1/PA2/PA4 residence rooms and PA5 toilet. PB1/PB2 residence rooms, PB3 kitchen and PB4 toilet. PC1/PC2/PC3/PC4/PC5/PC7 residence rooms and PC6 toilet. PD1/PD2/PD5 residence rooms, PD3 kitchen and PD4 toilet. The plan supplies room numbers only for most of these spaces. Two opposing exterior stairs serve the four entries. | All 20 rooms and the stair approaches already had keys. |
| Detached and arcade rooms | Near C2, P017 women's computer room. Near C6, P018 women's washroom lobby and P018A women's washroom. Near C9, P019 men's computer room and P020 P.C.R. In the central arcade, P001 Commons Shared Space and P021 counter-equipped service room, with only a number printed for P021. | No graph points in these seven spaces. The P.C.R. branches from the marked entry area of the men's computer pavilion. The washroom lobby is a named HALLWAY on the route to P018A. |

### Added room and landing keys

| Key | Label |
| --- | --- |
| `RESID_P_P007_C11` | `Storage_P007_C11` |
| `RESID_P_COMMONS_P001` | `Commons_Shared_Space_P001` |
| `RESID_P_COMMONS_P021` | `Service_Room_P021` |
| `RESID_P_WCOMP_P017` | `Womens_Computer_Room_P017` |
| `RESID_P_MCOMP_P019` | `Mens_Computer_Room_P019` |
| `RESID_P_MCOMP_P020` | `PCR_P020` |
| `RESID_P_H_WASH_P018` | `Womens_Washroom_Lobby_P018` |
| `RESID_P_WASH_P018A` | `Womens_Washroom_P018A` |
| `RESID_P_TOWER_P017` | `Entry_Tower_P017` |
| `RESID_P_LIFT_C8` | `Elevator_Residence_Admin` |
| `RESID_P_STAIR_C8` | `Stairs_Residence_Admin_Interior` |
| `RESID_P_STAIR_C8_LAUNDRY` | `Stairs_Residence_Admin_Laundry` |
| `RESID_P_STAIR_C8_ARCADE` | `Stairs_Residence_Admin_Arcade` |
| `RESID_P_STAIR_C11` | `Stairs_Residence_Study_Wing` |
| `RESID_P_P012_C10` | `Kitchenette_PB8_P012_C10` |
| `RESID_P_P014_C10` | `Bathroom_PB3_P014_C10` |
| `RESID_P_P016_C10` | `Bedroom_PB5_P016_C10` |
| `RESID_P_ROOM_PB3_C14` | `Bathroom_PB3_Cluster_14` |
| `RESID_P_ROOM_PB5_C14` | `Bedroom_PB5_Cluster_14` |
| `RESID_P_ROOM_PB8_C14` | `Kitchenette_PB8_Cluster_14` |
| `RESID_P_ROOM_PB9_C15` | `Kitchenette_PB9_Cluster_15` |

Preserved and moved `RESID_P_P004_C9` (`Lounge_P004_Cluster_9`), `RESID_P_P004_C15` (`Lounge_P004_Cluster_15`), `RESID_P_PB4_C15` (`Bathroom_PB4_Cluster_15`) and `RESID_P_PB7_C15` (`Bathroom_PB7_Cluster_15`). The lounges end in their entrance vestibules because the fitted seating and counters occupy the areas around the printed tags.

### Plan features left out

- C11 P012A FCR has a drawn door facing the electrical panels room P012. The plan shows no direct door from a public corridor, so routing to it would require traversing P012.
- Two separate landscape diamonds marked R.NO. P018 and P019 have no walk-in opening on the plaza plan. The accessible washroom lobby P018 and men's computer room P019 are mapped separately.
- Open courts, the commons outdoor terrace, arcades, general plaza steps, suite-entrance tags and internal lobbies are circulation features. The new routes include corridor and entry points where they use these spaces.
- The new lift and stair destinations have local plaza access. The existing upper-floor data contains no matching keys for these landings, so cross-floor connections are pending upper-floor survey.

### Verification

| Checker | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 2,358 | 2,340 | 235 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 2,467 | 2,449 | 235 | 0 | 0 | 0 | 0 | 0 | 0 |

The before and after checker issue lists match exactly. Opened both checker images and inspected enlarged PDF overlays of the changed routes. `tools/H_add_resid_p.py` preserves existing keys and keeps IDs sequential. It computes lengths from the plaza median of 0.99965 weight units per plan unit and replaces three existing corridor edges with splits at the new branches. A second run made zero changes.

## RESID_P - inner-room follow-up complete

- The remaining room in the plaza inventory was C11 R.NO. P012A, tagged P-010 FCR. Its doorway opens into the already-mapped electrical panels room P012.
- Added `RESID_P_P012A_C11` (`FCR_P012A_C11`) and `RESID_P_D_P012A_C11` (`Door_FCR_P012A_C11`). The route runs from `RESID_P_P012_C11` through the shared doorway into P012A. Shifted the existing P012 point 4.4 plan units within the electrical room to clear the printed tag and recalculated its approach weight. The updated `tools/H_add_resid_p.py` reproduces the change. A second run left both data files byte-for-byte identical.
- The two landscape diamonds marked R.NO. P018 and P019 remain excluded. Neither has a drawn entrance. All plaza rooms with a verified entrance are accounted for.

| Checker | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 2,467 | 2,449 | 235 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 2,469 | 2,451 | 235 | 0 | 0 | 0 | 0 | 0 | 0 |

The checker lists the same flagged edges before and after. Inspected both checker images and an enlarged PDF overlay of the shared doorway.

## RESID_F1 - first-floor inventory and additions complete

Used the PyMuPDF text layer for the smaller description tags and enlarged the plan for the outlined R.NO. tags, especially in C7, C11, C12, C13, C14 and C15. The room numbers below are the R.NO. labels. Suite entrance and outside corridor tags identify circulation points.

### Plan inventory and prior coverage

| Area | Plan rooms and landings | Coverage before this pass |
| --- | --- | --- |
| C1-C7, C9-C10 and C13-C15, suite A | 1A1 living room, 1A2/1A4/1A5/1A7 bedrooms, 1A3/1A6 bathrooms, 1A8 kitchenette. | All eight names per cluster were in the graph. In C7 the copied points were in other suites or outside the actual rooms. Restored correct positions and doorway access for all eight. In C14 corrected 1A2/1A3/1A6/1A7/1A8. |
| C1-C7, C9-C10 and C13-C15, suite B | 1B1 living room, 1B2/1B4/1B5/1B7 bedrooms, 1B3/1B6 bathrooms, 1B8 kitchenette. | All eight names per cluster were in the graph. Corrected all eight room positions in C7 and the 1B3/1B6/1B8 points in C14. |
| C1-C7, C9 and C13-C14, suite C | 1C1/1C2/1C3 double bedrooms, 1C4 single bedroom and 1C5 bathroom. | All five names per cluster were in the graph. Moved C7 1C4 from the adjacent bathroom to its own room. |
| C10 and C15, suite C | 1C1 bathroom, 1C2 single bedroom, 1C3/1C4/1C5 double bedrooms. | All five physical rooms had points. Corrected the copied numbers in the display labels for 1C1, 1C2, 1C4 and 1C5 while preserving the keys and positions. |
| C1-C7, C10 and C13-C14, suite D | 1D1 resident assistant apartment, 1D2 single bedroom, 1D3 bathroom. | All three names per cluster were in the graph. Corrected all three C7 points and the C14 bedroom and bathroom points. The verified door sequence is apartment to bedroom to bathroom in the two corrected suites. |
| C1-C7, C9-C10 and C13-C15, stair cores | ST01 and ST02 at each cluster. | Both already had stair keys in all 12 clusters. |
| C8, administration roof | R.NO. 1001 mechanical room (R-001), R.NO. 1002 elevator machine room (R-002), and the top of the laundry-side stair. | No points. The machine room opens off 1001. The upper stair point is inferred from the laundry stair's footprint on the registered plaza and first-floor plans, at the edge of the first-floor roof deck. |
| C11, study wing upper level | In each of suites 1A and 1B, room 1 is the living room, 2 kitchenette, 3 bathroom, 4 and 5 bedrooms, 6 dressing room, and 7 bathroom. Also ST01 at the shared stair and two furnished open terraces. | No first-floor room or stair points. Added both suites and the landing, connecting the latter to the existing plaza stair in the same core. |
| C12, rotated residence | Suites 1A, 1B, 1C and 1D each have room 1 living/dining, room 2 kitchenette and room 3 toilet. ST01 west and ST02 east serve the four entries. | All 12 rooms and four provisional suite stair points existed. Added the two numbered common stair landings along the drawn stair flights. |

### New room and landing keys

| Key | Label |
| --- | --- |
| `RESID_F1_ST01_C11` | `Stairs_ST01_Study_Wing` |
| `RESID_F1_1A1_C11` | `Living_Room_1A1_C11` |
| `RESID_F1_1A2_C11` | `Kitchenette_1A2_C11` |
| `RESID_F1_1A3_C11` | `Bathroom_1A3_C11` |
| `RESID_F1_1A4_C11` | `Bedroom_1A4_C11` |
| `RESID_F1_1A5_C11` | `Bedroom_1A5_C11` |
| `RESID_F1_1A6_C11` | `Dressing_Room_1A6_C11` |
| `RESID_F1_1A7_C11` | `Bathroom_1A7_C11` |
| `RESID_F1_1B1_C11` | `Living_Room_1B1_C11` |
| `RESID_F1_1B2_C11` | `Kitchenette_1B2_C11` |
| `RESID_F1_1B3_C11` | `Bathroom_1B3_C11` |
| `RESID_F1_1B4_C11` | `Bedroom_1B4_C11` |
| `RESID_F1_1B5_C11` | `Bedroom_1B5_C11` |
| `RESID_F1_1B6_C11` | `Dressing_Room_1B6_C11` |
| `RESID_F1_1B7_C11` | `Bathroom_1B7_C11` |
| `RESID_F1_STAIR_C8_LAUNDRY` | `Stairs_Residence_Admin_Roof` |
| `RESID_F1_1001_C8` | `Mechanical_Room_1001` |
| `RESID_F1_1002_C8` | `Elevator_Machine_Room_1002` |
| `RESID_F1_ROOM_1A4_C7` | `Bedroom_1A4_C7` |
| `RESID_F1_ROOM_1A5_C7` | `Bedroom_1A5_C7` |
| `RESID_F1_ST01_C12` | `Stairs_ST01_Cluster_12` |
| `RESID_F1_ST02_C12` | `Stairs_ST02_Cluster_12` |

Corrected 28 existing room positions while retaining their keys. In C7 the corrected existing keys cover 1A1/1A2/1A3/1A6/1A7/1A8, 1B1-1B8, 1C4 and 1D1-1D3. In C14 they cover 1A2/1A3/1A6/1A7/1A8, 1B3/1B6/1B8 and 1D2/1D3. The copied C7 1A4 and 1A5 endpoints on flagged edges are still present. The two new room keys identify their surveyed locations.

### Plan features left out

- The C9 and C15 drawings show roof voids at the offsets used for copied 1D1, 1D2 and 1D3 keys. The first-floor plan shows no apartment or entry there, so no destinations were added there.
- The Commons roof, detached pavilion roofs, C8 entrance tower roof and the C11 center void above ST01 have no indoor room entrance at this level. The two open C11 terraces are exterior seating areas.
- There are no pending indoor rooms or named stair landings from this floor's inventory.

### Verification

| Checker | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 2,439 | 2,423 | 279 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 2,565 | 2,547 | 279 | 0 | 0 | 0 | 0 | 0 | 0 |

The issue lists match exactly. Opened both checker images and reviewed enlarged PDF overlays of the changed routes. `tools/H_add_resid_f1.py` uses the first-floor median scale of 0.99937 weight units per plan unit, splits three existing corridor edges, and uses the established rise weight of 113 for the two new plaza stair links. Verified that all prior keys and sequential IDs were preserved and a second script run made zero changes.

## RESID_F2 - second-floor inventory and additions complete

Used the second-floor PDF's PyMuPDF word layer and enlarged plan crops to match the printed room names, R.NO. balloons, footprint and door swings. The inventory accounts for 178 rooms and 28 stair landings. The baseline had 172 room and bathroom keys and all 28 stair landings. Some copied keys used a different suite number or placed the pin outside its intended room.

### Plan inventory and prior coverage

| Area | Rooms and landings shown | Coverage before this pass |
| --- | --- | --- |
| C1–C6, C9 and C13, suite 2A | 2A1 living room, 2A2 kitchenette, 2A3/2A5/2A7/2A8 suite bedrooms, 2A4/2A6 bathrooms. The repeating description tags are 2-001 living, 2-002 kitchenette, 2-003/2-004/2-007/2-009 bedrooms, 2-005/2-008 bathrooms and 2-006 terrace. | All eight room numbers had keys per cluster. Corrected 2A4 in C2, C4, C5, C6 and C13, 2A6 in C4, C5, C6 and C13, 2A5 in C5 and C13, 2A8 in C5 and C13, 2A2 in C5 and C13 and 2A3 in C13. |
| C1–C6, C9 and C13, suite 2B | 2B1/2B2/2B3 double bedrooms, 2B4 single bedroom, 2B5 bathroom. Description tags 2-012/2-013/2-015 identify the doubles, 2-016 the single and 2-017 the bath. | All five had points in each cluster. |
| C7 | Northwest suite 2A has 2A1/2A2/2A3 double bedrooms, 2A4 single bedroom and 2A5 bathroom. Southeast suite 2B has 2B1 living room, 2B2 kitchenette, 2B3/2B4/2B6/2B8 suite bedrooms and 2B5/2B7 bathrooms. | Thirteen copied keys used the opposite suite letters. Corrected eleven labels in place and rebuilt the kitchenette and 2B7 bathroom approaches. |
| C10 and C15 | Suite 2A has 2A1 kitchenette, 2A2 living room, 2A3/2A4/2A6/2A8 suite bedrooms and 2A5/2A7 bathrooms. Suite 2B has 2B1/2B2/2B3 double bedrooms, 2B4 single bedroom and 2B5 bathroom. | Thirteen copied destinations per cluster. Relocated or supplied replacement endpoints for all thirteen per cluster using the western-wing plan. |
| C14 | North suite 2B has 2B2 living room, 2B9 kitchenette, 2B3/2B4/2B6/2B8 suite bedrooms and 2B5/2B7 bathrooms. South suite 2A has 2A1 bathroom, 2A2 single bedroom and 2A3/2A4/2A5 double bedrooms. | Thirteen copied destinations used the opposite suite letters. Rebuilt the approaches and applied the printed room numbers. |
| C12 | 2A1 and 2A3 service rooms, 2A2 living/dining and 2A4 bathroom. 2B1 service room, 2B2 living/dining and two separate rooms marked 2B, one bathroom and one service room. 2C1 and 2C3 service rooms, 2C2 bedroom/living and 2C4 bathroom. 2D1 and 2D3 service rooms, 2D2 bedroom/living and 2D4 bathroom. | All sixteen had keys. Moved the 2C3 service room and 2C4 bathroom pins through their surveyed doorways. |
| C9 and C15, resident assistant apartments | Each apartment has R.NO. 2C1 bedroom/living, 2C2 bathroom and 2C3 dressing room. The 2C entry serves all three. The smaller plan tags identify 2-019 bedroom/living, 2-020 room entry, 2-021 dressing and 2-022 bathroom. | No room keys in either apartment. Added all six with routes through the two gallery approaches. The bathroom and dressing routes branch from the apartment interiors. |
| Stairs | ST01 and ST02 in each of C1–C7, C9, C10 and C13–C15, plus the four C12 stair landings. | All 28 were already present. The existing cross-floor edges were preserved. |

### Added room keys

| Key | Label |
| --- | --- |
| `RESID_F2_2C1_C9` | `Resident_Assistant_Bedroom_Living_2C1_Cluster_9` |
| `RESID_F2_2C2_C9` | `Bathroom_2C2_Cluster_9` |
| `RESID_F2_2C3_C9` | `Dressing_Room_2C3_Cluster_9` |
| `RESID_F2_2C1_C15` | `Resident_Assistant_Bedroom_Living_2C1_Cluster_15` |
| `RESID_F2_2C2_C15` | `Bathroom_2C2_Cluster_15` |
| `RESID_F2_2C3_C15` | `Dressing_Room_2C3_Cluster_15` |
| `RESID_F2_ROOM_2A6_C6` | `Bathroom_2A6_Cluster_6` |
| `RESID_F2_ROOM_2A5_C13` | `Bedroom_2A5_Cluster_13` |
| `RESID_F2_ROOM_2A8_C13` | `Bedroom_2A8_Cluster_13` |
| `RESID_F2_ROOM_2A3_C10` | `Bedroom_2A3_Cluster_10` |
| `RESID_F2_ROOM_2A6_C10` | `Bedroom_2A6_Cluster_10` |
| `RESID_F2_ROOM_2A8_C10` | `Bedroom_2A8_Cluster_10` |
| `RESID_F2_ROOM_2A4_C15` | `Bedroom_2A4_Cluster_15` |
| `RESID_F2_ROOM_2A6_C15` | `Bedroom_2A6_Cluster_15` |
| `RESID_F2_ROOM_2B3_C14` | `Bedroom_2B3_Cluster_14` |
| `RESID_F2_ROOM_2B7_C14` | `Bathroom_2B7_Cluster_14` |
| `RESID_F2_ROOM_2A1_C14` | `Bathroom_2A1_Cluster_14` |
| `RESID_F2_ROOM_2A3_C14` | `Bedroom_Double_2A3_Cluster_14` |
| `RESID_F2_ROOM_2A4_C14` | `Bedroom_Double_2A4_Cluster_14` |

Six are the previously absent assistant-apartment rooms. Thirteen provide correct destinations for existing pins whose former terminal edges carry Phase 1 WALL flags. Their original keys stay in the graph as HALLWAY endpoints so the existing flags stay visible and the room labels resolve to the surveyed positions. Moved 46 existing destinations and corrected 11 labels in place. Added four splits at existing corridor edges.

### Plan features left out

- The twelve open suite terraces appear as 2-006 or as furnished outdoor areas by the suite lobbies. The open C12 terraces are exterior plan areas as well.
- The sheet shows roof areas over C8, C11, the Commons and the detached plaza pavilions. No indoor rooms with entrances appear on those roof footprints at this level. Tags 2A, 2B and 2C at suite or apartment entries label circulation spaces.
- No pending indoor rooms or named stair landings remain from this floor's inventory.

### Verification

| Checker | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 1,206 | 1,190 | 109 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 1,419 | 1,403 | 109 | 0 | 0 | 0 | 0 | 0 | 0 |

The checker issue lists match exactly. Opened both checker images and inspected enlarged overlays at the surveyed doorways. The script `tools/H_add_resid_f2.py` computed weights at the second-floor scale of 0.99917 weight units per plan unit. Verified sequential IDs, preservation of every existing key, unchanged other-floor locations and cross-floor edges, and byte-for-byte repeatability on a second script run.
