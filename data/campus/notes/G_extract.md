# Job G — Phase 2 room extraction

## LIB_G — Phase 2 finished

Inventoried page 1 of the Garden Level library plan. PyMuPDF returned four E03-7 markings in the text layer. The room tags are drawn as vectors. I read the rotated R.NO. tags in enlarged crops and compared the 76 tags with the original keys and their positions. The plan supplies numbers, so the inventory uses the graph labels for room names.

| Plan R.NO. | Existing graph label | Phase 2 result |
| --- | --- | --- |
| G001 | `Study_Room_G001` | Already represented |
| G002 | `Study_Room_G002` | Already represented |
| G003 | `Study_Room_G003` | Already represented |
| G004 | `Study_Carrel_G004` | Already represented |
| G005 | `Study_Carrel_G005` | Already represented |
| G006 | `Study_Carrel_G006` | Already represented |
| G007 | `Study_Carrel_G007` | Already represented |
| G008 | `Study_Carrel_G008` | Already represented |
| G009 | `Study_Carrel_G009` | Already represented |
| G010 | `Study_Carrel_G010` | Already represented |
| G011 | `Study_Carrel_G011` | Already represented |
| G012 | `Study_Carrel_G012` | Already represented |
| G013 | `Study_Carrel_G013` | Already represented |
| G014 | `Study_Carrel_G014` | Already represented |
| G015 | `Study_Carrel_G015` | Already represented |
| G016 | `Room_G016` | Already represented |
| G017 | `Restroom_G017` | Already represented |
| G018 | `Restroom_G018` | Already represented |
| G019 | `Lounge_G019` | Already represented |
| G020 | `Office_G020` | Already represented |
| G021 | `Room_G021` | Already represented |
| G022 | `Library_Work_Area_G022` | Already represented |
| G023 | `Office_G023` | Already represented |
| G024 | `Office_G024` | Already represented |
| G025 | `Room_G025` | Already represented |
| G026 | `Office_G026` | Already represented |
| G027 | `Meeting_Room_G027` | Already represented |
| G028 | `Office_G028` | Already represented |
| G029 | `Office_Area_G029` | Already represented |
| G030 | `Room_G030` | Already represented |
| G031 | `Room_G031` | Already represented |
| G032 | `Office_G032` | Already represented |
| G033 | `Office_G033` | Already represented |
| G034 | `Office_G034` | Already represented |
| G035 | `Office_G035` | Already represented |
| G036 | `Office_G036` | Already represented |
| G037 | `Office_G037` | Already represented |
| G038 | `Office_G038` | Already represented |
| G039 | `Office_G039` | Already represented |
| G040 | `Meeting_Room_G040` | Already represented |
| G041 | `Room_G041` | Already represented |
| G042 | `Room_G042` | Already represented |
| G043 | `Study_Room_G043` | Pin and doorway corrected |
| G044 | `Storage_G044` | Pin and doorway corrected |
| G045 | `Room_G045` | Already represented |
| G046 | `Room_G046` | Pin and doorway corrected |
| G047 | `Room_G047` | Already represented |
| G048 | `Office_G048` | Already represented |
| G049 | `Room_G049` | Already represented |
| G050 | `Room_G050` | Already represented |
| G051 | `Room_G051` | Already represented |
| G052 | `Room_G052` | Already represented |
| G053 | `Corridor_G053` | Already represented |
| G054 | `Room_G054` | Already represented |
| G055 | `Room_G055` | Already represented |
| G056 | `Room_G056` | Already represented |
| G057 | `Room_G057` | Already represented |
| G058 | `Room_G058` | Already represented |
| G059 | `Office_G059` | Already represented |
| G060 | `Room_G060` | Already represented |
| G061 | `Room_G061` | Already represented |
| G062 | `Room_G062` | Already represented |
| G063 | `Large_Room_G063` | Already represented |
| G064 | `Shelving_Area_G064` | Already represented |
| G065 | `Room_G065` | Already represented |
| G066 | `Room_G066` | Already represented |
| G067 | `Room_G067` | Pin and doorway corrected |
| G068 | `Restroom_G068` | Pin and doorway corrected |
| G069 | `Restroom_G069` | Already represented |
| G070 | `Restroom_G070` | Already represented |
| G071 | `Reading_Area_G071` | Already represented |
| G072 | `Office_G072` | Already represented |
| G073 | `Office_G073` | Already represented |
| G074 | `Office_G074` | Already represented |
| G075 | `Room_G075` | Already represented |
| G076 | `Room_G076` | Already represented |

The four interior stairs and three elevator shafts were already represented. They are the north, west, central and east stairs (`LIB_G_ST01` through `LIB_G_ST04`) and the north, south and west elevators (`LIB_G_ET01` through `LIB_G_ET03`). Their existing inter-floor edges remain in the graph. The terrace entrance was already represented by `LIB_G_EN01`.

**Added destination**

| Plan tag | Key | Label |
| --- | --- | --- |
| L-081 | `LIB_G_L081` | `Study_Terrace_L081` |

The furnished terrace gets a pin beside its tag, an aisle turn clear of the chairs, and a connection through `LIB_G_D_L081` (`Door_L081`). The doorway and its indoor approach split the existing terrace entrance edge. G043, G044, G046, G067 and G068 retain their original keys and now connect to the adjoining corridor through their own doorways. The former G067 approach passed through G068. All added or changed edges use the established 1.6 scale.

**Rooms left out**

None of the 76 R.NO. spaces were omitted. L-036, L-041 and L-080 are vestibules. The desk by the central stairs is open to the reading floor. The west bays run along a drawing break and have no identifiable room tags or confirmed access. L-049 and L-084/L-085 show the south tunnel landing and approach. The drawing does not establish a matched, walkable tunnel connection. L-082/L-083 and the steps at the east façade are exterior site circulation.

| Checker | Points | Edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 439 | 442 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 447 | 450 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |

The same 15 WALL edges from the baseline remain open, including the previously documented G047 access issue. The new approaches were checked against the final overlay at `data/campus/check/LIB_G.png`. Existing keys, consecutive IDs, edge endpoints, weights and file hashes after reapplication were verified. Reproduce with `python tools/G_add_lib_g.py`.

## LIB_P — Phase 2 finished

Read page 1 of the Plaza Level library plan. PyMuPDF returned eight isolated digits in the text layer. Enlarged crops of the drawn room tags show P001–P066 and a second P039. The names below follow the graph labels or the visible room use where a label was added or corrected.

| Plan R.NO. | Room label | Phase 2 result |
| --- | --- | --- |
| P001 | `Study_Room_P001` | Already represented |
| P002 | `Study_Room_P002` | Already represented |
| P003 | `Study_Room_P003` | Already represented |
| P004 | `Study_Room_P004` | Already represented |
| P005 | `Study_Room_P005` | Already represented |
| P006 | `Room_P006` | Already represented |
| P007 | `Room_P007` | Already represented |
| P008 | `Office_Area_P008` | Already represented |
| P009 | `Office_P009` | Already represented |
| P010 | `Office_P010` | Already represented |
| P011 | `Office_P011` | Already represented |
| P012 | `Office_P012` | Already represented |
| P013 | `Office_P013` | Already represented |
| P014 | `Office_P014` | Existing pin moved from P013 to its own office and doorway |
| P015 | `Study_Room_P015` | Already represented |
| P016 | `Study_Room_P016` | Already represented |
| P017 | `Study_Room_P017` | Already represented |
| P018 | `Room_P018` | Already represented |
| P019 | `Office_P019` | Already represented |
| P020 | `Study_Room_P020` | Already represented |
| P021 | `Study_Room_P021` | Already represented |
| P022 | `Office_P022` | Already represented |
| P023 | `Restroom_P023` | Already represented |
| P024 | `Office_P024` | Already represented |
| P025 | `Office_P025` | Already represented |
| P026 | `Office_P026` | Already represented |
| P027 | `Library_Office_P027` | Already represented |
| P028 | `Meeting_Room_P028` | Already represented |
| P029 | `Office_P029` | Already represented |
| P030 | `Office_P030` | Already represented |
| P031 | `Office_P031` | Already represented |
| P032 | `Office_P032` | Already represented |
| P033 | `Office_P033` | Already represented |
| P034 | `Office_P034` | Already represented |
| P035 | `Study_Room_P035` | Already represented |
| P036 | `Office_P036` | Existing pin moved from P066 to its own office and doorway |
| P037 | `Office_P037` | Already represented |
| P038 | `Office_P038` | Already represented |
| P039 | `Office_P039` | Northwest office already represented |
| P039, central | `Room_P039_Central` | Added as a distinct room above the west elevator |
| P040 | `Office_P040` | Already represented |
| P041 | `Office_P041` | Already represented |
| P042 | `Office_P042` | Already represented |
| P043 | `Office_P043` | Already represented |
| P044 | `Office_P044` | Already represented |
| P045 | `Office_P045` | Already represented |
| P046 | `Office_P046` | Already represented |
| P047 | `Office_P047` | Already represented |
| P048 | `Office_P048` | Already represented |
| P049 | `Office_P049` | Already represented |
| P050 | `Office_P050` | Already represented |
| P051 | `Study_Room_P051` | Already represented |
| P052 | `Study_Room_P052` | Existing pin moved from P027 to its own room and doorway |
| P053 | `Restroom_P053` | Already represented |
| P054 | `Restroom_P054` | Already represented |
| P055 | `Room_P055` | Already represented |
| P056 | `Restroom_P056` | Already represented |
| P057 | `Restroom_P057` | Already represented |
| P058 | `Room_P058` | Already represented |
| P059 | `Office_P059` | Already represented |
| P060 | `Room_P060` | Already represented |
| P061 | `Reading_and_Shelving_P061` | Already represented |
| P062 | `Room_P062` | Already represented |
| P063 | `Office_P063` | Already represented |
| P064 | `Office_P064` | Already represented |
| P065 | `Office_P065` | Already represented |
| P066 | `Meeting_Room_P066` | Added as a distinct meeting room |

The four interior stairs and three elevator shafts were already in the graph. They are the north, west, central and east stairs (`LIB_P_ST01`–`LIB_P_ST04`) and the north, south and west elevators (`LIB_P_ET01`–`LIB_P_ET03`). Their existing inter-floor edges remain in place.

**Added rooms**

| Plan tag | Key | Label |
| --- | --- | --- |
| P039, central | `LIB_P_P039_CENTRAL` | `Room_P039_Central` |
| P066 | `LIB_P_P066` | `Meeting_Room_P066` |

The central P039 has its own north doorway and a split in the adjoining corridor. P066 uses the east doorway and the aisle south of the meeting table. Its pin sits in the clear aisle near the tagged end of the table. The previous `Meeting_Room_P036` pin was inside P066. Its existing key `LIB_P_P036` now identifies `Office_P036` in the room marked P036. New and changed edges use the floor median of 1.6 times plan distance.

**Rooms left out**

None of the 67 spaces with R.NO. tags were omitted. The horizontal P-060 tag lies in the open reading floor already represented by P061. The crossed-out P-059 area is an opening below the floor. The exterior stair runs and lower exterior outlines, including the steps outside the west entry, are site circulation. The sheet does not identify corresponding landings for those exterior runs in the library room graph.

| Checker | Points | Edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 426 | 425 | 25 | 0 | 0 | 0 | 0 | 0 | 2 |
| After | 436 | 435 | 25 | 0 | 0 | 0 | 0 | 0 | 2 |

The baseline WALL edges and FAR reports for P035 and P061 remain open. The new approaches were inspected in the final `data/campus/check/LIB_P.png` overlay. All original keys and IDs were preserved, and a second run reproduced the same file hashes. Reproduce with `python tools/G_add_lib_p.py`.

## LIB_F1 — Phase 2 finished

Inventoried page 1 of the First Floor library plan. PyMuPDF returned 57 text words, including the horizontal 1-xxx plan labels and the stair and elevator designations. The angled R.NO. labels are drawn on the plan. Enlarged crops and rotated tag details show 1001–1043, each with an original graph key. The plan gives room numbers and furniture rather than written room names. The inventory uses the existing graph labels for names.

| Plan R.NO. | Existing graph label | Phase 2 result |
| --- | --- | --- |
| 1001 | `Study_Room_1001` | Already represented |
| 1002 | `Study_Room_1002` | Already represented |
| 1003 | `Study_Room_1003` | Already represented |
| 1004 | `Study_Room_1004` | Already represented |
| 1005 | `Study_Room_1005` | Already represented |
| 1006 | `Study_Room_1006` | Already represented |
| 1007 | `Study_Room_1007` | Already represented |
| 1008 | `Study_Room_1008` | Pin and doorway corrected |
| 1009 | `Study_Room_1009` | Pin and doorway corrected |
| 1010 | `Room_1010` | Pin and doorway corrected |
| 1011 | `Room_1011` | Pin and doorway corrected |
| 1012 | `Room_1012` | Already keyed. Older boundary pin and WALL approach remain open |
| 1013 | `Room_1013` | Already represented |
| 1014 | `Restroom_1014` | Already represented |
| 1015 | `Restroom_1015` | Already represented |
| 1016 | `Room_1016` | Already represented |
| 1017 | `Room_1017` | Already represented |
| 1018 | `Restroom_1018` | Already represented |
| 1019 | `Restroom_1019` | Already represented |
| 1020 | `Study_Room_1020` | Already represented |
| 1021 | `Study_Area_1021` | Already represented |
| 1022 | `Study_Area_1022` | Already represented |
| 1023 | `Office_1023` | Already represented |
| 1024 | `Office_1024` | Already represented |
| 1025 | `Office_1025` | Already represented |
| 1026 | `Office_1026` | Already represented |
| 1027 | `Office_1027` | Already represented |
| 1028 | `Office_1028` | Already represented |
| 1029 | `Study_Area_1029` | Already represented |
| 1030 | `Office_1030` | Already represented |
| 1031 | `Office_1031` | Already represented |
| 1032 | `Room_1032` | Already represented |
| 1033 | `Room_1033` | Already represented |
| 1034 | `Room_1034` | Already represented |
| 1035 | `Study_Area_1035` | Already represented |
| 1036 | `Office_1036` | Already represented |
| 1037 | `Study_Area_1037` | Already represented |
| 1038 | `Study_Room_1038` | Already represented |
| 1039 | `Shelving_1039` | Already represented |
| 1040 | `Room_1040` | Already represented |
| 1041 | `Room_1041` | Already represented |
| 1042 | `Room_1042` | Already represented |
| 1043 | `Room_1043` | Already represented |

The interior stairs and elevator shafts were already represented. The printed STAIR 03 (north), STAIR 02 (west), and STAIR 01 (east) correspond to `LIB_F1_ST01`, `LIB_F1_ST02`, and `LIB_F1_ST04`. The central stair is `LIB_F1_ST03`. The shaft designations P 1019, P 1018, and P 1020 correspond to `LIB_F1_ET01`, `LIB_F1_ET02`, and `LIB_F1_ET03`.

**Added destinations**

