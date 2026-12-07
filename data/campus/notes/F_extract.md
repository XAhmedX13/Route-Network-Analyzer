## JAMEEL_P — Phase 2 inventory complete

**Plan.** Page 1 of `JAMEEL-PLAZA-Layout1.pdf`. PyMuPDF's word layer exposed only fragments of the classroom tags. The rendered vector tags yielded 110 distinct R.NO. numbers. The sheet also shows dashed P-### stamps, many of which use a second number for a room or identify circulation. I compared the stamps, room boundaries, furniture and door swings against the existing points. Names below use the existing labels where the plan provides only a number.

### Numbered rooms on the plan

| Name | R.NO. tags | Status |
| --- | --- | --- |
| Classroom | CP01–CP06, CP10–CP15, P086, P087, P089, P090 | Existing keys. P086 relocated to its classroom. See the P088/P090 discrepancy below. |
| Lecture hall | CP07–CP09 | Existing |
| Main office | P079 | Existing |
| Meeting room | P037, P063, P085, P095 | Existing |
| Office | P001, P015, P021, P022, P025, P026, P027, P029, P031, P032, P034, P035, P041, P067, P069, P070, P071, P072, P073, P074, P076, P078, P094, P097, P100 | Existing |
| Office | P050 | Added |
| Restroom | P004, P005, P012, P013, P044, P045, P091, P092 | Existing. P044 and P045 have restroom fixtures and currently carry generic room labels. |
| Room | P002, P003, P009, P010, P011, P014, P016, P017, P018, P019, P020, P023, P024, P028, P030, P033, P036, P038, P039, P040, P042, P043, P046, P047, P048, P049, P051, P052, P053, P054, P055, P056, P057, P058, P059, P060, P061, P062, P064, P065, P066, P068, P075, P077, P080, P081, P082, P083, P084, P093, P096, P099, P101 | Existing |

Other existing destinations include P006 and P102 in the two small rooms off the P-125 vestibule, the five stair points STX1–STX5, and the two elevator points ETX1–ETX2. P088 is a legacy classroom label. Its point is in the classroom stamped R.NO. P090 / P-056, while the existing P090 point is in the classroom stamped R.NO. P086 / P-053. I moved P086 and its door key W1413 from the office row to the P086 classroom and connected it through the P-054 hall. The existing P088/P090 assignments still need a separate routing review. The south doorway of the P090 classroom opens into the fixture area between classrooms, and the sheet did not establish a clear onward path from there to a shared corridor.

### Added destinations

| Key | Label | Plan location |
| --- | --- | --- |
| `JAMEEL_P_P050` | `Office_P050` | R.NO. P050 off the lower office corridor |
| `JAMEEL_P_ALT028` | `Room_P-028` | Dashed P-028, north of R.NO. P015 |
| `JAMEEL_P_ALT132` | `Room_P-132` | Dashed P-132, south of the octagonal lobby |
| `JAMEEL_P_ALT133` | `Lobby_P-133` | Dashed P-133, west of the octagonal lobby |
| `JAMEEL_P_ALT134` | `Room_P-134` | Dashed P-134, off the north side of the P-133 lobby walkway |
| `JAMEEL_P_STX6` | `Stairs_West_Landing` | Untagged stair landing beside the P-054 hall |
| `JAMEEL_P_STX7` | `Stairs_Central_Landing` | Untagged stair landing beside P-123 and P-074 |

Each addition has a doorway and corridor approach. The approach to P-134 follows the walkway around the circular fixture in P-133. The west stair and P086 approach follows the exterior side of the west annex from an existing exterior graph segment to the outward-swinging door. The annex perimeter and door appear on this sheet. The exterior paving is unspecified. STX6 and STX7 currently represent plaza landings. Neither has a verified matching point in the neighboring-floor graph for a vertical edge.

### Other stamps and spaces

- Dashed P-007 and P-008 are CP11 and CP10. Dashed P-098 is P052. Those stamps refer to existing destinations. No separate R.NO. P007, P008 or P098 was found.
- Dashed P-054, P-064, P-103, P-122 and P-125 label the west hall, classroom vestibule, octagonal lobby, open central hall with seating and service vestibule, respectively. The dashed P-057/P-058 area is part of the west restroom approaches. P-126 sits by an interior partition at the P038/P040/P099 suite. The smaller furnished enclosure there opens inside the suite.
- Dashed P-019 marks the courtyard area drawn with a diagonal X. P-131 marks a narrow perimeter enclosure by CP04. The sheet shows no verified pedestrian doorway into either space. The square shaft north of P-134 and the fixture area between west classrooms also lack a verified independent route from a shared corridor. These features were left out of the destination graph.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 682 | 685 | 41 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 713 | 716 | 41 | 0 | 0 | 0 | 0 | 0 | 0 |

Used `PYTHONPATH=tools/.pylib` with `python tools/check_paths.py JAMEEL_P --png --max 300` and inspected the before and after overlays and the new doorway branches at higher zoom. The 41 WALL findings match edge for edge. With those 41 edges excluded from the graph, the new destinations and P086 lose their campus connection, so end-to-end campus walkability still depends on the Phase 1 work. Verified sequential IDs, unique keys, existing and inter-floor edges outside JAMEEL_P, the 2.6 scale on added and updated segments, and a byte-identical second run of `tools/F_add_jameel_p.py`.

## JAMEEL_F1 — Phase 2 inventory complete

Page 1 of `JAMEEL-FIRST-Layout1.pdf` has zero PyMuPDF words. Zoomed renders yielded 98 R.NO. tags and a second set of dashed 1-### stamps. All 98 R.NO. tags had keys before this pass. The table uses existing room names where the sheet gives only a number, with the restroom fixtures identifying 1034 and 1036.

| Name | R.NO. tags with existing keys |
| --- | --- |
| Classroom | 1053, 1054, 1055, 1063, 1065, 1067, 1094, C105–C108, C110–C115 |
| Lecture hall | C101–C104, C109 |
| Meeting room | 1027 |
| Office | 1008, 1010–1026, 1028–1033, 1035, 1064, 1090, 1092 |
| Restroom | 1006, 1007, 1034, 1036, 1056, 1058, 1073, 1074 |
| Room | 1002–1005, 1009, 1037–1052, 1057, 1059, 1060, 1066, 1068–1072, 1075–1080, 1083, 1091 |
| Study room | 1061 |

The existing graph also had classroom 1062, legacy room keys 1082 and 1093, stairs STX1–STX5 and elevators ETX1–ETX2. The legacy 1093 point lies inside the room tagged 1083. The existing 1083 key lies in 1092 on a baseline WALL branch, which remains part of the Phase 1 findings.

### Added destinations

| Key | Label | Location and access |
| --- | --- | --- |
| `JAMEEL_F1_ALT069` | `Lobby_1-069` | Seating gallery at the octagonal opening, entered through its west doorway from 1-117 |
| `JAMEEL_F1_ALT116` | `Elevator_Lobby_1-116` | West lift vestibule, entered through its south doorway from 1-117 |
| `JAMEEL_F1_ETX3` | `Elevator_West` | Cab shown by the nested shaft outline and threshold, with its door connected to the 1-116 lobby point |
| `JAMEEL_F1_STX6` | `Stairs_West_Landing` | West classroom landing, connected through its door to the local hall and to the matching plaza stair |
| `JAMEEL_F1_STX7` | `Stairs_Central_Landing` | Central landing, entered from hall 1-056 and connected to the matching plaza stair |

Moved the existing 1034, 1035, 1036, 1075, 1076, 1079, 1080, C105 and C106 endpoints into their tagged rooms and routed them through their actual doorways. Corrected the 1054 doorway so its first-floor approach uses the hall served by STX6. The two new stair links use the existing plaza-to-first-floor convention of weight 113 and accessibility 0. ETX3 is a first-floor destination pending a verified matching elevator key on another floor.

### Spaces left out

- **1-008** beside 1067 and the east stairs, and **1-013** beside 1063 and 1078, are enclosed on the sheet without a drawn entrance.
- The outlined shafts north of 1091 and beside the east stair, the areas marked with a diagonal X, and the closed rectangles in the west classroom hall have no drawn pedestrian entrance.
- Dashed stamps such as 1-012 within 1078, 1-027 within 1002 and 1-026 within 1079 identify space already represented. 1-045, 1-056, 1-071 and 1-117 identify circulation.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 746 | 748 | 75 | 0 | 0 | 0 | 1 | 0 | 0 |
| After | 779 | 780 | 75 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py JAMEEL_F1 --png --max 300` before and after and inspected both overlays and the doorway crops. The same 75 WALL findings remain. Moving 1034 into its restroom cleared the stack with 1031. Verified existing keys, sequential IDs, the floor scale of 2.6 on changed and added segments, and a byte-identical second run of `tools/F_add_jameel_f1.py`.

## JAMEEL_F2 — Phase 2 inventory complete

Page 1 of `JAMEEL-SECOND-Layout1.pdf` yielded 13 PyMuPDF words, all dimensions or fixture annotations. The room numbers and room-use lettering are vector outlines. Zoomed renders and separated vector lettering yielded 155 R.NO. stamps for 154 rooms. The same kitchenette has two overlaid 2054 stamps. The west and east rooms both carry 2117, and the graph already distinguishes the eastern room with key suffix `2117_E`. Of the numbered rooms, only associate dean's office 2119 lacked a key.

### Numbered rooms on the plan

The names combine the readable room-use lettering with the graph labels. Generic names are retained where the sheet gives only a number or where a printed use shares a footprint with another label. All rows below were present before this pass except 2119.

| Name | R.NO. tags |
| --- | --- |
| Classroom / lab | 2133, 2134 (news lab), 2157 (shared drop-in lab) |
| Computer lab | 2004 |
| Electrical room | 2052, 2128 |
| Elevator lobby | 2112 |
| FCR room | 2039 |
| Janitor room | 2131 |
| Kitchenette | 2054, 2111 |
| Kitchen | 2124 |
| Lab | 2043, 2045, 2047 |
| Main office | 2135 |
| Meeting room | 2027, 2053, 2110, 2126 (graphics lab on the plan), 2127, 2158 |
| Office | 2001–2003, 2006–2016, 2018–2026, 2028, 2029, 2031, 2032, 2040–2042, 2044, 2046, 2048–2051, 2056–2058, 2060, 2062, 2064, 2066, 2068, 2070, 2072, 2073, 2075, 2077–2098, 2103–2109, 2113, 2114, 2117 east, 2136, 2140, 2143–2148, 2151–2153, 2159, 2160 |
| Associate dean's office | 2119 (added) |
| Dean's office | 2120 |
| Custodian / service room | 2123 |
| Reception | 2118 |
| Restroom | 2035, 2036, 2061, 2063, 2099, 2101, 2129, 2130 |
| Room | 2005, 2034, 2037, 2038, 2059, 2065, 2067, 2069, 2071, 2074, 2076, 2100, 2102, 2115, 2117 west, 2125, 2141, 2142, 2150, 2161 |
| Storage / file room | 2030, 2033, 2055, 2116, 2121 |
| Trash room | 2132 |
| Workroom | 2122 |

The graph already represented the unnumbered furnished rooms keyed 2155 and 2156, stairs STX1–STX5, and elevators ETX1–ETX2. Terrace G is the west stair landing enclosure. Other terrace lettering shares space with existing numbered or legacy destinations, including H at 2156, I at 2150, J at 2151, N at 2141, O at 2140 and P at 2144. The open seating bay south of 2127 is part of the meeting suite, with a wide opening to its table area. The reception furniture near 2119 stands in the common hall.

### Added destinations

| Key | Label | Location and access |
| --- | --- | --- |
| `JAMEEL_F2_2119` | `Office_Associate_Dean_2119` | Office doorway off the northeast hall |
| `JAMEEL_F2_TERRACE_A` | `Terrace_A` | Gallery with octagonal opening, west doorway |
| `JAMEEL_F2_TERRACE_B` | `Terrace_B` | West seating terrace, double door by STX6 |
| `JAMEEL_F2_TERRACE_K` | `Terrace_K` | Small terrace above the east stair landing, west door |
| `JAMEEL_F2_TERRACE_L` | `Terrace_L` | Terrace above office 2119, separate door off the northeast hall |
| `JAMEEL_F2_TERRACE_M` | `Terrace_M` | Long gallery along the atrium, north double door |
| `JAMEEL_F2_STX6` | `Stairs_West_Landing_Terrace_G` | West stair landing and terrace in one enclosure |
| `JAMEEL_F2_STX7` | `Stairs_Central_Landing` | Central stair landing, north door |
| `JAMEEL_F2_ETX3` | `Elevator_West` | West cab threshold opens into 2112 |
| `JAMEEL_F2_OFFICE_2136_WEST` | `Office_Beside_2136` | Furnished office with a separate door via the vestibule west of 2136 |
| `JAMEEL_F2_TESTING_SOUTH_STAIR` | `Testing_Room_South_Stair` | Testing room reached through 2040 |
| `JAMEEL_F2_LAB_2004_WEST` | `Study_Room_2004_West` | Inner seating room reached through lab 2004 |
| `JAMEEL_F2_LAB_2004_EAST` | `Study_Room_2004_East` | Inner seating room reached through lab 2004 |
| `JAMEEL_F2_TESTING_2043` | `Testing_Room_2043_Inner` | Testing room reached through 2043 |
| `JAMEEL_F2_TESTING_2041` | `Testing_Room_2041_Inner` | Testing room reached through 2041 |

Room 2112 was moved below the cab threshold, into its vestibule. The five inner study and testing rooms connect through their doors to their outer room points. The two stair links to matching first-floor landings use weight 113 and accessibility 0. The west elevator link to the matching first-floor cab uses weight 212 and accessibility 1.

Moved the mislabeled western office-row endpoints into 2060, 2062, 2064, 2066, 2068, 2070, 2072 and 2140. Realigned the existing endpoints for 2033, 2037, 2039, 2040, 2128, 2131, 2132 and 2136, plus the parent room points for 2004, 2041 and 2043 so the nested approaches use clear aisles.

### Spaces left out

Terrace Q is drawn as a closed narrow strip between 2143 and 2103. The unnumbered enclosure above 2123 also has a closed outline. Neither has a drawn doorway. The atrium void and the other shaft rectangles marked with an X have no pedestrian entrance.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 1066 | 1068 | 99 | 0 | 0 | 0 | 1 | 0 | 0 |
| After | 1148 | 1150 | 99 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py JAMEEL_F2 --png --max 300` before and after. Inspected the overlays and doorway crops. The same 99 WALL findings remain. Moving 2062 and 2060 into their own offices cleared the stack. Verified all existing keys, sequential IDs, the 2.6 scale on new and changed same-floor edges, the three inter-floor links and a byte-identical rerun of `tools/F_add_jameel_f2.py`.

## CORE_G — Phase 2 inventory complete

Used page 1 of `CORE BLDG - GARDEN LEVEL-Model.pdf`. PyMuPDF's word layer supplies the room names and L- tags. The 49 R.NO. tags are vector outlines, read from the enlarged plan and checked against the graph. All 49 already had keys. P024's point was in the exit stair passage south of the lecture room, so it now routes through the lecture room's east doors.

### Numbered rooms already in the graph

| Name | R.NO. tags |
| --- | --- |
| IT primary communications room | G001 |
| Men's restroom | G002 |
| Women's restroom | G003 |
| Electrical rooms | G004, G014 (main), G021 (theater) |
| Reception office and workroom | G005, G047 |
| Conference room | G006 |
| Associate vice president's office | G007 |
| File workrooms | G008, G022, G040 |
| Custodian room and storage | G009 (room), G013 (storage) |
| Trash room | G010 |
| Mechanical room | G011 |
| Building and grounds standby room | G012 |
| Vehicle turnaround | G015 |
| Loading dock | G016 |
| Commons | G017 |
| Howard Cafe theater storage | G018, G020 |
| Howard Cafe theater / music art studio | G019 |
| Control rooms | G023, G042 (Howard Cafe) |
| Open office | G024 |
| Kitchenette | G025 |
| Technical support offices | G026, G027 |
| Associate director offices | G028, G034 |
| Administrative assistant offices | G029, G036 |
| Director offices | G030, G035 |
| Computing resources office | G031 |
| Network specialist office | G032 |
| Technician office | G033 |
| Systems application offices | G037, G038 |
| User help office | G039 |
| Howard Cafe dimmer room | G041 |
| Offices | G043–G046, G048 |
| Lecture room | P024 (L-050) |

The graph also contains the elevator marked P0917 (ETX1), the five stair points STX1–STX5, and entrances EN01 (L-009), EN02 (L-021) and EN03 (library connection). The legacy L- tags printed in the numbered rooms refer to the same physical rooms. L-011 and L-049 label corridors. L-042 is the open commons-side landing along the existing circulation route.

### Added destinations

| Key | Label | Access |
| --- | --- | --- |
| `CORE_G_L010` | `Entrance_Lobby_L010` | Garden entry's double doors, reusing the waypoint at the threshold |
| `CORE_G_L028` | `Courtyard_L028` | South double doors and the clear aisle between the furniture groups |
| `CORE_G_L054` | `Elevator_Lobby_L054` | Door off corridor L-011 |
| `CORE_G_L056` | `Service_Foyer_L056` | Door off the south side of the elevator lobby |
| `CORE_G_STX_DOCK` | `Stairs_Loading_Dock` | Open lower threshold at the vehicle turnaround, using the existing dock stair for the level change |

### Spaces left out

- The north twin stair run beside L-009 has no drawn Garden-level opening to the entrance or interior.
- The crossed shaft south of P0917 shows no elevator car. The sheet identifies one elevator.
- L-047 marks the tunnel circulation branch. Its lower dashed doorway is at the construction limit for the separate tunnel contract. It has no confirmed room entrance on this sheet.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 460 | 458 | 32 | 0 | 12 | 0 | 0 | 0 | 2 |
| After | 482 | 480 | 32 | 0 | 12 | 0 | 0 | 0 | 2 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py CORE_G --png --max 300` before and after and inspected both overlays and the doorway crops. The checker findings match exactly. The 12 baseline CUT points are in the G041/G042 theater stair component. STX3 and EN03 account for the two baseline FAR findings. Verified all existing keys, sequential IDs, the 0.32 scale on changed and added same-floor segments, and a byte-identical rerun of `tools/F_add_core_g.py`.

## CORE_P — Phase 2 inventory complete

Used page 1 of `CORE BLDG - PLAZA LEVEL-Model.pdf`. PyMuPDF's word layer supplied the room names and legacy P- numbers. The 26 modern R.NO. tags were read from enlarged vector crops, including two separate P000 tags. The graph already contained 25 of the 26 tagged spaces. P009 was missing.

### Modern room tags already in the graph

| R.NO. | Room | Legacy tag or plan detail |
| --- | --- | --- |
| P000 | Open office and lounge | North of the advising area |
| P000 | Closet | P-025, south of the advising area, key `CORE_P_P000_Closet` |
| P001 | Office | P-026 |
| P002 | Office | P-024 |
| P003 | Office and meeting area | P-023, through the adjoining P005 office |
| P004 | Office | P-021. Moved the original point from the corridor into the office through its north doorway |
| P005 | Office | Adjoins P003 |
| P006, P007 | Offices | East of the courtyard void |
| P008 | Advising area | Advisor 1–10 desks and older P-014–P-019 tags. These are open workstations inside P008 |
| P012 | Men's restroom | P-005 |
| P013 | Women's restroom | P-006. Updated the generic restroom label using the printed plan name |
| P014 | Electrical room | P-007 |
| P015 | Office suite | P-002 |
| P015A | Office | Opens into P015 |
| P016, P017 | Offices | P-004 and P-003 respectively |
| P018, P019 | Offices | P-001 and P-011 respectively |
| P020, P021 | Offices | P-010 and P-009 respectively |
| P022 | Custodian room | P-036 |
| P023 | Trash room | P-037 |
| P024 | Lecture room, 228 seats | P-032 |
| P025 | Food outlet | P-031 |

The graph also had elevator P0917 (ETX1), stairs STX1–STX4, the plaza foyer entrance EN01 and the exterior lecture stair door EN02. P-008, P-020, P-022, P-030 and P-034 label circulation on the sheet. P-027, P-029, P-033 and P-035 had hallway points or paths before the review. They now have destination points.

### Added destinations

| Key | Label | Plan number and access |
| --- | --- | --- |
| `CORE_P_P009` | `Service_Alcove_P009` | Modern P009. The alcove with sink and casework opens south of the elevator lobby. Its threshold connects directly to the lobby |
| `CORE_P_L012` | `Registration_Terminal_L012` | Legacy P-012. Open approach in front of the west-side kiosks |
| `CORE_P_L027` | `Entrance_Lobby_L027` | P-027. Open south threshold from the EN01 foyer approach |
| `CORE_P_L028_N` | `Terrace_North_L028` | North P-028 tag. Open west threshold beside the P000 entrance |
| `CORE_P_L028_E` | `Terrace_East_L028` | East P-028 tag. Door at the east end of P-020, with a walking connection around the terrace to the north |
| `CORE_P_L029` | `Plaza_Foyer_L029` | P-029. Open west threshold beside the foyer seating area |
| `CORE_P_L033` | `Lecture_Lobby_L033` | P-033. Open threshold east of STX4, before the lecture room doors |
| `CORE_P_L035` | `Elevator_Lobby_L035` | P-035. Door off P-034 |
| `CORE_P_STX_NORTH` | `Stairs_North_Plaza` | The paired north stair flights, off the open passage north of P-034 |
| `CORE_P_STX_TERRACE` | `Stairs_East_Terrace` | Exterior stair at the east terrace, approached from its south landing |

### Spaces left out

- The center rectangle labeled “Courtyard Below” is open to the floor below. The plaza plan shows a perimeter barrier and no entry at this level.
- The crossed shaft south of elevator P0917 has no drawn elevator cab or elevator doorway. The nearby opening serves the P009 alcove.
- The library area beyond the expansion joint is identified by reference to the separate library drawings. This sheet shows no room or doorway there.

Every destination with a plaza entrance is accounted for. The two new stair points are reachable plaza landings with `STAIRS 0` edges. Neither has a verified counterpart among the existing points on adjacent levels, so the new routes stop at the landings.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 280 | 279 | 14 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 319 | 319 | 14 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py CORE_P --png --max 300` before and after and inspected both overlays and enlarged plan crops. All 14 checker findings match the baseline exactly. Verified all original keys, sequential IDs, the 0.32 scale on every added or changed edge, the existing inter-floor edges and a byte-identical rerun of `tools/F_add_core_p.py`.

## CORE_F1 — Phase 2 inventory complete

Used page 1 of `CORE BLDG - FIRST FLOOR LEVEL-Model.pdf`. PyMuPDF's word layer supplied the room names and legacy 1- numbers. Enlarged vector crops showed 18 modern R.NO. tags, each with an existing graph key.

### Modern room tags already in the graph

| R.NO. | Room | Legacy tag |
| --- | --- | --- |
| C123 | Classroom | 1-002 |
| 1001 | Men's restroom | 1-003 |
| 1002 | Women's restroom | 1-004 |
| 1003 | Electrical room | 1-005 |
| 1004 | IT primary communications room | 1-008 |
| 1005 | Classroom support room | 1-007 |
| C1122 | Classroom | 1-009 |
| C121 | Classroom | 1-010 |
| C120 | Classroom | 1-011 |
| C119 | Classroom | 1-012 |
| C118 | Classroom | 1-015 |
| C117 | Classroom | 1-016 |
| C116 | Classroom | 1-017 |
| C126 | Classroom | 1-019 |
| C124 | Classroom | 1-021 |
| C125 | Classroom | 1-022 |
| 1006 | Custodian room | 1-023 |
| 1007 | Trash room | 1-025 |

The elevator marked P0917 (ETX1) and west, east and central stairs (STX1–STX3) were already in the graph. The passage tagged 1-006, east corridor 1-014 and west corridor 1-020 are circulation spaces. The marked benches are corridor furniture.

The 1004 location was in the room's north wall. Moved it inside near the tag, reused its original door key at the actual east doorway, and connected it to the west corridor. Added walking points in the east aisle of C116, clearing its FAR finding.

### Added destinations

| Key | Label | Plan number and access |
| --- | --- | --- |
| `CORE_F1_L001` | `Terrace_West_1-001` | West terrace 1-001, through C123's northwest doorway and along the clear aisle inside C123 |
| `CORE_F1_L013` | `Terrace_East_1-013` | East terrace 1-013, through the door at the end of the east corridor |
| `CORE_F1_L024` | `Elevator_Lobby_1-024` | Elevator lobby 1-024, through its north doorway |
| `CORE_F1_SERVICE_SOUTH` | `Service_Alcove_Elevator_Lobby` | Untagged alcove beneath the trash room. Its open east threshold connects directly to the elevator lobby |
| `CORE_F1_STX_TERRACE` | `Stairs_East_Terrace` | Exterior stair east of the terrace, approached from the north landing. Linked to the matching plaza stair `CORE_P_STX_TERRACE` with the existing plaza-to-first stair weight of 113 and accessibility 0 |

### Spaces left out

- The crossed shaft south of elevator P0917 shows no cab or elevator doorway. The long and small crossed spaces west of the service rooms also show no entrance.
- The west and south areas marked “Open to Below” are voids. The area marked “Library Building” beyond the east terrace shows no room or doorway on this sheet.

No rooms with confirmed entrances remain to add on this floor.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 181 | 180 | 4 | 0 | 0 | 0 | 0 | 0 | 1 |
| After | 205 | 204 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py CORE_F1 --png --max 300` before and after and inspected both overlays and the doorway crops. The four WALL findings match the baseline exactly. Verified all keys, sequential IDs, the 0.32 scale on changed same-floor edges, the stair connection, and a byte-identical rerun of `tools/F_add_core_f1.py`.

## CORE_F2 — Phase 2 inventory complete

Used page 1 of `CORE BLDG - SECOND FLOOR LEVEL-Model.pdf`. PyMuPDF's word layer supplied the room names and legacy 2- numbers. Enlarged vector crops showed 17 modern R.NO. tags, each with an existing graph key.

### Modern room tags already in the graph

| R.NO. | Room | Legacy tag |
| --- | --- | --- |
| C208 | Classroom | 2-001 |
| 2001 | Men's restroom | 2-002 |
| 2002 | Women's restroom | 2-003 |
| 2003 | Electrical room | 2-004 |
| 2004 | Classroom support room | 2-006 |
| C207 | Classroom | 2-007 |
| C206 | Classroom | 2-008 |
| C205 | Classroom | 2-009 |
| C204 | Classroom | 2-010 |
| C203 | Classroom | 2-012 |
| C202 | Classroom | 2-013 |
| C201 | Classroom | 2-014 |
| 2007 | Computer service center, including its seating area | 2-016 |
| 2008 | Public access computer lab | 2-018 |
| 2009 | Public access computer lab | 2-019 |
| 2006 | Trash room | 2-021 |
| 2005 | Custodian room | 2-022 |

The elevator marked P0917 (ETX1) and the west, east and central stairs (STX1–STX3) were already in the graph. The west corridors 2-005 and 2-015 and east corridor 2-011 are circulation areas. The marked benches are corridor furniture. Added waypoints in the existing C201 and C202 aisles, clearing both FAR findings.

### Added destination

| Key | Label | Plan number and access |
| --- | --- | --- |
| `CORE_F2_L020` | `Elevator_Lobby_2-020` | Elevator lobby 2-020. The path splits the entrance spur off the east-west corridor, passes through the north doorway, and reaches the open lobby floor beside the tag |

### Spaces left out

- The equipment compartment below trash room 2006 and the adjacent crossed service spaces have no drawn entrance.
- The crossed shaft south of elevator P0917 has no cab or elevator doorway.
- The area west of C208 above the first-floor west terrace and the two spaces along the west corridor are marked “Open to Below.”
- The exterior terrace stair east of the first-floor stairwell has no second-floor landing or doorway on this plan.

No rooms with confirmed entrances remain to add on this floor.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 154 | 153 | 7 | 0 | 0 | 0 | 0 | 0 | 2 |
| After | 163 | 162 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py CORE_F2 --png --max 300` before and after and inspected both overlays and the enlarged plan crops. All seven WALL findings match the baseline exactly. Verified original keys, sequential IDs, the 0.32 scale on changed same-floor edges, the existing inter-floor edges, and a byte-identical rerun of `tools/F_add_core_f2.py`.

## PVA_P — Phase 2 in progress, batch 1

Inventoried page 1 of `PVA BLDG - PLAZA LEVEL-Model.pdf` using the PyMuPDF word layer for the printed legacy P- numbers and room names. Read the modern R.NO. tags from enlarged vector crops. Numbering restarts in different wings, so repeated numbers refer to different rooms. This pass adds 26 rooms and service destinations across the northeast Information Center wing and the eastern edge of the southeast wing. The next pass should continue PVA_P.

### Rooms already in the graph

The table uses the existing keys and labels with the common `PVA_P_` prefix omitted from the keys. These rooms are in the southeast portion of the sheet.

| Existing keys | Rooms in the graph |
| --- | --- |
| P000, P001, P002 | Meeting room, fire alarm room, open office |
| P003, P004, P005, P006, P007 | Offices P003, P004, P006 and P007, file room P005 |
| P008, P009, P010, P011, P012, P013, P014, P015 | Storage, FCR, restroom, janitor, restroom, computer lab, service room, electrical room |
| P015_B, P017, P018, P019, P020, P021, P022, P023 | Electrical room, PCR, restroom, office, restroom, office, office, office. The text layer labels the room at P022 as kitchenette P-067 |
| P016, P014_B, P013_B, P012_B, P011_B, P009_B | Storage, computer lab, computer lab, office, office, storage. The legacy P-054 label at P011_B reads SRC library |
| STX1, STX2, EN01 | Two stair points and the courtyard door |

### Added rooms and service destinations

| Key | Label | Plan tag and access |
| --- | --- | --- |
| `PVA_P_NE_L002` | `Entrance_Foyer_P002` | Legacy P-002, through the north arcade's double doors |
| `PVA_P_NE_P001` | `Open_Office_P001` | R.NO. P001 in the open office and reception area tagged P-006 and P-007 |
| `PVA_P_NE_P002` | `FCR_Room_P002` | P-005, angled doorway off the reception approach |
| `PVA_P_NE_P003` | `Cashier_P003` | P-004, open end of the cashier counter |
| `PVA_P_NE_P006` | `Restroom_P006` | P-014, south off the reception hallway |
| `PVA_P_NE_P007` | `File_Room_P007` | P-010, north off the reception hallway |
| `PVA_P_NE_P008` | `Restroom_P008` | P-015, south off the reception hallway |
| `PVA_P_NE_P010` | `Electrical_Room_P010` | P-023, west of the lower hallway |
| `PVA_P_NE_P015` | `Office_P015` | P-022, east of the lower hallway |
| `PVA_P_NE_P019` | `Office_P019` | P-026, through the opening on the southwest side of the lower corridor |
| `PVA_P_NE_P020` | `Office_P020` | P-027, west of the lower corridor |
| `PVA_P_NE_P021` | `Office_Suite_P021` | Suite reception P-031, east of the lower corridor |
| `PVA_P_NE_P021A` | `Office_P021A` | Southwest office opening into P021 |
| `PVA_P_NE_P021B` | `Office_P021B` | Southeast office opening into P021 |
| `PVA_P_NE_P021C` | `Office_P021C` | Middle east office opening into P021 |
| `PVA_P_NE_P022` | `Office_P022` | P-029, at the south end of the lower corridor |
| `PVA_P_NE_P023` | `Office_P023` | P-028, through the shared doorway from P022 |
| `PVA_P_NE_P024` | `Office_P024` | Northeast office opening into P021 |
| `PVA_P_NE_P025` | `Office_P025` | Small office north of the entry foyer beside the space tagged P-003 |
| `PVA_P_NE_P026` | `Restroom_P026` | West restroom off the shared wash vestibule north of P025 |
| `PVA_P_NE_P027` | `Restroom_P027` | East restroom off the shared wash vestibule north of P025 |
| `PVA_P_SE_P001` | `Kitchenette_P001` | P-039, on the north side of the octagonal light well |
| `PVA_P_SE_P005` | `Meeting_Room_P005` | P-045, from the north opening off the west-side corridor |
| `PVA_P_SE_P006` | `Open_Office_P006` | P-049, through the west door from the passage at P-050 |
| `PVA_P_SE_P007` | `Office_P007` | P-047, through the small office doorway off P006 |
| `PVA_P_SE_P008` | `Reading_Room_P008` | P-046 reference, reading and meeting room, from the south door via the P006 side aisle |

The new `PVA_P_EN_NE` point marks the north arcade entrance at the foot of its steps. Its job-local link to the existing `CAMPUS_O_W17` North Approach uses the paved diagonal visible when the Plaza and Campus Layout footprints are aligned. The steps into the arcade are `STAIRS 0`. An accessible route into this wing still needs verification.

### Rooms still to add or verify

| Plan area | Rooms and destinations still pending |
| --- | --- |
| Northeast Information Center | P004 janitor (P-013), P005 kitchenette (P-012), upper office suite P009, P011, P012, P013 and P014 (P-011, P-018, P-016, P-017 and P-019), P017 kitchenette (P-024), P018 trash chute (P-025), the stair landings and elevator. Verify entry into the upper suite from the perimeter, and distinguish the enclosed P-030 vestibule from the main circulation |
| Southeast offices and portal | P002, P003 and P004 offices (P-041–P-043) need a verified approach from their own enclosing hall. The glazing along the octagonal light well has no opening into that hall. P006A and P006B offices, P009 small room by the south stair, P010 custodian (P-052), south and east stair landings, and main portal P-033 remain |
| Northwest block | Main lounge P001, counter area P001A, two open work/study bays both tagged P001C, side room P001D, side office P002, classroom P003, workspace P004, storage P005/P006, service or kitchenette P007, open office P009, three small service/work rooms P010–P012, work area P013, storage P014, stair lobby P015, toilets P016/P017, equipment and service rooms P018–P020, room P021, restrooms P022/P023, office P024, furnished terrace north of P001, stair landings and elevator |
| East studios and southern theater support | P-086 art studio classroom, P-087 computer lab, P-089 entrance, P-091 electrical, P-092 janitor, P-093 kitchenette, P-094/P-095 toilets, P-096 art studio, P-097 lobby, P-098 classroom, P-099 storage, P-100 FCR/IT and P-101 film equipment storage |
| Film and art studios | P-102 lobby, P-103 film screening, P-104 vestibule, P-105 film production studio, P-106 computer lab, P-108 vestibule, P-109 custodian, P-110 standby room, P-111 office, P-112/P-113 art studios, P-114/P-116 toilets, P-115 janitor, P-117 dye room, P-118 laundry, P-119 shop, P-121–P-124 storage, P-125 compressor room, P-126/P-127 loading docks |
| Black Box Theater and east entrance | P-129/P-131 toilets, P-130/P-133 dressing, P-132 janitor, P-135 shop, P-136/P-139 storage, P-137 FCR, P-138 Black Box Theater, P-140 electrical, P-141 vestibule, P-142 kitchenette, P-143 kiosk, P-144 main entrance, P-145 box office, P-146/P-147 vestibules, P-148 janitor, P-149/P-150 toilets, P-151/P-152 vestibules, P-153 gallery, P-156 office, P-157/P-160 entrances, P-158 toilet, P-159/P-161 storage |
| Main theater and backstage | P-163 theater, P-164 stage extension, P-166 lobby, P-167 electrical, P-168 theater stage, P-169 rehearsal, P-170 vestibule, P-171/P-174 storage, P-173 electrical, P-175/P-179 dressing, P-176/P-181 showers, P-177/P-180 toilets, P-178 janitor, P-182 makeup, P-183 green room. Verify the open levels, stage thresholds, stair landings and elevator before adding links |