| Plan room or area | Key | Label |
| --- | --- | --- |
| Glazed east reading lounge, unnumbered | `LIB_F1_LOUNGE_EAST` | `Reading_Lounge_East` |
| 1-046, furnished south study terrace | `LIB_F1_TERRACE_1_046` | `South_Study_Terrace_1_046` |

The east lounge uses its west doorway and the aisle beside the shelves. The south terrace uses the south double-door threshold. Moved the existing 1008–1011 pins inside their tagged rooms and connected each through its own opening. 1008 and 1009 share the aisle alongside the rooms. 1010 and 1011 share the aisle south of the shelf rows. The previous shelf-crossing edge leading toward the old 1010 approach remains an open baseline WALL report on a dead-end branch. All changed edge weights follow the floor scale of 1.6 times plan distance.

**Rooms left out**

None of the 43 R.NO. spaces were omitted. The west desk bay immediately south of 1031 is open to the 1029 study area along its east side. The lower east seating bay opens onto the 1039 reading floor, and 1-028 labels its southern shelving zone. The older `LIB_F1_1058` key also represents the open reading and shelving floor and has no matching R.NO. tag here. Crossed-out areas are floor openings, and the exterior stair drawings are site circulation.

| Checker | Points | Edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 300 | 300 | 29 | 0 | 0 | 0 | 0 | 0 | 2 |
| After | 314 | 314 | 29 | 0 | 0 | 0 | 0 | 0 | 2 |

The same 29 WALL edges and two FAR destinations (1058 and ST03) remain open. The new approaches were inspected in the final `data/campus/check/LIB_F1.png` overlay. A second script run preserved both source-file hashes. Reproduce with `python tools/G_add_lib_f1.py`.

## LIB_F2 — Phase 2 finished

Inventoried page 1 of the Second Floor library plan. PyMuPDF found no text words. Enlarged floor plan crops and rotated views of the drawn labels show all 43 R.NO. tags from 2001 through 2043. Each already had a graph key. The inventory uses the graph labels for room names because the plan gives numbers and furniture layouts.

| Plan R.NO. | Existing graph label |
| --- | --- |
| 2001 | `Study_Room_2001` |
| 2002 | `Study_Room_2002` |
| 2003 | `Study_Room_2003` |
| 2004 | `Study_Room_2004` |
| 2005 | `Study_Room_2005` |
| 2006 | `Study_Room_2006` |
| 2007 | `Study_Room_2007` |
| 2008 | `Study_Room_2008` |
| 2009 | `Study_Room_2009` |
| 2010 | `Room_2010` |
| 2011 | `Room_2011` |
| 2012 | `Room_2012` |
| 2013 | `Room_2013` |
| 2014 | `Restroom_2014` |
| 2015 | `Restroom_2015` |
| 2016 | `Room_2016` |
| 2017 | `Room_2017` |
| 2018 | `Room_2018` |
| 2019 | `Restroom_2019` |
| 2020 | `Restroom_2020` |
| 2021 | `Study_Area_2021` |
| 2022 | `Room_2022` |
| 2023 | `Study_Area_2023` |
| 2024 | `Office_2024` |
| 2025 | `Office_2025` |
| 2026 | `Office_2026` |
| 2027 | `Meeting_Room_2027` |
| 2028 | `Office_2028` |
| 2029 | `Office_2029` |
| 2030 | `Office_2030` |
| 2031 | `Office_2031` |
| 2032 | `Room_2032` |
| 2033 | `Shelving_Area_2033` |
| 2034 | `Study_Area_2034` |
| 2035 | `Office_2035` |
| 2036 | `Meeting_Room_2036` |
| 2037 | `Office_2037` |
| 2038 | `Office_Area_2038` |
| 2039 | `Office_2039` |
| 2040 | `Reading_and_Shelving_2040` |
| 2041 | `Elevator_Service_2041` |
| 2042 | `Study_Room_2042` |
| 2043 | `Office_2043` |

The north, west, central, and east indoor stairs (`LIB_F2_ST01`–`LIB_F2_ST04`) and the north, south, and west elevator shafts (`LIB_F2_ET01`–`LIB_F2_ET03`) were already in the graph.

**Added rooms**

| Plan room or area | Key | Label |
| --- | --- | --- |
| 2-040, glazed east lounge | `LIB_F2_LOUNGE_2_040` | `East_Reading_Lounge_2_040` |
| 2-052, southwest stacks | `LIB_F2_STACKS_2_052` | `Southwest_Stacks_2_052` |
| Unnumbered room north of the west elevator | `LIB_F2_WEST_ELEVATOR_NORTH` | `Room_North_of_West_Elevator` |

The lounge uses the southern of its two west doorways and follows the clear aisle beside the chairs. The southwest stacks use the double doorway off the south corridor. The 2-052 tag is printed over the shelving, so the pin sits in the clear adjacent aisle at the same depth. The existing aisle points there were shifted clear of the shelves. The room north of the west elevator has its own north doorway and a corridor approach passing north of the printed 2-024 label. New and changed edges use 1.6 times plan distance, rounded to graph units.

**Rooms left out**

The unnumbered east bay between the 2005 and 2006 blocks has no doorway shown. All rooms with a drawn entrance are represented. Horizontal tags 2-031, 2-032, and 2-051 denote zones in the continuous main reading and shelving floor represented by 2040. The crossed-out rectangles are floor openings.

| Checker | Points | Edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 311 | 311 | 31 | 0 | 0 | 0 | 0 | 0 | 2 |
| After | 324 | 324 | 31 | 0 | 0 | 0 | 0 | 0 | 2 |

The checker reported the same 31 WALL edges and two FAR destinations (2033 and ST03). The new approaches were visually checked in `data/campus/check/LIB_F2.png`. Reapplying `python tools/G_add_lib_f2.py` produced the same hashes for both data files.

## LIB_F3 — Phase 2 finished

Inventoried page 1 of the Third Floor library plan. PyMuPDF found four text words, including 3-037. Enlarged floor plan crops and the rotated vector tags show 40 R.NO. labels, 3001–3039 and 3045. All 40 were already keyed in the graph. The inventory uses the graph labels for room names.

| Plan R.NO. | Existing graph label |
| --- | --- |
| 3001 | `Room_3001` |
| 3002 | `Room_3002` |
| 3003 | `Room_3003` |
| 3004 | `Restroom_3004` |
| 3005 | `Restroom_3005` |
| 3006 | `Reading_Area_3006` |
| 3007 | `Office_3007` |
| 3008 | `Restroom_3008` |
| 3009 | `Restroom_3009` |
| 3010 | `Room_3010` |
| 3011 | `Room_3011` |
| 3012 | `Room_3012` |
| 3013 | `Room_3013` |
| 3014 | `Meeting_Room_3014` |
| 3015 | `Study_Area_3015` |
| 3016 | `Reading_Area_3016` |
| 3017 | `Meeting_Room_3017` |
| 3018 | `Meeting_Room_3018` |
| 3019 | `Room_3019` |
| 3020 | `Shelving_Area_3020` |
| 3021 | `Study_Room_3021` |
| 3022 | `Study_Carrel_3022` |
| 3023 | `Office_3023` |
| 3024 | `Office_3024` |
| 3025 | `Office_3025` |
| 3026 | `Office_3026` |
| 3027 | `Office_3027` |
| 3028 | `Office_3028` |
| 3029 | `Office_3029` |
| 3030 | `Office_3030` |
| 3031 | `Office_3031` |
| 3032 | `Office_3032` |
| 3033 | `Office_3033` |
| 3034 | `Office_Area_3034` |
| 3035 | `Office_3035` |
| 3036 | `Room_3036` |
| 3037 | `Study_Area_3037` |
| 3038 | `Study_Room_3038` |
| 3039 | `Room_3039` |
| 3045 | `Elevator_Service_3045` |

The north, west, central, and east indoor stairs (`LIB_F3_ST01`–`LIB_F3_ST04`) and the north, south, and west elevator shafts (`LIB_F3_ET01`–`LIB_F3_ET03`) were already represented. Finish tag 3-046 is in the same equipment enclosure as 3001. The text label 3-037 is inside room 3027.

**Added rooms**

| Plan room or area | Key | Label |
| --- | --- | --- |
| 3-045, central court | `LIB_F3_COURT_3_045` | `Central_Court_3_045` |
| 3-044, west elevator lobby | `LIB_F3_LOBBY_3_044` | `West_Elevator_Lobby_3_044` |
| Unnumbered office immediately north of 3035 | `LIB_F3_OFFICE_SW` | `Southwest_Office` |

The court route uses the aisle inside outer room 3037, the steps, and the eastern pair of doors. The stair edge has Accessible 0. The court pin sits beside 3-045, and the route passes east of the interior posts. The elevator lobby uses its south double doorway. The southwest office uses its east door from the short corridor by the west stair. New and changed weights use 1.6 times the plan distance, rounded to graph units.

**Rooms left out**

The unnumbered equipment bay immediately west of rooms 3002 and 3003 has no drawn entrance. The 3-047 label identifies the exterior roof footprint. Its access passage, tagged 3-020, already has routing points.

| Checker | Points | Edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 336 | 336 | 31 | 0 | 0 | 0 | 0 | 0 | 1 |
| After | 351 | 352 | 31 | 0 | 0 | 0 | 0 | 0 | 1 |

The checker reported the same 31 open WALL edges and the same FAR report on 3015. The three door approaches were inspected in `data/campus/check/LIB_F3.png`. Reapplying `python tools/G_add_lib_f3.py` preserved the hashes of both source data files.


## CC_P — Phase 2 in progress

The plan is page 1 of `University maps/CAMPUS CENTER/CC-PLAZA-Layout1.pdf`. PyMuPDF returned a few fixture and chase labels in the text layer. I read the room-number capsules and the separate room-name annotations from zoomed plan crops and isolated vector strokes. The numbers restart by wing. The larger `Pnnn` room tags and smaller `P-nnn` plan annotations use different numbering. The position and doorway identify each room when those numbers differ.

### Numbered room inventory

The sector lists identify the plan rooms by their larger `Pnnn` caps. Where the plan name could not be matched conclusively, the name below describes the space or comes from the existing graph.

| Sector | Rooms on the plan |
| --- | --- |
| Northwest service and dining wing | P022 electrical room, P023 janitor, P024 file/workroom, P025 and P026 bathrooms, P027 administrative dining, P028 director office, P029 storage, P030 and P032–P033 prep/sales kitchens, P035 janitor, P036 women’s toilet, P037 men’s toilet, P038 foodcourt dining, P039 storage. |
| North food, shops, and services | P001 food outlet, P002 food-service counter, P003 main dining, P004 dishwashing, P005 clean dishes, P006 kitchen, P007 bank supervisor office, P008 servery, P009 electrical room, P010–P011 toilets, P012–P015 storage, P016 service desk, P017 west arcade/retail area, P018 public service printshop, P019 bank, P034 janitor, P040 men’s toilet, P041 women’s toilet, P042 arcade-side room, P043 room west of the lift core. |
| Middle offices and reception | P001–P008 offices, P009 therapy room, P010–P014 offices, P015 reception, P016 kitchen/service room, P017 men’s toilet, P018 women’s toilet, P019 storage, P020 mail hall, P021 electrical/service room, P022 hall, P023 storage, P024 reception-side room, P025 reception, P026 storage, P027–P028 meeting rooms. |
| Clinic and classrooms | P029 lobby/office, P030 storage, P031 laundry, P032 storage, P033 quarantine, P034 toilet, P035 secretary/sleeping suite, P036 electrical room, P037–P038 classrooms, P039–P041 toilets, P042 classroom, P043–P045 toilets, P046 library, P047 lunch room, P048 kitchen, P049–P050 service/toilet rooms, P051 reception, P052–P056 medical rooms, P057–P058 toilets, P059 office/reception, P060 lab, P061 toilet, P062 pharmacy, P063 storage, P064 bathroom, P065 medical room, P066–P071 medical rooms, P072 data/service room. |
| Auditorium | P010 janitor, P011 women’s toilet, P023 electrical room, P024 men’s toilet, P030 auditorium/meeting room, P031 dimmer room, P032 projection room, P033 sound system. `P-010` also labels two separate vestibules on this drawing. |
| East meeting and lounge wing | P015 classroom support, P016 storage, P017 kitchen, P018 lobby, P019–P022 meeting rooms, P025 graduate lounge, P026 lobby, P027 electrical room, P028 TV lounge, P029 general lounge west, P034 general lounge east, P035 and P037 adjoining rooms. The small `P-015` electrical room and `P-003` registration/terminal shop are distinct from the similarly numbered larger tags. |
| South lecture and office wing | P001 file room, P002 reception/assistant, P003 office chair, P004 VIP toilet, P005 VIP lounge, P006 lecture room, P007 lecture/film screening room, P008 lecture room, P009 projection room, P012 janitor, P013 men’s toilets, P014 women’s toilets. The small `P-029` entry, `P-030` terrace, and `P-021` and `P-022` lobbies identify separate areas. |
| Detached east hall | P034 south foyer, P036 and P037 A/C unit enclosure tags, P038 audio rack room, P039 electrical room, P040 storage, P041 kitchenette, P042–P043 restrooms, P044 small service enclosure. The small tags also identify the south lobby `P-010`, meeting room `P-011`, north foyer `P-012`, west entry `P-014`, service entry `P-004`, women’s toilet `P-006`, men’s toilet `P-007`, and their vestibule `P-008`. |

### Points already in the data

- **Northwest** — P036 women’s toilet. **North** — P001, P003–P007, P016–P019, P040–P043, the north entrance, STX1 stair, and ETX1 elevator. Existing `CC_P_P008` is within about one plan unit of the P009 tag. The separate P008 servery tag is near (584, 143). P017 and P043 have keys in the data and require a position check.
- **Middle** — P001–P028 have keys. P019 and P021 have points by each other’s tags. The existing positions and labels need to be reconciled with the room boundaries before adding any separate destination there.
- **Clinic and classrooms** — P029–P072 have keys. P035 needs a position check against the secretary/sleeping area. The clinic’s existing names sometimes differ from the drawing, including P036, P048, P062 and P072.
- **Auditorium** — all eight larger room tags have keys. STX2 and the arcade entrance are also present. **East meeting/lounge wing** — P016–P022, P025, P027–P029, P034–P035 and P037 have keys. **South lecture/office wing** — P001–P008 and P012–P014 have keys. **Detached east hall** — no prior named room points or local routes.
- The baseline contained 126 non-hallway points including the three vertical connectors and two entrances. The other stair flights and lift shafts displayed on the plan still need to be reconciled with the existing vertical connector keys.

### Rooms added in this pass