The legacy corridor and arcade tags are useful for connecting the pending rooms. These include P-001, P-020, P-030, P-032, P-034, P-038, P-048, P-051, P-064, P-069, P-076, P-082, P-084/P-085, P-090, P-107, P-120, P-128, P-134, P-154/P-155, P-162, P-165, P-172 and P-184/P-185. Map the repeated modern tags in the theater and studio blocks against these legacy names by position as their doorway batches are added. The light wells P-035, P-037, P-040, P-044, P-050, P-070 and P-088 and the crossed voids beside the stairs are excluded as room destinations. The map shows walkable passages around some of these voids.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 216 | 215 | 13 | 0 | 0 | 0 | 0 | 0 | 1 |
| After | 323 | 321 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_P --png --max 300` before and after and inspected both images and the enlarged doorways. All 13 WALL findings match the baseline. The STX2 link is still 55 plan units long. Its FAR flag dropped because the added wing increased the floor extent used by the checker. Added weights use 0.972 per plan unit. `tools/F_add_pva_p.py` repeats this batch and its campus link.

## PVA_P — Phase 2 in progress, batch 2

Continued on page 1 of `PVA BLDG - PLAZA LEVEL-Model.pdf` in the northwest block, the Hebeka Building on the Campus Layout. Its text layer identifies an office but provides few room names. Read the R.NO. tags from enlarged crops and used the fixtures and furniture to identify functions where possible. There were no preexisting points in this block. The baseline included the original southeast rooms and the 26 northeast and southeast destinations recorded in batch 1.

### Northwest plan inventory and added destinations

| R.NO. or plan feature | Key | Label |
| --- | --- | --- |
| P001 main lounge | `PVA_P_NW_P001` | `Lounge_P001` |
| P001A counter room | `PVA_P_NW_P001A` | `Counter_Room_P001A` |
| P001C north study alcove | `PVA_P_NW_P001C_N` | `Study_Area_North_P001C` |
| P001C south study alcove | `PVA_P_NW_P001C_S` | `Study_Area_South_P001C` |
| P001D small room off the entry | `PVA_P_NW_P001D` | `Side_Room_P001D` |
| P002 office | `PVA_P_NW_P002` | `Office_P002` |
| P003 classroom | `PVA_P_NW_P003` | `Classroom_P003` |
| P005 storage | `PVA_P_NW_P005` | `Storage_P005` |
| P006 storage | `PVA_P_NW_P006` | `Storage_P006` |
| P007 service room with counter and sink | `PVA_P_NW_P007` | `Service_Room_P007` |
| P009 open office | `PVA_P_NW_P009` | `Open_Office_P009` |
| P010 workroom off P009 | `PVA_P_NW_P010` | `Workroom_P010` |
| P011 workroom off P009 | `PVA_P_NW_P011` | `Workroom_P011` |
| P012 workroom off P009 | `PVA_P_NW_P012` | `Workroom_P012` |
| P013 workspace behind the lift and stair | `PVA_P_NW_P013` | `Workspace_P013` |
| P014 storage | `PVA_P_NW_P014` | `Storage_P014` |
| P015 west stair lobby | `PVA_P_NW_P015` | `Stair_Lobby_P015` |
| P016 south restroom off the stair lobby | `PVA_P_NW_P016` | `Restroom_P016` |
| P017 north restroom off the stair lobby | `PVA_P_NW_P017` | `Restroom_P017` |
| P019 utility room with sink | `PVA_P_NW_P019` | `Utility_Room_P019` |
| P020 service closet | `PVA_P_NW_P020` | `Service_Room_P020` |
| P021 northwest room with no printed function | `PVA_P_NW_P021` | `Room_P021` |
| P024 office | `PVA_P_NW_P024` | `Office_P024` |
| Furnished terrace north of P001 | `PVA_P_NW_TERRACE` | `Terrace_Northwest` |
| Lift off the central corridor | `PVA_P_NW_ELEVATOR` | `Elevator_Northwest` |
| Central stair | `PVA_P_NW_STX_CENTRAL` | `Stairs_Northwest_Central` |
| West stair | `PVA_P_NW_STX_WEST` | `Stairs_Northwest_West` |

The east entrance `PVA_P_EN_NW` connects to the existing `CAMPUS_O_W24` Arts North Walk by the paved approach and outdoor steps visible on the Campus Layout. The link uses the drawn approach length and `STAIRS 0`. A step-free entrance route remains unverified. The northwest lift and stairs have Plaza-level points. The existing PVA data contains no matching northwest points on adjacent levels.

### Rooms still to add or verify

- **Northwest P004, P018, P022 and P023.** P004 is a workspace below P005. The swing is drawn against a continuous dark partition, and the opening from the lounge or P005 could not be confirmed. P018 is the equipment recess above P017. It shows no clear pedestrian doorway. P022 and P023 are restrooms with internal doors drawn, but the suite's connection to the main corridor or P024 could not be confirmed. Leave all four pending for a focused doorway check. The crossed bay west of the corridor is excluded as a room destination.
- **Other parts of PVA_P.** All other pending areas in batch 1 still need work. These include the northeast upper suite, service rooms, lift and stair landings, southeast offices and portal, east studios, film and art studios, Black Box Theater, and the main theater and backstage. Use the batch 1 table for their room numbers and names. Continue PVA_P on the next pass.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 323 | 321 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 427 | 424 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_P --png --max 300` before and after and inspected the overlays and enlarged doorways. The 13 WALL findings match the baseline. Both batches are in `tools/F_add_pva_p.py`, which replays without duplicating points, edges or links.

## PVA_P — Phase 2 in progress, batch 3

Read the room names from the PyMuPDF text layer on page 1 of `PVA BLDG - PLAZA LEVEL-Model.pdf`. Matched the legacy P-number names to the vector-drawn R.NO. tags and checked the room outlines and doors in enlarged plan crops. The inventory in batches 1 and 2 and the three tables below cover the plan areas reviewed to date. This pass added 33 plan destinations and one exterior approach point. Continue Plaza on the next turn.

### Already in the graph at the start of this pass

The original southeast rooms and the northeast, southeast and northwest additions are listed in batches 1 and 2. The starting data also contained the following 25 southwest and south-arts destinations from an earlier script update. Their keys have the `PVA_P_` prefix.

| Existing key suffixes | Plan rooms and features |
| --- | --- |
| ART_L086, ART_L087, ART_L089, ART_L091 | Art studio classroom P-086, computer lab P-087, entrance vestibule P-089, electrical room P-091 |
| ART_ELEVATOR, ART_STX_P090, ART_WASH_094, ART_WASH_095 | South arts lift, stair off P-090, separate wash vestibules adjoining P-094 and P-095 |
| ART_L096, ART_L097, ART_L098, ART_L099 | Art studio P-096, lobby P-097, classroom P-098, storage P-099 |
| ART_L100, ART_L101, ART_L102, ART_L103 | FCR/IT P-100, film equipment storage P-101, film lobby P-102, screening room P-103 |
| ART_L104, ART_L105, ART_L106, ART_L108, ART_STX_P107 | Vestibule P-104, film production studio P-105, computer lab P-106, stair vestibule P-108, film wing stair landing off P-107 |
| ART_L109, ART_L110, ART_L111, ART_L112 | Custodian P-109, standby room P-110, office P-111, art studio P-112 |

### Added this pass

| Key | Label | Plan tag and entry |
| --- | --- | --- |
| `PVA_P_NW_P004` | `Workspace_P004` | R.NO. P004, east door off the northwest lounge |
| `PVA_P_NE_STX_WEST` | `Stairs_Information_Center_West` | West stair landing off the northeast reception hall |
| `PVA_P_ART_L092` | `Janitor_Room_P092` | R.NO. P004, legacy P-092, from the north restroom |
| `PVA_P_ART_L094` | `Restroom_P094` | R.NO. P006, legacy P-094, from its wash vestibule |
| `PVA_P_ART_L095` | `Restroom_P095` | R.NO. P007, legacy P-095, from its wash vestibule |
| `PVA_P_SE_P002` | `Office_P002` | P-041, inner office hall reached from the northwest end of the glazing at P-038 |
| `PVA_P_SE_P003` | `Office_P003` | P-042, middle office off the same hall |
| `PVA_P_SE_P004` | `Office_P004` | P-043, far office off the same hall |
| `PVA_P_SE_P006A` | `Office_P006A` | R.NO. P006A, inner office off the P006 open office |
| `PVA_P_SE_P006B` | `Office_P006B` | R.NO. P006B, from the P-051 passage |
| `PVA_P_SE_P009` | `Service_Room_P009` | Small R.NO. P009 by the southeast stair, through its own west doorway |
| `PVA_P_SE_P010` | `Custodian_Room_P010` | P-052, off the south passage |
| `PVA_P_ART_L135` | `Shop_P135` | R.NO. P063, from corridor P-162 |
| `PVA_P_ART_L136` | `Storage_P136` | R.NO. P034, via the shop doorway |
| `PVA_P_ART_L137` | `FCR_Room_P137` | R.NO. P037, from P-162 by the stair |
| `PVA_P_ART_L140` | `Electrical_Room_P140` | R.NO. P036, west door off P-162 |
| `PVA_P_ART_L144` | `Main_Theater_Entrance_P144` | P-144 entrance court and double doors into P-162 |
| `PVA_P_ART_L146` | `Vestibule_P146` | P-146, separate double door off the entrance court |
| `PVA_P_ART_L163` | `Theater_P163` | P-163 audience area, from the west aisle door off P-162 |
| `PVA_P_ART_L166` | `Lobby_P166` | P-166, from the west aisle door inside the rehearsal room |
| `PVA_P_ART_L167` | `Electrical_Room_P167` | R.NO. P054, via the lobby door |
| `PVA_P_ART_L168` | `Theater_Stage_P168` | R.NO. P038, from the backstage hall P-172, with the destination in the clear area inside the stage door |
| `PVA_P_ART_L169` | `Rehearsal_Room_P169` | R.NO. P053, from P-170 |
| `PVA_P_ART_L170` | `Rehearsal_Vestibule_P170` | P-170, from P-172 |
| `PVA_P_ART_L171` | `Storage_P171` | R.NO. P052, through its door off P-170 |
| `PVA_P_ART_L173` | `Electrical_Room_P173` | R.NO. P041, off the narrow west service passage |
| `PVA_P_ART_L174` | `Storage_P174` | R.NO. P042, off the same passage |
| `PVA_P_ART_L175` | `Dressing_Room_P175` | R.NO. P043, west dressing room off P-172 |
| `PVA_P_ART_L177` | `Restroom_P177` | R.NO. P045, via the west dressing room |
| `PVA_P_ART_L179` | `Dressing_Room_P179` | R.NO. P046, east dressing room off P-172 |
| `PVA_P_ART_L180` | `Restroom_P180` | R.NO. P048, via the east dressing room |
| `PVA_P_ART_L182` | `Makeup_Room_P182` | R.NO. P050, off P-172 |
| `PVA_P_ART_L183` | `Green_Room_P183` | R.NO. P051, off P-172 |

`PVA_P_EN_TH` (`Theater_Court_Entrance`) joins `CAMPUS_O_W24` using the approach traced on the Campus Layout and the gap before the main court. The link uses `STAIRS 0` pending confirmation of a step-free approach. The P-162 stairs also use `STAIRS 0`. The new Information Center stair point represents the Plaza landing. Its matching upper landing is absent from the current graph. The added edge lengths use the existing Plaza scale of 0.972. The southeast approach to P-052 splits W142–RW_0331.

### Rooms still to add or verify

| Plan area | Remaining inventory and access question |
| --- | --- |
| Northeast Information Center | P004 janitor (P-013), P005 kitchenette (P-012), P009/P011/P012/P013/P014 upper office and storage suite (P-011, P-018, P-016, P-017 and P-019), P017 kitchenette (P-024), P018 trash chute (P-025), east stair and elevator. Trace the suite and core entries around P-020 and P-030. |
| Northwest Hebeka block | P022 and P023 restrooms. The internal doors are visible, but the surrounding suite's entrance from P024 or the main corridor still needs verification. |
| Southeast and portal | P-033 main portal, P-036 entrance and the remaining south and east stair landings. Verify the connections at P-034, P-038, P-048 and P-051 against the existing southeast points. |
| Western arts studios and loading | P-113 art studio, P-114/P-116 toilets, P-115 janitor, P-117 dye room, P-118 laundry, P-119 shop, P-121 through P-124 storage, P-125 compressor and P-126/P-127 loading docks. Trace P-120 and P-128 and determine the landing level at the crossed bays beside P-113. |
| Black Box Theater | P-129/P-131 toilets, P-130/P-133 dressing, P-132 janitor, P-138 Black Box Theater, P-139 storage, P-141 vestibule, P-142 kitchenette, P-143 kiosk and the associated lift and stair landings. Verify the path through P-134 and the upper lobby doors. |
| Theater entrance, arcade and gallery | P-145 box office, P-147/P-151 toilet vestibules, P-148 janitor, P-149/P-150 toilets, P-152 vestibule, P-153 gallery, P-156 office, P-157/P-160 entrances, P-158 toilet and P-159/P-161 storage. Trace the approach from the paved court or P-165. |
| Main theater and backstage | P-164 stage extension, P-176/P-181 showers, P-178 janitor, and any still-unmapped stair or lift landings. Check the internal doors and distinguish the walkable passages from the crossed portions of P-184/P-185. |

Northwest P018 is an equipment recess with no pedestrian opening shown. The enclosure tagged P-093 in the south arts block has a sink and a continuous outline with no pedestrian door shown. Both are left out. The light wells and crossed voids identified in batch 1 are excluded from the room count.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 526 | 523 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 689 | 685 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_P --png --max 300` before and after and inspected both overlays and the enlarged doorways. All 13 WALL findings match the baseline by edge and wall-cell count. Replaying `tools/F_add_pva_p.py` produced byte-identical files. Verified the sequential IDs, unique keys, edge endpoints, added edge weights and previous cross-floor edges.

## PVA_P — Phase 2 in progress, batch 4

Extracted the room numbers and names from page 1 of `PVA BLDG - PLAZA LEVEL-Model.pdf` with PyMuPDF and checked the newer R.NO. tags against enlarged crops. Batches 1–3 list the 147 existing non-hallway points, including entrances, stair and elevator landings, and the furnished terrace. Relevant starting destinations included P-135 shop and P-136 storage for Black Box access, P-144 and P-146 by the main court, P-166 rehearsal lobby, and the P-175/P-179 dressing rooms. The west storage and shop block beyond P-127 and the rooms east of the gallery each needed their own circulation branches. This batch added 34 plan destinations.

### Added this pass

| Key | Label | Room number and entry |
| --- | --- | --- |
| `PVA_P_ART_L114` | `Restroom_P114` | R.NO. P021, east washroom off P-120 |
| `PVA_P_ART_L115` | `Janitor_Room_P115` | R.NO. P066, separate door between the washroom doors |
| `PVA_P_ART_L116` | `Restroom_P116` | R.NO. P022, west washroom off P-120 |
| `PVA_P_ART_L117` | `Dye_Room_P117` | R.NO. P024, south door off the shop |
| `PVA_P_ART_L118` | `Laundry_P118` | R.NO. P025, north door off the shop |
| `PVA_P_ART_L119` | `Shop_P119` | R.NO. P023, through the double doors off P-120 |
| `PVA_P_ART_L121` | `Storage_P121` | R.NO. P027, southwest side of P-120 |
| `PVA_P_ART_L122` | `Storage_P122` | R.NO. P026, east side of P-120 |
| `PVA_P_ART_L123` | `Storage_P123` | R.NO. P028, northwest side of P-120 |
| `PVA_P_ART_L124` | `Storage_P124` | R.NO. P029, reached through double doors off P-128 |
| `PVA_P_ART_L125` | `Compressor_Room_P125` | R.NO. P065, door near the east end of P-128 |
| `PVA_P_ART_L127` | `Loading_Dock_P127` | Legacy P-127, open landing through the south doors of P-134 |
| `PVA_P_ART_L129` | `Restroom_P129` | R.NO. P030A, via the south dressing room P-130 |
| `PVA_P_ART_L130` | `Dressing_Room_P130` | R.NO. P030, south door off P-134 |
| `PVA_P_ART_L131` | `Restroom_P131` | R.NO. P031A, via the north dressing room P-133 |
| `PVA_P_ART_L133` | `Dressing_Room_P133` | R.NO. P031, north door off P-134 |
| `PVA_P_ART_L138` | `Black_Box_Theater_P138` | R.NO. P032, reached through storage P-139 |
| `PVA_P_ART_L139` | `Storage_P139` | R.NO. P033, doorway from P-136 |
| `PVA_P_ART_L141` | `Black_Box_Vestibule_P141` | Legacy P-141, east side of the theater's north aisle |
| `PVA_P_ART_L143` | `Kiosk_P143` | Legacy P-143, through the northwest door of P-141 |
| `PVA_P_ART_L150` | `Restroom_P150` | Legacy P-150 wash area, off P-152 |
| `PVA_P_ART_L151` | `Toilets_Vestibule_P151` | R.NO. P056, through the opening from P-150 |
| `PVA_P_ART_L152` | `Vestibule_P152` | Legacy P-152, exterior double doors east of the box office court |
| `PVA_P_ART_L156` | `Office_P156` | R.NO. P059, north end of the gallery's east aisle |
| `PVA_P_ART_L158` | `Restroom_P158` | R.NO. P060, east gallery aisle |
| `PVA_P_ART_L159` | `Storage_P159` | R.NO. P061, south end of the gallery's east aisle |
| `PVA_P_ART_L161` | `Storage_P161` | R.NO. P055, door off the gallery's southeast vestibule |
| `PVA_P_ART_L178` | `Janitor_Room_P178` | R.NO. P047, off the east dressing room P-179 |
| `PVA_P_ART_L033` | `Main_Portal_P033` | Legacy P-033, north of the entrance pavilion |
| `PVA_P_ART_L036` | `Entrance_Pavilion_P036` | Legacy P-036, reached by the steps from P-069 |
| `PVA_P_SE_STX_P051` | `Stairs_Southeast_Office_Wing` | Stair landing off P-051 |
| `PVA_P_NE_P004` | `Janitor_Room_P004` | R.NO. P004, legacy P-013, from the lower reception stair landing |
| `PVA_P_NE_P005` | `Kitchenette_P005` | R.NO. P005, legacy P-012, from the alcove off P-020 |
| `PVA_P_NE_P018` | `Trash_Chute_P018` | R.NO. P018, legacy P-025, at the east end of the narrow passage below P017 |

Two existing P-020 hallway edges were split for the Information Center branches. The west studio and gallery corridors also have separate front-of-door approach points. Edge weights use 0.972 per plan unit. The stair runs at the entrance pavilion and the Information Center janitor approach use `STAIRS 0`. The southeast stair is represented at its Plaza landing. Its connection to another floor still needs verification.

### Remaining Plaza inventory

| Plan area | Rooms and access still to verify |
| --- | --- |
| Northeast Information Center | P009/P011/P012/P013/P014, the upper office and storage suite (P-011, P-018, P-016, P-017 and P-019). Its internal doors are visible, but the perimeter entrance is unclear. P017 kitchenette (P-024), east stair and elevator still need a verified hallway opening. |
| Northwest Hebeka block | P022 and P023 restrooms open into a narrow shared vestibule. Its connection to the main corridor, upper lounge or P024 remains unclear. |
| Southeast office wing | East stair by P-038. The apparent direct path from the office corridor crosses a continuous partition at the foot of the stairs. Locate the landing entrance from the perimeter. |
| Western arts and Black Box | P-126 loading dock, P-132 janitor, P-142 kitchenette and the associated unrepresented stair and lift landings. P-126 is across the sloped divider from P-127. P-132 shows an internal door but the opening to P-134 is unclear. P-142 is beside the lift enclosure, and its approach still needs tracing. |
| Theater entrance and gallery | P-145 box office, P-147 toilet vestibule, P-148 janitor, P-149 toilets, P-153 gallery, and P-157/P-160 entrances. Box office access depends on the courtyard level. The west toilet suite and the P-154/P-155 arcade entrances need verified connections. The exterior gallery door reaches the stair enclosure, with the route to the tagged central space still unresolved. |
| Main theater | P-164 stage extension and any additional lift or stair landings. Confirm the level change at the front of the auditorium. |

The Plaza drawing shows continuous perimeter partitions around P-113 art studio (R.NO. P020) and the P-176 and P-181 shower enclosures. The shower-stall doors are visible inside those enclosures. The plan shows no entrance into the enclosures themselves, so these three rooms are left out. The exclusions for the northwest P018 recess and south arts P-093 enclosure are recorded in batch 3.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 689 | 685 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 867 | 863 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_P --png --max 300` before and after and inspected both overlays. The same 13 edges have the same WALL counts. `tools/F_add_pva_p.py` replayed byte-for-byte. Verified contiguous IDs, unique keys, edge endpoints, new edge weights and access flags, and the existing inter-floor and campus links. Continue PVA Plaza for the pending areas above.

## PVA_P — Phase 2 doorway inventory, batch 5

Reconciled the Plaza PDF word layer, the enlarged R.NO. tags and the plotted graph with the room-by-room inventory in batches 1–4. PyMuPDF extracted 494 words and 185 distinct legacy P- tags, including passage and light-well tags. The starting graph contained 190 named destinations, including entrances, stair and lift landings, and the northwest terrace. Nine of those points were already present after batch 4 and before this pass.

| Keys already present after batch 4 | Plan destinations |
| --- | --- |
| `PVA_P_EN_DOCK_W`, `PVA_P_ART_L126` | West loading approach and P-126 loading dock |
| `PVA_P_ART_STX_BB_COURT`, `PVA_P_ART_STX_BB_LIFT`, `PVA_P_ART_BB_LIFT` | Black Box court stair, lift-lobby stair and elevator |
| `PVA_P_ART_STX_GALLERY_W`, `PVA_P_ART_P058` | West gallery stair and the east gallery hall at R.NO. P058 |
| `PVA_P_ART_STX_TH_W`, `PVA_P_ART_STX_TH_E` | West and east theater spiral stairs |

The existing southeast office keys `PVA_P_P003`, `PVA_P_P004` and `PVA_P_P006` cover legacy offices P-071a, P-071b and P-071c, respectively.

### Added this pass

| Key | Label | Plan tag and access |
| --- | --- | --- |
| `PVA_P_ART_P064` | `Service_Closet_P064` | R.NO. P064. The south door opens directly into the P-131 restroom, beside the fixture at the back of the wash area. |
| `PVA_P_ART_STX_P065` | `Stairs_Arts_Terrace_P065` | R.NO. P065. The terrace approach crosses the gap between the ends of the west wall and reaches the tagged landing. |

The P065 route splits the existing upper terrace edge at its junction. New weights use 0.972 per displayed plan unit. The route ends at the Plaza landing. The current graph has no matching upper landing at this stair.

### Left out by the Plaza plan

| Plan destinations | Doorway finding |
| --- | --- |
| Information Center upper suite P009, P011, P012, P013, P014 (legacy P-011, P-018, P-016, P-017 and P-019) | The five rooms have internal doors. The perimeter shared with P-020 and P-010 and the exterior glazing show no door from a Plaza passage into the suite. |
| Information Center P017 kitchenette (P-024) and east elevator lobby | The Plaza drawing closes the kitchenette's south bay and the lift lobby's west bay with continuous double lines. The First Floor sheet shows openings in these locations. The Plaza lift cabin opens into the enclosed lobby. |
| Hebeka P022 and P023 restrooms | Both swing into an enclosed shared vestibule. Its boundary against P024, the north alcove and the south corridor is continuous. |
| Southeast stair beside P-038 | The enclosure is closed along the P-038 side. The swing at its opposite landing opens toward the crossed P-037 light well. |
| P-132 janitor room, P-142 kitchenette and the large Black Box court return stair | P-132 has an internal swing in the crossed bay and a continuously outlined boundary at P-134. P-142 has continuous walls along the lift lobby and P-162. The larger return stair footprint has continuous lines along the court side. The mapped court steps and lift-lobby stair are separate. |
| P-145 box office (R.NO. P062) | Its north door opens toward the crossed court bay. The other sides are closed. No route into that bay is drawn at Plaza level. |
| P-147 toilet vestibule, P-148 janitor room (R.NO. P039), P-149 toilets (R.NO. P040) | The inner doors are drawn. Continuous perimeter lines separate the suite from P-146 and the court. |
| P-153 central gallery (R.NO. P057) | The west door opens onto the outer stair ring. The inner octagonal boundary around the tagged space is continuous. |
| P-157 and P-160 entrances | The internal double door joins the two vestibules. The only outer double door in P-157 opens toward a crossed bay between arcades P-154 and P-155. |
| P-164 stage extension | The extension has a continuous crossed outline. Neither the audience aisle nor the stage drawing shows an opening onto it. |
| Previously excluded northwest P018, arts P-093, P-113 (R.NO. P020), and showers P-176 and P-181 | The perimeter outlines show no pedestrian entry. The shower stalls have internal doors. |

### Access still to verify

The Information Center east stair has two exterior door swings. The Plaza sheet shows a continuous wall between the stair and the interior hall. The Campus Layout shows landscaping beyond the exterior landing, with no continuous pedestrian approach that could be traced to a campus waypoint. The stair is still pending and PVA_P remains open for that access check.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 910 | 905 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 920 | 915 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_P --png --max 300` before and after and inspected both overlays and the enlarged new routes. The 13 WALL flags match by edge and wall-cell count. Verified sequential IDs, unique keys, edge endpoints, computed weights, the single terrace edge split, and byte-identical replay of `tools/F_add_pva_p.py`.

## PVA_P — Phase 2 complete

Closed the access check for the unnumbered Information Center east stair from batch 5. The Plaza sheet shows a continuous partition between the stair and the interior hall. Both door swings lead onto the same small exterior landing. Aligning the Campus Layout with the Plaza footprint shows that the landing borders the planted strip and that the double line along the strip's south side meets the building without a pedestrian gap. The sheets also show no path from the other side of the strip to the landing. The First and Second Floor sheets draw doors from the interior corridors into this same stair enclosure on their respective levels.

The east stair is left out of the Plaza graph because the plans show no pedestrian entrance to it from Plaza circulation. This closes the pending item in batch 5. The earlier exclusion table covers the other spaces without a usable Plaza entrance.

The Plaza inventory is recorded across batches 1–5. PyMuPDF returned 494 words and 185 distinct legacy P- tags, including passages and light wells. The starting graph for this check had 192 named destinations, including the P064 service closet and P065 terrace stair landing from batch 5. There were no additional destinations to add in this pass. Replaying `tools/F_add_pva_p.py` produced byte-identical PVA locations, edges, and links.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 920 | 915 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 920 | 915 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_P --png --max 300` before and after and inspected both overlays. The 13 WALL findings match by edge and wall-cell count.

## PVA_F1 — Phase 2 in progress, batch 1

Read page 1 of the PVA First Floor plan with PyMuPDF. Its word layer contains 353 words and supplies the legacy `1-…` labels. The enlarged plan crops supply the newer R.NO. tags. Room numbers repeat across wings, so each comparison uses the tag and position. The plan also shows crossed voids, roofs and circulation labels among the room tags. This pass covers the Information Center and Hebeka rooms with confirmed routes from their Plaza stairs. The south studios, theater and southeast wings still need their own doorway review.

### Destinations already in the graph

The following keys use the `PVA_F1_` prefix. All are in the southeast graph.

| Existing keys | Existing labels or functions |
| --- | --- |
| STX1, STX2 | Two provisional stair landings |
| 1001, 1011 | Computer labs |
| 1002, 1003, 1004, 1005 | Storage, open office, two offices |
| 1007, 1008, 1009, 1010 | Office, seminar room, restroom, janitor room |
| 1012, 1013, 1014 | Restroom, janitor room, electrical room |
| 1020, 1022, 1024, 1026, 1028 | Workroom, meeting room, group workroom, two offices |
| 1030, 1031, 1032, 1033, 1034 | Janitor room, electrical room, restroom, office, restroom |
| 1035, 1036, 1037, 1038 | Office, IT room, two offices |

### Added this pass

Keys in this table have the common `PVA_F1_` prefix. The two new inter-floor links join matching stair enclosures already mapped on Plaza. They use the existing PVA stair weight of 113. First Floor edges use 0.972 per displayed plan unit.

| Key suffix | Label | Plan tag or feature |
| --- | --- | --- |
| `NE_STX_WEST` | `Stairs_Information_Center_West` | West atrium stair |
| `NE_1001` | `Meeting_Room_1001` | R.NO. 1001 |
| `NE_1002` | `Meeting_Room_1002` | R.NO. 1002 |
| `NE_1003` | `File_Room_1003` | 1-007 |
| `NE_1004` | `Office_1004` | R.NO. 1004 |
| `NE_1005` | `Office_1005` | 1-014b |
| `NE_1006` | `Office_1006` | 1-014c |
| `NE_1007` | `Office_1007` | 1-014d |
| `NE_1008` | `Office_1008` | 1-014e |
| `NE_1009` | `Office_1009` | R.NO. 1009 |
| `NE_1012` | `Restroom_1012` | 1-016, via its vestibule off office 1013 |
| `NE_1013` | `Office_1013` | 1-018 |
| `NE_1015` | `Trash_Chute_1015` | 1-021 |
| `NE_1016` | `Office_1016` | 1-025 |
| `NE_1017` | `Open_Office_1017` | 1-024 |
| `NE_1018` | `Office_1018` | 1-027 |
| `NE_1019` | `Graduate_Storage_1019` | 1-026 |
| `NE_1020` | `Office_1020` | 1-024b, off 1017 |
| `NE_1021` | `Office_1021` | 1-024a, off 1017 |
| `NE_1022` | `Secure_Filing_1022` | 1-023 |
| `NE_1023` | `Secure_Filing_1023` | 1-022, from 1022 |
| `NE_1024` | `Electrical_Room_1024` | 1-019 |
| `NE_1025` | `Restroom_1025` | 1-012 |
| `NE_1026` | `Restroom_1026` | 1-011 |
| `NE_1027` | `Janitor_1027` | 1-009 |
| `NE_1028` | `Kitchenette_1028` | 1-010 |
| `NE_1030` | `Office_Suite_1030` | R.NO. 1030 |
| `NE_1030A` | `Office_1030A` | Inner east office |
| `NE_1030B` | `Office_1030B` | Inner northeast office |
| `NE_1030C` | `Office_1030C` | Inner northwest office |
| `NE_L001` | `Terrace_1-001` | Terrace reached through the classroom's west doors |
| `NE_L002` | `Classroom_1-002` | Classroom off the west atrium hall |
| `NE_ELEVATOR` | `Elevator_Information_Center_East` | Lift from the east hall |
| `NE_STX_EAST` | `Stairs_Information_Center_East` | East stair from the east hall |
| `NW_STX_CENTRAL` | `Stairs_Northwest_Central` | Hebeka central stair |
| `NW_1001` | `Office_1001` | R.NO. 1001 |
| `NW_1002` | `Office_1002` | R.NO. 1002 |
| `NW_1003` | `Meeting_Room_1003` | R.NO. 1003 |
| `NW_1004` | `Office_1004` | R.NO. 1004 |
| `NW_1005` | `Office_1005` | R.NO. 1005 |

### Remaining inventory for PVA_F1

The following legacy names come from the word layer. Confirm modern R.NO. tags, room positions and doors when mapping the remaining wings.

| Area | Rooms and landings still to map or verify |
| --- | --- |
| Information Center | R.NO. 1010 meeting office and its unnumbered north annex. The annex has an internal swing, and the opening from the shared vestibule into 1010 is unclear. R.NO. 1014 kitchenette has a dashed segment in the south boundary that needs a doorway check. Review the exterior stairs along the north and west sides separately from the two mapped indoor stairs. |
| Hebeka | Central lift and possible west stair landing. The First Floor lift vestibule shows a continuous north boundary facing the stair lobby. The west area shows crossed bays and a grid. Verify a walkable entrance to each before adding it. |
| Southeast, east office wing | 1-029 kitchenette and the former computer-lab lounge by 1-073. Offices 1-030, 1-031 and 1-033 through 1-046, terrace 1-047, offices 1-048 and 1-049, and the stair landings along 1-028, 1-032 and 1-050. The east office row is outside the present graph. |
| Southeast, west and south rooms | Offices 1-052, 1-054 and 1-055 and storage 1-058. Compare the mapped workroom, meeting room and group workroom against 1-053, 1-056 and 1-057. Check terrace 1-059, offices 1-060 through 1-062, and the 1-063 through 1-072 service and office rooms against the mapped points. Confirm the south stair position. |
| Southeast, north office cluster and gallery passage | Compare 1-073 computer lab, 1-074 storage, 1-076 open office and 1-076a through 1-076c with the mapped 1001–1005 points. The 1-077 terrace and the 1-075 approach toward it still need review. Confirm the matches for 1-078 seminar room, 1-080 office, 1-081 through 1-085 service rooms, and 1-087 computer lab. |
| South arts and photography | 1-091 computer lab, 1-092 storage, 1-093 photography lab, 1-094 electrical room, 1-095 kitchenette, 1-096 janitor room, 1-097 and 1-098 restrooms, 1-100 art studio and associated lifts and stairs. Check the connections across 1-088, 1-090 and 1-099. |
| Music studios | 1-101 and 1-106 music studios, 1-102 electronic music recording, 1-103 vestibule, 1-104 and its A/B recording and storage annexes, 1-105 and 1-113 terraces, 1-107 and 1-109 through 1-112 practice rooms, and the stairs off 1-108 and the south studios. |
| Black Box, main theater and gallery | 1-114 terrace, 1-115 kiosk and associated stairs, 1-116 Black Box control room, 1-117 electrical room, 1-118 lift-side service room, the lift, 1-119 terrace, 1-120 and 1-123 theater vestibules, 1-121 control room, 1-122 terrace, 1-124 central gallery and the outer gallery hall, the audience level, spiral stairs, and the two dimmer rooms. |