| Key | Label |
| --- | --- |
| `CC_P_P022_NW` | `Electrical_Room_P022` |
| `CC_P_P023_NW` | `Janitor_P023` |
| `CC_P_P024_NW` | `File_Workroom_P024` |
| `CC_P_P025_NW` | `Restroom_P025` |
| `CC_P_P026_NW` | `Restroom_P026` |
| `CC_P_P027_NW` | `Administrative_Dining_P027` |
| `CC_P_P028_NW` | `Director_Office_P028` |
| `CC_P_P029_NW` | `Storage_P029` |
| `CC_P_P030_NW` | `Prep_And_Sales_Kitchen_P030` |
| `CC_P_P032_NW` | `Prep_And_Sales_Kitchen_P032` |
| `CC_P_P033_NW` | `Prep_And_Sales_Kitchen_P033` |
| `CC_P_P035_NW` | `Janitor_P035` |
| `CC_P_P037_NW` | `Men_Toilet_P037` |
| `CC_P_P038_NW` | `Foodcourt_Dining_P038` |
| `CC_P_P010_N` | `Toilet_P010` |
| `CC_P_P011_N` | `Toilet_P011` |
| `CC_P_P012_N` | `Storage_P012` |
| `CC_P_P013_N` | `Storage_P013` |
| `CC_P_P014_N` | `Storage_P014` |
| `CC_P_P015_N` | `Storage_P015` |
| `CC_P_P034_N` | `Janitor_P034` |
| `CC_P_P015_B` | `Classroom_Support_P015` |
| `CC_P_P026_B` | `Lobby_P026` |
| `CC_P_P009_S` | `Projection_Room_P009` |
| `CC_P_LOBBY_SW_EAST` | `Lobby_Southwest_East_Hall` |
| `CC_P_P034_E` | `Foyer_P034` |
| `CC_P_P041_E` | `Kitchenette_P041` |
| `CC_P_P040_E` | `Storage_Room_P040` |
| `CC_P_P038_E` | `Audio_Rack_Room_P038` |
| `CC_P_P042_E` | `Restroom_P042` |
| `CC_P_P043_E` | `Restroom_P043` |

The northwest director office opens off administrative dining. The northwest dining room and the service wing use the terrace doors. The east audio rack room opens inside the storage suite. The south projection room opens into the screening room. The detached hall connects to the plaza from the southwest lobby. Corridor approaches follow the CAD door gaps, and interior bends avoid wall returns where a straight edge from the tag would cross one. The new weights are the geometric plan lengths times 3.2, rounded to graph units.

### Remaining on CC_P

The floor is still in progress under the large-floor allowance. Start with these candidates and match the smaller tags to the plan’s physical walls and doorways.

| Area | Remaining rooms and access to verify |
| --- | --- |
| Northwest | P039 storage at (346, 224), `P-045` graphic design center at (336, 232), `P-048` satellite bookshop at (330, 211), `P-054` and `P-055` storage near (431, 250) and (416, 265), lobby `P-038` near (353, 184), lobby `P-043` near (361, 222), the paired lift shafts near (342, 176) and the stair landings. Trace the doors and exterior landings, and determine whether the two smaller storage tags describe separate enclosures or areas inside the kitchen suite. |
| North | P002 food-service counter near (564, 122), P008 servery near (584, 143), P009 electrical room near (604, 179), the two coolers `P-011` and `P-012` near (636, 189) and (633, 192), `P-032` computer services center near (609, 248), `P-035` bank manager’s room near (635, 270), and the service-side lift/stair landings. Verify the west shop and arcade boundaries for `P-028` and `P-029` against P017 and P043 before assigning additional destinations. |
| Middle and clinic | Check the separate `P-004` secretary room near (632, 435), `P-010` sleeping room near (659, 448), `P-010` mail office near (646, 385), `P-024` office near (590, 359), and `P-049` and `P-050` toilet compartments near (605, 516) and (610, 518). Match the meeting lobby `P-013`, office lobby `P-034` and the classroom lobby `P-036` to existing corridor vertices. The two court yards `P-025` and `P-060` need a separate access check. |
| Auditorium and south | Both `P-010` auditorium vestibules near (767, 510) and (794, 483), `P-029` VIP entry near (758, 635), `P-030` terrace near (758, 671), `P-021` and `P-022` southeast lobbies near (932, 649) and (948, 665), and the associated stair landings. |
| East meeting/lounge wing | `P-003` registration/terminal shop near (930, 488), `P-015` electrical room near (941, 626), `P-016` service lobby near (933, 626), `P-011` meeting entry near (920, 559), and the stairs at the north end and service block. Check which of P029 and P034 is the point inside the labeled general lounge. |
| Detached east hall | P039 electrical room, P036/P037 A/C enclosure, P044 service enclosure, north foyer `P-012`, meeting room `P-011`, west entry `P-014`, service entry `P-004`, south restroom vestibule `P-008`, women’s toilet `P-006`, men’s toilet `P-007`, and the southeast service stairs. The two A/C tags appear in one enclosure. Verify the service entry and the P044 opening before treating them as separate rooms. |

The duplicate north P019 capsule marks the same bank room. The 0000 mark near (646, 299) sits on a hatched outline. The cropped plan fragment below the south wing has no room tag or confirmed connection at plaza level. These were excluded from the room additions.

| Checker | Points | Edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 703 | 702 | 62 | 0 | 0 | 0 | 0 | 0 | 1 |
| After | 838 | 837 | 62 | 0 | 0 | 0 | 0 | 0 | 1 |

The exact WALL edge list matches the baseline. The FAR report still names STX2. I opened the checker overlay and inspected the added routes in zoomed plan crops. Rerunning `python tools/G_add_cc_p.py` produced identical hashes for both CC source files. The next pass should continue CC_P.


## CC_P — Phase 2 finished