The crossed atrium bays in the Information Center and Hebeka, the light well tagged P-070 and the crossed roof bays tagged 1-131 or 1-132 were excluded as room destinations. The east Information Center stair and lift added here lack a mapped Plaza counterpart and currently connect via the First Floor hall and west stair. Continue PVA_F1 with the rooms above.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 165 | 164 | 10 | 0 | 0 | 0 | 0 | 0 | 1 |
| After | 340 | 337 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F1 --png --max 300` before and after, and inspected the overlays and enlarged doorway crops. The 10 WALL findings match by edge and wall-cell count. The wider graph extent raises the FAR threshold past the original 55-unit STX2 link. Verified sequential IDs, unique keys, existing rows, new edge lengths and byte-identical replay of `tools/F_add_pva_f1.py`.

## PVA_F1 — Phase 2 in progress, batch 2

Read the First Floor PDF word layer (353 words) and compared the legacy room labels, newer R.NO. tags and doorways with the enlarged route overlay. The starting graph had 69 named destinations from the original southeast graph and batch 1. This pass adds 25 southeast destinations and five in the south arts wing.

### Plan rooms already represented

Keys in this section use the `PVA_F1_` prefix. Room positions establish the matches where the older and newer labels differ.

| Legacy plan names | Existing keys |
| --- | --- |
| 1-053 workroom, 1-056 meeting room, 1-057 group workroom | `1020`, `1022`, `1024` |
| 1-060 and 1-062 offices | `1026`, `1028` |
| 1-063 electrical, 1-064 janitor, 1-065 and 1-066 offices, 1-067 and 1-068 restrooms | `1031`, `1030`, `1033`, `1035`, `1032`, `1034` |
| 1-070 and 1-071 offices, 1-072 kitchenette (IT room in the graph) | `1037`, `1038`, `1036` |
| 1-073 computer lab, 1-074 storage, 1-076 open office, 1-076a and 1-076b offices | `1001`, `1002`, `1003`, `1004`, `1005` |
| 1-078 seminar, 1-080 office, 1-081 restroom, 1-082 janitor, 1-083 restroom, 1-084 trash chute, 1-085 electrical and 1-087 computer lab | `1008`, `1007`, `1009`, `1010`, `1012`, `1013`, `1014`, `1011` |

The separate words “New Lounge” sit at the north end of the same 1-073 enclosure as “Computer Lab.” The plan shows a continuous room footprint there, so the existing `1001` destination covers the enclosure.

### Added this pass

All keys have the `PVA_F1_` prefix. The number range pairs each suffix with the label of the same number.

| Key suffix | Label | Plan tag or entry |
| --- | --- | --- |
| `SE_L033` through `SE_L046` | `Office_1-033` through `Office_1-046` | Individual doors off corridor 1-032 |
| `SE_L047` | `Terrace_1-047` | North opening from office 1-046 |
| `SE_L048` | `Office_1-048` | South end of the east office row |
| `SE_L049` | `Office_1-049` | Next door west of 1-048 |
| `SE_L052` | `Office_1-052` | East end of the south office corridor |
| `SE_L054` | `Office_1-054` | Doorway near W237 |
| `SE_L055` | `Office_1-055` | Doorway near W236 |
| `SE_L058` | `Storage_1-058` | Storage aisle through the door near W235 |
| `SE_L059` | `Terrace_1-059` | Outside the east door of 1-061 |
| `SE_L061` | `Office_1029` | R.NO. 1029, through the shared doorway with 1-062 |
| `SE_L076C` | `Office_1-076c` | Inner office through 1-076 |
| `SE_STX_SOUTH_W` | `Stairs_Southeast_South_West` | Larger south return stair through 1-051 |
| `ART_STX_P090` | `Stairs_South_Arts_1-090` | West flight at the south arts atrium |
| `ART_L091` | `Computer_Lab_1001` | 1-091, R.NO. 1001 |
| `ART_L092` | `Storage_1002` | 1-092, R.NO. 1002 |
| `ART_L093` | `Photography_Lab_1003` | 1-093, R.NO. 1003 |
| `ART_ELEVATOR` | `Elevator_South_Arts` | Lift next to the south arts stair |

The east office spine joins the corridor around the octagonal light well and the existing south corridor via 1-051. Four existing corridor edges are split at approach points. Same-floor weights use 0.972 per displayed plan unit. The south arts stair and lift align with existing Plaza points `PVA_P_ART_STX_P090` and `PVA_P_ART_ELEVATOR`. Their inter-floor weights use 113 for stairs and 212 for the lift. The larger southeast return stair has a First Floor landing in this batch. The existing Plaza `SE_STX_P051` point is at the narrower stair. The larger stair still needs a separate Plaza counterpart to support inter-floor routing.

### Remaining inventory and access checks

| Area | Rooms still to map or verify |
| --- | --- |
| Southeast north end | 1-029 kitchenette, offices 1-030 and 1-031 and the north stair by the kitchenette. The short passage serving 1-030 and 1-031 has a closed south partition facing 1-032. The east swing in 1-031 leads toward a crossed bay. Verify any alternative entrance to this cluster. |
| Southeast south end and gallery link | The narrow stair at 1-050 and its match to Plaza, and terrace 1-077 through the 1-075 side or the gallery. |
| Information Center and Hebeka | R.NO. 1010 and its north annex, R.NO. 1014 kitchenette, the exterior north and west stairs, and Hebeka's central lift and possible west landing from the batch 1 list. |
| South arts service and studio rooms | 1-094 electrical room, 1-095 kitchenette, 1-096 janitor room, 1-097 and 1-098 restrooms, and 1-100 art studio. The corridor off 1-099 still needs a confirmed connection to the upper atrium or music wing. |
| Music studios | 1-101 and 1-106 music studios, 1-102 electronic music recording, 1-103 vestibule, 1-104 and its recording and storage annexes, terraces 1-105 and 1-113, practice rooms 1-107 and 1-109 through 1-112, and the stairs off 1-108 and the studios. |
| Black Box, main theater and gallery | 1-114 terrace, 1-115 kiosk and stairs, 1-116 Black Box control room, 1-117 electrical room, 1-118 lift-side service room and the lift, 1-119 and 1-122 terraces, 1-120 and 1-123 vestibules, 1-121 control room, 1-124 central gallery, the outer gallery hall, auditorium, spiral stairs and both dimmer rooms. |

The crossed light well and facade bays beside the east office row are excluded as room destinations. Continue PVA_F1 for the remaining rooms in the table.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 340 | 337 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 462 | 459 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F1 --png --max 300` before and after and inspected both overlays and zoomed doorway crops. The same 10 WALL findings match by edge and wall-cell count. Verified sequential IDs, unique keys, existing locations, the four splits, inter-floor connections, weights and byte-identical replay of `tools/F_add_pva_f1.py`.

## PVA_F1 Phase 2, batch 3

Continued the First Floor inventory from the two entries above. The page has 353 PyMuPDF words. The room names and legacy numbers come from the word layer, and the R.NO. numbers, door swings and stair runs come from the rendered drawing. There were 99 named destinations already mapped, including the 40 destinations from batch 1 and the 30 from batch 2. The first door off corridor 1-032 serves office 1-033, which was mapped in batch 2. Office 1-031 is farther north, beyond the short partitioned passage.

### Added destinations

| Key | Label | Plan location |
| --- | --- | --- |
| `PVA_F1_ART_STX_TH_W` | `Stairs_Main_Theater_W` | West spiral stair upper flight |
| `PVA_F1_ART_STX_TH_E` | `Stairs_Main_Theater_E` | East spiral stair upper flight |
| `PVA_F1_TH_AUDITORIUM` | `Main_Theater_1024` | R.NO. 1024, front audience aisle |
| `PVA_F1_TH_L119` | `Terrace_1-119` | West terrace through the paired doors of 1-120 |
| `PVA_F1_TH_L120` | `Vestibule_1-120` | West rear auditorium vestibule |
| `PVA_F1_TH_L121` | `Control_Room_1025` | 1-121, R.NO. 1025, east rear aisle door |
| `PVA_F1_TH_L123` | `Vestibule_1-123` | East rear auditorium vestibule |
| `PVA_F1_ART_STX_GALLERY_W` | `Stairs_Gallery_West` | Gallery stair landing at the south terrace door |
| `PVA_F1_TH_L131` | `Roof_Terrace_1-131` | Furnished terrace south of the gallery stair |
| `PVA_F1_ART_BB_LIFT` | `Elevator_Black_Box` | Lift serving the upper Black Box foyer |
| `PVA_F1_SE_STX_P051` | `Stairs_Southeast_1-050` | Narrow stair south of corridor 1-051 |
| `PVA_F1_SE_L077` | `Terrace_1-077` | Door from seminar room 1-078 |
| `PVA_F1_SE_STX_029` | `Stairs_Southeast_1-029` | Stair landing through the angled door west of the kitchenette |
| `PVA_F1_NE_1014` | `Kitchenette_1014` | 1-020, R.NO. 1014, opening off the east hall |
| `PVA_F1_NE_1010` | `Meeting_Room_1010` | R.NO. 1010, north opening off the shared vestibule |
| `PVA_F1_NE_1010A` | `Meeting_Room_Annex_1010` | Unnumbered annex through the west door of 1010 |
| `PVA_F1_NW_ELEVATOR` | `Elevator_Hebeka_Central` | Lift door south of the Hebeka central landing |

The two theater spirals, gallery stair and southeast stair at 1-050 connect to their existing Plaza landings with weight 113 and accessibility 0. The Black Box lift connects to its existing Plaza counterpart with weight 212 and accessibility 1. Auditorium routes use the two stepped aisles and the clear area in front of the seats. The Hebeka lift and the stair beside 1-029 have First Floor access. Their Plaza landing matches still need verification. The replay script uses 0.972 per displayed plan unit for same-floor segments and splits the corridor edges for 1-050 and 1-020.

### Remaining inventory and access checks

| Area | Destinations and access evidence |
| --- | --- |
| South arts | 1-094 electrical room (R.NO. 1004), 1-095 kitchenette (1005), 1-096 janitor room (1006), 1-097 and 1-098 restrooms (1007 and 1008), and 1-100 art studio (1009). The service wing opens onto outdoor corridor 1-099. The paired lines north of that corridor continue to the lift enclosure, and the north approach remains unverified. |
| Music | 1-101 music studio (1010), 1-102 electronic music recording (1011) and its inner store (1012), 1-103 vestibule, 1-104 electronic music recording (1013), 1-104a vestibule, its internal store (1014) and 1-104b store (1015), 1-105 terrace, 1-106 music studio (1016), 1-107 practice room (1018), 1-109 practice room (1017), 1-110 practice room (1020), 1-111 practice room (1021), 1-112 practice room (1019), and 1-113 terrace. Interior doors and the two inter-room storage doors are visible. The matching Plaza stair at P-107 aligns with the First Floor stair beside the practice rooms, but the strip beyond the stair has three transverse boundaries. Verify a walkable landing approach to corridor 1-108 before connecting the suite. |
| Black Box | 1-114 terrace, 1-115 kiosk (R.NO. 1029), 1-116 control room (1028), 1-117 electrical room (1027), 1-118 service room (1026), and the courtyard stair. The electrical room has a north-facing swing and the control room has a swing from a separate west foyer. Verify access to their approaches. The kiosk tag is under radial roof lines. The First Floor lift foyer has a continuous north boundary, and the service room shares a solid west wall with that foyer. |
| Main theater and gallery | 1-122 terrace, 1-124 central gallery (R.NO. 1030), outer gallery hall (1031), the dimmer room and new dimmer room (1023). The terrace and the central gallery have continuous perimeters on the drawing. The outer gallery access is unresolved. Both dimmer swings face the crossed theater bay. The remaining 1-131 and 1-132 labels mark roof bays without a visible walking entrance. |
| Southeast and north | Kitchenette 1-029 (R.NO. 1001), offices 1-030 and 1-031, and exterior stairs at the Information Center and Hebeka. Individual office doors open into the short passage north of 1-032. Its south end is closed, and the east swing in 1-031 faces a crossed bay. Verify another way into the passage and confirm any upper landings for the exterior stairs. The New Lounge label is in the existing 1-073 enclosure with the computer lab point. |

This batch added 17 verified destinations. Continue PVA_F1 because several rooms with visible local doorways still need a confirmed route from the campus graph.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 462 | 459 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 540 | 534 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F1 --png --max 300` before and after and inspected both overlays. The same 10 WALL findings remain. Verified that existing location rows and links are byte-identical, the two replaced corridor edges were split, new weights match drawn distances, IDs stay sequential and the helper replays byte-identically.

## PVA_F1 Phase 2, batch 4

The First Floor had 116 named destinations before this batch. The previous three entries record the destinations already mapped and the remaining numbered rooms. I matched the 353-word First Floor text layer to zoomed R.NO. tags and doorway swings, then compared the stair and corridor geometry with the Plaza and Second Floor plans.

### Added destinations

| Key | Label | Plan location |
| --- | --- | --- |
| `PVA_F1_MUS_STX_P107` | `Stairs_Music_West` | East flight of the music stair above Plaza P-107 |
| `PVA_F1_MUS_L113` | `Terrace_1-113` | Terrace north of the practice rooms |
| `PVA_F1_MUS_L111` | `Practice_Room_1021` | 1-111, R.NO. 1021 |
| `PVA_F1_MUS_L112` | `Practice_Room_1019` | 1-112, R.NO. 1019 |
| `PVA_F1_MUS_L109` | `Practice_Room_1017` | 1-109, R.NO. 1017 |
| `PVA_F1_MUS_L110` | `Practice_Room_1020` | 1-110, R.NO. 1020 |
| `PVA_F1_MUS_L107` | `Practice_Room_1018` | 1-107, R.NO. 1018 |
| `PVA_F1_MUS_L106` | `Music_Studio_1016` | 1-106, R.NO. 1016, south door off 1-108 |
| `PVA_F1_MUS_L103` | `Vestibule_1-103` | East end of corridor 1-108 |
| `PVA_F1_MUS_L101` | `Music_Studio_1010` | 1-101, R.NO. 1010, east of the inner lobby |
| `PVA_F1_MUS_L102` | `Electronic_Music_Recording_1011` | 1-102, R.NO. 1011 |
| `PVA_F1_MUS_1012` | `Storage_1012` | R.NO. 1012, inner store off 1-102 |
| `PVA_F1_MUS_L104A` | `Vestibule_1-104a` | Antechamber on the west side of the inner lobby |
| `PVA_F1_MUS_L104` | `Electronic_Music_Recording_1013` | 1-104, R.NO. 1013, through 1-104a |
| `PVA_F1_MUS_1014` | `Storage_1014` | R.NO. 1014, west store off 1-104 |
| `PVA_F1_MUS_L104B` | `Storage_1015` | 1-104b, R.NO. 1015, south store off 1-104 |
| `PVA_F1_TH_STX_BB_COURT` | `Stairs_Black_Box_Upper_Court` | Straight courtyard stair off terrace 1-119 |

The music approach follows the east stair flight to the covered passage along the west wall and then turns at terrace 1-113. The corresponding passage on the Second Floor leads across the same transverse framing to the working door at 2-113. I used that comparison to interpret the transverse lines on the First Floor as framing over the approach. The new upstairs stair point connects to `PVA_P_ART_STX_P107` with weight 113 and accessibility 0. The new Black Box stair is the straight run off 1-119. Its matching Plaza landing still needs verification. Same-floor edges use 0.972 per displayed unit. All added corridor points are on the new branches.

### Remaining inventory and access checks

| Area | Destinations and access evidence |
| --- | --- |
| South arts | 1-094 electrical room (R.NO. 1004), 1-095 kitchenette (1005), 1-096 janitor room (1006), 1-097 and 1-098 restrooms (1007 and 1008), and 1-100 art studio (1009). The pair of lines at the north end of 1-099 joins the exterior wall and the lift enclosure. The wall at the west end of the south leg of 1-099 is continuous across the approach from 1-103. These rooms still need a confirmed campus approach. |
| Music | Terrace 1-105. The plan draws a lattice over the terrace with a continuous south boundary facing 1-103. No entrance is visible through that boundary or at either end. |
| Black Box | 1-114 terrace, 1-115 kiosk (R.NO. 1029), 1-116 control room (1028), 1-117 electrical room (1027), 1-118 service room (1026), and the lower match for the straight court stair. The line west of 1-119 meets both the court boundary and the service block, cutting off the direct east approach to the electrical door. The control room opens into a separate foyer, and the kitchenette partition beside the lift is continuous. The kiosk sits under the radial canopy lines. |
| Main theater and gallery | 1-122 terrace and 1-124 central gallery (R.NO. 1030) have continuous plan boundaries. The outer gallery hall (1031) has no clear entrance on its drawn perimeter. Both dimmer swings, including the one by R.NO. 1023, face the crossed stage bay. The unserved 1-131 and 1-132 labels mark roof bays. |
| Southeast and north | 1-029 kitchenette (R.NO. 1001), offices 1-030 and 1-031, exterior stairs at the Information Center and Hebeka, and the Plaza match for the Hebeka lift. The kitchenette lies past the short enclosure beside the stair. The exterior side of the 1-030/031 passage continues to 1-032 as a solid partition, and the separate east swing of 1-031 faces the crossed bay. |

This batch added 17 destinations. PVA_F1 remains open because the service and office groups contain doors that still lack a verified route to the campus graph.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 540 | 534 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 616 | 609 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F1 --png --max 300` before and after. I opened both overlays and checked the music and court stair approaches in zoomed crops. The same 10 WALL findings remain. All existing location and edge rows and the links file were preserved, IDs are sequential, new weights match the drawn distances, and replay is byte-identical.

## PVA_F1 Phase 2, batch 5 (finished)

The First Floor had 133 named destinations from the original graph and batches 1–4. I reconciled the 353-word PyMuPDF text layer, the room-number annotations and the zoomed plans with those locations. The plans' CAD layers gave the distinguishing evidence for the remaining approaches. In particular, the paired lines across the arts corridor, the east end of 1-103, the southeast office passage, and the side openings of 1-122 are on `A-FLOR-OVHD`. The surrounding wall and pier lines remain when the overhead geometry is hidden. The new paths use the gaps between those walls and piers.

### Added destinations