Continued the [CC_P numbered inventory](#cc_p--phase-2-in-progress) on page 1 of `CC-PLAZA-Layout1.pdf`. The text layer returned 16 words, mostly fixture labels. I read the larger room tags and smaller plan annotations from enlarged crops. The first pass had already added 31 named points. This pass compared the smaller tags against the existing 157 named points, room boundaries and doorways.

| Sector | Inventory resolved in this pass |
| --- | --- |
| Northwest | P039 storage, P-045 graphic design center, P-054 and P-055 storage alcoves, P-038 lift lobby, P-043 restroom lobby, east elevator cabin, west stair and studio stair. P-048 satellite bookshop and the west lift enclosure are listed below. |
| North | P002 food service counter, P008 servery, P009 electrical room, P-011 and P-012 coolers, P-032 computer services center, P-035 bank manager area, P-029 satellite bookshop, P017 arcade, P043 west service room, the bank stairs and the existing north service elevator. `P-028` names the arcade around P017. |
| Middle and clinic | P-004 secretary, P-010 sleeping room (larger P035), P-010 mail office, P-013 meeting lobby, P-034 office lobby, P-036 classroom lobby, P-025 and P-060 courts, and P-049 and P-050 toilets. The smaller P-024 office annotation is inside the existing P001 office polygon. |
| Auditorium and south | Both P-010 auditorium vestibules, P-029 VIP entry, P-030 terrace, south P-021 lobby and the P-022 restroom lobby. The existing STX2 marks the auditorium stair. |
| East meeting/lounge wing | P-003 registration/terminal shop, P-015 electrical room, P-016 service lobby, P-011 meeting entry, and the north and exterior stairs. P029 and P034 already have separate points in the two lounge sections. |
| Detached east hall | P039 electrical room, P037 A/C room, P044 service room, P-012 north foyer, P-011 meeting room, P-014 west entry, P-004 service entry, P-008 restroom vestibule, P-006 women’s toilet, P-007 men’s toilet, and the service stair. P036 and P037 are inside the same A/C enclosure and share its one approach. |

### Existing keys reconciled with the plan

| Key | Label | Plan position or entrance |
| --- | --- | --- |
| `CC_P_P008` | `Electrical_Room_P009` | Kept the key at the electrical room. Its actual door uses the existing `CC_P_W1902` key with label `Door_P009`. The separate servery now has its own point. |
| `CC_P_P043` | `Satellite_Bookshop_P029` | Kept the existing point inside the shop. The room at the larger P043 tag now has a separate point. |
| `CC_P_P017` | `Arcade_P017` | Moved the point from below the boundary to the arcade tag and connected it through the shop-side opening. |
| `CC_P_P035` | `Sleeping_Room_P035` | Moved the point to its larger tag in the sleeping room and used the south doorway. |
| `CC_P_ETX1` | `North_Service_Elevator` | Moved the point into the cabin at its drawn door. Its existing first-floor elevator edge remains in the graph. |

### Rooms and landings added in this pass

| Key | Label |
| --- | --- |
| `CC_P_FOYER_N_E_P012` | `North_Foyer_P012` |
| `CC_P_MEETING_E_P011` | `Meeting_Room_P011` |
| `CC_P_WC_VEST_E_P008` | `Restroom_Vestibule_P008` |
| `CC_P_WC_E_P006` | `Women_Toilet_P006` |
| `CC_P_WC_E_P007` | `Men_Toilet_P007` |
| `CC_P_SERVICE_ENTRY_E_P004` | `Service_Entry_P004` |
| `CC_P_P039_E` | `Electrical_Room_P039` |
| `CC_P_P037_E` | `Air_Conditioning_Room_P037` |
| `CC_P_ST_E_SERVICE` | `East_Hall_Service_Stairs` |
| `CC_P_P044_E` | `Service_Room_P044` |
| `CC_P_WEST_ENTRY_E_P014` | `West_Entry_P014` |
| `CC_P_VEST_N_AUD_P010` | `North_Auditorium_Vestibule_P010` |
| `CC_P_VEST_W_AUD_P010` | `West_Auditorium_Vestibule_P010` |
| `CC_P_VIP_ENTRY_S_P029` | `VIP_Entry_P029` |
| `CC_P_TERRACE_S_P030` | `Outdoor_Terrace_P030` |
| `CC_P_LOBBY_S_P021` | `South_Lobby_P021` |
| `CC_P_LOBBY_S_P022` | `Restroom_Lobby_P022` |
| `CC_P_SHOP_B_P003` | `Registration_Terminal_Shop_P003` |
| `CC_P_LOBBY_B_P016` | `Service_Lobby_P016` |
| `CC_P_ELEC_B_P015` | `Electrical_Room_P015` |
| `CC_P_MEETING_ENTRY_B_P011` | `Meeting_Entry_P011` |
| `CC_P_ST_B_NORTH` | `Meeting_Wing_North_Stairs` |
| `CC_P_ST_B_EXTERNAL` | `Meeting_Wing_Exterior_Stairs` |
| `CC_P_SEC_M_P004` | `Secretary_Room_P004` |
| `CC_P_MAIL_M_P010` | `Mail_Office_P010` |
| `CC_P_LOBBY_M_P013` | `Meeting_Lobby_P013` |
| `CC_P_LOBBY_M_P034` | `Office_Lobby_P034` |
| `CC_P_LOBBY_M_P036` | `Classroom_Lobby_P036` |
| `CC_P_COURT_M_P025` | `Courtyard_P025` |
| `CC_P_COURT_CLINIC_P060` | `Clinic_Courtyard_P060` |
| `CC_P_WC_CLINIC_P049` | `Toilet_Compartment_P049` |
| `CC_P_WC_CLINIC_P050` | `Toilet_Compartment_P050` |
| `CC_P_P002_N` | `Food_Service_P002` |
| `CC_P_P008_N` | `Servery_P008` |
| `CC_P_COOLER_N_P012` | `Cooler_P012` |
| `CC_P_COOLER_N_P011` | `Cooler_P011` |
| `CC_P_COMPUTER_N_P032` | `Computer_Services_Center_P032` |
| `CC_P_ST_N_BANK` | `Bank_Stairs` |
| `CC_P_MANAGER_N_P035` | `Bank_Manager_Office_P035` |
| `CC_P_P043_N` | `West_Service_Room_P043` |
| `CC_P_ET_NW_E` | `Northwest_East_Elevator` |
| `CC_P_ST_NW_W` | `Northwest_West_Stairs` |
| `CC_P_LOBBY_NW_P038` | `Lift_Lobby_P038` |
| `CC_P_WC_LOBBY_NW_P043` | `Restroom_Lobby_P043` |
| `CC_P_STORAGE_NW_P054` | `Storage_P054` |
| `CC_P_STORAGE_NW_P055` | `Storage_P055` |
| `CC_P_ST_NW_STUDIO` | `Northwest_Studio_Stairs` |
| `CC_P_STUDIO_NW_P045` | `Graphic_Design_Center_P045` |
| `CC_P_P039_NW` | `Storage_P039` |

The two coolers each use their own entrance off the kitchen. Rooms inside suites use doorways from their outer room or its vestibule. The courts, open lobbies and storage alcoves use their drawn openings. The studio approach crosses a stair flight with Accessible 0. The other new stair and lift destinations are at plaza entrances or landings. The existing graph supplies a matching upper-level key for ETX1. The additional landings have no identified upper-level counterpart in the current keys.

### Enclosures left out

| Plan space | Reason |
| --- | --- |
| Northwest P-048 satellite bookshop near (330, 211) | The surrounding plaza-level walls show no doorway. The stair drawing is inside the enclosed footprint. |
| Northwest west elevator and its well near (342, 176) | The cabin opens into a closed well with no doorway to the plaza corridor. |
| North west elevator and P-017 lift lobby near (583, 179) | The cabin opens into a lobby enclosed on its other sides on the plaza plan. |
| East meeting-wing enclosed service stairs near (948, 624) | The stair footprint is bounded by continuous walls on the plaza level. The separate exterior stair has an open approach and was added. |
| South circular restroom-core stairs near (956, 677) | The stair enclosure has no opening to the restroom lobbies on this plan. |

The overhead linework outside the north food wing and the detached outline below the south wing do not show separate plaza-level rooms.

| Checker | Points | Edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before this pass | 838 | 837 | 62 | 0 | 0 | 0 | 0 | 0 | 1 |
| After | 1039 | 1038 | 62 | 0 | 0 | 0 | 0 | 0 | 1 |

The post-edit `CC_P.png` overlay was opened and compared against the zoomed layout. The WALL reports match edge for edge. The FAR report still names STX2. Replaying the second pass gave the same point and edge rows. Rerunning `tools/G_add_cc_p.py` preserved both source file hashes. The next floor is CC_F1.


## CC_F1 — Phase 2 finished

I used the displayed first page of `University maps/CAMPUS CENTER/CC-FIRST-Layout1.pdf`. PyMuPDF's word layer contained only `CP`, `CP`, and `kitchenette`. I read the 122 drawn number capsules and the older room names from enlarged crops, then matched them to the graph by room boundaries and doors. The 1062 and 1059 tags each appear twice at the same spot. There are two distinct north-wing rooms numbered 1029.

### Rooms and named spaces on the plan

| Area | R.NO. inventory | Additional plan labels and facilities |
| --- | --- | --- |
| North lounge and service core | 1001 lounge, 1002 orientation office, 1003 mail/computer, 1004 dining/servery, 1005 storage/workroom, 1006–1008 toilets, 1016 women's washroom, 1017 men's washroom, 1018 electrical room, 1070 kitchenette | 1-001 and 1-005 terraces, 1-021 service lobby, core stairs, east and west elevator cabins. The older kitchenette tag 1-017 is in 1070. |
| North offices and student services | 1009 assistant office, 1010 director, 1011 student organizations, 1012 accountant, 1014 assistant director, 1019–1021 offices, 1022 office workroom, 1023–1026 offices, 1027 meeting room, 1028–1050 offices and work cells (including both 1029 rooms), 1051 kitchenette, 1053 file workroom, 1054 assistant, 1055–1056 associate offices, 1059 student files, 1060 services director, 1061–1063 coordinators, 1064–1068 offices and service cells, 1071 office | 1-010 director office, 1-012 coordinator office, 1-026 and 1-027 terraces, 1-033 reception lounge, 1-034 international student files, 1-035 Dean of Students, 1-037 dean office, 1-043 men's toilet, 1-044 women's toilet. The two older 1-024 storage annotations are on open bays within the reconfigured office area. |
| West office wing and suite | 1002 ante-room, 1003–1004 offices, 1005–1006 meeting rooms, 1007–1011 offices, 1012 room, 1013 library, 1014–1019 offices, 1020 storage, 1021–1022 toilets, 1023 electrical room, 1024 storage | 1-009 office, 1-010 stair lobby, 1-012 office-suite reception, 1-013–1-015 offices, 1-018 restroom lobby, 1-019 storage, 1-028 kitchen, two spaces labeled 1-034 (reception and office-suite lobby), north and south stairs opening off the stair lobby. The older storage labels 1-021 and 1-033 correspond to 1020 and 1024. |
| Auditorium | 1001 auditorium | 1-001 lobby, 1-002 entry, 1-003 auditorium seating, 1-004 vestibule, west stairs. |
| East recreation and meeting wing | 1012 and 1015 electrical rooms, 1014 billiards, 1016 recreation storage, 1017–1020 study rooms, 1021 restroom, 1022 and 1024 study rooms, 1025–1032 offices, 1033 room | P-001 table tennis (printed on this floor), 1-010 recreation control desk, 1-012 terrace, 1-013 service lobby, north stairs and exterior stairs. A second older 1-012 terrace label is inside the current 1026 office enclosure. The older 1-007 control-desk storage and 1-014 electrical labels match 1016 and 1012. |
| South arts and restroom core | 1002 and 1004 music practice, 1003 music rehearsal studio, 1005 instrument storage, 1006 craft/paint/ceramics studio, 1007 art-supply storage, 1008 dance studio, 1009 costume storage, 1010–1011 toilets | Two 1-015 lobbies, 1-027 seating area, southwest stairs and circular-restroom-core stairs. |

### Already represented

- North had the numbered rooms above except mail/computer 1003, office 1021, and office workroom 1022. The original `CC_F1_1003` point was in 1017, so it now names that washroom. The existing `CC_F1_1058` was physically at 1038 and now carries the 1038 label. The original `CC_F1_1038` point serves the dean-suite corridor. The original stair and east elevator keys are `CC_F1_STX1` and `CC_F1_ETX1`.
- West had the numbered rooms above except the office at the physical 1016 tag. The previous 1016–1019 keys in the south row were offset from the plan's numbering. Their destinations now match the enclosures. The last of those keys is the approach to 1020 storage. Both existing 1023 electrical-room keys are retained, including the baseline STACK pair.
- The auditorium 1001 and its west stairs (`CC_F1_STX2`) were represented. The east wing had all its modern tags represented by locations or corridor points. The south arts wing already had 1006–1011.

### Added destinations

| Key | Label |
| --- | --- |
| `CC_F1_TERRACE_N_001` | `Terrace_1_001` |
| `CC_F1_TERRACE_N_005` | `Terrace_1_005` |
| `CC_F1_1003_N` | `Mail_Computer_1003` |
| `CC_F1_LOBBY_N_021` | `Service_Lobby_1_021` |
| `CC_F1_ET_N_WEST` | `North_West_Elevator` |
| `CC_F1_OFFICE_N_010` | `Director_Office_1_010` |
| `CC_F1_COORD_N_012` | `Coordinator_Office_1_012` |
| `CC_F1_1021_N` | `Office_1021` |
| `CC_F1_1022_N` | `Office_Workroom_1022` |
| `CC_F1_TERRACE_N_027` | `Terrace_1_027` |
| `CC_F1_TERRACE_N_026` | `Terrace_1_026` |
| `CC_F1_WC_N_044` | `Women_Toilet_1_044` |
| `CC_F1_WC_N_043` | `Men_Toilet_1_043` |
| `CC_F1_RECEPTION_N_033` | `Reception_Lounge_1_033` |
| `CC_F1_FILES_N_034` | `International_Student_Files_1_034` |
| `CC_F1_DEAN_N_037` | `Dean_Office_1_037` |
| `CC_F1_DEAN_N_035` | `Dean_Of_Students_1_035` |
| `CC_F1_1016_UPPER_W` | `Office_1016` |
| `CC_F1_KITCHEN_W_028` | `Kitchen_1_028` |
| `CC_F1_RECEPTION_W_034` | `Reception_1_034` |
| `CC_F1_LOBBY_W_010` | `Stair_Lobby_1_010` |
| `CC_F1_ST_W_NORTH` | `West_North_Stairs` |
| `CC_F1_ST_W_SOUTH` | `West_South_Stairs` |
| `CC_F1_OFFICE_W_009` | `Office_1_009` |
| `CC_F1_LOBBY_W_018` | `Restroom_Lobby_1_018` |
| `CC_F1_LOBBY_W_034` | `Office_Suite_Lobby_1_034` |
| `CC_F1_RECEPTION_W_012` | `Office_Suite_Reception_1_012` |
| `CC_F1_STORAGE_W_019` | `Storage_1_019` |
| `CC_F1_OFFICE_W_015` | `Office_1_015` |
| `CC_F1_OFFICE_W_013` | `Office_1_013` |
| `CC_F1_OFFICE_W_014` | `Office_1_014` |
| `CC_F1_ENTRY_AUD_002` | `Auditorium_Entry_1_002` |
| `CC_F1_LOBBY_AUD_001` | `Auditorium_Lobby_1_001` |
| `CC_F1_VEST_AUD_004` | `Auditorium_Vestibule_1_004` |
| `CC_F1_CONTROL_E_010` | `Recreation_Control_Desk_1_010` |
| `CC_F1_TABLE_TENNIS_E_P001` | `Table_Tennis_P001` |
| `CC_F1_ST_E_NORTH` | `Meeting_Wing_North_Stairs` |
| `CC_F1_LOBBY_E_013` | `Service_Lobby_1_013` |
| `CC_F1_TERRACE_E_012` | `Terrace_1_012` |
| `CC_F1_ST_E_EXTERNAL` | `Meeting_Wing_Exterior_Stairs` |
| `CC_F1_1002_S` | `Music_Practice_Room_1002` |
| `CC_F1_1003_S` | `Music_Rehearsal_Studio_1003` |
| `CC_F1_1004_S` | `Music_Practice_Room_1004` |
| `CC_F1_1005_S` | `Instrument_Storage_1005` |
| `CC_F1_SEATING_S_027` | `Seating_Area_1_027` |
| `CC_F1_ST_S_WEST` | `South_West_Stairs` |
| `CC_F1_LOBBY_S_015_N` | `South_Arts_Lobby_1_015` |
| `CC_F1_LOBBY_S_015_S` | `South_Restroom_Lobby_1_015` |
| `CC_F1_ST_S_CORE` | `South_Restroom_Core_Stairs` |

### Existing point corrections

| Key | Previous label | Current label |
| --- | --- | --- |
| `CC_F1_1003` | `Restroom_1003` | `Men_Washroom_1017` |
| `CC_F1_1018` | `Room_1018` | `Electrical_Room_1018` |
| `CC_F1_1070` | `Office_1070` | `Kitchenette_1070` |
| `CC_F1_ETX1` | `Elevator_ETX1_Provisional` | `North_Service_Elevator` |
| `CC_F1_1051` | `Office_1051` | `Kitchenette_1051` |
| `CC_F1_1058` | `Office_1058` | `Office_1038` |
| `CC_F1_1038` | `Office_1038` | `Corridor_Dean_Suite` |
| `CC_F1_1043` | `Office_1043` | `Office_1043` |
| `CC_F1_1044` | `Office_1044` | `Office_1044` |
| `CC_F1_1045` | `Office_1045` | `Office_1045` |
| `CC_F1_1066` | `Office_1066` | `Office_1066` |
| `CC_F1_1016_W` | `Office_1016` | `Office_1017` |
| `CC_F1_1017_W` | `Office_1017` | `Office_1018` |
| `CC_F1_1018_W` | `Office_1018` | `Office_1019` |
| `CC_F1_1020_W` | `Room_1020` | `Storage_1020` |
| `CC_F1_1019_W` | `Office_1019` | `Storage_1020_Approach` |
| `CC_F1_1024_M` | `Room_1024` | `Storage_1024` |
| `CC_F1_1014_B` | `Recreation_1014` | `Billiards_1014` |
| `CC_F1_1015` | `Room_1015` | `Electrical_Room_1015` |
| `CC_F1_1024_B` | `Corridor_1024` | `Study_1024` |

Enclosed rooms use their surveyed doorways. Open areas use the corridor opening, and inner rooms use doors from the containing suite. The auditorium vestibule opens from the auditorium aisle. The two meeting-wing stair runs connect to `CC_P_ST_B_NORTH` and `CC_P_ST_B_EXTERNAL` with `STAIRS 0` edges, using the existing 113-unit CC stair transition weight. The other new stairs and the west lift are connected to their first-floor approaches. Their corresponding landings have no verified keys on neighboring floors.

### Spaces left out

No tagged room was left out. Roof linework at the detached center pavilion and below the west office wing shows no first-floor room entrance. The wells next to the north kitchenette and the closed sector north of the circular restrooms show no first-floor opening. The circular restroom stairs have an open landing off the shared lobby and are included.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 624 | 623 | 58 | 0 | 0 | 0 | 1 | 0 | 0 |
| After | 811 | 810 | 58 | 0 | 0 | 0 | 1 | 0 | 0 |

The before and after `CC_F1.png` overlays were opened. The WALL and STACK findings matched edge for edge and key for key. The added and rerouted segments had no intersections with the plan's wall, column or glazing linework. The same-floor weights use 3.2 times the drawn distance, rounded to the nearest whole unit. Every original key and ID was preserved. Rerunning `tools/G_add_cc_f1.py` preserved both source file hashes. The next floor is CC_F2.


## CC_F2 — Phase 2 finished

I inventoried page 1 of `University maps/CAMPUS CENTER/CC-SECOND-Layout1.pdf` in displayed coordinates. PyMuPDF's word layer returned zero words. Zoomed crops showed nine R.NO. tags and 14 older room and circulation labels. I matched them by position, walls, and doors.

### Rooms and named spaces on the plan

| R.NO. | Name on the plan | Previous graph key |
| --- | --- | --- |
| 2001 | Lobby (2-007) | `CC_F2_2001` |
| 2002 | Department toilet (2-003) | `CC_F2_2002` |
| 2003 | Department toilet (2-008) | `CC_F2_2003` |
| 2004 | Student Union office (2-009) | `CC_F2_2004` |
| 2005 | President's office (2-011) | `CC_F2_2005` |
| 2006 | Treasurer's office (2-012) | `CC_F2_2006` |
| 2007 | Electrical room (2-005) | `CC_F2_2007` |
| 2008 | Mechanical room (2-013) | `CC_F2_2008` |
| 2009 | Mechanical room (2-014) | `CC_F2_2009` |

The other numbered spaces are outdoor area 2-001, northwest terrace 2-002, corridor 2-004, inner service lobby 2-006, and the President's office terrace 2-010. The core also shows a service vestibule, two elevator cabins, an enclosed stair, and open stair runs at the main lobby and the north roof. The auditorium stair tower and southwest stair head open to roof decks. Service rooms with drawn doors comprise the auditorium mechanical room, the west roof room and its inner lift equipment enclosure, two east roof equipment rooms, and the two rooms on the circular roof.

All nine R.NO. rooms were already keyed. The east elevator `CC_F2_ETX1` and enclosed north stair `CC_F2_STX1` were also already keyed. I kept both vertical links and corrected their local approaches. I routed the 2002 toilet, 2006 treasurer's office, and 2007 electrical room through their actual doorways and adjusted both mechanical room entrances. The route to 2006 now goes through 2004, which serves its inner doorway.

### Added destinations

| Key | Label |
| --- | --- |
| `CC_F2_OUT_N_001` | `Outdoor_Area_2_001` |
| `CC_F2_TERRACE_N_002` | `Terrace_2_002` |
| `CC_F2_ET_N_WEST` | `North_West_Elevator` |
| `CC_F2_LOBBY_N_006` | `Service_Lobby_2_006` |
| `CC_F2_VEST_N_SERVICE` | `North_Service_Vestibule` |
| `CC_F2_ST_N_OPEN` | `North_Open_Stairs` |
| `CC_F2_TERRACE_W_010` | `Terrace_2_010` |
| `CC_F2_ST_N_ROOF` | `North_Roof_Stairs` |
| `CC_F2_ROOM_ROOF_W` | `West_Roof_Service_Room` |
| `CC_F2_ROOM_ROOF_W_LIFT` | `West_Roof_Lift_Equipment` |
| `CC_F2_ST_AUD_ROOF` | `Auditorium_Roof_Stairs` |
| `CC_F2_ROOM_AUD_ROOF` | `Auditorium_Roof_Mechanical_Room` |
| `CC_F2_ST_SW_ROOF` | `Southwest_Roof_Stairs` |
| `CC_F2_ROOM_ROOF_E_N` | `East_Roof_Mechanical_Enclosure` |
| `CC_F2_ROOM_ROOF_E_S` | `East_Roof_Equipment_Room` |
| `CC_F2_ROOM_ROOF_ROUND_W` | `Circular_Roof_West_Service_Room` |
| `CC_F2_ROOM_ROOF_ROUND_E` | `Circular_Roof_East_Service_Room` |

The west passenger lift, auditorium stairs, and southwest roof stair head connect to `CC_F1_ET_N_WEST`, `CC_F1_STX2`, and `CC_F1_ST_S_WEST`, respectively. The lift transition uses the existing 212-unit ELEVATOR weight and Accessible 1. The stair transitions use the existing 113-unit STAIRS weight and Accessible 0. The north open stairs and north roof stairs have verified second-floor approaches. The graph has no verified downstairs key for either flight.

The west roof lift enclosure shows lift equipment and has a doorway inside the west service room. The first-floor plan shows no matching passenger landing at that position. The outdoor-area point sits beside the square roof feature so its approach stays clear of the feature. The east equipment-room route follows the roof plan's side strip across the thin roof-layer join near (776, 633). The plan shows no wall or steps at that join.

### Spaces left out

| Space | Reason |
| --- | --- |
| Northwest roof extension beyond terrace 2-002 | The roof division is continuous. No second-floor entrance is shown for the portion farther northwest. |
| North core shaft recesses and the void beside 2004 | The plan shows closed shaft and void outlines with no walk-in entrance. |
| Triangular enclosure northwest of the auditorium roof | All three sides are closed on this plan, with no door swing or gap. |
| Upper equipment bay above the east roof mechanical entry | The separate bay behind the lower service strip has no doorway drawn through its perimeter. The lower room with the double doors is included. |
| West half of the small east equipment enclosure | The visible door opens into its east half. The dividing line has no opening into the west half. |

No numbered room or tagged non-corridor space remains to be added. The detached pavilion, roof panels, and exterior lines projected from lower levels show no additional second-floor room entrances.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 45 | 44 | 2 | 0 | 0 | 0 | 0 | 0 | 4 |
| After | 158 | 155 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |

I opened both `CC_F2.png` overlays and checked the added and rerouted segments against the plan's structural and equipment linework. Both baseline WALL reports are identical. They are `CC_F2_RW_0148`–`CC_F2_W03` and `CC_F2_RW_0226`–`CC_F2_RW_0227`. I calculated the same-floor weights at 3.2 times plan distance, verified consecutive IDs and all original keys, and confirmed that rerunning `tools/G_add_cc_f2.py` preserves both data-file hashes. The next floor is HUSS_P.

## HUSS_P — Phase 2 in progress

I reviewed page 1 of `University maps/PRINCE ALWALEED BIN TALAL BIN ABDULAZIZ ALSAUD HALL/HUSS BLDG - PLAZA LEVEL-Model.pdf`. PyMuPDF returned 813 words, including the older space names and IDs such as P-201. The oval R.NO. tags are linework. I read them from zoomed crops and associated them with the rooms outlined on the plan. The table of additions and the inventory below use those oval IDs. Where a small room lacks its own name, its label describes its function or location on the plan.

### Already in the graph

The eastern and southern classroom wings already contained Classroom CP52 through CP72, inclusive. Their keys are `HUSS_P_CP52` through `HUSS_P_CP72`. The plan also shows these existing rooms and circulation points.

| Plan room or point | Existing key |
| --- | --- |
| Restrooms P141, P143, P155, P156 | `HUSS_P_P141`, `HUSS_P_P143`, `HUSS_P_P155`, `HUSS_P_P156` |
| Janitor P156A | `HUSS_P_P156A` |
| Support room P150 | `HUSS_P_P150` |
| Fire room P151 | `HUSS_P_P151` |
| Electrical room P152 | `HUSS_P_P152` |
| IT room P153 | `HUSS_P_P153` |
| Security P154 | `HUSS_P_P154` |
| South classroom wing door, northern entrance, upper east entrance | `HUSS_P_EN01`, `HUSS_P_EN02`, `HUSS_P_EN03` |
| Stair landing by P132 and P-047 | `HUSS_P_STX2` |

### Added destinations

| Key | Label |
| --- | --- |
| `HUSS_P_CP49` | `Classroom_CP49` |
| `HUSS_P_CP50` | `Classroom_CP50` |
| `HUSS_P_CP51` | `Classroom_CP51` |
| `HUSS_P_CP73` | `Classroom_CP73` |
| `HUSS_P_CP74` | `Classroom_CP74` |
| `HUSS_P_CP75` | `Classroom_CP75` |
| `HUSS_P_P117` | `Food_Outlet_Entry_P117` |
| `HUSS_P_P118` | `Restroom_P118` |
| `HUSS_P_P119` | `Food_Outlet_P119` |
| `HUSS_P_P120` | `Restroom_P120` |
| `HUSS_P_P121` | `Lab_P121` |
| `HUSS_P_P122` | `Lab_P122` |
| `HUSS_P_P123` | `Lab_P123` |
| `HUSS_P_P124` | `Lab_P124` |
| `HUSS_P_P125` | `Lab_P125` |
| `HUSS_P_P126` | `Open_Office_P126` |
| `HUSS_P_P127` | `Workroom_P127` |
| `HUSS_P_P127A` | `Office_P127A` |
| `HUSS_P_P127B` | `Workroom_P127B` |
| `HUSS_P_P128` | `Office_P128` |
| `HUSS_P_P129` | `Storage_P129` |
| `HUSS_P_P130` | `Office_P130` |
| `HUSS_P_P131` | `Meeting_Room_P131` |
| `HUSS_P_P132` | `Stair_Lobby_P132` |
| `HUSS_P_P134` | `Janitor_P134` |
| `HUSS_P_P136` | `Electrical_P136` |
| `HUSS_P_P137` | `Lab_P137` |
| `HUSS_P_P138` | `One_Stop_Shop_P138` |
| `HUSS_P_P140` | `Support_Room_P140` |
| `HUSS_P_P142` | `Janitor_P142` |
| `HUSS_P_P144` | `Janitor_P144` |
| `HUSS_P_P145` | `Lab_Visually_Impaired_Statistics_P145` |
| `HUSS_P_P146` | `IT_Room_P146` |
| `HUSS_P_P147` | `IT_Room_P147` |
| `HUSS_P_P148` | `Electrical_P148` |
| `HUSS_P_P149` | `Storage_P149` |
| `HUSS_P_P165` | `Lab_P165` |
| `HUSS_P_P166` | `Lab_P166` |

The added access routes include both courtyard aisles, the three north diagonal classrooms off corridor P-335, and the classrooms and service rooms along the south wings. CP49 uses the doorway from lobby P-091, with its room point in the aisle between the tables. P138 uses the doorway from lobby P-204. Inner doors serve P119 from P117, P127B from P126, P127 and P127A from P127B, P128–P130 from P126, P134 from P132, and P142 from P141. The P146 and P147 approaches branch from a new point on the former `HUSS_P_W07`–`HUSS_P_RW_0026` corridor edge.

### Remaining inventory

The following tagged west and south wing rooms are still pending their doorway survey, corridor links, and checker verification. Ranges are inclusive.

| R.NO. tags | Plan names |
| --- | --- |
| P001–P008, P010–P022, P024 | Offices |
| P009, P026 | Material rooms |
| P023, P025 | Restrooms |
| P027 | Lockers |
| P028–P032, P034–P062, P064–P068 | Offices |
| P033 | Kitchen |
| P063 | Restroom |
| P069 | Material room |
| P070 | Kitchen |
| P071 | Conference room |
| P072–P077, P079–P081, P083 | Offices |
| P078 | Open office |
| P082 | Storage |
| P084 | Meeting room |
| P085–P109, P111, P113, P115 | Offices |
| P110 | Open office |
| P112 | Writing Program |
| P114 | Resource room |
| P158, P159, P170 | Restrooms |
| P160, P300, P302 | Electrical rooms |
| P161 | Kitchen |
| P162–P164 | Offices |
| P167, P301, P303 | Janitor rooms |
| P169 | IT FCR |

Other pending spaces include the north P000 enclosure with a drawn double-swing doorway beside the round structure, Registration P-040 south of CP59, the area marked Fire Room P-199 beside P136, and the unnumbered lift and stair landings. Check in particular the lift beside P132, the stair off P-183 beside P127, the east classroom stairs, and the office-wing stair flights. The north and west corridor network and its approaches still need to be traced, including the connection from the courtyard P-133 and P-172 approaches. No Plaza doorway is drawn into the separate P000 outline south of CP49 or the crossed-out trash enclosure marked P-194 by the east courtyard stair. Those two outlines were left out.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 238 | 241 | 21 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 496 | 499 | 21 | 0 | 0 | 0 | 0 | 0 | 0 |

I opened both `HUSS_P.png` overlays and reviewed the additions on enlarged plan crops. The checker issue lists match exactly. New edges use 0.65 times the drawn distance, rounded to the nearest whole unit. The check verified every existing location row, consecutive IDs, unique edges and the split edge. Running `tools/G_add_huss_p.py` a second time preserved both data-file hashes. Continue HUSS_P next turn with the west and south wings.

## HUSS_P — Phase 2 continued, in progress

I matched the south and west wing R.NO. tags to the earlier space names on page 1 of the HUSS Plaza plan. The inventory for this batch is P001–P070, excluding the two north-wing offices P059 and P061, plus P169, P170, and P300–P303. The two stair landings use the adjacent plan IDs P-286 and P-326. The room names and keys are below.

### Already in the graph at the start of this pass

Classrooms CP49–CP75, the 42 other rooms in the preceding HUSS_P entry, the three building entrances, and stair `HUSS_P_STX2` were already represented. The existing courtyard route provided the connection for the south wing. The inspected south and west wing rooms in the addition table had no destination keys in the baseline.

### Added destinations

| Key | Label |
| --- | --- |
| `HUSS_P_P001` | `Office_P001` |
| `HUSS_P_P002` | `Office_P002` |
| `HUSS_P_P003` | `Office_P003` |
| `HUSS_P_P004` | `Office_P004` |
| `HUSS_P_P005` | `Office_P005` |
| `HUSS_P_P006` | `Office_P006` |
| `HUSS_P_P007` | `Office_P007` |
| `HUSS_P_P008` | `Office_P008` |
| `HUSS_P_P009` | `Material_Room_P009` |
| `HUSS_P_P010` | `Office_P010` |
| `HUSS_P_P011` | `Office_P011` |
| `HUSS_P_P012` | `Office_P012` |
| `HUSS_P_P013` | `Office_P013` |
| `HUSS_P_P014` | `Office_P014` |
| `HUSS_P_P015` | `Office_P015` |
| `HUSS_P_P016` | `Office_P016` |
| `HUSS_P_P017` | `Office_P017` |
| `HUSS_P_P018` | `Office_P018` |
| `HUSS_P_P019` | `Office_P019` |
| `HUSS_P_P020` | `Office_P020` |
| `HUSS_P_P021` | `Office_P021` |
| `HUSS_P_P022` | `Office_P022` |
| `HUSS_P_P023` | `Restroom_P023` |
| `HUSS_P_P024` | `Office_P024` |
| `HUSS_P_P025` | `Restroom_P025` |
| `HUSS_P_P026` | `Material_Room_P026` |
| `HUSS_P_P027` | `Lockers_P027` |
| `HUSS_P_P028` | `Office_P028` |
| `HUSS_P_P029` | `Office_P029` |
| `HUSS_P_P030` | `Office_P030` |
| `HUSS_P_P031` | `Office_P031` |
| `HUSS_P_P032` | `Office_P032` |
| `HUSS_P_P033` | `Kitchen_P033` |
| `HUSS_P_P034` | `Office_P034` |
| `HUSS_P_P035` | `Office_P035` |
| `HUSS_P_P036` | `Office_P036` |
| `HUSS_P_P037` | `Office_P037` |
| `HUSS_P_P038` | `Office_P038` |
| `HUSS_P_P039` | `Office_P039` |
| `HUSS_P_P040` | `Office_P040` |
| `HUSS_P_P041` | `Office_P041` |
| `HUSS_P_P042` | `Office_P042` |
| `HUSS_P_P043` | `Office_P043` |
| `HUSS_P_P044` | `Office_P044` |
| `HUSS_P_P045` | `Office_P045` |
| `HUSS_P_P046` | `Office_P046` |
| `HUSS_P_P047` | `Office_P047` |
| `HUSS_P_P048` | `Office_P048` |
| `HUSS_P_P049` | `Office_P049` |
| `HUSS_P_P050` | `Office_P050` |
| `HUSS_P_P051` | `Office_P051` |
| `HUSS_P_P052` | `Office_P052` |
| `HUSS_P_P053` | `Office_P053` |
| `HUSS_P_P054` | `Office_P054` |
| `HUSS_P_P055` | `Office_P055` |
| `HUSS_P_P056` | `Office_P056` |
| `HUSS_P_P057` | `Office_P057` |
| `HUSS_P_P058` | `Office_P058` |
| `HUSS_P_P060` | `Office_P060` |
| `HUSS_P_P062` | `Office_P062` |
| `HUSS_P_P063` | `Restroom_P063` |
| `HUSS_P_P064` | `Office_P064` |
| `HUSS_P_P065` | `Office_P065` |
| `HUSS_P_P066` | `Office_P066` |
| `HUSS_P_P067` | `Office_P067` |
| `HUSS_P_P068` | `Office_P068` |
| `HUSS_P_P069` | `Material_Room_P069` |
| `HUSS_P_P070` | `Kitchen_P070` |
| `HUSS_P_P169` | `IT_FCR_P169` |
| `HUSS_P_P170` | `Restroom_P170` |
| `HUSS_P_P300` | `Electrical_P300` |
| `HUSS_P_P301` | `Janitor_P301` |
| `HUSS_P_P302` | `Electrical_P302` |
| `HUSS_P_P303` | `Janitor_P303` |
| `HUSS_P_ST_P326` | `Stair_Landing_P326` |
| `HUSS_P_ST_P286` | `Stair_Landing_P286` |

The new corridor starts on the split courtyard edge between `HUSS_P_C_COURTYARD_ENTRANCE_02` and `HUSS_P_C_COURTYARD_ENTRANCE_03`. It follows the P-305 passage and double doorway into P-310 and P-324. P-286 and the P-288 crossing connect the west office and service corridors. The P023, P025, P063, and P170 entrances use the small bays ahead of the restroom fixtures. P033 and P070 use the open side gaps shown in their kitchen outlines. The two stair destination points sit on their Plaza landings. Corresponding first-floor graph keys for those flights are still unverified, so their edges currently describe Plaza approaches only.

### Remaining inventory

The 55 tagged rooms below are still pending the north and northwest wing corridor and doorway survey.

| R.NO. tags | Plan names |
| --- | --- |
| P059, P061 | Offices |
| P071 | Conference room |
| P072–P077, P079–P081, P083 | Offices |
| P078 | Open office |
| P082 | Storage |
| P084 | Meeting room |
| P085–P109, P111, P113, P115 | Offices |
| P110 | Open office |
| P112 | Writing Program |
| P114 | Resource room |
| P158, P159 | Restrooms |
| P160 | Electrical room |
| P161 | Kitchen |
| P162–P164 | Offices |
| P167 | Janitor room |

Also pending are the north P000 enclosure with a drawn doorway, Registration P-040, Fire Room P-199, the north and east stair flights, and the lift beside P132. Verify the seating alcoves P-302 and P-304, the garden lobby P-265, and the other office-wing stair flights when surveying their connections. The north and northwest approach survey can use the P-133 and P-172 passage openings and the existing southern service approach near P302 and P169. The southern P000 outline and the P-194 enclosure remain excluded because the plan shows no Plaza entrances.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 496 | 499 | 21 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 788 | 792 | 21 | 0 | 0 | 0 | 0 | 0 | 0 |

I opened both checker overlays and inspected the new geometry on enlarged plan crops. The checker issued the same 21 WALL findings. I verified the consecutive IDs, original location rows, valid edge endpoints, and weights calculated at 0.65 times plan distance. Rerunning `tools/G_add_huss_p.py` preserved both data-file hashes. Continue HUSS_P next turn with the north and northwest rooms.


## HUSS_P — Phase 2 finished

I finished the Plaza inventory against the room tags and space labels on page 1 of the HUSS Plaza plan. The 813-word PyMuPDF layer supplied the older P-numbered names. I read the oval R.NO. identifiers from enlarged crops. The north and northwest batch covers P059, P061, P071–P115, P158–P164, and P167. The table also covers the north P000 enclosure and the previously pending service spaces, seating areas, lift, and stair landings that have a Plaza approach. Old space IDs identify unnamed destinations and indicate the adjacent lobby for the stairs.

### Already in the graph

The graph already held CP49–CP75, the courtyard and east-wing rooms in the first HUSS_P entry, and the 74 numbered south and west wing rooms in the continuation entry. The prior passes also accounted for the three public entrances and stair landings STX2, P326 and P286. Those entries list the earlier room keys and labels.

### Added destinations

| Key | Label |
| --- | --- |
| `HUSS_P_P059` | `Office_P059` |
| `HUSS_P_P061` | `Office_P061` |
| `HUSS_P_P071` | `Conference_Room_P071` |
| `HUSS_P_P072` | `Office_P072` |
| `HUSS_P_P073` | `Office_P073` |
| `HUSS_P_P074` | `Office_P074` |
| `HUSS_P_P075` | `Office_P075` |
| `HUSS_P_P076` | `Office_P076` |
| `HUSS_P_P077` | `Office_P077` |
| `HUSS_P_P078` | `Open_Office_P078` |
| `HUSS_P_P079` | `Office_P079` |
| `HUSS_P_P080` | `Office_P080` |
| `HUSS_P_P081` | `Office_P081` |
| `HUSS_P_P082` | `Storage_P082` |
| `HUSS_P_P083` | `Office_P083` |
| `HUSS_P_P084` | `Meeting_Room_P084` |
| `HUSS_P_P085` | `Office_P085` |
| `HUSS_P_P086` | `Office_P086` |
| `HUSS_P_P087` | `Office_P087` |
| `HUSS_P_P088` | `Office_P088` |
| `HUSS_P_P089` | `Office_P089` |
| `HUSS_P_P090` | `Office_P090` |
| `HUSS_P_P091` | `Office_P091` |
| `HUSS_P_P092` | `Office_P092` |
| `HUSS_P_P093` | `Office_P093` |
| `HUSS_P_P094` | `Office_P094` |
| `HUSS_P_P095` | `Office_P095` |
| `HUSS_P_P096` | `Office_P096` |
| `HUSS_P_P097` | `Office_P097` |
| `HUSS_P_P098` | `Office_P098` |
| `HUSS_P_P099` | `Office_P099` |
| `HUSS_P_P100` | `Office_P100` |
| `HUSS_P_P101` | `Office_P101` |
| `HUSS_P_P102` | `Office_P102` |
| `HUSS_P_P103` | `Office_P103` |
| `HUSS_P_P104` | `Office_P104` |
| `HUSS_P_P105` | `Office_P105` |
| `HUSS_P_P106` | `Office_P106` |
| `HUSS_P_P107` | `Office_P107` |
| `HUSS_P_P108` | `Office_P108` |
| `HUSS_P_P109` | `Office_P109` |
| `HUSS_P_P110` | `Open_Office_P110` |
| `HUSS_P_P111` | `Office_P111` |
| `HUSS_P_P112` | `Writing_Program_P112` |
| `HUSS_P_P113` | `Office_P113` |
| `HUSS_P_P114` | `Resource_Room_P114` |
| `HUSS_P_P115` | `Office_P115` |
| `HUSS_P_P158` | `Restroom_P158` |
| `HUSS_P_P159` | `Restroom_P159` |
| `HUSS_P_P160` | `Electrical_P160` |
| `HUSS_P_P161` | `Kitchen_P161` |
| `HUSS_P_P162` | `Office_P162` |
| `HUSS_P_P163` | `Office_P163` |
| `HUSS_P_P164` | `Office_P164` |
| `HUSS_P_P167` | `Janitor_P167` |
| `HUSS_P_FIRE_P199` | `Fire_Room_P199` |
| `HUSS_P_EL_P195` | `Elevator_P195` |
| `HUSS_P_REG_P040` | `Registration_P040` |
| `HUSS_P_P000_N` | `North_Enclosure_P000` |
| `HUSS_P_LOUNGE_P139` | `Seating_Area_P139` |
| `HUSS_P_LOUNGE_P304` | `Seating_Area_P304` |
| `HUSS_P_LOUNGE_P302` | `Seating_Area_P302` |
| `HUSS_P_LOUNGE_P060` | `Seating_Area_P060` |
| `HUSS_P_LOBBY_P265` | `Garden_Lobby_P265` |
| `HUSS_P_LOBBY_P178` | `Lobby_P178` |
| `HUSS_P_LOBBY_P179` | `Lobby_P179` |
| `HUSS_P_ST_P125` | `Stair_Landing_P125` |
| `HUSS_P_ST_P150` | `Stair_Landing_P150` |
| `HUSS_P_ST_P183` | `Stair_Landing_P183` |
| `HUSS_P_ST_P139` | `Stair_Landing_P139` |
| `HUSS_P_ST_P243` | `Stair_Landing_P243` |
| `HUSS_P_ST_P053` | `Stair_Landing_P053` |
| `HUSS_P_ST_P015` | `Stair_Landing_P015` |
| `HUSS_P_LOUNGE_P020` | `Seating_Area_P020` |

The north offices connect through P-133, P-125, and P-172. P080 uses the interior door from P078. The P082 and P084 doors face the narrow aisle entered from that open office. P113 and P115 open into P110, and P-179 opens from P-178. The conference room uses the door from corridor P-093. Registration enters from the open front at the school forecourt. The lift and Fire Room P-199 enter from the central lobby. The classroom-wing stair off P-053 connects at a new point on the split `HUSS_P_RW_0005`–`HUSS_P_RW_0006` edge.

The P-183 stair has a matching first-floor stair in the same shaft and now connects to `HUSS_F1_STX1` using the existing weight 113 and `STAIRS 0` convention. The remaining added stair and lift keys describe their Plaza landings and do not yet have corresponding upper-floor graph keys. The short drawn steps on the garden, west porch, and P-172 approaches use `STAIRS 0`. Same-floor weights use 0.65 times plan distance.

### Spaces left out

| Space | Plan evidence |
| --- | --- |
| Southern P000 outline below CP49 | The room outline has no doorway onto the Plaza level. The separate north P000 enclosure has a double doorway and was added. |
| Trash enclosure P-194 beside P132 | The crossed enclosure has no Plaza doorway. |
| Stair enclosure beside P-104 | Its west door opens onto an enclosed exterior landing. The landing perimeter at the Plaza terrace and the stair enclosure wall beside P-104 show no opening from the Plaza walkway. |
| Stair flight beside seating area P-020 | Continuous outlines separate the flight from the Plaza seating recess and P-335. The seating recess itself has an opening and was added. |
| Crossed shafts and voids in the office blocks | The plan shows closed perimeters without doors. |

All tagged rooms with a drawn Plaza route are represented. The only excluded outlines are the ones described above with no drawn Plaza entry.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 788 | 792 | 21 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 1139 | 1144 | 21 | 0 | 0 | 0 | 0 | 0 | 0 |

I opened both checker overlays and inspected enlarged room, stair, and courtyard crops. The after check reproduced the same 21 WALL reports edge for edge. The script preserves the existing location keys and consecutive IDs, and rerunning it preserved both data-file hashes. The next floor is HUSS_F1.


## HUSS_F1 — Phase 2 finished

I inventoried page 1 of the first-floor HUSS plan. PyMuPDF returned 563 text-layer words, including the earlier 1-series space IDs and names. The enlarged vector oval tags identified 163 destinations. The baseline held 113 of those tags and the two stair landings STX1 and STX2. This pass added the other 50 tagged destinations and 33 spaces identified by older plan labels or by their location on the plan.

### Rooms and landings already in the graph

| Existing key | Existing label |
| --- | --- |
| `HUSS_F1_1001` | `Meeting_Room_1001` |
| `HUSS_F1_1002` | `Office_1002` |
| `HUSS_F1_1003` | `Office_1003` |
| `HUSS_F1_1004` | `Office_1004` |
| `HUSS_F1_1005` | `Office_1005` |
| `HUSS_F1_1006` | `Open_Office_1006` |
| `HUSS_F1_1007` | `Office_1007` |
| `HUSS_F1_1008` | `Storage_1008` |
| `HUSS_F1_1009` | `Office_1009` |
| `HUSS_F1_1010` | `Office_1010` |
| `HUSS_F1_1011` | `Office_1011` |
| `HUSS_F1_1012` | `Office_1012` |
| `HUSS_F1_1015` | `Office_1015` |
| `HUSS_F1_1017` | `Office_1017` |
| `HUSS_F1_1018` | `Office_1018` |
| `HUSS_F1_1019` | `Office_1019` |
| `HUSS_F1_1020` | `Office_1020` |
| `HUSS_F1_1021` | `Office_1021` |
| `HUSS_F1_1022` | `Office_1022` |
| `HUSS_F1_1023` | `Kitchenette_1023` |
| `HUSS_F1_1024` | `Office_1024` |
| `HUSS_F1_1025` | `Office_1025` |
| `HUSS_F1_1026` | `Office_1026` |
| `HUSS_F1_1027` | `Office_1027` |
| `HUSS_F1_1028` | `Office_1028` |
| `HUSS_F1_1029` | `Office_1029` |
| `HUSS_F1_1030` | `Office_1030` |
| `HUSS_F1_1031` | `Office_1031` |
| `HUSS_F1_1032` | `Office_1032` |
| `HUSS_F1_1033` | `Office_1033` |
| `HUSS_F1_1034` | `Office_1034` |
| `HUSS_F1_1035` | `Office_1035` |
| `HUSS_F1_1036` | `Office_1036` |
| `HUSS_F1_1037` | `Open_Office_1037` |
| `HUSS_F1_1038` | `Office_1038` |
| `HUSS_F1_1039` | `Office_1039` |
| `HUSS_F1_1040` | `Office_1040` |
| `HUSS_F1_1041` | `Meeting_Room_1041` |
| `HUSS_F1_1042` | `Office_1042` |
| `HUSS_F1_1043` | `Janitor_1043` |
| `HUSS_F1_1044` | `Office_1044` |
| `HUSS_F1_1045` | `Restroom_1045` |
| `HUSS_F1_1046` | `Office_1046` |
| `HUSS_F1_1047` | `Restroom_1047` |
| `HUSS_F1_1048` | `Office_1048` |
| `HUSS_F1_1049` | `Office_1049` |
| `HUSS_F1_1050` | `Office_1050` |
| `HUSS_F1_1051` | `Office_1051` |
| `HUSS_F1_1052` | `Office_1052` |
| `HUSS_F1_1053` | `Office_1053` |
| `HUSS_F1_1054` | `Office_1054` |
| `HUSS_F1_1055` | `Office_1055` |
| `HUSS_F1_1056` | `Kitchen_1056` |
| `HUSS_F1_1057` | `Electrical_1057` |
| `HUSS_F1_1059` | `Office_1059` |
| `HUSS_F1_1060` | `Office_1060` |
| `HUSS_F1_1061` | `Office_1061` |
| `HUSS_F1_1062` | `Office_1062` |
| `HUSS_F1_1063` | `Kitchenette_1063` |
| `HUSS_F1_1064` | `Office_1064` |
| `HUSS_F1_1065` | `Office_1065` |
| `HUSS_F1_1066` | `File_Room_1066` |
| `HUSS_F1_1067` | `Storage_1067` |
| `HUSS_F1_1067A` | `Lounge_1067A` |
| `HUSS_F1_1068` | `Office_1068` |
| `HUSS_F1_1069` | `Office_1069` |
| `HUSS_F1_1070` | `Open_Office_1070` |
| `HUSS_F1_1070A` | `Kitchenette_1070A` |
| `HUSS_F1_1071` | `Workroom_1071` |
| `HUSS_F1_1072` | `Meeting_Room_1072` |
| `HUSS_F1_1073` | `Open_Office_1073` |
| `HUSS_F1_1074` | `Office_1074` |
| `HUSS_F1_1075` | `Storage_1075` |
| `HUSS_F1_1076` | `Office_1076` |
| `HUSS_F1_1077` | `Office_1077` |
| `HUSS_F1_1078` | `Office_1078` |
| `HUSS_F1_1079` | `Office_1079` |
| `HUSS_F1_1080` | `Janitor_1080` |
| `HUSS_F1_1081` | `Office_1081` |
| `HUSS_F1_1082` | `Restroom_1082` |
| `HUSS_F1_1083` | `Office_1083` |
| `HUSS_F1_1084` | `Restroom_1084` |
| `HUSS_F1_1085` | `Office_1085` |
| `HUSS_F1_1086` | `Office_1086` |
| `HUSS_F1_1088` | `Office_1088` |
| `HUSS_F1_1089` | `Electrical_1089` |
| `HUSS_F1_1090` | `Office_1090` |
| `HUSS_F1_1091` | `Office_1091` |
| `HUSS_F1_1092` | `Office_1092` |
| `HUSS_F1_1093` | `Office_1093` |
| `HUSS_F1_1094` | `Office_1094` |
| `HUSS_F1_1095` | `Office_1095` |
| `HUSS_F1_1096` | `Office_1096` |
| `HUSS_F1_1098` | `Office_1098` |
| `HUSS_F1_1102` | `Storage_1102` |
| `HUSS_F1_1104` | `Meeting_Room_1104` |
| `HUSS_F1_1106` | `Lab_1106` |
| `HUSS_F1_1119` | `Lab_1119` |
| `HUSS_F1_1120` | `Lab_1120` |
| `HUSS_F1_1121` | `Lab_1121` |
| `HUSS_F1_1122` | `Lab_Support_1122` |
| `HUSS_F1_1133` | `Room_1133` |
| `HUSS_F1_1135` | `Restroom_1135` |
| `HUSS_F1_1136` | `Restroom_1136` |
| `HUSS_F1_1137` | `Janitor_1137` |
| `HUSS_F1_C137` | `Classroom_C137` |
| `HUSS_F1_C138` | `Classroom_C138` |
| `HUSS_F1_C139` | `Classroom_C139` |
| `HUSS_F1_C140` | `Classroom_C140` |
| `HUSS_F1_C141` | `Classroom_C141` |
| `HUSS_F1_C142` | `Classroom_C142` |
| `HUSS_F1_C143` | `Classroom_C143` |
| `HUSS_F1_C144` | `Classroom_C144` |
| `HUSS_F1_STX1` | `Stairs_Provisional_1` |
| `HUSS_F1_STX2` | `Stairs_Provisional_2` |

The older plan label identifies room 1133 as Electrical 1-245. The graph already represents it as `Room_1133`.

### Added destinations

| Key | Label |
| --- | --- |
| `HUSS_F1_1000` | `Room_1000` |
| `HUSS_F1_1058` | `Sullivan_Lounge_1058` |
| `HUSS_F1_1087` | `Kitchenette_1087` |
| `HUSS_F1_1097` | `Open_Office_1097` |
| `HUSS_F1_1099` | `Storage_1099` |
| `HUSS_F1_1100` | `Office_1100` |
| `HUSS_F1_1101` | `Office_1101` |
| `HUSS_F1_1103` | `Office_1103` |
| `HUSS_F1_1105` | `Office_1105` |
| `HUSS_F1_1107` | `Lab_1107` |
| `HUSS_F1_1108` | `Lab_1108` |
| `HUSS_F1_1109` | `Lab_1109` |
| `HUSS_F1_1110` | `Lab_1110` |
| `HUSS_F1_1111` | `Restroom_1111` |
| `HUSS_F1_1112` | `Restroom_1112` |
| `HUSS_F1_1113` | `Lab_1113` |
| `HUSS_F1_1114` | `Lab_1114` |
| `HUSS_F1_1115` | `Electrical_1115` |
| `HUSS_F1_1116` | `Lab_1116` |
| `HUSS_F1_1117` | `Janitor_1117` |
| `HUSS_F1_1118` | `Stair_Lobby_1118` |
| `HUSS_F1_1123` | `Classroom_VCR_1123` |
| `HUSS_F1_1124` | `Restroom_1124` |
| `HUSS_F1_1125` | `Toilet_Annex_1125` |
| `HUSS_F1_1126` | `Restroom_1126` |
| `HUSS_F1_1127` | `Electrical_1127` |
| `HUSS_F1_1128` | `Support_Room_1128` |
| `HUSS_F1_1129` | `Support_Room_1129` |
| `HUSS_F1_1130` | `Electrical_1130` |
| `HUSS_F1_1131` | `Restroom_1131` |
| `HUSS_F1_1132` | `Restroom_1132` |
| `HUSS_F1_C127` | `Classroom_C127` |
| `HUSS_F1_C128` | `Classroom_C128` |
| `HUSS_F1_C129` | `Classroom_C129` |
| `HUSS_F1_C130` | `Classroom_C130` |
| `HUSS_F1_C131` | `Classroom_C131` |
| `HUSS_F1_C132` | `Classroom_C132` |
| `HUSS_F1_C133` | `Classroom_C133` |
| `HUSS_F1_C134` | `Classroom_C134` |
| `HUSS_F1_C135` | `Classroom_C135` |
| `HUSS_F1_C136` | `Classroom_C136` |
| `HUSS_F1_C145` | `Classroom_C145` |
| `HUSS_F1_C146` | `Classroom_C146` |
| `HUSS_F1_C147` | `Classroom_C147` |
| `HUSS_F1_C148` | `Classroom_C148` |
| `HUSS_F1_C149` | `Classroom_C149` |
| `HUSS_F1_C150` | `Classroom_C150` |
| `HUSS_F1_C151` | `Classroom_C151` |
| `HUSS_F1_C152` | `Classroom_C152` |
| `HUSS_F1_C153` | `Classroom_C153` |
| `HUSS_F1_EL_155` | `Elevator_EL_155` |
| `HUSS_F1_LOBBY_140` | `Lobby_LOBBY_140` |
| `HUSS_F1_LOBBY_164` | `Lobby_LOBBY_164` |
| `HUSS_F1_LOUNGE_166` | `Seating_Area_LOUNGE_166` |
| `HUSS_F1_LOUNGE_237` | `Seating_Area_LOUNGE_237` |
| `HUSS_F1_ST_022_EAST` | `Stair_Landing_ST_022_EAST` |
| `HUSS_F1_ST_022_NORTH` | `Stair_Landing_ST_022_NORTH` |
| `HUSS_F1_ST_023` | `Stair_Landing_ST_023` |
| `HUSS_F1_ST_026` | `Stair_Landing_ST_026` |
| `HUSS_F1_ST_039` | `Stair_Landing_ST_039` |
| `HUSS_F1_ST_042` | `Stair_Landing_ST_042` |
| `HUSS_F1_ST_050` | `Stair_Landing_ST_050` |
| `HUSS_F1_ST_065` | `Stair_Landing_ST_065` |
| `HUSS_F1_ST_077` | `Stair_Landing_ST_077` |
| `HUSS_F1_ST_097` | `Stair_Landing_ST_097` |
| `HUSS_F1_ST_139` | `Stair_Landing_ST_139` |
| `HUSS_F1_ST_139_WEST` | `Stair_Landing_ST_139_WEST` |
| `HUSS_F1_ST_164` | `Stair_Landing_ST_164` |
| `HUSS_F1_ST_194` | `Stair_Landing_ST_194` |
| `HUSS_F1_ST_214` | `Stair_Landing_ST_214` |
| `HUSS_F1_ST_226` | `Stair_Landing_ST_226` |
| `HUSS_F1_ST_238` | `Stair_Landing_ST_238` |
| `HUSS_F1_ST_249` | `Stair_Landing_ST_249` |
| `HUSS_F1_TER_006` | `Terrace_TER_006` |
| `HUSS_F1_TER_018` | `Terrace_TER_018` |
| `HUSS_F1_TER_020` | `Terrace_TER_020` |
| `HUSS_F1_TER_022` | `Terrace_TER_022` |
| `HUSS_F1_TER_029` | `Terrace_TER_029` |
| `HUSS_F1_TER_065` | `Terrace_TER_065` |
| `HUSS_F1_TER_142` | `Terrace_TER_142` |
| `HUSS_F1_TER_145` | `Terrace_TER_145` |
| `HUSS_F1_TER_182` | `Terrace_TER_182` |
| `HUSS_F1_TER_258` | `Terrace_TER_258` |

The additions opened routes through the north and south classroom wings, the west and south sides of the lab courtyard, and the north office aisle. Thirteen existing corridor edges were split at approaches. The access to room 1000 is from the STX1 landing. Room 1125 opens from restroom 1124, and janitor room 1117 opens from lobby 1118. The older 1-018, 1-020, 1-029, 1-142 and 1-145 terraces use their doors from C152, C153, C143, 1107 and 1106 respectively. Some classroom and lab destination points sit in the nearest clear aisle inside their room to avoid desks and fixed seating.

The Plaza elevator P195 connects to EL_155. Plaza stair landings P125, P015, P139, P243, P053 and P286 connect to ST_097, ST_026, ST_139, ST_214, ST_039 and ST_249 respectively. These edges use the existing 212-unit elevator and 113-unit stair weights. The other added landings have first-floor approaches. Their cross-floor edges depend on verified destination keys on the adjacent levels. Drawn steps on the first-floor approaches use `STAIRS 0`. Same-floor weights are 0.65 times plan distance, rounded to the nearest whole unit.

### Spaces left out

| Space or plan label | Plan evidence |
| --- | --- |
| Janitor 1-049 and Lighting 1-051 | Both have continuous enclosure outlines. The nearby doors serve the restroom and toilet annex. |
| Lighting 1-021 | The callout sits by the service end of the 1-020 terrace. The plan gives no separate first-floor entry for a lighting room. |
| Trash 1-153 | The crossed enclosure east of 1118 has a closed perimeter. |
| Enclosed bay beside the Office 1-201 annotation | The bay adjoining 1034 has a continuous perimeter. The drawn doorway above it enters 1036. |
| Terrace 1-009 | The outline between terraces 1-006 and 1-029 shows continuous boundaries at its approaches. |
| Terrace callout 1-185 | The adjacent first-floor lobby and office have a continuous exterior side at this callout. |
| Additional stair runs beside the southeast restroom block and inside the 1-063 void, and crossed shafts and voids elsewhere | The plan shows continuous enclosure or railing lines at the first-floor approaches. |

The earlier Storage 1-202 label is within the open office 1037 footprint. It has no independent room outline or door on this plan. All 163 oval tags are represented on the floor.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 459 | 460 | 32 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 918 | 921 | 32 | 0 | 0 | 0 | 0 | 0 | 0 |

I opened the before and after overlays and reviewed enlarged plan crops. The 32 earlier WALL reports match edge for edge. All original location rows and keys were preserved. Consecutive IDs, unique edges, split points, and computed weights were checked. Rerunning `tools/G_add_huss_f1.py` preserved both data-file hashes. The next floor is HUSS_F2.


## HUSS_F2 — Phase 2 in progress

Page 1 of the second-floor plan contains 656 PyMuPDF text-layer words and 194 vector oval tags. The second 2111 tag falls inside the same lab as the first. Three separate rooms carry the tag 2000, at about (743, 640), (1733, 1062), and (1571, 1620) in page coordinates. This gives 193 distinct tagged destinations. The baseline held 25 of them plus two stair landings. This pass added 48 tagged destinations and 12 additional spaces, with 120 tagged destinations still pending.

### Already in the graph

| Key | Label |
| --- | --- |
| `HUSS_F2_2081` | `Kitchenette_2081` |
| `HUSS_F2_2082` | `Janitor_2082` |
| `HUSS_F2_2083` | `Office_2083` |
| `HUSS_F2_2084` | `Restroom_2084` |
| `HUSS_F2_2085` | `Office_2085` |
| `HUSS_F2_2086` | `Restroom_2086` |
| `HUSS_F2_2087` | `Office_2087` |
| `HUSS_F2_2089` | `Office_2089` |
| `HUSS_F2_2091` | `Office_2091` |
| `HUSS_F2_2108` | `Lab_2108` |
| `HUSS_F2_2109` | `Lab_2109` |
| `HUSS_F2_2110` | `Lab_2110` |
| `HUSS_F2_2111` | `Lab_2111` |
| `HUSS_F2_2112` | `Lab_2112` |
| `HUSS_F2_2113` | `Lab_2113` |
| `HUSS_F2_2114` | `Restroom_2114` |
| `HUSS_F2_2115` | `Restroom_2115` |
| `HUSS_F2_2117` | `Lab_2117` |
| `HUSS_F2_2121` | `Service_Room_2121` |
| `HUSS_F2_2122` | `Service_Room_2122` |
| `HUSS_F2_2123` | `Lab_2123` |
| `HUSS_F2_2123A` | `Lab_Support_2123A` |
| `HUSS_F2_2123B` | `Lab_Support_2123B` |
| `HUSS_F2_2124` | `Lab_2124` |
| `HUSS_F2_2125` | `Lab_Support_2125` |
| `HUSS_F2_STX1` | `Stairs_Provisional_1` |
| `HUSS_F2_STX2` | `Stairs_Provisional_2` |

### Added destinations

| Key | Label |
| --- | --- |
| `HUSS_F2_2000_LAB_S` | `Room_2000_LAB_S` |
| `HUSS_F2_2000_NW` | `Room_2000_NW` |
| `HUSS_F2_2000_STX1` | `Room_2000_STX1` |
| `HUSS_F2_2058` | `Office_2058` |
| `HUSS_F2_2059` | `Office_2059` |
| `HUSS_F2_2060` | `Office_2060` |
| `HUSS_F2_2061` | `Office_2061` |
| `HUSS_F2_2062` | `Office_2062` |
| `HUSS_F2_2063` | `Storage_2063` |
| `HUSS_F2_2064` | `Office_2064` |
| `HUSS_F2_2065` | `Office_2065` |
| `HUSS_F2_2066` | `Storage_2066` |
| `HUSS_F2_2067` | `Office_2067` |
| `HUSS_F2_2068` | `Office_2068` |
| `HUSS_F2_2069` | `Office_2069` |
| `HUSS_F2_2070` | `Office_2070` |
| `HUSS_F2_2071` | `Edith_Howe_Meeting_Room_2071` |
| `HUSS_F2_2072` | `Office_2072` |
| `HUSS_F2_2073` | `Office_2073` |
| `HUSS_F2_2074` | `Office_2074` |
| `HUSS_F2_2075` | `Office_2075` |
| `HUSS_F2_2076` | `Office_2076` |
| `HUSS_F2_2077` | `Office_2077` |
| `HUSS_F2_2078` | `Office_2078` |
| `HUSS_F2_2079` | `Office_2079` |
| `HUSS_F2_2080` | `Office_2080` |
| `HUSS_F2_2090` | `Kitchenette_2090` |
| `HUSS_F2_2092` | `Office_2092` |
| `HUSS_F2_2093` | `Electrical_2093` |
| `HUSS_F2_2094` | `Office_2094` |
| `HUSS_F2_2095` | `Office_2095` |
| `HUSS_F2_2096` | `Office_2096` |
| `HUSS_F2_2097` | `Office_2097` |
| `HUSS_F2_2098` | `Office_2098` |
| `HUSS_F2_2099` | `Office_2099` |
| `HUSS_F2_2100` | `Office_2100` |
| `HUSS_F2_2101` | `Open_Office_2101` |
| `HUSS_F2_2101A` | `Meeting_Room_2101A` |
| `HUSS_F2_2102` | `Storage_2102` |
| `HUSS_F2_2103` | `Office_2103` |
| `HUSS_F2_2104` | `Meeting_Room_2104` |
| `HUSS_F2_2105` | `Office_2105` |
| `HUSS_F2_2106` | `Office_2106` |
| `HUSS_F2_2107` | `Office_2107` |
| `HUSS_F2_2118` | `Lab_2118` |
| `HUSS_F2_2119` | `Lab_2119` |
| `HUSS_F2_2120` | `Electrical_2120` |
| `HUSS_F2_2190` | `Electrical_2190` |
| `HUSS_F2_EL_LAB_S` | `Elevator_EL_LAB_S` |
| `HUSS_F2_LOBBY_182` | `Lobby_LOBBY_182` |
| `HUSS_F2_LOUNGE_237` | `Seating_Area_LOUNGE_237` |
| `HUSS_F2_ST_102` | `Stair_Landing_ST_102` |
| `HUSS_F2_ST_122` | `Stair_Landing_ST_122` |
| `HUSS_F2_ST_130` | `Stair_Landing_ST_130` |
| `HUSS_F2_ST_183` | `Stair_Landing_ST_183` |
| `HUSS_F2_TER_106` | `Terrace_TER_106` |
| `HUSS_F2_TER_152` | `Terrace_TER_152` |
| `HUSS_F2_TER_176` | `Terrace_TER_176` |
| `HUSS_F2_TER_178` | `Terrace_TER_178` |
| `HUSS_F2_TER_286` | `Terrace_TER_286` |

The additions connect the north office wings, the lab courtyard south corridor, and the outdoor west corridor as far as electrical room 2190 and seating area 2-237. The northwest room tagged 2000 provides access to 2066, 2068 and 2070. The north aisle of 2101 serves 2102 and 2103. The terrace doors follow their containing rooms. Several destination points sit in the clear aisle just inside their rooms to avoid fixed furniture at the printed tags.

ST_102, ST_122, and ST_183 connect to the matching first-floor landings ST_077, ST_097, and ST_164 at 113 units per stair flight. EL_LAB_S connects to EL_155 at 212 units. ST_130, by corridor 2-130, has a second-floor approach and still needs its adjacent-floor graph point. The threshold along the outdoor west passage is inside the 2-095 opening.

### Remaining tagged inventory

The 120 rooms below still need a door and corridor survey. Ranges are inclusive.

| Wing | R.NO. tags | Plan names |
| --- | --- | --- |
| South and west | 2001–2003, 2006–2009, 2011–2018, 2020–2031, 2033, 2036–2041, 2044–2051, 2054, 2056 | Offices |
| South and west | 2004 | Open office |
| South and west | 2005, 2043 | Storage |
| South and west | 2010 | Meeting room |
| South and west | 2019 | Kitchenette |
| South and west | 2032, 2034, 2055, 2057 | Restrooms |
| South and west | 2035, 2053 | Janitor rooms |
| South and west | 2042 | Material test room |
| South and west | 2052 | Kitchen |
| South and west | 2187 | Electrical room |
| East south | 2126, 2128, 2130, 2132, 2134–2140, 2143 | Offices |
| East south | 2127 | Janitor/sink room |
| East south | 2129, 2131, 2133 | Restrooms |
| East south | 2141 | Open office |
| East south | 2142 | Storage |
| East south | 2144 | Meeting room |
| East and northeast | 2145–2153, 2156–2162, 2164–2166, 2168, 2170–2171, 2173, 2176, 2178–2180 | Offices |
| East and northeast | 2154, 2167, 2172, 2181 | Open offices |
| East and northeast | 2155, 2191 | Electrical rooms |
| East and northeast | 2163, 2185 | Storage |
| East and northeast | 2169, 2175 | Meeting rooms |
| East and northeast | 2174 | Reading room |
| East and northeast | 2177 | Storage/workroom |
| East and northeast | 2182, 2184 | Restrooms |
| East and northeast | 2183 | Janitor room |
| East and northeast | 2186 | Kitchen |

The pending unnumbered survey includes the west and south office-wing stairs, seating bays 2-250, 2-261 and 2-282, terraces 2-199, 2-222 and 2-271, and the east-wing stairs and landings. In the east, check the entrances to storage 2-033, the older workroom area beside 2-012/2-013, the terraces 2-026, 2-034 and 2-040, open spaces 2-024 and 2-025, and seating bays 2-027, 2-058 and 2-093. Check the lobby approaches shown at 2-001, 2-007, 2-015, 2-029, 2-069 and 2-088 when connecting those rooms. Candidate paths into the unsurveyed areas run from seating 2-237 through corridor 2-238 on the west, from lobby 2-182 and corridor 2-280 toward the south, and along the 2-284 and 2-291 outdoor corridors toward the east.

### Spaces left out in this pass

| Space | Plan evidence |
| --- | --- |
| Trash 2-172 east of 2122 | Its crossed enclosure has a continuous perimeter. The adjacent drawn doors lead to 2122 and the stair approach. |
| Crossed voids between the north office rows and next to the lab courtyard | The plan shows perimeter walls or railings with no room doorway. |

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 109 | 108 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 442 | 444 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

I opened the before and after overlays and checked enlarged plan crops. The 10 baseline WALL reports match edge for edge. Original location rows and keys, consecutive IDs, the four corridor splits, and edge endpoints were verified. The same-floor weights use 0.65 times plan distance, rounded to the nearest whole unit. Rerunning `tools/G_add_huss_f2.py` preserved both data-file hashes. Continue HUSS_F2 with the south, west, and east wings.


## HUSS_F2 — Phase 2 finished

The first HUSS_F2 entry records the complete inventory from page 1 and the tagged rooms already mapped in the north wing and central labs. At the start of this pass the graph had 73 tagged destinations and 14 other rooms and landings, all listed in that entry. I checked the remaining 120 tags against the PDF text layer and enlarged plan crops. I added 119 tagged destinations and 29 other spaces. The only omitted oval tag is kitchen 2186, which has a continuous perimeter with no doorway. The graph represents 192 of the 193 distinct tagged destinations.

### Added destinations

| Key | Label |
| --- | --- |
| `HUSS_F2_2001` | `Office_2001` |
| `HUSS_F2_2002` | `Office_2002` |
| `HUSS_F2_2003` | `Office_2003` |
| `HUSS_F2_2004` | `Open_Office_2004` |
| `HUSS_F2_2005` | `Storage_2005` |
| `HUSS_F2_2006` | `Office_2006` |
| `HUSS_F2_2007` | `Office_2007` |
| `HUSS_F2_2008` | `Office_2008` |
| `HUSS_F2_2009` | `Office_2009` |
| `HUSS_F2_2010` | `Meeting_Room_2010` |
| `HUSS_F2_2011` | `Office_2011` |
| `HUSS_F2_2012` | `Office_2012` |
| `HUSS_F2_2013` | `Office_2013` |
| `HUSS_F2_2014` | `Office_2014` |
| `HUSS_F2_2015` | `Office_2015` |
| `HUSS_F2_2016` | `Office_2016` |
| `HUSS_F2_2017` | `Office_2017` |
| `HUSS_F2_2018` | `Office_2018` |
| `HUSS_F2_2019` | `Kitchenette_2019` |
| `HUSS_F2_2020` | `Office_2020` |
| `HUSS_F2_2021` | `Office_2021` |
| `HUSS_F2_2022` | `Office_2022` |
| `HUSS_F2_2023` | `Office_2023` |
| `HUSS_F2_2024` | `Office_2024` |
| `HUSS_F2_2025` | `Office_2025` |
| `HUSS_F2_2026` | `Office_2026` |
| `HUSS_F2_2027` | `Office_2027` |
| `HUSS_F2_2028` | `Office_2028` |
| `HUSS_F2_2029` | `Office_2029` |
| `HUSS_F2_2030` | `Office_2030` |
| `HUSS_F2_2031` | `Office_2031` |
| `HUSS_F2_2032` | `Restroom_2032` |
| `HUSS_F2_2033` | `Office_2033` |
| `HUSS_F2_2034` | `Restroom_2034` |
| `HUSS_F2_2035` | `Janitor_2035` |
| `HUSS_F2_2036` | `Office_2036` |
| `HUSS_F2_2037` | `Office_2037` |
| `HUSS_F2_2038` | `Office_2038` |
| `HUSS_F2_2039` | `Office_2039` |
| `HUSS_F2_2040` | `Office_2040` |
| `HUSS_F2_2041` | `Office_2041` |
| `HUSS_F2_2042` | `Material_Test_Room_2042` |
| `HUSS_F2_2043` | `Storage_2043` |
| `HUSS_F2_2044` | `Office_2044` |
| `HUSS_F2_2045` | `Office_2045` |
| `HUSS_F2_2046` | `Office_2046` |
| `HUSS_F2_2047` | `Office_2047` |
| `HUSS_F2_2048` | `Office_2048` |
| `HUSS_F2_2049` | `Office_2049` |
| `HUSS_F2_2050` | `Office_2050` |
| `HUSS_F2_2051` | `Office_2051` |
| `HUSS_F2_2052` | `Kitchen_2052` |
| `HUSS_F2_2053` | `Janitor_2053` |
| `HUSS_F2_2054` | `Office_2054` |
| `HUSS_F2_2055` | `Restroom_2055` |
| `HUSS_F2_2056` | `Office_2056` |
| `HUSS_F2_2057` | `Restroom_2057` |
| `HUSS_F2_2126` | `Office_2126` |
| `HUSS_F2_2127` | `Janitor_2127` |
| `HUSS_F2_2128` | `Office_2128` |
| `HUSS_F2_2129` | `Restroom_2129` |
| `HUSS_F2_2130` | `Office_2130` |
| `HUSS_F2_2131` | `Restroom_2131` |
| `HUSS_F2_2132` | `Office_2132` |
| `HUSS_F2_2133` | `Restroom_2133` |
| `HUSS_F2_2134` | `Office_2134` |
| `HUSS_F2_2135` | `Office_2135` |
| `HUSS_F2_2136` | `Office_2136` |
| `HUSS_F2_2137` | `Office_2137` |
| `HUSS_F2_2138` | `Office_2138` |
| `HUSS_F2_2139` | `Office_2139` |
| `HUSS_F2_2140` | `Office_2140` |
| `HUSS_F2_2141` | `Open_Office_2141` |
| `HUSS_F2_2142` | `Storage_2142` |
| `HUSS_F2_2143` | `Office_2143` |
| `HUSS_F2_2144` | `Meeting_Room_2144` |
| `HUSS_F2_2145` | `Office_2145` |
| `HUSS_F2_2146` | `Office_2146` |
| `HUSS_F2_2147` | `Office_2147` |
| `HUSS_F2_2148` | `Office_2148` |
| `HUSS_F2_2149` | `Office_2149` |
| `HUSS_F2_2150` | `Office_2150` |
| `HUSS_F2_2151` | `Office_2151` |
| `HUSS_F2_2152` | `Office_2152` |
| `HUSS_F2_2153` | `Office_2153` |
| `HUSS_F2_2154` | `Open_Office_2154` |
| `HUSS_F2_2155` | `Electrical_2155` |
| `HUSS_F2_2156` | `Office_2156` |
| `HUSS_F2_2157` | `Office_2157` |
| `HUSS_F2_2158` | `Office_2158` |
| `HUSS_F2_2159` | `Office_2159` |
| `HUSS_F2_2160` | `Office_2160` |
| `HUSS_F2_2161` | `Office_2161` |
| `HUSS_F2_2162` | `Office_2162` |
| `HUSS_F2_2163` | `Storage_2163` |
| `HUSS_F2_2164` | `Office_2164` |
| `HUSS_F2_2165` | `Office_2165` |
| `HUSS_F2_2166` | `Office_2166` |
| `HUSS_F2_2167` | `Open_Office_2167` |
| `HUSS_F2_2168` | `Office_2168` |
| `HUSS_F2_2169` | `Meeting_Room_2169` |
| `HUSS_F2_2170` | `Office_2170` |
| `HUSS_F2_2171` | `Office_2171` |
| `HUSS_F2_2172` | `Open_Office_2172` |
| `HUSS_F2_2173` | `Office_2173` |
| `HUSS_F2_2174` | `Reading_Room_2174` |
| `HUSS_F2_2175` | `Meeting_Room_2175` |
| `HUSS_F2_2176` | `Office_2176` |
| `HUSS_F2_2177` | `Storage_Workroom_2177` |
| `HUSS_F2_2178` | `Office_2178` |
| `HUSS_F2_2179` | `Office_2179` |
| `HUSS_F2_2180` | `Office_2180` |
| `HUSS_F2_2181` | `Open_Office_2181` |
| `HUSS_F2_2182` | `Restroom_2182` |
| `HUSS_F2_2183` | `Janitor_2183` |
| `HUSS_F2_2184` | `Restroom_2184` |
| `HUSS_F2_2185` | `Storage_2185` |
| `HUSS_F2_2187` | `Electrical_2187` |
| `HUSS_F2_2191` | `Electrical_2191` |
| `HUSS_F2_EL_029` | `Elevator_EL_029` |
| `HUSS_F2_LOUNGE_027` | `Seating_Area_LOUNGE_027` |
| `HUSS_F2_LOUNGE_058` | `Seating_Area_LOUNGE_058` |
| `HUSS_F2_LOUNGE_093` | `Seating_Area_LOUNGE_093` |
| `HUSS_F2_LOUNGE_250` | `Seating_Area_LOUNGE_250` |
| `HUSS_F2_LOUNGE_261` | `Seating_Area_LOUNGE_261` |
| `HUSS_F2_LOUNGE_282` | `Seating_Area_LOUNGE_282` |
| `HUSS_F2_LOUNGE_ROOF_NE` | `Seating_Area_LOUNGE_ROOF_NE` |
| `HUSS_F2_LOUNGE_ROOF_SE` | `Seating_Area_LOUNGE_ROOF_SE` |
| `HUSS_F2_LOUNGE_ROOF_SW` | `Seating_Area_LOUNGE_ROOF_SW` |
| `HUSS_F2_ROOF_024` | `Open_Space_ROOF_024` |
| `HUSS_F2_ROOF_025` | `Open_Space_ROOF_025` |
| `HUSS_F2_ST_029` | `Stair_Landing_ST_029` |
| `HUSS_F2_ST_068` | `Stair_Landing_ST_068` |
| `HUSS_F2_ST_206` | `Stair_Landing_ST_206` |
| `HUSS_F2_ST_230` | `Stair_Landing_ST_230` |
| `HUSS_F2_ST_238` | `Stair_Landing_ST_238` |
| `HUSS_F2_ST_247` | `Stair_Landing_ST_247` |
| `HUSS_F2_ST_264` | `Stair_Landing_ST_264` |
| `HUSS_F2_ST_ROOF_N` | `Stair_Landing_ST_ROOF_N` |
| `HUSS_F2_ST_ROOF_SE` | `Stair_Landing_ST_ROOF_SE` |
| `HUSS_F2_ST_ROOF_SW` | `Stair_Landing_ST_ROOF_SW` |
| `HUSS_F2_TER_013` | `Terrace_TER_013` |
| `HUSS_F2_TER_026` | `Terrace_TER_026` |
| `HUSS_F2_TER_034` | `Terrace_TER_034` |
| `HUSS_F2_TER_040` | `Terrace_TER_040` |
| `HUSS_F2_TER_199` | `Terrace_TER_199` |
| `HUSS_F2_TER_222` | `Terrace_TER_222` |
| `HUSS_F2_TER_271` | `Terrace_TER_271` |

The south and west offices connect through 2-238, the 2-182 lab lobby bridge, and the corridors around the office courts. Storage 2005 uses its door inside office 2004. The east wings connect from the 2-291 bridge and through the 2-285 south passage. Storage 2163 and office 2165 use the north aisle of 2167, which also provides the approach to meeting room 2169. Meeting room 2144 opens from 2141, and rooms 2177 and 2178 open off 2176. Some room points are in the clear aisles beside their tags to avoid fixed furniture.

This pass added nine verified first-floor stair pairs, each using a weight of 113 and `STAIRS 0`. The lift off 2-029, the southeast roof stair, and the previously mapped 2-130 landing have second-floor approaches that terminate on this floor, pending verified adjacent-level graph keys.

### Enclosures with no second-floor entrance

| Space | Plan evidence |
| --- | --- |
| 2186, Kitchen 2-017 | The four enclosure walls show a continuous perimeter. The doors beside the east and south walls serve lobby 2-015 and office 2179. |
| Janitor 2-072 above 2127 | The larger outline has a continuous perimeter. The accessible sink closet 2127 was added through its own door from 2-071. |
| Storage 2-033 beside terrace 2-034 | Its small perimeter has no door into the adjacent corridor or terrace. |
| L.C.P. 2-031 beside the west end of 2154 | The enclosure has a continuous perimeter beside the outside corridor. |
| Triangular east stair beside terrace 2-040 | The adjacent terrace and office edges are continuous along the outlined stair. |
| Trash 2-172 and the crossed shafts and voids | These enclosures have continuous boundaries, as recorded in the previous entry. |

The 2-012 storage/workroom annotation shares the open 2-013 terrace with no separate partition or doorway. The 2-272 storage annotation is within 2005. The open lobby annotations at 2-001, 2-007, 2-015, 2-029, 2-069, and 2-088 fall within the connected circulation paths.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 442 | 444 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 1367 | 1372 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |

I inspected both checker overlays and the enlarged plan crops. The 10 WALL reports match the baseline edge for edge. The pass preserved every incoming key and edge, kept location IDs consecutive, and used weights of 0.65 times the drawn distance rounded to whole units. Rerunning `tools/G_add_huss_f2.py` left both data files byte-identical.