| Key | Label | Plan location |
| --- | --- | --- |
| `PVA_F1_ART_L094` | `Electrical_Room_1004` | 1-094, door west of the lift shaft |
| `PVA_F1_ART_L095` | `Kitchenette_1005` | 1-095, south opening from 1-099 |
| `PVA_F1_ART_L096` | `Janitor_1006` | 1-096, inner door off the north wash lobby |
| `PVA_F1_ART_L097` | `Restroom_1007` | 1-097, east of the north wash lobby |
| `PVA_F1_ART_L098` | `Restroom_1008` | 1-098, east of the south wash lobby |
| `PVA_F1_ART_L100` | `Art_Studio_1009` | 1-100, west door off the return of 1-099 |
| `PVA_F1_MUS_L105` | `Terrace_1-105` | Covered terrace north of 1-103 |
| `PVA_F1_SE_L029` | `Kitchenette_1001` | 1-029, south opening beside the stair |
| `PVA_F1_SE_L030` | `Office_1-030` | First door in the short covered office passage |
| `PVA_F1_SE_L031` | `Office_1-031` | Second door in the covered office passage |
| `PVA_F1_TH_L122` | `Terrace_1-122` | West opening off the approach from terrace 1-119 |
| `PVA_F1_TH_L124` | `Gallery_1030` | 1-124, west paired doors and inner gallery |
| `PVA_F1_TH_1031` | `Gallery_Hall_1031` | Outer gallery, through the opening north of 1-124 |
| `PVA_F1_TH_L117` | `Electrical_Room_1027` | 1-117, door on the Black Box service walk |
| `PVA_F1_TH_L118` | `Service_Room_1026` | 1-118, opening east of the Black Box lift foyer |
| `PVA_F1_TH_STX_BB_KIOSK` | `Stairs_Black_Box_Kiosk` | Steps along the south rim of the kiosk opening |
| `PVA_F1_TH_L116` | `Black_Box_Control_Room_1028` | 1-116, door off the lower side of the kiosk stair |

The Hebeka lift now joins the corresponding Plaza shaft with weight 212 and accessibility 1. The two drawings show the same cabin and door. The music stair uses the west return flight. The two lines across its previously mapped east approach are on `A-WALL`, and the west approach crosses only overhead framing between the columns. Both existing music stair keys were retained. The auditorium key was retained and its label corrected to `Main_Theater_1022` from the R.NO. annotation over the seating. Same-floor weights use 0.972 per displayed plan unit.

### Excluded from First Floor routing

| Plan item | Reason |
| --- | --- |
| 1-114 terrace | The label lies west of the Black Box exterior wall and kiosk rail. The First Floor plan shows no entrance to that terrace from the service walk or the kiosk stair. |
| 1-115 kiosk, R.NO. 1029 | The tag lies inside the octagonal `A-FLOR-OPEN` outline. The First Floor walkway and stairs run around the opening. The kiosk itself is already represented on Plaza. |
| Dimmer room and new dimmer room, R.NO. 1023 | Their door swings face the crossed stage opening. There is no First Floor walking approach to either threshold. |
| Other 1-131 roof bays and 1-132 roof | Roof and open-below footprints with no walking entrances shown. The furnished terrace at the gallery door was mapped in batch 3. |
| Additional exterior stair outlines at Hebeka and the Information Center | The drawings show no separate First Floor landing entrance through the parapet at Hebeka or the crossed exterior bays at the Information Center. The indoor flights are already mapped. |

The First Floor now has 150 named destinations. The upper court stair, the larger southeast return stair and the stair by 1-029 have First Floor approaches. Their separate Plaza landing nodes are absent from the existing Plaza graph. The next floor for extraction is PVA_F2.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 616 | 609 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 714 | 708 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F1 --png --max 300` before and after and opened both overlays. The same 10 WALL findings remain. Checked the new segments against the architectural layers for walls, columns, rails and floor openings. All existing keys and IDs are preserved. Verified the new weights, the unchanged links file, and byte-identical replay of `tools/F_add_pva_f1.py`.

## PVA_F2 Phase 2, batch 1 (in progress)

Inventoried the Second Floor with 315 PyMuPDF text words, the SHX room-number annotations, and zoomed crops of the door swings and architectural layers. The plan repeats R.NO. values across the arts, Information Center, and office wings. The wing prefixes distinguish those rooms. The plan uses separate `2-xxx` drawing numbers, which are used for destinations without an R.NO. tag.

### Already in the graph

The central offices and services around 2-044 through 2-060 and 2-064 through 2-074 were already represented. The table lists their existing keys by suffix. Each key begins with `PVA_F2_`.

| Existing keys | Existing labels |
| --- | --- |
| `2001`, `2002`, `2003`, `2004` | `Lounge_2001`, `Storage_2002`, `Open_Office_2003`, `Dean_Office_2004` |
| `2005`, `2006`, `2007`, `2008` | `Office_2005`, `Meeting_Room_2006`, `Restroom_2007`, `Office_2008` |
| `2009`, `2010`, `2011`, `2012`, `2013`, `2014` | `Janitor_2009`, `Restroom_2010`, `Office_2011`, `Service_Room_2012`, `Electrical_Room_2013`, `Kitchenette_2014` |
| `2020`, `2021`, `2022`, `2023`, `2024`, `2025`, `2026` | `Room_2020`, `Meeting_Room_2021`, `Office_2022`, `Office_2023`, `Electrical_Room_2024`, `Janitor_2025`, `Office_2026` |
| `2027`, `2028`, `2029`, `2030`, `2031`, `2032` | `Restroom_2027`, `Office_2028`, `Restroom_2029`, `Office_2030`, `IT_Room_2031`, `Office_2032` |
| `STX1`, `STX2` | `Stairs_Provisional_1`, `Stairs_Provisional_2` |

### Added destinations

Each key below begins with `PVA_F2_`. Ranges include both endpoints and use the numeric suffix in the corresponding label. There are 92 additions and 121 named destinations on the floor. Nine vertical edges connect six previously modeled First Floor stairs, the southeast stair, and two lifts to their Second Floor points. The lift links use accessibility 1, and stair links use accessibility 0.

| Wing or plan area | Added key suffixes | Labels |
| --- | --- | --- |
| South arts, rooms 2-079 through 2-112 | `ART_2001`, `ART_2002`, `ART_2003`, `ART_2004`, `ART_2005` | `Meeting_Room_2001`, `Storage_2002`, `Open_Office_2003`, `Office_2004`, `Electrical_Room_2005` |
| South arts | `ART_2006`, `ART_2007`, `ART_2016` | `Restroom_2006`, `Restroom_2007`, `Kitchenette_2016` |
| South arts | `ART_2008`–`ART_2015`, `ART_2017`–`ART_2031` | `Office_2008`–`Office_2015`, `Office_2017`–`Office_2031` |
| South arts terraces | `ART_L105`, `ART_L109` | `Terrace_2-105`, `Terrace_2-109` |
| South arts landings | `ART_STX_MUSIC`, `ART_STX_EAST`, `ART_ELEVATOR` | `Stairs_Arts_West`, `Stairs_South_Arts_East`, `Elevator_South_Arts` |
| Information Center, rooms 2-001 through 2-016 | `NE_L001`, `NE_2001`, `NE_2002`, `NE_2003`, `NE_2004` | `Lobby_2-001`, `Kitchenette_2001`, `Janitor_2002`, `Restroom_2003`, `Restroom_2004` |
| Information Center suite and inner offices | `NE_2005`, `NE_2005A`–`NE_2005E` | `Office_Suite_2005`, `Office_2005A`–`Office_2005E` |
| Information Center | `NE_2006`, `NE_2007`, `NE_2008`, `NE_2009`, `NE_2011`–`NE_2015` | `Electrical_Room_2006`, `Office_2007`, `Kitchenette_2008`, `Trash_Chute_2009`, `Office_2011`–`Office_2015` |
| Information Center landings | `NE_STX_WEST`, `NE_STX_EAST`, `NE_ELEVATOR` | `Stairs_Information_Center_West`, `Stairs_Information_Center_East`, `Elevator_Information_Center_East` |
| Southeast, 2-017 and 2-018 | `SE_STX_NORTH`, `SE_2001` | `Stairs_Southeast_2-017`, `Kitchenette_2001` |
| Southeast, 2-023 through 2-028 | `SE_2004`–`SE_2009` | `Office_2004`–`Office_2009` |
| Southeast, 2-029 through 2-033 | `SE_L029`, `SE_L030`, `SE_L031`, `SE_2013`, `SE_2014` | `Office_2-029`, `Office_2-030`, `Terrace_2-031`, `Office_2013`, `Office_2014` |
| Southeast opposite office row | `SE_2033`–`SE_2038`, `SE_SENATE` | `Office_2033`–`Office_2038`, `Senate_and_AUC_Forum` |
| Southwest, 2-034 through 2-041 | `SW_2015`–`SW_2019`, `SW_L040` | `Office_2015`–`Office_2019`, `Terrace_2-040` |
| Central terraces | `L071`, `L118`, `L119` | `Terrace_2-071`, `Terrace_2-118`, `Terrace_2-119` |
| Main Theater, 2-114 and 2-116 | `TH_2032`, `TH_2033`, `TH_STX_W`, `TH_STX_E` | `Dimmer_Room_2032`, `Projection_Room_2033`, `Stairs_Main_Theater_West`, `Stairs_Main_Theater_East` |

The south arts and Information Center routes reach their interior corridor center lines from the existing First Floor stairs and lifts. The southeast office corridor 2-021 joins the existing exterior walk at the light well. The 2005A–E offices open into the Information Center suite. Terrace 2-031 opens into office 2-032 and terrace 2-119 is reached through the existing lounge and its vestibule. The Main Theater routes follow the upper catwalk and mark its short flights as stairs. Drawing labels 2-075 through 2-078, 2-083, and 2-113 identify circulation spaces.

### Rooms and landings still to verify

| Plan item | Remaining check |
| --- | --- |
| Southeast office 2-019 (R.NO. 2002) and office 2-020 (R.NO. 2003) | Both rooms show door swings onto the short diagonal passage. The drawn wall and parapet interrupt the candidate approaches from 2-017 and 2-021. The graph still needs a verified approach to the passage. |
| Theater machine room 2-115 (R.NO. 2034) | The east door opens onto the Black Box-side service area. The adjoining roof and floor-opening outlines interrupt the candidate approach from the projection catwalk. The service landing still needs a verified connection. |
| Gallery-side exterior flight and southeast return stair | The stair outlines are visible. The usable Second Floor landings and their matches to the existing First Floor graph need verification. |

### Plan spaces without a confirmed entrance

| Plan item | Reason for leaving out |
| --- | --- |
| Information Center terrace 2-013, R.NO. 2010 | A continuous parapet is drawn across both apparent approaches from 2-008. No clear walking entrance was found on the other sides. |
| Southwest terrace 2-042 | The crossed enclosure is bounded by continuous lines, with no visible doorway into the adjacent office corridor. |
| Roofs and open-below footprints labeled 2-121 and 2-122 | The plan shows roof and crossed bays. No Second Floor doorway into the footprints was identified. |

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 201 | 200 | 10 | 0 | 0 | 0 | 0 | 0 | 1 |
| After | 621 | 616 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` before and after and opened both overlays. The same 10 WALL findings remain. The FAR check uses the floor graph's bounding box, which grew with the added wings. The original stair `PVA_F2_STX2` and its edges are unchanged. Verified sequential IDs, preservation of existing location and edge rows and the links file, and same-floor weights rounded from 0.98 times the displayed length. `tools/F_add_pva_f2.py` replays byte-identically.

## PVA_F2 Phase 2, batch 2 (in progress)

The floor started this batch with 121 named destinations. The room and service inventory in batch 1 still applies. Compared the Second Floor text and architectural layers with the existing graph and used paired First Floor crops to identify the gallery and southeast stairs. The labels 2-034 and 2-035 denote outdoor circulation. The additional short flight east of 2-035 is drawn on the overhead layer. The northwest detached outline has no Second Floor room tag or active stair geometry.

| Added key | Label | Plan evidence and connection |
| --- | --- | --- |
| `PVA_F2_ART_STX_GALLERY_W` | `Stairs_Gallery_West` | The upper landing marked `DN` is on the west side of the octagonal gallery tower. The ring landing leads to the north door. The wrapping flights match `PVA_F1_ART_STX_GALLERY_W` at the lower landing. |
| `PVA_F2_SE_STX_SOUTH_W` | `Stairs_Southeast_South_West` | The stairwell opens onto 2-035 through a door near the end of 2-037. The flight and enclosure match `PVA_F1_SE_STX_SOUTH_W`. |
| `PVA_F2_STX_3` | `Stairs_3` | The labeled stair opens from the landing west of 2-076. The route splits the existing 2-075 corridor edge and passes through the double doors to the stairwell. The First Floor drawing shows the matching enclosure beside 1-088, where the First Floor graph has no stair point. |

The floor now has 124 named destinations. Both new vertical edges use the existing floor-to-floor stair weight of 113 and accessibility 0. Same-floor weights use 0.98 times the drawn length, rounded to the nearest unit.

### Remaining rooms and connections

| Plan item | Evidence |
| --- | --- |
| Office 2-019 (R.NO. 2002) and office 2-020 (R.NO. 2003) | Both doors open onto the same diagonal passage. The `A-WALL` strokes close the ends near the 2-017 corridor and the corner of 2-023. The kitchenette partition is solid. The tested approaches all hit those walls, so the two rooms still need an approach supported by the plan or a site check. |
| Theater machine room 2-115 (R.NO. 2034) | The door opens onto a roof-side service area above the Black Box lift. The Black Box court stair's upper east edge has continuous `A-FLOR-HRAL` strokes. Roof boundaries also separate the service threshold from the court route, and the projection catwalk is separated by a wall. The door remains unmapped until the approach can be verified. |
| Stair 3 lower connection | The Second Floor landing is reachable. The corresponding First Floor landing beside 1-088 needs a stair node and a route to its door. |
| Exterior flight beyond the gallery north roof edge | The drawing shows a flight marked `DN` beyond the curved roof outlines. No continuous Second Floor landing approach across those outlines was verified. |

The Information Center terrace 2-013, southwest terrace 2-042, and roof or open-below footprints 2-121 and 2-122 retain the exclusions in batch 1.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 621 | 616 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 650 | 644 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` and opened both overlays and the three stair crops. The same ten WALL findings remain. Verified sequential IDs, preservation of the original location rows and links, the 2-075 edge split, accessibility 0 on both vertical stair edges, the new weights, and byte-identical replay of `tools/F_add_pva_f2.py`.

## PVA_F2 Phase 2, batch 3 (in progress)

Compared the 315-word PyMuPDF text layer and the room annotations with the 124 existing destinations and the inventory in batches 1 and 2. Checked the unresolved doors against the wall, parapet, roof and stair layers in the Second Floor plan and compared the gallery and Stair 3 with the First Floor drawing.

| Added key | Label | Plan location |
| --- | --- | --- |
| `PVA_F2_D_GALLERY_STAIR_EAST` | `Door_Gallery_Upper_Stair_East` | East doorway in the octagonal gallery stair enclosure |
| `PVA_F2_C_GALLERY_EAST_LANDING` | `Corridor_GALLERY_EAST_LANDING` | Enclosed landing outside the east doorway |

The new corridor follows the north and east sides of the gallery ring around the atrium opening. It reaches the east doorway from the existing gallery stair. The nine added points are doorway and corridor points. No new room destination was added.

| Still open | Plan evidence |
| --- | --- |
| Offices 2-019 (R.NO. 2002) and 2-020 (R.NO. 2003) | Both doors open into the short diagonal passage. Zooming in shows the northwest wall meeting the parapet beside 2-017 and the southeast wall closing the passage beside 2-023. The partition shared with kitchenette 2-018 also lacks a gap. The two office doors still need a verified campus approach. |
| Theater machine room 2-115 (R.NO. 2034) | The door opens onto the Black Box lift's roof-side service landing. The court stair's handrail and the roof boundaries separate it from the court approach. The wall on the projection catwalk side is continuous. The service landing still needs a verified approach. |
| Exterior gallery flight marked `DN` | The documented First Floor opening is across the curved roof outlines from the Second Floor gallery door. The gray lines over the opening on PVA_F2 belong to the roof layer. The drawing does not establish a continuous Second Floor walking surface from the gallery to the flight. |
| Stair 3 vertical connection | The First Floor crop confirms the corresponding enclosure beside 1-088. Completing the link requires a stair node and approach on `PVA_F1`. The Second Floor stair and its approach are already mapped. |

Terraces 2-013 and 2-042 and the roof or open-below footprints 2-121 and 2-122 remain excluded as described in batch 1. Both apparent terrace 2-013 doors have continuous parapet lines through the thresholds. Terrace 2-042 is enclosed by walls and parapets without a drawn opening.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 650 | 644 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 659 | 653 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` before and after, and opened both overlays and the gallery crop. The ten original WALL findings are identical. Verified sequential IDs, all existing rows and links, weights rounded from 0.98 times the drawn distance, and byte-identical replay of `tools/F_add_pva_f2.py`.

## PVA_F2 Phase 2, batch 4 (in progress)

Rechecked the 315-word Second Floor text layer and the 353-word First Floor text layer against the earlier inventory and the enlarged stair drawings. The Second Floor has 124 existing destinations, including its Stair 3 landing. The stair has the same switchback enclosure and doorway on both drawings. Its lower doorway opens off 1-088, through the double doors from corridor 1-086.

| Added key | Label | Purpose |
| --- | --- | --- |
| `PVA_F1_STX_3` | `Stairs_3` | Lower endpoint of the link to existing `PVA_F2_STX_3` |
| `PVA_F1_D_STX_3` | `Door_Stair_3` | Threshold of the lower stair enclosure |
| `PVA_F1_D_088` | `Door_Outdoor_Corridor_1-088` | Double doorway between 1-086 and the exterior landing |

The lower approach branches from `PVA_F1_RW_0109`, clears the double-door leaves, and enters the stairwell from 1-088. This batch adds the First Floor endpoint and its local approach for the Second Floor stair connection. It adds no Second Floor room. The new inter-floor edge is `STAIRS` with weight 113 and accessibility 0. Lower approach weights follow the First Floor scale of 0.972 per drawn unit.

| Still open | Evidence |
| --- | --- |
| Office 2-019 (R.NO. 2002) and office 2-020 (R.NO. 2003) | The separate office doors are visible, and both exit into the same diagonal passage. The passage meets solid wall or parapet at either end. No doorway or stair connects the passage to another mapped destination in the available plans. |
| Theater machine room 2-115 (R.NO. 2034) | The threshold at the east side of the machine room opens onto a separate roof-side service landing. The Black Box court flight and the projection catwalk have physical boundaries between their approaches and that landing. The documented lift stops below the machine room. |
| Exterior gallery flight marked `DN` | The First Floor plan shows the opening toward the exterior flight. The Second Floor shows the bridge geometry on the roof outlines without a confirmed connection from its gallery doorway to the flight's upper landing. |

These rooms and the exterior flight need a plan or site observation that establishes the missing approaches. The documented exclusions for terraces 2-013 and 2-042 and roof or open-below footprints 2-121 and 2-122 still apply.

| Floor and run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PVA_F2 before | 659 | 653 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| PVA_F2 after | 659 | 653 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| PVA_F1 before | 714 | 708 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| PVA_F1 after | 724 | 718 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran the checker with `--png --max 300` and opened the Second Floor overlays and the lower approach crop. Both floors have their original ten WALL findings. Verified sequential IDs, existing location and edge rows, the lower approach weights, the exact vertical edge, and byte-identical replay of `tools/F_add_pva_f2.py`.

## PVA_F2 Phase 2, batch 5 (in progress)

Rechecked the 315-word Second Floor inventory against the 124 existing destinations and compared the exterior flight on the Plaza, First Floor and Second Floor drawings. The three drawings show the distinctive flight configuration at Plaza stair P065. On the Second Floor, `DN` is printed at the upper landing. The First Floor approach starts at `PVA_F1_C_TH_E_GAL_WALK`, stays west of the gallery wall, and crosses between the piers through the opening under the curved overhead structure.

| Added key | Label | Plan location |
| --- | --- | --- |
| `PVA_F2_ART_STX_P065` | `Stairs_Arts_Terrace_P065` | Upper flight and adjacent landing marked `DN` |
| `PVA_F1_ART_STX_P065` | `Stairs_Arts_Terrace_P065` | Matching First Floor flight and approach from the gallery-side exterior walk |

The Second Floor now has 125 destinations. The new floor-to-floor edge uses `STAIRS`, weight 113 and accessibility 0. The approach ends at the upper landing. The separate route across the Second Floor roof from the gallery doorway remains unverified. Same-floor weights use 0.98 per drawn unit on PVA_F2 and 0.972 on PVA_F1.

| Rooms left out | Plan evidence |
| --- | --- |
| Offices 2-019 (R.NO. 2002) and 2-020 (R.NO. 2003) | The doors open onto a common diagonal passage. The route into that passage is still unverified. It meets solid wall or parapet at both ends, and the shared kitchenette wall has no drawn opening. |
| Theater machine room 2-115 (R.NO. 2034) | The door opens onto a separate roof-side service landing above the lift. The drawing shows barriers on the tested approaches from the court stairs and the projection catwalk. |

Terraces 2-013 and 2-042 and the roof or open-below areas 2-121 and 2-122 retain their earlier exclusions. The closer crop of terrace 2-013 shows two `A-WALL-PRHT` lines across each swing doorway. Both approaches remain excluded pending evidence of a walkable threshold.

| Floor and run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PVA_F2 before | 659 | 653 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| PVA_F2 after | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| PVA_F1 before | 724 | 718 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| PVA_F1 after | 735 | 729 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran the checker with `--png --max 300` before and after. Opened both Second Floor overlays and the route crops for the two landings. Both floors retain the same ten WALL findings. Verified existing rows and links, sequential IDs, the new route weights, and byte-identical replay of `tools/F_add_pva_f2.py`.

## PVA_F2 Phase 2, batch 6 (access blocked)

The room inventory in batches 1–5 was checked against the 315-word Second Floor PDF text layer and its room-number tags. All 125 destinations already in the graph remain represented. The following three rooms show doors, but the plans do not establish walking approaches from the campus graph. This pass added zero room keys or graph edges.

| Room on the plan | Graph status and access evidence |
| --- | --- |
| Office 2-019, R.NO. 2002 (`Office_2002`) | Unmapped. Its door shares the diagonal passage with 2-020. The gap test on the Second Floor wall, glazing, parapet and column linework found only narrow drafting gaps at the ends of the passage. Neither end admits a route with 1.5 plan units of clearance on each side, compared with the roughly 15-unit width of a drawn door. The comparable First Floor approach to offices 1-030 and 1-031 crosses overhead lines through a gap in the walls. The Second Floor wall and parapet geometry differs at that location. |
| Office 2-020, R.NO. 2003 (`Office_2003`) | Unmapped. Its other exterior faces are walls or glazing. Its drawn door reaches the same isolated passage as 2-019. |
| Theater machine room 2-115, R.NO. 2034 (`Machine_Room_2034`) | Unmapped. Its door opens toward a roof-side service landing. The square symbol on that landing is drawn on `A-ROOF`. The corresponding area below contains equipment and shows no stair or ladder to the landing. The short stair west of the machine enclosure is visible through an open-below bay and ends at the enclosure wall on this plan. No documented route from the court stairs, projection catwalk or gallery landing reaches the machine-room door. |

The earlier terrace and open-below exclusions still apply. Closing the three room items requires a marked-up plan, section, or site observation that identifies usable entrances into the office passage and the roof service landing.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` before and after and opened both overlays and the three access crops. The same ten WALL findings remain. Replaying `tools/F_add_pva_f2.py` left the locations, edges and links byte-identical.

## PVA_F2 Phase 2, batch 7 (supplemental plan needed)

Checked the existing 125 named destinations against the previous inventory and the Second Floor PDF's 315-word text layer and R.NO. annotations. The three local PVA PDFs are single-sheet drawings with no embedded attachments. The publicly indexed campus maps and arts facilities pages did not provide a detail drawing that resolves these approaches. AUC identifies its Office of the University Architect's Document Control unit as the holder of project drawings. [Campus maps](https://www.aucegypt.edu/maps), [Arts facilities](https://huss.aucegypt.edu/academics/departments/arts/facilities), [Office of the University Architect](https://www.aucegypt.edu/about/offices/university-architect)

The coordinates below locate the R.NO. tags on the displayed Second Floor page. They distinguish these rooms from repeated R.NO. values elsewhere on the sheet.

| Room on plan | R.NO. tag X, Y | Evidence still needed |
| --- | --- | --- |
| Southeast office 2-019, R.NO. 2002 | 2427.5, 1560.5 | Door from the shared diagonal passage. A marked approach into that passage from corridor 2-017, corridor 2-021, or another documented connection would resolve both offices. |
| Southeast office 2-020, R.NO. 2003 | 2455.0, 1608.0 | Door from the same diagonal passage. Its other exterior faces are walls or glazing in the available sheet. |
| Theater machine room 2-115, R.NO. 2034 | 1294.5, 867.5 | Its east door reaches the small roof service landing. A roof access plan or section showing a staircase or walkable connection to that landing would establish the route. |

No room keys were added. The other exclusions in batch 6 still apply.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` before and after and opened both overlays. The same ten WALL findings remain. `tools/F_add_pva_f2.py` replay was byte-identical, and all existing keys and sequential IDs were verified.

## PVA_F2 Phase 2, batch 8 (access evidence pending)

The inventory still has 125 mapped destinations. The 315-word Second Floor text layer and current graph confirm the three room locations in batch 7. Office 2-019 (R.NO. 2002) and office 2-020 (R.NO. 2003) still need an entrance to their shared passage. Machine room 2-115 (R.NO. 2034) still needs a connection to its roof service landing. No room keys or edges were added.

The public campus map's text view supplied no room-level approach, and the browser session could not access the interactive view. AUC's services page identifies the Arts Center's First Floor roof as a prayer location. It does not identify a route to the Second Floor machine room or show access to the southeast passage. [Campus maps](https://www.aucegypt.edu/maps), [Campus services](https://www.aucegypt.edu/services/other-services)

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran the checker with `--png --max 300` before and after and opened both overlays. The ten prior wall findings are identical. Replaying `tools/F_add_pva_f2.py` left the location, edge, and link files byte-identical.

## PVA_F2 Phase 2, batch 9 (as-built access needed)

Rechecked the Second Floor drawing's 315-word text layer, the R.NO. tags for the three open items, and the current graph. The existing inventory in batches 1-5 accounts for 125 mapped destinations: 85 rooms, 8 restrooms, 10 other destinations, 13 stair landings, 2 elevators, and 7 outdoor destinations. This pass added zero rooms or edges.

| Room left out | Confirmed plan evidence |
| --- | --- |
| Office 2-019, R.NO. 2002 | Its doorway opens into the same passage as 2-020. Aligning the two floor plans on the identical corners of the office wall projects the First Floor approach into the passage at about (2410.12, 1580.88) and (2413.84, 1579.74). The lines crossed on the First Floor are overhead outlines, and the lines crossed on the Second Floor are on the parapet layer. |
| Office 2-020, R.NO. 2003 | Its doorway opens into the shared passage. At the 2-021 end, a solid wall spans the passage at roughly X 2415-2432 and Y 1636-1640, with no doorway through that wall on the sheet. |
| Theater machine room 2-115, R.NO. 2034 | Its door swings onto the small roof service landing. The five tread lines west of the enclosure match those drawn inside First Floor electrical room 1027 to within 0.11 plan units after aligning the drawings. The Second Floor shows those treads inside the open-below bay and shows no opening from the stair into the machine room or its landing. |

The three rooms have drawn doors and remain open items. Completion requires an as-built plan, section, or site observation showing a walking entrance to the shared office passage and the machine-room landing. The earlier exclusions for terraces 2-013 and 2-042 and roof or open-below footprints 2-121 and 2-122 still apply.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` before and after and opened both overlays and door detail crops. Verified sequential IDs, unique keys, and valid edge endpoints. Replaying `tools/F_add_pva_f2.py` requested no writes.

## PVA_F2 Phase 2, batch 10 (room inventory reconciled, access pending)

The Second Floor PDF contains 315 text words and 103 distinct R.NO. markers with number annotations. The tag inventory matches 99 existing destinations by room number and location. The graph contains 26 additional destinations identified by a drawing number, room function, or landing. Their existing keys and labels are listed below. This pass added zero rooms and zero edges.

The backup PVA sheets match the repository's three PDFs byte for byte. The PVA_F2 sketch provides a partial graph over the same plan. A targeted Google Drive search yielded no supplemental drawing.

| Unmapped plan space | R.NO. | Why it is left out |
| --- | --- | --- |
| Southeast office 2-019 | 2002 | Opens onto the shared passage. The parapet blocks the approach projected from the floor below. |
| Southeast office 2-020 | 2003 | Opens onto the same passage. The wall at the 2-021 end spans the passage without a gap. |
| Theater machine room 2-115 | 2034 | Opens onto the roof service landing. The Black Box court stair footprint appears in the Plaza and both upper drawings. The Second Floor sheet gives no walkable continuation from that flight to the service landing. |
| Information Center terrace 2-013 | 2010 | Both apparent door swings have a continuous parapet across their thresholds. |
| Southwest terrace 2-042 | No R.NO. | The wall along corridor 2-037 is continuous, and the outline shows no other walking entrance. |
| Roof and open-below footprints 2-121 and 2-122 | No R.NO. | The sheet shows roof or open-below areas without Second Floor doorways. |

The office passage and the machine-room landing still need an as-built detail or site observation marking how to reach them on foot. These three rooms remain open items.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` before and after and opened both overlays. Verified sequential IDs, unique keys, valid edge endpoints, and that replaying `tools/F_add_pva_f2.py` requested no file writes.

<details>
<summary>PVA_F2 mapped destination inventory (125)</summary>

| R.NO. or drawing number | Existing key | Existing label |
| --- | --- | --- |
| 2001 | `PVA_F2_ART_2001` | `Meeting_Room_2001` |
| 2002 | `PVA_F2_ART_2002` | `Storage_2002` |
| 2003 | `PVA_F2_ART_2003` | `Open_Office_2003` |
| 2004 | `PVA_F2_ART_2004` | `Office_2004` |
| 2005 | `PVA_F2_ART_2005` | `Electrical_Room_2005` |
| 2006 | `PVA_F2_ART_2006` | `Restroom_2006` |
| 2007 | `PVA_F2_ART_2007` | `Restroom_2007` |
| 2008 | `PVA_F2_ART_2008` | `Office_2008` |
| 2009 | `PVA_F2_ART_2009` | `Office_2009` |
| 2010 | `PVA_F2_ART_2010` | `Office_2010` |
| 2011 | `PVA_F2_ART_2011` | `Office_2011` |
| 2012 | `PVA_F2_ART_2012` | `Office_2012` |
| 2013 | `PVA_F2_ART_2013` | `Office_2013` |
| 2014 | `PVA_F2_ART_2014` | `Office_2014` |
| 2015 | `PVA_F2_ART_2015` | `Office_2015` |
| 2016 | `PVA_F2_ART_2016` | `Kitchenette_2016` |
| 2017 | `PVA_F2_ART_2017` | `Office_2017` |
| 2018 | `PVA_F2_ART_2018` | `Office_2018` |
| 2019 | `PVA_F2_ART_2019` | `Office_2019` |
| 2020 | `PVA_F2_ART_2020` | `Office_2020` |
| 2021 | `PVA_F2_ART_2021` | `Office_2021` |
| 2022 | `PVA_F2_ART_2022` | `Office_2022` |
| 2023 | `PVA_F2_ART_2023` | `Office_2023` |
| 2024 | `PVA_F2_ART_2024` | `Office_2024` |
| 2025 | `PVA_F2_ART_2025` | `Office_2025` |
| 2026 | `PVA_F2_ART_2026` | `Office_2026` |
| 2027 | `PVA_F2_ART_2027` | `Office_2027` |
| 2028 | `PVA_F2_ART_2028` | `Office_2028` |
| 2029 | `PVA_F2_ART_2029` | `Office_2029` |
| 2030 | `PVA_F2_ART_2030` | `Office_2030` |
| 2031 | `PVA_F2_ART_2031` | `Office_2031` |
| 2001 | `PVA_F2_2001` | `Lounge_2001` |
| 2002 | `PVA_F2_2002` | `Storage_2002` |
| 2003 | `PVA_F2_2003` | `Open_Office_2003` |
| 2004 | `PVA_F2_2004` | `Dean_Office_2004` |
| 2005 | `PVA_F2_2005` | `Office_2005` |
| 2006 | `PVA_F2_2006` | `Meeting_Room_2006` |
| 2007 | `PVA_F2_2007` | `Restroom_2007` |
| 2008 | `PVA_F2_2008` | `Office_2008` |
| 2009 | `PVA_F2_2009` | `Janitor_2009` |
| 2010 | `PVA_F2_2010` | `Restroom_2010` |
| 2011 | `PVA_F2_2011` | `Office_2011` |
| 2012 | `PVA_F2_2012` | `Service_Room_2012` |
| 2013 | `PVA_F2_2013` | `Electrical_Room_2013` |
| 2014 | `PVA_F2_2014` | `Kitchenette_2014` |
| 2020 | `PVA_F2_2020` | `Room_2020` |
| 2021 | `PVA_F2_2021` | `Meeting_Room_2021` |
| 2022 | `PVA_F2_2022` | `Office_2022` |
| 2023 | `PVA_F2_2023` | `Office_2023` |
| 2024 | `PVA_F2_2024` | `Electrical_Room_2024` |
| 2025 | `PVA_F2_2025` | `Janitor_2025` |
| 2026 | `PVA_F2_2026` | `Office_2026` |
| 2027 | `PVA_F2_2027` | `Restroom_2027` |
| 2028 | `PVA_F2_2028` | `Office_2028` |
| 2029 | `PVA_F2_2029` | `Restroom_2029` |
| 2030 | `PVA_F2_2030` | `Office_2030` |
| 2031 | `PVA_F2_2031` | `IT_Room_2031` |
| 2032 | `PVA_F2_2032` | `Office_2032` |
| 2001 | `PVA_F2_NE_2001` | `Kitchenette_2001` |
| 2002 | `PVA_F2_NE_2002` | `Janitor_2002` |
| 2003 | `PVA_F2_NE_2003` | `Restroom_2003` |
| 2004 | `PVA_F2_NE_2004` | `Restroom_2004` |
| 2005 | `PVA_F2_NE_2005` | `Office_Suite_2005` |
| 2005A | `PVA_F2_NE_2005A` | `Office_2005A` |
| 2005B | `PVA_F2_NE_2005B` | `Office_2005B` |
| 2005C | `PVA_F2_NE_2005C` | `Office_2005C` |
| 2005D | `PVA_F2_NE_2005D` | `Office_2005D` |
| 2005E | `PVA_F2_NE_2005E` | `Office_2005E` |
| 2006 | `PVA_F2_NE_2006` | `Electrical_Room_2006` |
| 2007 | `PVA_F2_NE_2007` | `Office_2007` |
| 2008 | `PVA_F2_NE_2008` | `Kitchenette_2008` |
| 2009 | `PVA_F2_NE_2009` | `Trash_Chute_2009` |
| 2011 | `PVA_F2_NE_2011` | `Office_2011` |
| 2012 | `PVA_F2_NE_2012` | `Office_2012` |
| 2013 | `PVA_F2_NE_2013` | `Office_2013` |
| 2014 | `PVA_F2_NE_2014` | `Office_2014` |
| 2015 | `PVA_F2_NE_2015` | `Office_2015` |
| 2001 | `PVA_F2_SE_2001` | `Kitchenette_2001` |
| 2004 | `PVA_F2_SE_2004` | `Office_2004` |
| 2005 | `PVA_F2_SE_2005` | `Office_2005` |
| 2006 | `PVA_F2_SE_2006` | `Office_2006` |
| 2007 | `PVA_F2_SE_2007` | `Office_2007` |
| 2008 | `PVA_F2_SE_2008` | `Office_2008` |
| 2009 | `PVA_F2_SE_2009` | `Office_2009` |
| 2013 | `PVA_F2_SE_2013` | `Office_2013` |
| 2014 | `PVA_F2_SE_2014` | `Office_2014` |
| 2033 | `PVA_F2_SE_2033` | `Office_2033` |
| 2034 | `PVA_F2_SE_2034` | `Office_2034` |
| 2035 | `PVA_F2_SE_2035` | `Office_2035` |
| 2036 | `PVA_F2_SE_2036` | `Office_2036` |
| 2037 | `PVA_F2_SE_2037` | `Office_2037` |
| 2038 | `PVA_F2_SE_2038` | `Office_2038` |
| 2015 | `PVA_F2_SW_2015` | `Office_2015` |
| 2016 | `PVA_F2_SW_2016` | `Office_2016` |
| 2017 | `PVA_F2_SW_2017` | `Office_2017` |
| 2018 | `PVA_F2_SW_2018` | `Office_2018` |
| 2019 | `PVA_F2_SW_2019` | `Office_2019` |
| 2032 | `PVA_F2_TH_2032` | `Dimmer_Room_2032` |
| 2033 | `PVA_F2_TH_2033` | `Projection_Room_2033` |
| No tag | `PVA_F2_ART_ELEVATOR` | `Elevator_South_Arts` |
| 2-105 | `PVA_F2_ART_L105` | `Terrace_2-105` |
| 2-109 | `PVA_F2_ART_L109` | `Terrace_2-109` |
| No tag | `PVA_F2_ART_STX_EAST` | `Stairs_South_Arts_East` |
| No tag | `PVA_F2_ART_STX_GALLERY_W` | `Stairs_Gallery_West` |
| No tag | `PVA_F2_ART_STX_MUSIC` | `Stairs_Arts_West` |
| No tag | `PVA_F2_ART_STX_P065` | `Stairs_Arts_Terrace_P065` |
| 2-071 | `PVA_F2_L071` | `Terrace_2-071` |
| 2-118 | `PVA_F2_L118` | `Terrace_2-118` |
| 2-119 | `PVA_F2_L119` | `Terrace_2-119` |
| No tag | `PVA_F2_NE_ELEVATOR` | `Elevator_Information_Center_East` |
| 2-001 | `PVA_F2_NE_L001` | `Lobby_2-001` |
| No tag | `PVA_F2_NE_STX_EAST` | `Stairs_Information_Center_East` |
| No tag | `PVA_F2_NE_STX_WEST` | `Stairs_Information_Center_West` |
| 2-029 | `PVA_F2_SE_L029` | `Office_2-029` |
| 2-030 | `PVA_F2_SE_L030` | `Office_2-030` |
| 2-031 | `PVA_F2_SE_L031` | `Terrace_2-031` |
| No tag | `PVA_F2_SE_SENATE` | `Senate_and_AUC_Forum` |
| 2-017 | `PVA_F2_SE_STX_NORTH` | `Stairs_Southeast_2-017` |
| No tag | `PVA_F2_SE_STX_SOUTH_W` | `Stairs_Southeast_South_West` |
| No tag | `PVA_F2_STX1` | `Stairs_Provisional_1` |
| No tag | `PVA_F2_STX2` | `Stairs_Provisional_2` |
| No tag | `PVA_F2_STX_3` | `Stairs_3` |
| 2-040 | `PVA_F2_SW_L040` | `Terrace_2-040` |
| No tag | `PVA_F2_TH_STX_E` | `Stairs_Main_Theater_East` |
| No tag | `PVA_F2_TH_STX_W` | `Stairs_Main_Theater_West` |

</details>

## PVA_F2 Phase 2, batch 11 (office terrace added)

The plan still has 103 R.NO. tags, of which 99 match existing destinations. The previous inventory lists the 125 destinations already in the graph. A second pass over the door-swing curves and zoomed plan crops identified an additional furnished terrace without a tag or drawing number. The graph now has 126 destinations.

| Plan space | Added key | Added label |
| --- | --- | --- |
| Private terrace off arts office 2-100, R.NO. 2021 | `PVA_F2_ART_2021_TERRACE` | `Terrace_Office_2021` |
| Office-to-terrace doorway | `PVA_F2_D_ART_2021_TERRACE` | `Door_ART_2021_TERRACE` |
| Aisle and threshold approach inside the office | `PVA_F2_C_ART_2021_TERRACE_AISLE_N`, `PVA_F2_C_ART_2021_TERRACE_AISLE_S`, `PVA_F2_C_ART_2021_TERRACE_FRONT` | `Corridor_ART_2021_TERRACE_AISLE_N`, `Corridor_ART_2021_TERRACE_AISLE_S`, `Corridor_ART_2021_TERRACE_FRONT` |

The terrace opens only into the office. Its route branches from the existing interior point `PVA_F2_C_ART_2021_INSIDE`, follows the clear aisle west of the table, and crosses the terrace doorway. The five new edges use 0.98 times the drawn distance, rounded to plan-length weights.

| Room left out | Evidence needed |
| --- | --- |
| Southeast office 2-019, R.NO. 2002 | Walking entrance into the shared passage. The plan shows a parapet across the northern approach. |
| Southeast office 2-020, R.NO. 2003 | Walking entrance into the same passage. The southern approach meets the continuous wall at 2-021. |
| Theater machine room 2-115, R.NO. 2034 | Walking connection to the roof service landing at its door. The visible court stairs and theater catwalk do not establish that connection. |

Terraces 2-013 and 2-042 and the roof and open-below footprints 2-121 and 2-122 retain the exclusions recorded in batch 10.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 662 | 655 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 667 | 660 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran the checker with `--png --max 300` before and after. Inspected the checker overlays and a route crop at the terrace doorway. Verified existing location and edge rows, the links file, sequential IDs, new edge weights, and byte-identical replay of `tools/F_add_pva_f2.py`.

## PVA_F2 Phase 2, batch 12 (Information Center roof landing added)

Rechecked the Second Floor's 315 text words, all 103 R.NO. markers, and 163 distinct hinge positions extracted from the door-swing curves. The numbered inventory in batch 10 and the office terrace in batch 11 account for the 126 previously mapped destinations. The survey identified one additional unnumbered exterior landing off lobby 2-001. The graph now has 127 destinations.

| Plan space | Added key | Added label |
| --- | --- | --- |
| Roof landing west of Information Center lobby 2-001 | `PVA_F2_NE_ROOF_LANDING` | `Roof_Landing_Information_Center_2-001` |
| West door of lobby 2-001 | `PVA_F2_D_NE_ROOF_LANDING` | `Door_NE_ROOF_LANDING` |
| Inside approach to the west door | `PVA_F2_C_NE_ROOF_LANDING_FRONT` | `Corridor_NE_ROOF_LANDING_FRONT` |

The plan shows an outward door swing across a gap between the lobby's west jambs. The route starts at the existing lobby point and ends on the clear apron immediately outside. The three corridor edges have weights 18, 10, and 14, rounded from 0.98 times the respective drawn distances.

| Room left out | Evidence needed |
| --- | --- |
| Southeast office 2-019, R.NO. 2002 | A walking entrance to its shared passage. The northern approach meets the parapet. |
| Southeast office 2-020, R.NO. 2003 | A walking entrance to the same passage. The southern approach meets the wall at 2-021. |
| Theater machine room 2-115, R.NO. 2034 | A walking route to its separate roof service landing. The visible door faces the landing, with no verified connection to adjacent circulation. |

The exclusions for terraces 2-013 and 2-042 and roof or open-below footprints 2-121 and 2-122 still apply. The three rooms above keep the floor open.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 667 | 660 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 670 | 663 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` before and after. Inspected the checker overlay and the route crop at the west door. Verified the existing location and edge rows, the links file, sequential IDs, new weights, and byte-identical replay of `tools/F_add_pva_f2.py`.

## PVA_F2 Phase 2, batch 13 (stair and landing audit)

The plan still has 103 R.NO. tags, 99 of which match the tagged destinations listed in batch 10. The graph has 127 existing destinations, including 13 stairs and 2 lifts with matching First Floor edges. All 13 stair links have accessibility 0, and both lift links have accessibility 1. This pass added zero rooms or edges.

Reviewed the stair runs in the Second Floor drawing against the First Floor and Plaza drawings. The exterior bridge south of corridor 2-035, including the treads and direction arrow beyond the building edge, is drawn on `A-FLOR-OVHD`. The sheet gives no evidence of a walkable connection from 2-035 onto that overhead bridge. The separate switchback stair west of 2-035 already has a First Floor link. The north Information Center exterior stair outlines repeat on the lower sheet, and the Second Floor sheet gives no confirmed continuation from the mapped lobby roof landing to those flights.

| Room still left out | Evidence needed |
| --- | --- |
| Offices 2-019 (R.NO. 2002) and 2-020 (R.NO. 2003) | A marked walking entrance to their shared passage, where the plan shows a parapet at the north end and a solid wall at the south end. |
| Theater machine room 2-115 (R.NO. 2034) | A section or site observation showing how to reach the service landing at the machine-room door. The drawing does not establish a connection from the court stairs or the catwalk. |

Terraces 2-013 and 2-042 and roof or open-below footprints 2-121 and 2-122 retain the exclusions in batch 10. The three rooms above keep the floor open pending access evidence.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 670 | 663 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 670 | 663 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran the checker with `--png --max 300` before and after and opened both overlays. Verified sequential IDs, valid edge endpoints, and replay of `tools/F_add_pva_f2.py` without file writes.

## PVA_F2 Phase 2, batch 14 (access evidence pending)

Reconciled the 315 PyMuPDF text words and 103 R.NO. markers with the room inventory in batch 10 and the two unnumbered additions in batches 11 and 12. The graph has 127 existing destinations. The drawing labels and zoomed crops confirm that 2-009 Storage is the furnished room at `PVA_F2_NE_2007` (`Office_2007`), 2-058 Lounge is the same space as `PVA_F2_2001` (`Lounge_2001`), and the lounge and kitchenette labels for 2-066 share the enclosure at `PVA_F2_2014` (`Kitchenette_2014`). The doorway audit extracted 163 distinct swing hinges and reviewed all 21 hinges more than 18 plan units from a graph edge. Those openings lead to rooms already inventoried, circulation areas, or the excluded spaces below. Rooms added in this pass were zero.

| Room on plan | R.NO. tag X, Y | Evidence still needed |
| --- | --- | --- |
| Southeast office 2-019, R.NO. 2002 | 2427.5, 1560.5 | The office door faces the shared passage. The parapet along the passage joins a solid wall at each end. A marked walking entrance to the passage would establish access to both offices. |
| Southeast office 2-020, R.NO. 2003 | 2455.0, 1608.0 | The second office door faces the same passage. The partition to 2-021 has no doorway. |
| Theater machine room 2-115, R.NO. 2034 | 1294.5, 867.5 | The east door opens onto the roof-side service landing. The short flight shown in First Floor electrical room 1-117 appears within a crossed opening on the Second Floor and ends at the continuous west wall of the machine enclosure. The upper catwalk and court stair do not show a connection to the landing. A section or site observation would need to identify the approach. |

Terrace 2-013 (R.NO. 2010) has a parapet through the two drawn thresholds. Terrace 2-042 has a continuous perimeter at its adjacent corridor. The areas labeled 2-121 and 2-122 are roofs or open-below footprints with no verified walking entrance. The two offices and machine room have visible doors, so their access remains an open Phase 2 item.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 670 | 663 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 670 | 663 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran the checker with `--png --max 300` before and after and opened both overlays. Verified sequential IDs, unique keys, valid edge endpoints, and replay of `tools/F_add_pva_f2.py` without file writes.

## PVA_F2 Phase 2, batch 15 (Information Center roof stair added)

Matched the 103 R.NO. markers to number annotations and compared the 315 text words and enlarged plan crops with the inventory in batches 10–14. The same 99 tagged destinations were already in the graph. Four tags still lack a graph destination, including terrace 2-013. The graph had 127 destinations before this pass and now has 128.

The Second Floor shows an unnumbered L-shaped stair off the north door of Information Center corridor 2-002. The doorway opens onto the apron at the foot of the first flight. The First Floor and Plaza drawings show occupied space below the stair footprint. AUC identifies the Information Center's Second Floor roof as a prayer location. The new route reaches the stair from 2-002. The repository floor plans give no upper roof endpoint for an inter-floor edge. [AUC Services on Campus](https://www.aucegypt.edu/ar/node/1684)

| Plan space | Added key | Added label |
| --- | --- | --- |
| Information Center roof stair, unnumbered | `PVA_F2_NE_STX_ROOF` | `Stairs_Information_Center_Roof` |
| North doorway of corridor 2-002 | `PVA_F2_D_NE_STX_ROOF` | `Door_Information_Center_Roof_Stair` |
| Corridor centerline facing the door | `PVA_F2_C_NE_STX_ROOF_FRONT` | `Corridor_NE_STX_ROOF_FRONT` |
| Exterior apron and foot of the lower flight | `PVA_F2_C_NE_STX_ROOF_APRON`, `PVA_F2_C_NE_STX_ROOF_FOOT` | `Corridor_NE_STX_ROOF_APRON`, `Corridor_NE_STX_ROOF_FOOT` |

Split the 2-002 edge between `PVA_F2_C_NE_002_W` and `PVA_F2_C_NE_2002_FRONT` at the centerline point opposite the door. The route crosses the threshold and turns on the apron before reaching the lower flight. New weights are the drawn lengths multiplied by 0.98 and rounded. The edge onto the flight is `STAIRS` with accessibility 0. Verified the route crop, sequential IDs, existing keys, edge endpoints, PVA links, and byte-identical replay of `tools/F_add_pva_f2.py`.

| Room left out | Evidence still needed |
| --- | --- |
| Southeast office 2-019 (R.NO. 2002) | A walking entrance into the common passage behind the parapet along corridor 2-017. |
| Southeast office 2-020 (R.NO. 2003) | A walking entrance into the same passage. Its south end meets the solid wall at 2-021. |
| Theater machine room 2-115 (R.NO. 2034) | A connection to the separate service landing at its east door. The short flight shown below ends against the enclosure wall on this sheet. |

Terrace 2-013 (R.NO. 2010), terrace 2-042, and the roof and open-below footprints 2-121 and 2-122 retain the exclusions in batch 10. The two offices and the machine room still keep Phase 2 open.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 670 | 663 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 675 | 668 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `PYTHONPATH=tools/.pylib python tools/check_paths.py PVA_F2 --png --max 300` before and after and opened both overlays. The ten WALL findings match the baseline.

## PVA_F2 Phase 2, batch 16 (projection booth stair added)

The 315 text words and 103 R.NO. markers still reconcile to the tagged-room inventory in batch 10, with 99 tagged destinations represented. The graph had 128 destinations before this pass. Comparing the stair, hidden-line, and overhead layers across the PVA sheets identified an unnumbered flight inside the existing projection booth, 2-116 (R.NO. 2033). The visible treads in First Floor control room 1-121 (R.NO. 1025) align with that flight, and the remaining treads are drawn overhead on the First Floor. The graph now has 129 destinations.

| Plan space | Added key | Added label |
| --- | --- | --- |
| Upper end of the projection booth stair | `PVA_F2_TH_STX_PROJECTION` | `Stairs_Projection_Room_2033` |
| Approach inside the booth | `PVA_F2_C_TH_PROJECTION_STAIR_AISLE`, `PVA_F2_C_TH_PROJECTION_STAIR_TURN`, `PVA_F2_C_TH_PROJECTION_STAIR_HEAD` | `Corridor_TH_PROJECTION_STAIR_AISLE`, `Corridor_TH_PROJECTION_STAIR_TURN`, `Corridor_TH_PROJECTION_STAIR_HEAD` |

The stair opens directly into the booth at its east end. The route uses the existing booth opening `PVA_F2_D_TH_2033` and room point `PVA_F2_TH_2033`, then follows the aisle to the top tread. The four added edge weights are 12, 52, 33, and 19, rounded from 0.98 times the drawn length. The edge onto the flight is `STAIRS` with accessibility 0. The lower end in 1-121 still needs a First Floor stair node and inter-floor edge.

| Room left out | Evidence still needed |
| --- | --- |
| Southeast office 2-019 (R.NO. 2002) | A walking entrance through the continuous boundary of the shared passage. The parapet separates the passage from 2-017. |
| Southeast office 2-020 (R.NO. 2003) | Access from the same passage. The wall at 2-021 closes its south end. |
| Theater machine room 2-115 (R.NO. 2034) | A walking connection to the east door's roof service landing. The projection booth stair connects a different pair of spaces. |

Rechecked the clear areas reachable from corridors 2-017 and 2-021, the theater catwalk, and the Information Center hall using the PDF wall, parapet, railing, roof, and floor-opening layers. These approaches stop at the drawn barriers. Terrace 2-013 (R.NO. 2010), terrace 2-042, and roof and open-below footprints 2-121 and 2-122 retain the exclusions in batch 10.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 675 | 668 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 679 | 672 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran the checker with `--png --max 300` before and after and opened both overlays and the booth approach crop. Verified all four added weights, sequential IDs, floor-only additions, existing keys and links, and byte-identical replay of `tools/F_add_pva_f2.py`. Phase 2 remains open.
