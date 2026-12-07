# Phase 2 room extraction · Job E

## SSE_P · School of Sciences and Engineering, Plaza · 2026-11-27

Inventoried 181 tagged destinations on page 1 of the SSE Plaza space allocation plan. The PDF text layer provided room names. Zoomed crops supplied the outlined R.NO. tags, room boundaries, and door locations. Of these destinations, 168 had graph keys, eight were added, and five are pending verification of a direct walkable entrance.

### Plan rooms already represented (168)

All IDs in this section refer to existing `SSE_P_<ID>` keys. The descriptions follow the plan where it names a room.

| Plan tags | Rooms |
|---|---|
| P001–P006 | P001 electrical room, P002 women's restroom, P003 and P004 men's restrooms, P005 women's restroom, P006 computer lab |
| P007A–P018 | P007A and P007B offices, P008 computer lab, P009 advanced manufacturing systems lab, P010 advanced materials testing lab, P011 composites lab, P012 material handling lab, P013 materials testing lab, P014 surveying lab, P015 mechanical engineering lounge, P016 electrical room, P017 lab engineer office, P018 powder metallurgy and metallisation flame-spray lab |
| P019 (west)–P034 | P019 heat treatment and sample preparation lab, P020 robotics lab, P021 additive manufacturing lab, P022 workshop supervisor office, P023 advanced characterization and electron microscope lab, P024 metallurgy lab, P025 lab support workroom, P026 machine shop, P027 technical support shop, P028 lab engineer office, P029 technical support engineer office, P030 lab supervisor office, P031 basic fluid mechanics lab, P032 material processing lab, P033 applied fluid mechanics lab, P034 welding lab |
| P035–P045 | P035 media services support office, P036 storage area, P037 electrical room, P038 men's restroom, P039 women's restroom, P040 and P041 janitor washrooms, P042 hydraulics and fluid mechanics lab, P043 research staff office, P044 technician office, P045 soils lab |
| P048–P058A, P060 | P048 materials lab, P049 lab support machine room, P050 aggregate lab, P051 concrete/aggregate lab, P052 asphalt lab, P053 humidity room, P054 IT room, P055 electrical room, P056 construction methods lab, P057 structural testing facility, P058 building sciences lab, P058A fabrication and modeling lab, P060 lab engineer office |
| P061–P074 | P061 media services support office, P061A and P062 electrical rooms, P063 machines room, P064 photonics lab, P065 men's restroom, P066 women's restroom, P066A janitor washroom, P067 photonics research (II) lab, P068 solar energy and research lab, P069 optics lab, P070 IT room, P071 energy materials (I) lab, P072 workshop, P073 solid state and modern physics lab, P074 nuclear (I) lab |
| P075–P087 | P075 and P076 PPDU labs, P076A hot desks lab, P077 unnamed room marked with equipment and electric panels, P078 gowning room, P078A microfabrication clean room, P078B store/service area and machine room, P080 PPDU lab, P081 nanomaterial fabrication lab, P082 spark sintering lab, P083 SEM lab, P084 TEM lab, P085 CVD biology lab, P086 fluid visualization lab, P086A lab support, P087 laser lab |
| P088–P106 | P088 IT room, P089 men's restroom, P090 women's restroom, P091 housekeeping room, P092 Mathematical Learning Center, P093 IT room, P094 electrical room, P095 introductory science lab, P096 faculty research lab, P097 lab support, P098 faculty research lab, P099 lab support, P100 faculty research lab, P101 introductory chemistry lab, P102 chemical store lab, P103 office, P104 and P105 lab support storage, P106 faculty research lab |
| P109, P111, P113, P115, P117–P118 | P109 biomedical lab, P111 signature office, P113 faculty research lab, P115 gallery/exhibition room, P117 green technologies lab, P118 design studio (I) |
| CP16–CP48 | CP43 biology lab and all other tags in this range classrooms. The plan names CP16 Link Development, CP17 Ahmed Sharafeldin, CP18 Art and Susan Lindenauer, CP20 ITWORX, CP28 STAAR Foundation, CP40 Emad Z. Elsewwdy, CP42 Henkel Egypt, and CP45 Dr. Hassanein Amer. |
| ST00–ST11, ST13–ST15 | Stairs 00–11 and 13–15 |
| ET01–ET04 | ET01 and ET02 passenger elevators, ET03 and ET04 freight elevators |

### Rooms added (8)

| Plan room | Key | Label | Door approach |
|---|---|---|---|
| P007, office | `SSE_P_P007` | `Office_P007` | Southeast door onto ORP16 |
| P019, unnamed eastern enclosure | `SSE_P_P019_East` | `Room_P019_East` | South door onto ORP15 near EN04 |
| P036A, unnamed furnished room | `SSE_P_P036A` | `Room_P036A` | Double doorway onto the ORP10 aisle in Medhat Haroun Hall |
| P062A, unnamed furnished room | `SSE_P_P062A` | `Room_P062A` | Double doorway onto ORP06 |
| P107, SU Help Desk | `SSE_P_P107` | `SU_Help_Desk_P107` | East door onto the outside walkway |
| P108, SU Market | `SSE_P_P108` | `SU_Market_P108` | Northeast double doorway onto the open approach |
| P112, unnamed enclosure | `SSE_P_P112` | `Room_P112` | East double doorway next to CP39 |
| P116, unnamed furnished room | `SSE_P_P116` | `Room_P116` | East-end doorway on the north wall |

The plan prints P019 twice. `SSE_P_P019` remains the Heat Treatment lab and the eastern enclosure gets its own key. The P116 marker is in the open aisle near the tag so the room-to-door segment clears the furniture. The script splits existing corridor edges at the new connections, adds the bends shown by the plan, and moves three existing through-routes onto the open passage around CP29/P107, the east side of P116, and the ORP16 aisle outside the P007 suite. The scale derived from existing Plaza corridor edges is 1.00 weight per plan unit, rounded to integer edge weights.

### Rooms left out (5)

| Plan room | Reason |
|---|---|
| P007C, office | The only door shown opens into office P007. |
| P019A, unnamed room | The only door shown opens into the eastern P019 enclosure. |
| P079, unnamed room | The only door shown opens into P077. |
| P110, food outlet | The plan encloses it at the far end of ST10, next to P006 and P008. No doorway or walkable connection from the stair landing or exterior is shown clearly enough to route. |
| P114, unnamed service room | The only door shown opens into the P113 faculty research lab. |

Phase 2 status for SSE_P is pending these five entrances. A confirmed independent approach or an explicit exception for a pass-through route is needed for the affected rooms.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 909 | 917 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 946 | 954 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `python tools/check_paths.py SSE_P --png --max 300` with `PYTHONPATH=tools/.pylib` and inspected the graph overlay before and after. All 15 WALL flags match the baseline edges. Verified that all original keys and vertical links are present, and a second run of `tools/E_add_sse_p.py` leaves the source files byte-for-byte identical.

### SSE_P continuation · 2026-11-27

Rechecked the five pending tags against the Plaza PDF text layer and enlarged room-boundary crops. The inventory above still accounts for 181 tagged destinations. At the start of this turn, 176 already had graph keys, comprising the 168 original matches and the eight additions listed above.

Added the office P007C as `SSE_P_P007C` with label `Office_P007C`. The drawing shows an unfurnished shared vestibule at P007 with an entrance from ORP16 and three separate office doors. The new route splits the approach inside the suite entrance, follows the vestibule, and enters P007C through its own door. The P007 destination stays on a spur. The updated `tools/E_add_sse_p.py` supports the original source and the source with the first eight rooms already applied. A repeat run was byte-identical.

| Plan room still pending | Entrance evidence |
|---|---|
| P019A, unnamed room | The only doorway shown leads into the separately enclosed eastern P019 room. The north and east faces have no doorway, and the west side is partitioned from P009. |
| P079, unnamed room | The only doorway shown leads into P077, which contains lab equipment. The side partitions and exterior wall are continuous. |
| P110, food outlet | A solid line separates the outlet from ST10. The campus layout also shows a continuous boundary along the outlet frontage beside the tree planters. Neither drawing shows a pedestrian opening into the outlet. |
| P114, unnamed service room | The only doorway shown leads into the P113 faculty research lab. The west wall along ST03 has no doorway. |

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 946 | 954 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 951 | 959 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |

Inspected both checker overlays. The 15 WALL flags match the baseline. All existing keys and cross-floor connections were preserved. SSE_P remains pending the four entrances above.

### SSE_P entrance verification · 2026-11-27

The inventory above still contains 181 tagged destinations. The graph contains 177. This turn added zero rooms.

Compared each pending entrance on the SSE Plaza plan with the corresponding area on the campus layout. The Plaza plan shows P019A opening into eastern P019, P079 into the equipped P077 lab, and P114 into the P113 faculty research lab. The campus layout supplied no independent entrances for those rooms. For P110, both drawings separate the outlet from ST10, and the campus layout shows a continuous boundary along the planted exterior frontage. AUC's public dining directory supplies no room-level access information for P110. [AUC dining directory](https://www.aucegypt.edu/student-life/dining)

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 951 | 959 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 951 | 959 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |

SSE_P remains pending physical entrance verification or a project-owner decision to record P019A, P079, P110, and P114 as intentional exclusions.

### SSE_P · Phase 2 finished · 2026-11-27

The Plaza plan inventory above contains 181 tagged destinations. The graph had 177 before this turn. The updated inner-room rule allowed three additions, bringing the graph to 180 represented destinations.

| Plan room | Key | Label | Existing outer room |
|---|---|---|---|
| P019A, unnamed room | `SSE_P_P019A` | `Room_P019A` | `SSE_P_P019_East` |
| P079, unnamed lab room | `SSE_P_P079` | `Room_P079` | `SSE_P_P077` |
| P114, unnamed service room | `SSE_P_P114` | `Room_P114` | `SSE_P_P113` |

Each new room has a door point in the shared doorway and a direct edge from that door to the outer-room point. The six new edges use the measured Plaza scale of 1.00 weight per plan unit. Repeated `tools/E_add_sse_p.py` execution produced byte-identical source files. All existing graph records were preserved.

**Sole exclusion:** P110, Food Outlet. The Plaza plan shows no entrance. A solid partition separates it from ST10, and the campus layout shows a continuous boundary along the exterior frontage. This qualifies as a no-entrance room under the updated rule.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 951 | 959 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 957 | 965 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |

Inspected the checker overlays and the three shared doorways. The same 15 WALL flags remain. SSE_F1 is the next floor for Phase 2.


## SSE_F1 · Phase 2 finished · 2026-11-27

Page 1 of the SSE First Floor space allocation plan shows 259 tagged room, stair, and elevator destinations. PyMuPDF supplied the printed names and zoomed plan crops supplied the R.NO. tags, doorway geometry, and room boundaries. The graph had keys for 246 of these destinations before extraction. OR corridors and OS lobbies, terraces, and other circulation areas were used to identify approaches.

### Rooms, stairs, and elevators already represented (246)

| Plan use or room name | Tags in the existing graph |
|---|---|
| Department office | 1001, 1041 |
| Chair office | 1002, 1040, 1117, 1153, 1194 |
| Storage workroom | 1003, 1018, 1043, 1076, 1118, 1154, 1195 |
| Lab engineer office | 1004, 1030 |
| Faculty office | 1005, 1006, 1007, 1034, 1035, 1036, 1037, 1038, 1039, 1045, 1053, 1055, 1057, 1059, 1061, 1062, 1064, 1066, 1073, 1084, 1102, 1103, 1104, 1105, 1106, 1107, 1108, 1109, 1110, 1111, 1112, 1113, 1114, 1134, 1135, 1136, 1137, 1138, 1139, 1140, 1141, 1142, 1143, 1144, 1145, 1146, 1147, 1148, 1149, 1178, 1179, 1180, 1181, 1182, 1184, 1188, 1189, 1192, 1225, 1226 |
| GTA office | 1008, 1054, 1056, 1065, 1067, 1068, 1070, 1072, 1074, 1128, 1129, 1130, 1185, 1186, 1221A |
| Men's restroom | 1009, 1014, 1080, 1155, 1198 |
| Women's restroom | 1010, 1013, 1081, 1156, 1156A, 1199 |
| Adjunct faculty office | 1011, 1012, 1046, 1047, 1048, 1049, 1051, 1058, 1187, 1191 |
| Program officer office | 1015 |
| Meeting room | 1016, 1044, 1063, 1095, 1119, 1196 |
| Center office | 1017 |
| Call center | 1017A, 1017B |
| Director office | 1019 |
| Professional office | 1020, 1121 |
| Work design and productivity lab | 1021 |
| Renewable energy lab | 1022 |
| Quality control lab | 1023 |
| Heat transfer and thermodynamics lab | 1024 |
| Electrical room | 1025, 1050, 1078, 1090, 1124, 1151, 1203 |
| Mechatronics and intelligent systems lab | 1027 |
| Mechatronics and design lab | 1028 |
| Lab supervisor office | 1029, 1174 |
| Core plug preparation lab | 1031A |
| Drilling simulator lab | 1031B |
| Drilling fluids lab | 1031C |
| Automatic control and mechanical vibrations lab | 1032 |
| Mechanical systems and ergonomics lab | 1033 |
| Research staff office | 1042, 1123, 1125 |
| IT room | 1052, 1091, 1120, 1163, 1190, 1202, 1270 |
| Kitchenette | 1060, 1122 |
| Engineering drawing lab | 1069 |
| KAUST research faculty office | 1071 |
| TA room | 1075 |
| Trash room | 1079, 1150 |
| Housekeeping room | 1082, 1200 |
| Design studio (II) | 1083 |
| CAD lab (I) | 1085 |
| Staff office | 1085A, 1089 |
| Design studio (III) | 1086 |
| Construction computer CAD lab | 1087 |
| CAD and printing lab (II) | 1088 |
| CAD lab (III) | 1092 |
| Reserved | 1093, 1094 |
| Teaching assistants office | 1099, 1100, 1101 |
| Assistant office | 1115, 1152, 1193 |
| Executive assistant to chair office | 1116 |
| GRA office | 1126, 1127 |
| Lounge | 1151A |
| Assistant to chair office | 1152A |
| Physics computer lab | 1158 |
| Faculty office (CENG) | 1159 |
| Thermoacoustics lab | 1160 |
| Computer lab (CENG–Physics) | 1161 |
| Fun lab | 1162 |
| Sensors lab | 1164 |
| Computer lab (Chemistry–Mathematics) | 1165 |
| Nuclear lab (II) | 1166 |
| Hot room lab | 1167 |
| Lab support / electronics preparation | 1168 |
| Energy materials lab (II) | 1169 |
| Lab support room | 1169A |
| Dark room | 1169B |
| Intermediate electronics lab | 1170 |
| Energy materials lab (I) | 1171 |
| Active learning lab | 1172, 1175, 1224 |
| Physics lab storage (I) | 1173 |
| Lab store | 1176 |
| Unnamed main lab | 1177 |
| Graduate research students' office | 1183 |
| Rock lab | 1197 |
| Lab chemist office | 1201 |
| Physical chemistry lab | 1204 |
| Biochemistry and food chemistry lab | 1205 |
| Support lab | 1206 |
| Faculty research lab | 1207, 1209, 1212, 1215, 1217, 1222 |
| Lab support preparation room | 1208 |
| Instrumental lab | 1210 |
| LC-MS lab | 1211 |
| Analytical inorganic chemistry lab | 1213 |
| Organic lab | 1214 |
| X-ray lab | 1216 |
| X-ray room | 1216A |
| Design studio (V) | 1218 |
| PVT fluids lab | 1219 |
| Production lab | 1220 |
| Architectural engineering studio | 1221 |
| Lab support / assistant technicians | 1223 |
| Design studio (IV) | 1228 |
| Passenger elevator | ET01, ET02 |
| Freight elevator | ET03, ET04 |
| Stairs | ST03, ST05, ST07, ST08, ST09, ST10, ST11, ST12, ST13, ST14, ST15 |

### Added rooms (13)

| Plan room or visible use | Key | Label | Verified approach |
|---|---|---|---|
| 1026, unnamed furnished office | `SSE_F1_1026` | `Office_1026` | North double doorway from OR112 |
| 1095A, unnamed room | `SSE_F1_1095A` | `Room_1095A` | Shared doorway from meeting room 1095 |
| 1096, unnamed furnished room | `SSE_F1_1096` | `Room_1096` | Southwest doorway from OR127 |
| 1096A, unnamed furnished room | `SSE_F1_1096A` | `Room_1096A` | Southwest doorway from OR127, with bends around the seats |
| 1097, unnamed furnished room | `SSE_F1_1097` | `Room_1097` | Shared doorway from 1096 |
| 1098, unnamed furnished room | `SSE_F1_1098` | `Room_1098` | Shared doorway from 1096 |
| 1131, unnamed furnished office | `SSE_F1_1131` | `Office_1131` | Northeast doorway from OR105 |
| 1132, unnamed furnished office | `SSE_F1_1132` | `Office_1132` | Northeast doorway from OR105 |
| 1133, unnamed furnished office | `SSE_F1_1133` | `Office_1133` | Northeast doorway from OR105 |
| 1157, room with a meeting table | `SSE_F1_1157` | `Meeting_Room_1157` | Shared doorway from office 1152 |
| 1177A, GC/MS lab | `SSE_F1_1177A` | `Lab_GC_MS_1177A` | Shared doorway from main lab 1177 |
| 1177B, unnamed inner room | `SSE_F1_1177B` | `Room_1177B` | Shared doorway from main lab 1177 |
| 1177C, unnamed inner room | `SSE_F1_1177C` | `Room_1177C` | Shared doorway from main lab 1177 |

Names for the unnamed rooms describe the visible furnishings or use a generic room label. The script places the entry to meeting room 1095 at its OR127 double doorway and follows the aisle around the table to 1095A. The existing lab 1177 marker now sits in the east aisle to serve its three inner doors. The lab entrance approach follows the aisle along the north wall. The floor scale is 1.00 weight per plan unit. The script preserves all existing keys and cross-floor connections. A repeat run left all graph source files byte-for-byte identical.

**Rooms left out:** None. All 259 inventoried destinations now have graph keys.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 1596 | 1599 | 74 | 1 | 0 | 0 | 0 | 0 | 0 |
| After | 1638 | 1641 | 74 | 1 | 0 | 0 | 0 | 0 | 0 |

Ran `python tools/check_paths.py SSE_F1 --png --max 300` with `PYTHONPATH=tools/.pylib`. Inspected both overlays and the new connections in zoomed crops. The WALL and SCALE reports match the baseline. Reproduce with `tools/E_add_sse_f1.py`. SSE_F2 is next.


## SSE_F2 · Phase 2 finished · 2026-11-27

Page 1 of the SSE Second Floor space allocation plan shows 260 tagged spaces, counting the separate conference and waiting enclosures that both carry 2131 and each of the four separate ST00 landings. PyMuPDF supplied printed names, and zoomed plan crops supplied the R.NO. tags and entry geometry. The graph already represented 242 of these spaces. This turn added 17, bringing the total to 259. OR and OS tags for shared corridors, lobbies, ramps, and open terraces identify circulation. The individually tagged inner terrace 2180A is included as a destination.

### Rooms, stairs, and elevators already represented (242)

| Plan use or room name | Existing tags or keys |
|---|---|
| Faculty office | 2001, 2005, 2012, 2013, 2014, 2015, 2017, 2018, 2019, 2020, 2021, 2023, 2025, 2027, 2029, 2030, 2031, 2032, 2035, 2069, 2071, 2073, 2077, 2078, 2137, 2144, 2145, 2146, 2147, 2148, 2149, 2150, 2151, 2152, 2153, 2154, 2155, 2156, 2181, 2183, 2185, 2187, 2189, 2191, 2192, 2193 |
| Director of the Office of Sustainable Development | 2002 |
| Adjunct faculty office | 2003, 2006, 2007, 2075, 2141, 2142, 2188 |
| GTA office | 2004, 2139, 2184 |
| Technical operations manager office | 2008 |
| Men's restroom | 2009, 2011, 2040, 2083, 2163, 2200 |
| Women's restroom | 2010, 2038, 2084, 2164, 2201 |
| Kitchenette | 2016, 2126, 2224 |
| Director of Robotics, Control and Smart Systems Program office | 2022 |
| IT room | 2024, 2053, 2100, 2169, 2207 |
| Electrical room | 2026, 2054, 2081, 2099, 2130, 2161, 2209 |
| Meeting room | 2028, 2074, 2157, 2196 |
| Executive assistant to chair office | 2033 |
| Department office | 2034, 2072, 2132, 2159 |
| Storage workroom | 2036, 2047, 2076, 2129, 2160, 2197 |
| Chair office | 2036A, 2070A, 2158, 2195 |
| Adjunct faculty office (Scientific Thinking) | 2037 |
| Director of the Biotechnology Graduate Program office | 2039 |
| Director of the Environmental Engineering Graduate Program office | 2041 |
| Science and Technology Research Center meeting room | 2042 |
| YJ-STRC financial and administrative manager office | 2043 |
| Environmental engineering water quality lab | 2044 |
| TTO office | 2045 |
| Office | 2046, 2118 |
| Environmental engineering lab | 2048 |
| Sustainable Development Lab (I) | 2049 |
| Undergraduate general lab | 2050 |
| Engines and energy conversion lab | 2051 |
| Graduate general computation lab | 2052 |
| Technology and innovation lab | 2055 |
| Sustainable Development Lab (II) | 2056 |
| Sustainable Development Lab (III) | 2057 |
| Polymers lab | 2059 |
| Ceramics lab | 2061 |
| Lab supervisor office | 2062, 2213 |
| CAD lab (III) | 2063 |
| PPDU lab | 2064 |
| CAD lab (II) | 2065 |
| CAD lab (I) | 2067 |
| Lab engineer office | 2068, 2080, 2097, 2136 |
| Research staff office | 2079 |
| Trash room | 2082, 2162 |
| Housekeeping room | 2085, 2164A, 2202 |
| Research lab | 2086 |
| Machine learning lab | 2086A |
| VLSI lab | 2087 |
| Communications lab | 2088 |
| Support server room lab | 2089, 2172 |
| VSI lab office | 2090 |
| Senior project lab | 2091, 2093 |
| Students lounge | 2092 |
| Control waves PLC lab | 2094 |
| Server room | 2095 |
| Electronics department student club | 2096 |
| Microcontroller system design lab | 2101 |
| Electronics lab | 2102 |
| Store | 2103, 2104 |
| Logic design lab | 2105 |
| Circuit analysis lab | 2106 |
| Support preparation lab | 2107, 2108, 2214, 2215 |
| Assistant office | 2109 |
| Associate dean office | 2109A |
| Storage | 2109B, 2128 |
| Associate dean for graduate studies and research office | 2111 |
| Graduate program manager office | 2113 |
| Administrative affairs assistant office | 2114 |
| Grant financial and administration manager office | 2115 |
| Director of study abroad office | 2116 |
| Director of external affairs office | 2117 |
| External liaison office | 2119 |
| SSE IT specialist office | 2120 |
| Professional office | 2121, 2127 |
| Dean of SSE office and waiting area | 2122 |
| Copy room | 2123 |
| Reception office | 2124 |
| Dean of SSE department office | 2125 |
| Conference room | 2131 |
| Assistant to chair office | 2133, 2194 |
| Technical manager office | 2134, 2135 |
| GRA office | 2138, 2182 |
| Video room | 2140 |
| Service and printing room | 2143 |
| Lounge | 2160A |
| Digital design lab | 2165 |
| Mobile and pervasive computing lab | 2166 |
| Systems engineering lab | 2167 |
| Computer architecture lab | 2168 |
| Support workshop lab | 2170 |
| Graduate and research lab | 2171 |
| BYOD lab | 2173 |
| Social computing lab | 2174 |
| General lab (I) | 2175 |
| General lab (II) | 2176 |
| Embedded systems lab | 2177 |
| Senior project lab (I) | 2178 |
| Senior project lab (II) | 2179 |
| Bioinformatics lab | 2180 |
| Postdoctoral office | 2186 |
| Staff office | 2190 |
| Cell biology lab | 2198 |
| Plant tissue culture lab | 2199 |
| Anatomy, physiology and developmental biology lab | 2203 |
| Mammalian tissue culture lab | 2204 |
| Tissue culture clean room lab | 2205 |
| Lab specialist office | 2206 |
| Molecular biology, microbiology and immunology lab | 2210 |
| General biology lab | 2211 |
| Lab aides office | 2212 |
| Cell biology genetics lab | 2216 |
| Ecology diversity of life lab | 2217 |
| Preparation lab | 2218, 2219 |
| Genomics lab | 2220 |
| Aquatic biology lab | 2221 |
| Botany lab | 2222 |
| YJ-STRC biotechnology lab | 2223 |
| Design studio (VI) | 2225 |
| PhD computer lab | 2227 |
| Passenger elevator | ET01, ET02 |
| Freight elevator | ET03, ET04 |
| Stairs | ST03, ST05, ST07, ST08, ST09, ST11, ST12, ST13, ST14, ST15 |
| Stairs tagged ST00 (three separate landings) | STX00A, STX00B, STX00C |

### Added destinations (17)

| Plan room or visible use | Key | Label | Verified approach |
|---|---|---|---|
| 2058, unnamed room | `SSE_F2_2058` | `Room_2058` | South doorway from OR218 |
| 2060, unnamed equipment room | `SSE_F2_2060` | `Room_2060` | South doorway from OR218 |
| 2066, unnamed inner room | `SSE_F2_2066` | `Room_2066` | Through CAD lab 2067 and the shared vestibule |
| 2070, Electronics Engineering Department | `SSE_F2_2070` | `Office_Electronics_Engineering_Department_2070` | East double doorway from OR212 |
| 2098, unnamed inner room | `SSE_F2_2098` | `Room_2098` | Shared doorway from senior project lab 2091 |
| 2110, unnamed furnished room | `SSE_F2_2110` | `Room_2110` | Southwest doorway from OR207 |
| 2110A, unnamed inner room | `SSE_F2_2110A` | `Room_2110A` | Shared doorway from 2110 |
| 2110B, unnamed inner room | `SSE_F2_2110B` | `Room_2110B` | Shared doorway from 2110 |
| 2112, unnamed furnished room | `SSE_F2_2112` | `Room_2112` | Northwest doorway from the OR200 corridor |
| 2180A, terrace | `SSE_F2_2180A` | `Terrace_2180A` | Shared doorway from Bioinformatics Lab 2180 |
| 2180B, unnamed inner room | `SSE_F2_2180B` | `Room_2180B` | Shared doorway from Bioinformatics Lab 2180 |
| 2219A, unnamed inner room | `SSE_F2_2219A` | `Room_2219A` | Shared doorway from lab preparation room 2219 |
| 2221A, unnamed inner room | `SSE_F2_2221A` | `Room_2221A` | Shared doorway from 2222B |
| 2221B, unnamed inner room | `SSE_F2_2221B` | `Room_2221B` | Shared doorway from aquatic biology lab 2221 |
| 2222B, unnamed inner room | `SSE_F2_2222B` | `Room_2222B` | Shared doorway from botany lab 2222 |
| 2230, unnamed furnished room | `SSE_F2_2230` | `Room_2230` | South double doorway from OR218 |
| ST00, southeast stairs | `SSE_F2_STX00D` | `Stairs_00_Southeast` | South threshold at the bottom of the drawn short flight beside 2042 |

The approaches to existing outer rooms 2067, 2091, 2180, 2221, and 2222 follow the aisles around furniture. Their original keys are preserved. The fourth ST00 uses a stairs edge marked inaccessible along the drawn local flight. The corresponding area on the first-floor sheet shows rooms and no matching landing, so the graph uses the verified same-floor approach. Edge weights use 1.00 weight per plan unit. A repeat run left the graph source files byte-for-byte identical.

**Sole exclusion:** 2131, Conference Waiting. The main conference room with the same tag is already represented. The waiting enclosure is bounded by continuous partitions, including parallel strokes along the light-colored section near the corner. No doorway is shown into the waiting enclosure.

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 1551 | 1552 | 78 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 1610 | 1611 | 78 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `python tools/check_paths.py SSE_F2 --png --max 300` with `PYTHONPATH=tools/.pylib`. Inspected the before and after overlays and compared the exact 78 warning lines. Reproduce with `tools/E_add_sse_f2.py`. ADMIN_G is next.

## ADMIN_G · Phase 2 finished · 2026-11-28

Inventoried page 1 of `University maps/ADMINISTRATION BUILDING/REV01/ADMIN BUILDING - GARDEN LEVEL-Model.pdf`. PyMuPDF's word layer supplied the printed names. Zoomed crops supplied the outlined R.NO. tags and showed doorway swings, open thresholds, and service spaces. The existing mapping uses marker positions because several graph labels differ from the plan tags. The tags below cover enclosed rooms and occupiable destinations. Lobbies used for circulation, courtyards, planting areas, exterior arcades, corridors, ramps, entrances, and furniture tags retain their circulation or drawing roles.

### Plan rooms already represented

The keys in this table have the `ADMIN_G_` prefix.

| Plan tag | Name or use | Existing key suffix |
|---|---|---|
| G001 | Alumni Lounge | `LOUNGE` |
| G003 | Meeting Room | `MEETING_N` |
| G004 | Office | `XOFFICE15` |
| G005 | Department Office | `XOFFICE09` |
| G005A | Office | `XOFFICE07` |
| G005B | Storage | `XSTORAGE01` |
| G005C | Open Office | `XOFFICE01`, `XOFFICE02`, `XOFFICE13` |
| G006 | Office | `XOFFICE14` |
| G006A | Office | `XOFFICE04` |
| G006B | Office | `XOFFICE05` |
| G007 | Main Office | `XOFFICE12` |
| G007A | Office | `XOFFICE08` |
| G007B | Office | `XOFFICE03` |
| G007C | Office | `XOFFICE06` |
| G007D | Office | `XOFFICE11` |
| G007E | Office | `XOFFICE10` |
| G008 | Kitchenette | `XKITCHENETTE01` |
| G009 | Staff Room | `XSTAFF01` |
| G010 | Storage | `XSTORAGE02` |
| G011 | Office | `XOFFICE16` |
| G012 | Office | `XOFFICE17` |
| G013 | Electrical Room | `XELEC01` |
| G014 | Electrical Room | `XELEC02` |
| G015A | Waiting Area | `XWAITING01` |
| G016 | Director Office | `XOFFICE21` |
| G017 | Director Office | `XOFFICE22` |
| G018 | Meeting Room | `XMEETING01` |
| G022 | Office | `XOFFICE28` |
| G023 | Office | `XOFFICE27` |
| G025 | Toilet | `WC_SW1` |
| G026 | Janitor Room | `XJAN03` |
| G027 | Trash Room | `XTRASH01` |
| G034 | Electrical Room | `XELEC03` |
| G035 | Janitor Room | `XJAN02` |
| G036 | Toilet | `WC_SW2` |
| G038 | Office and Assistant Director workspace | `XOFFICE32`, `XASSISTANT03` |
| G039 | Meeting Room | `MEETING_SW` |
| G045 | Toilet | `WC_S2` |
| G046 | Toilet | `WC_S1` |
| G047 | Janitor Room | `XJAN01` |
| G049 | Office | `XOFFICE30` |
| G050 | Office | `XOFFICE31` |
| G051 | Manager Office | `XN01` |
| G052 | Manager Office | `XOFFICE29` |
| G055 | Office marked L-044 | `XOFFICE26` |
| G055A | Meeting Room | `MEETING_S` |
| G057 | Cashier Office | `XOFFICE24` |
| G058 | Director Office | `XOFFICE25` |
| G059 | Office | `XOFFICE23` |
| G060 | Office | `XOFFICE20` |
| G061 | Office | `XOFFICE19` |
| G062 | Office | `XOFFICE18` |
| G063 | Toilet | `WC_E2` |
| G064 | Janitor Room | `XJANITOR01` |
| G065 | Toilet | `WC_E1` |
| G066 | Kitchenette | `XKITCHENETTE02` |
| G071 | Assistant Director Office | `XASSISTANT02` |
| G072 | Director Office | `XDIRECTOR01` |
| G073 | Director Office | `XDIRECTOR02` |
| G074 | Executive Director Office | `XEXECUTIVE01` |
| ET02 | Passenger elevator | `ET_A` |
| ST01 | Stair-01 at the southwest service core | `ST01` |
| ST02 | Stair-03 south of ORG10A | `ST03` |
| ST03 | Stair-06 south of ORG10A | `ST06` |
| ST04 | Stair-04 beside the open arcade | `ST04` |
| ST05 | Stair-02 near the main lobby | `ST02` |
| ST08 | Lower Garden west steps | `ST_W` |
| OSG08 | Reception and Waiting | `REC` |
| G037 furniture plan | Sample Storage, Copy Room, Manager, Coffee Corner, Admin Assistant and Waiting, Junior and Senior Specialists, Lead Buyer, Buyers, Senior Buyers | `XSAMPLE01`, `XCOPY01`, `XMANGER01`, `COFFEE`, `XADMIN01`, `XASSISTANT01`, `XJUNIOR01`, `XSPECIALIST01`, `XLEAD01`, `XBUYER01`–`XBUYER05`, `XSENIOR01`–`XSENIOR05` |

### Added destinations (34)

| Plan tag or position | Key | Label |
|---|---|---|
| G015, Office | `ADMIN_G_G015` | `Office_G015` |
| G019, Office | `ADMIN_G_G019` | `Office_G019` |
| G019A, Office | `ADMIN_G_G019A` | `Office_G019A` |
| G019B, Office | `ADMIN_G_G019B` | `Office_G019B` |
| G020, Office Assistant and Secretary | `ADMIN_G_G020` | `Office_Assistant_Secretary_G020` |
| G021, Office | `ADMIN_G_G021` | `Office_G021` |
| G024, Office | `ADMIN_G_G024` | `Office_G024` |
| G028, Covered Area | `ADMIN_G_G028` | `Covered_Area_G028` |
| G028A, Covered Area Annex | `ADMIN_G_G028A` | `Covered_Area_G028A` |
| G029, Service Lobby | `ADMIN_G_G029` | `Lobby_G029` |
| G030, Standby Room | `ADMIN_G_G030` | `Standby_Room_G030` |
| G031, Custodian | `ADMIN_G_G031` | `Custodian_G031` |
| G032, F.A.P. | `ADMIN_G_G032` | `Fire_Alarm_Panel_G032` |
| G033, Housekeeper | `ADMIN_G_G033` | `Housekeeper_G033` |
| G037, Procurement Office | `ADMIN_G_G037` | `Procurement_Office_G037` |
| G040A, Waiting Area | `ADMIN_G_G040A` | `Waiting_Area_G040A` |
| G048, Accounting Support Services | `ADMIN_G_G048` | `Accounting_Support_Services_G048` |
| G048A, Accounting Support Office | `ADMIN_G_G048A` | `Accounting_Support_Office_G048A` |
| G053, Office | `ADMIN_G_G053` | `Office_G053` |
| G054, Office | `ADMIN_G_G054` | `Office_G054` |
| G054A, Office | `ADMIN_G_G054A` | `Office_G054A` |
| G056, Open Office | `ADMIN_G_G056` | `Office_G056` |
| G067, PCR | `ADMIN_G_G067` | `PCR_G067` |
| G068, Unnamed Room | `ADMIN_G_G068` | `Room_G068` |
| G069, Archives | `ADMIN_G_G069` | `Archives_G069` |
| G070, Seating Area | `ADMIN_G_G070` | `Seating_Area_G070` |
| ET01, Southwest Service Elevator | `ADMIN_G_ET01` | `Elevator_ET01` |
| ET03, South Elevator | `ADMIN_G_ET03` | `Elevator_ET03` |
| OSG14, Alumni Lounge Terrace | `ADMIN_G_OSG14` | `Alumni_Lounge_Terrace_OSG14` |
| ST06, Northwest Exterior Stair | `ADMIN_G_STAIR_NW` | `Stairs_ST06_Northwest` |
| ST07, North Entrance Stair | `ADMIN_G_STAIR_N` | `Stairs_ST07_North_Entrance` |
| OSG23, East Entrance Stair | `ADMIN_G_STAIR_E` | `Stairs_East_Entrance` |
| ORG08/ORG09, South Lobby Stair | `ADMIN_G_STAIR_LOBBY` | `Stairs_South_Lobby` |
| OSG14, Alumni Terrace Stair | `ADMIN_G_STAIR_TERRACE` | `Stairs_Alumni_Terrace` |

New corridor points split seven existing corridor edges. Inner doorways follow the open aisles in G020, G029, G048, G008, and G001. Stair segments use accessibility 0. ET01 connects to the existing Plaza service elevator `ADMIN_P_ET_B` with accessibility 1 and the same weight as the existing Garden–Plaza elevator. The Plaza sheet shows the ET03 shaft at the same position. Its graph point and vertical link can be added during ADMIN_P extraction.

### Rooms left out

The Garden plan shows seven spaces in the southeast suite below ramp L-051. The suite has internal doorways and a continuous outer boundary on the Garden plan. Its join with waiting area G040A shows a window assembly, its north and east sides show continuous walls and glazing, and its south wall bounds the procurement office. The plan shows no entrance from a routable Garden-level area.

| Plan tag | Name or apparent use |
|---|---|
| G040 | Furnished office and seating area |
| G041 | Meeting and office area |
| G041A | Office |
| G041B | Office |
| G042 | Office |
| G042A | Suite vestibule |
| G043 | Office |

The unnumbered tower beside G021 also shows no entrance. No routable Garden-level room remains to add. ADMIN_P is next.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 580 | 580 | 15 | 0 | 0 | 0 | 0 | 0 | 17 |
| After | 723 | 723 | 15 | 0 | 0 | 0 | 0 | 0 | 14 |

Ran `python tools/check_paths.py ADMIN_G --png --max 300` with `PYTHONPATH=tools/.pylib`. Inspected both overlays and compared the exact 15 WALL lines. The Alumni Lounge and northwest kitchenette gained shorter links. The new exterior stairs extended the floor bounds used to calculate the FAR threshold. New same-floor weights use 1.00 weight per plan unit. A repeat run of `tools/E_add_admin_g.py` left the graph files byte-for-byte identical.

## ADMIN_P · Phase 2 finished · 2026-11-28

Inventoried page 1 of the Plaza plan, `University maps/ADMINISTRATION BUILDING/REV01/ADMIN BUILDING - PLAZA FLOOR LEVEL-Model.pdf`. PyMuPDF extracted the printed names. Zoomed crops supplied the outlined R.NO. tags and the doorway geometry. Existing graph points were matched by position. The inventory includes room tags, separate numbered staff work areas, service rooms, and accessible terraces. Ordinary lobbies, bridges, corridors, ramps, and building entrances serve circulation.

### Plan rooms already represented

The existing keys have the `ADMIN_P_` prefix.

| Plan tag or position | Name or use | Existing key suffix |
|---|---|---|
| P002 | Staff office and work area | `XSTAFF01`, `XSTAFF03` |
| P004 | Filing | `XFILING01` |
| P005 | Office | `XOFFICE01` |
| P006 | North toilet, east | `WC_N2` |
| P007 | North toilet, west | `WC_N1` |
| P008 | Waiting Room | `WAITING`, `XROOM02` |
| P009 | Office | `XOFFICE04` |
| P010 | File Room | `XFILE01`, `XROOM01` |
| P011 | Office | `XOFFICE03` |
| P011A | Office | `XOFFICE06` |
| P012 | Staff office and work area | `XSTAFF02` |
| P013 | Office | `XOFFICE02` |
| P014 | Office | `XOFFICE05` |
| P015 | Office | `XOFFICE07` |
| P016 | Office | `XOFFICE08` |
| P017 | Office | `XOFFICE09` |
| P018 | Office | `XOFFICE10` |
| P019 | Kitchen and break area | `XKITCH01`, `XBREAK01` |
| P020 | Electrical Room | `XELEC01` |
| P021 | Elting, Laflin and Treat Families Conference Room | `CONF` |
| P022 | Electrical Room | `XELEC02` |
| P028 | Kitchenette | `XKITCH02` |
| P029 | Staff office and work area | `XSTAFF06` |
| P030 | Filing | `XFILING03` |
| P031 | Office | `XOFFICE22` |
| P032 | Office | `XOFFICE25` |
| P033, west enclosure | Toilet | `WC_SW1` |
| P033, east enclosure | Toilet | `XTOILET01` |
| P034 | Trash Room | `XTRASH01` |
| P035 | Staff office and work area | `XSTAFF07` |
| P036 | Electrical Room | `XELEC03` |
| P037 | Toilet | `WC_SW2` |
| P038 | Janitor Room | `XJAN02` |
| P039 | Toilet | `WC_SW3` |
| P040 | Seating and Waiting Area | `WAIT_S` |
| P041 | File Room | `XFILE03`, `XROOM05` |
| P042 | Office | `XOFFICE30` |
| P044 | Office | `XOFFICE28` |
| P045 | Office | `XOFFICE27` |
| P046 | Office | `XOFFICE26` |
| P047 | Office | `XOFFICE24` |
| P048 | Office | `XOFFICE23` |
| P049 | Office | `XOFFICE21` |
| P050 | Office | `XOFFICE20` |
| P051 | Filing | `XFILING05` |
| P052 | Filing | `XFILING04` |
| P054 | Toilet | `WC_S2` |
| P055 | Toilet | `WC_S1` |
| P056 | Janitor Room | `XJAN01` |
| P057 | Office | `XOFFICE18` |
| P058 | Office | `XOFFICE19` |
| P066 | File Room, east space | `XROOM04` |
| P066A | File Room, west space | `XFILE02` |
| P067 | Meeting Room | `MEETING_E` |
| P069 | Office | `XOFFICE16` |
| P070 | Office | `XOFFICE17` |
| P071 | Staff office and work area | `XSTAFF05` |
| P072 | Office | `XOFFICE14` |
| P073 | Staff office and work area | `XSTAFF04` |
| P074 | Office | `XOFFICE13` |
| P075 | Office | `XOFFICE15` |
| P076 | Office | `XOFFICE12` |
| P077 | Filing | `XFILING02` |
| P078 | Office | `XOFFICE11` |
| P079 | Toilet | `WC_E1` |
| P080 | Toilet | `WC_E2` |
| P083 | Janitor Room | `XJAN03` |
| Unnumbered, east of P089 | Office | `XOFFICE29` |
| Unnumbered, southwest of ORP03 | Storage | `XSTORAGE01` |
| ET01 | Southwest Service Elevator | `ET_B` |
| ET02 | Passenger Elevator | `ET_A` |
| ST01 | Stair-01 at the southwest service core | `ST01` |
| ST02 | Stair-03 by the south lounge | `ST03` |
| ST04 | Stair-04 by Customer Services | `ST04` |
| ST05 | Stair-02 by the VIP lobby | `ST02` |
| Lower Garden west | Exterior steps | `ST_W` |

P043 denotes the open distribution space for the southeast offices. It already contains hallway waypoints. The transaction, customer service, and reception labels within P023 describe zones of the same open room. The existing `XROOM03` and `XSERVICES01` markers are on open areas of the drawing, and both keys are retained.

### Added destinations (50)

| Plan tag or position | Name or use | Key | Label |
|---|---|---|---|
| P003 | Mary Iskander Terrace | `ADMIN_P_P003` | `Mary_Iskander_Terrace_P003` |
| P012A | Staff Office | `ADMIN_P_P012A` | `Staff_Office_P012A` |
| P012B | Staff Office | `ADMIN_P_P012B` | `Staff_Office_P012B` |
| P012C | Staff Office | `ADMIN_P_P012C` | `Staff_Office_P012C` |
| P012D | Staff Office | `ADMIN_P_P012D` | `Staff_Office_P012D` |
| P012E | Staff Office | `ADMIN_P_P012E` | `Staff_Office_P012E` |
| P023 | Customer Services | `ADMIN_P_P023` | `Customer_Services_P023` |
| OSP00 | Services Terrace | `ADMIN_P_OSP00` | `Services_Terrace_OSP00` |
| P025 | Office | `ADMIN_P_P025` | `Office_P025` |
| P025A | Office | `ADMIN_P_P025A` | `Office_P025A` |
| P026 | Office | `ADMIN_P_P026` | `Office_P026` |
| P026A | Office | `ADMIN_P_P026A` | `Office_P026A` |
| P027 | Office | `ADMIN_P_P027` | `Office_P027` |
| P029A | Staff Lounge | `ADMIN_P_P029A` | `Staff_Lounge_P029A` |
| P040A | Room | `ADMIN_P_P040A` | `Room_P040A` |
| P040B | Room | `ADMIN_P_P040B` | `Room_P040B` |
| P053A | Room | `ADMIN_P_P053A` | `Room_P053A` |
| P053B | Room | `ADMIN_P_P053B` | `Room_P053B` |
| P053C | Room | `ADMIN_P_P053C` | `Room_P053C` |
| P053D | Room | `ADMIN_P_P053D` | `Room_P053D` |
| P059 | Room | `ADMIN_P_P059` | `Room_P059` |
| P060 | Office | `ADMIN_P_P060` | `Office_P060` |
| P061 | Open Office | `ADMIN_P_P061` | `Open_Office_P061` |
| P062 | Office | `ADMIN_P_P062` | `Office_P062` |
| P063 | Office | `ADMIN_P_P063` | `Office_P063` |
| P064 | Office | `ADMIN_P_P064` | `Office_P064` |
| P065 | Office | `ADMIN_P_P065` | `Office_P065` |
| P068 | Office | `ADMIN_P_P068` | `Office_P068` |
| P069A | Office | `ADMIN_P_P069A` | `Office_P069A` |
| P073A | Staff Office | `ADMIN_P_P073A` | `Staff_Office_P073A` |
| P073B | Staff Office | `ADMIN_P_P073B` | `Staff_Office_P073B` |
| P084 | Room | `ADMIN_P_P084` | `Room_P084` |
| P085 | Seating Area | `ADMIN_P_P085` | `Seating_Area_P085` |
| P087 | Seating Area | `ADMIN_P_P087` | `Seating_Area_P087` |
| P088 | Room | `ADMIN_P_P088` | `Room_P088` |
| P089 | Office | `ADMIN_P_P089` | `Office_P089` |
| P089A | Office | `ADMIN_P_P089A` | `Office_P089A` |
| P090 | Office | `ADMIN_P_P090` | `Office_P090` |
| P091 | Staff Office | `ADMIN_P_P091` | `Staff_Office_P091` |
| P092 | Staff Office | `ADMIN_P_P092` | `Staff_Office_P092` |
| P093 | Store | `ADMIN_P_P093` | `Store_P093` |
| P094 | Staff Office | `ADMIN_P_P094` | `Staff_Office_P094` |
| P095 | Staff Office | `ADMIN_P_P095` | `Staff_Office_P095` |
| ET03 | South Elevator | `ADMIN_P_ET03` | `Elevator_ET03` |
| ORP21 | Break Area Terrace | `ADMIN_P_ORP21` | `Break_Area_Terrace_ORP21` |
| OSP02 | Meeting Terrace | `ADMIN_P_OSP02` | `Meeting_Terrace_OSP02` |
| OSP03 | Office Terrace | `ADMIN_P_OSP03` | `Office_Terrace_OSP03` |
| OSP07 | Office Terrace | `ADMIN_P_OSP07` | `Office_Terrace_OSP07` |
| ST06 | Northwest Stair | `ADMIN_P_STAIR_NW` | `Stairs_ST06_Northwest` |
| Unnumbered, west of ORP03 | Staff Area | `ADMIN_P_STAFF_AREA_SW` | `Staff_Area_Southwest` |

The new approaches split 13 existing corridor edges. The script computes same-floor walking lengths at 1.00 weight per plan unit. Inner rooms use the drawn openings and clear aisles of the parent rooms. ET03 links to the Garden ET03 shaft via an accessible elevator edge of weight 212. The northwest ST06 links to the Garden northwest stair via an inaccessible stair edge of weight 113.

### Rooms left out

- **P087A, upper seating alcove.** The plan shows continuous boundaries around the alcove and a narrow joint in the east partition. No walkable entrance is drawn from ORP04 or P087.
- **North ST07 and the east exterior steps.** The Plaza drawing shows the lower-level outlines at these positions. The Plaza perimeter shows no opening onto either flight. Garden-level destinations already cover these flights.

No routable Plaza room remains to add. ADMIN_F1 is next.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 544 | 544 | 9 | 0 | 0 | 0 | 0 | 0 | 8 |
| After | 772 | 772 | 9 | 0 | 0 | 0 | 0 | 0 | 5 |

Ran `python tools/check_paths.py ADMIN_P --png --max 300` with `PYTHONPATH=tools/.pylib` for both checks. Inspected the before and after overlays and matched all nine WALL warning lines. The new paths shortened the nearest links at `XSTAFF03`, `XOFFICE16`, and `XFILE03`. A repeat run of `tools/E_add_admin_p.py` left the graph source files byte-for-byte identical.

## ADMIN_F1 · Phase 2 finished · 2026-11-28

Inventoried page 1 of `University maps/ADMINISTRATION BUILDING/REV01/ADMIN BUILDING - FIRST FLOOR LEVEL-Model.pdf`. PyMuPDF's word extraction supplied printed names. Zoomed renders supplied the outlined R.NO. tags, door swings, and open thresholds. Existing markers were matched by position because several graph labels use earlier numbering.

### Plan rooms already represented

The keys in this table have the `ADMIN_F1_` prefix.

| Plan tag or position | Name or use | Existing key suffix |
|---|---|---|
| 1001 | Office | `XOFFICE05` |
| 1002 | Open Office | `XOFFICE02` |
| 1003 | Northeast Conference Room | `CONF_NE` |
| 1004 | President's Office | `XPRESIDENT01` |
| 1005 | North Toilet | `WC_N1` |
| 1006 | North Toilet | `WC_N2` |
| 1007 | West Conference Room | `CONF_W` |
| 1009 | Office | `XOFFICE01` |
| 1010 | Office | `XOFFICE03` |
| 1011 | Office | `XOFFICE04` |
| 1012 | Kitchenette | `XKITCHENETTE01` |
| 1014 | West Toilet | `WC_W1` |
| 1015 | West Toilet | `WC_W2` |
| 1016 | Electrical Room | `XELEC01` |
| 1018 | Electrical Room | `XELEC02` |
| 1019 | Central Toilet | `WC_C` |
| 1023 | Office | `XOFFICE06` |
| 1024 | Filing | `XFILING01` |
| 1025 | Office | `XOFFICE07` |
| 1026 | Southwest Toilet | `WC_S0` |
| 1027 | Kitchenette | `XKITCH01` |
| 1028 | Staff Office | `XSTAFF01` |
| 1029 | Storage and Filing | `XSTORAGE01` |
| 1030 | Ten-person Meeting Room | `MEET_SW` |
| 1031 | Director's Office and work area | `XOFFICE09`, `XOFFICE10` |
| 1032 | Office | `XOFFICE11`, `XOFFICE12` |
| 1033 | Office | `XOFFICE16`, `XOFFICE17` |
| 1034 | Open Office | `XOFFICE15`, `XOFFICE18`, `XOFFICE20` |
| 1035 | Office | `XOFFICE19` |
| 1037 | Office | `XOFFICE22` |
| 1038 | Office | `XOFFICE24`, `XOFFICE26` |
| 1039 | Southwest Toilet | `WC_SW1` |
| 1040 | Trash Room | `XTRASH01` |
| 1041 | Electrical Room | `XELEC03` |
| 1042 | Southwest Toilet | `WC_SW2` |
| 1043 | Janitor Room | `XJAN02` |
| 1044 | Reception and Waiting, Executive Assistant, and open office | `RECEP`, `XEXECUTIVE01`, `XOFFICE29` |
| 1045 | Associate Provost for Strategic Enrollment Management | `XOFFICE25` |
| 1046 | Senior Project Manager Office | `XSENIOR01` |
| 1047 | Senior Project Manager Office | `XSENIOR02` |
| 1047A | Open Office Space | `XOFFICE28` |
| 1049 | Office | `XOFFICE27` |
| 1050 | Office | `XOFFICE23` |
| 1051 | Office | `XOFFICE21` |
| 1052 | Office | `XOFFICE13` |
| 1053 | Office | `XOFFICE14` |
| 1054 | Archive | `XARCHIVE01` |
| 1055 | Toilet | `XTOILET01` |
| 1056 | South Conference Room | `CONF_S` |
| 1057 | Office | `XOFFICE08` |
| 1058 | South Toilet | `WC_S2` |
| 1059 | South Toilet | `WC_S1` |
| 1060 | Janitor Room | `XJAN01` |
| 1070 | Bacon Crary Room | `BACON`, `XROOM01` |
| 1070A | Lounge | `LOUNGE` |
| 1076 | Central Conference Room | `CONF_C` |
| 1082 | South Meeting Room | `MEET_S` |
| Unnumbered, between OR108 and OS107 | IT Closet | `XIT01` |
| PO608 | Passenger and accessible elevator | `ET_A` |
| PO610 | Service elevator | `ET_B` |
| ST01 | Stair-01, southwest service core | `ST01` |
| ST02 | Stair-03, southwest of south conference room | `ST03` |
| ST04 | Stair-04, below office 1020 | `ST04` |
| ST05 | Stair-02, west of the main lobby | `ST02` |
| ST09 | Stair-05, Arnold Terrace | `ST05` |

### Added destinations (45)

| Plan tag | Name or use | Key | Label |
|---|---|---|---|
| 1008 | Unlabeled furnished room | `ADMIN_F1_1008` | `Room_1008` |
| 1013 | Store | `ADMIN_F1_1013` | `Store_1013` |
| 1017 | Store | `ADMIN_F1_1017` | `Store_1017` |
| 1020 | Office | `ADMIN_F1_1020` | `Office_1020` |
| 1021 | Meeting Room | `ADMIN_F1_1021` | `Meeting_Room_1021` |
| 1022 | Office | `ADMIN_F1_1022` | `Office_1022` |
| 1048 | Office | `ADMIN_F1_1048` | `Office_1048` |
| 1048A | Open Office | `ADMIN_F1_1048A` | `Open_Office_1048A` |
| 1048B | Office | `ADMIN_F1_1048B` | `Office_1048B` |
| 1061 | Office | `ADMIN_F1_1061` | `Office_1061` |
| 1062 | Office | `ADMIN_F1_1062` | `Office_1062` |
| 1063 | Office | `ADMIN_F1_1063` | `Office_1063` |
| 1064 | Office | `ADMIN_F1_1064` | `Office_1064` |
| 1065 | Office | `ADMIN_F1_1065` | `Office_1065` |
| 1066 | Office | `ADMIN_F1_1066` | `Office_1066` |
| 1067 | Office | `ADMIN_F1_1067` | `Office_1067` |
| 1068 | Office | `ADMIN_F1_1068` | `Office_1068` |
| 1069 | Office | `ADMIN_F1_1069` | `Office_1069` |
| 1069A | Waiting Area | `ADMIN_F1_1069A` | `Waiting_Area_1069A` |
| 1071 | Office | `ADMIN_F1_1071` | `Office_1071` |
| 1072 | Office | `ADMIN_F1_1072` | `Office_1072` |
| 1073 | Office | `ADMIN_F1_1073` | `Office_1073` |
| 1074 | Conference annex | `ADMIN_F1_1074` | `Room_1074` |
| 1075 | Office | `ADMIN_F1_1075` | `Office_1075` |
| 1077 | Office | `ADMIN_F1_1077` | `Office_1077` |
| 1078 | Meeting Room | `ADMIN_F1_1078` | `Meeting_Room_1078` |
| 1079 | Furnished waiting area | `ADMIN_F1_1079` | `Room_1079` |
| 1080 | Office | `ADMIN_F1_1080` | `Office_1080` |
| 1081 | Office | `ADMIN_F1_1081` | `Office_1081` |
| 1083 | Furnished room inner to office 1053 | `ADMIN_F1_1083` | `Room_1083` |
| 1085 | Office | `ADMIN_F1_1085` | `Office_1085` |
| ET03 | South elevator | `ADMIN_F1_ET03` | `Elevator_ET03` |
| OS101 | Terrace | `ADMIN_F1_OS101` | `Terrace_OS101` |
| OS102 | Courtyard | `ADMIN_F1_OS102` | `Courtyard_OS102` |
| OS103 | Seating Area | `ADMIN_F1_OS103` | `Seating_Area_OS103` |
| OS104 | Terrace | `ADMIN_F1_OS104` | `Terrace_OS104` |
| OS105 | Arnold Terrace | `ADMIN_F1_OS105` | `Arnold_Terrace_OS105` |
| OS106 | Office Terrace | `ADMIN_F1_OS106` | `Office_Terrace_OS106` |
| OS107 | Terrace | `ADMIN_F1_OS107` | `Terrace_OS107` |
| OS108 | Terrace | `ADMIN_F1_OS108` | `Terrace_OS108` |
| OS109 | Terrace | `ADMIN_F1_OS109` | `Terrace_OS109` |
| OS110 | Terrace | `ADMIN_F1_OS110` | `Terrace_OS110` |
| OS111 | Office Terrace | `ADMIN_F1_OS111` | `Office_Terrace_OS111` |
| OS112 | Terrace | `ADMIN_F1_OS112` | `Terrace_OS112` |
| ST06 | Northwest stair | `ADMIN_F1_STAIR_NW` | `Stairs_ST06_Northwest` |

Nine corridor points split seven existing edges. The office-wing routes follow the shared hallway. Inner rooms use the drawn openings and clear aisles of their parent spaces. `CONF_C` moved from the conference table into the east aisle beside the doorway to 1074, with a new approach around the north side of the table. The key and label were preserved. Same-floor distances use 1.00 weight per plan unit. ET03 and ST06 connect to their existing Plaza counterparts with elevator weight 212 and stair weight 113. Elevator accessibility is 1 and stair accessibility is 0.

### Rooms left out

No first-floor rooms remain to add. The floor plan labels the voids, air-conditioning shafts, and exhaust tunnel as building features. The OS112 destination sits on the accessible balcony strip beside the void. ADMIN_F2 is next.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 478 | 477 | 7 | 0 | 0 | 0 | 0 | 0 | 8 |
| After | 678 | 677 | 7 | 0 | 0 | 0 | 0 | 0 | 7 |

Ran `python tools/check_paths.py ADMIN_F1 --png --max 300` with `PYTHONPATH=tools/.pylib`. Inspected both overlays and compared all seven WALL lines. The northwest stair extended the bounds used for the FAR threshold, so `XOFFICE24` is below the new threshold. A repeat run of `tools/E_add_admin_f1.py` left the graph files byte-for-byte identical.

## ADMIN_F2 · Phase 2 finished · 2026-11-30

### Room inventory and existing destinations

The source is page 1 of `University maps/ADMINISTRATION BUILDING/REV01/ADMIN BUILDING - SECOND FLOOR LEVEL-Model.pdf`. PyMuPDF returned two isolated characters and no room text. The R.NO. tags and doorway openings were read from enlarged renders. Names in the tables describe the furnishings, layout, or equipment visible on the plan where it prints only the tag.

The floor has 80 routable tagged destinations. Eight were already in the graph. The other 72 appear individually in the additions table. The separately tagged roof features with no drawn entrance are listed below.

| R.NO. | Room or facility | Existing key |
|---|---|---|
| 2008 | Northwest open office | `ADMIN_F2_HALL_NW` |
| 2020 | South conference room | `ADMIN_F2_CONF` |
| ET01 | Service elevator | `ADMIN_F2_ET_B` |
| ET02 | Passenger elevator | `ADMIN_F2_ET_A` |
| ST01 | Southwest stair | `ADMIN_F2_ST01` |
| ST02 | South stair near OR224 | `ADMIN_F2_ST03` |
| ST04 | Middle west stair | `ADMIN_F2_ST04` |
| ST05 | Main lobby stair | `ADMIN_F2_ST02` |

### Added destinations

| R.NO. | Room or facility | Key | Label |
|---|---|---|---|
| 2001 | Office | `ADMIN_F2_2001` | `Office_2001` |
| 2002 | Office | `ADMIN_F2_2002` | `Office_2002` |
| 2003 | Store | `ADMIN_F2_2003` | `Store_2003` |
| 2004 | Restroom | `ADMIN_F2_2004` | `Restroom_2004` |
| 2005 | Restroom | `ADMIN_F2_2005` | `Restroom_2005` |
| 2006 | Service room | `ADMIN_F2_2006` | `Service_Room_2006` |
| 2007 | Workroom | `ADMIN_F2_2007` | `Workroom_2007` |
| 2009 | Open office | `ADMIN_F2_2009` | `Open_Office_2009` |
| 2010 | Meeting room | `ADMIN_F2_2010` | `Meeting_Room_2010` |
| 2011 | Office | `ADMIN_F2_2011` | `Office_2011` |
| 2012 | Office | `ADMIN_F2_2012` | `Office_2012` |
| 2013 | Office | `ADMIN_F2_2013` | `Office_2013` |
| 2014 | Kitchenette | `ADMIN_F2_2014` | `Kitchenette_2014` |
| 2015 | Office | `ADMIN_F2_2015` | `Office_2015` |
| 2015A | Office | `ADMIN_F2_2015A` | `Office_2015A` |
| 2016 | Meeting room | `ADMIN_F2_2016` | `Meeting_Room_2016` |
| 2017 | Office | `ADMIN_F2_2017` | `Office_2017` |
| 2018 | Office | `ADMIN_F2_2018` | `Office_2018` |
| 2019 | Office | `ADMIN_F2_2019` | `Office_2019` |
| 2019A | Office | `ADMIN_F2_2019A` | `Office_2019A` |
| 2021 | Unfurnished room | `ADMIN_F2_2021` | `Unfurnished_Room_2021` |
| 2022 | Restroom | `ADMIN_F2_2022` | `Restroom_2022` |
| 2023 | Restroom | `ADMIN_F2_2023` | `Restroom_2023` |
| 2024 | Service room | `ADMIN_F2_2024` | `Service_Room_2024` |
| 2025 | Service room | `ADMIN_F2_2025` | `Service_Room_2025` |
| 2026 | Service room | `ADMIN_F2_2026` | `Service_Room_2026` |
| 2027 | Restroom | `ADMIN_F2_2027` | `Restroom_2027` |
| 2028 | Restroom | `ADMIN_F2_2028` | `Restroom_2028` |
| 2029 | Service room | `ADMIN_F2_2029` | `Service_Room_2029` |
| 2030 | Open office | `ADMIN_F2_2030` | `Open_Office_2030` |
| 2030A | Office | `ADMIN_F2_2030A` | `Office_2030A` |
| 2030B | Office | `ADMIN_F2_2030B` | `Office_2030B` |
| 2031 | Office | `ADMIN_F2_2031` | `Office_2031` |
| 2031A | Office | `ADMIN_F2_2031A` | `Office_2031A` |
| 2031B | Office | `ADMIN_F2_2031B` | `Office_2031B` |
| 2032 | Office | `ADMIN_F2_2032` | `Office_2032` |
| 2033 | Office | `ADMIN_F2_2033` | `Office_2033` |
| 2033A | Office | `ADMIN_F2_2033A` | `Office_2033A` |
| 2034 | Office | `ADMIN_F2_2034` | `Office_2034` |
| 2035 | Office | `ADMIN_F2_2035` | `Office_2035` |
| 2036 | Office | `ADMIN_F2_2036` | `Office_2036` |
| 2037 | Lounge | `ADMIN_F2_2037` | `Lounge_2037` |
| 2037A | Office | `ADMIN_F2_2037A` | `Office_2037A` |
| 2037B | Meeting room | `ADMIN_F2_2037B` | `Meeting_Room_2037B` |
| 2037C | Unfurnished room | `ADMIN_F2_2037C` | `Room_2037C` |
| 2038 | Office | `ADMIN_F2_2038` | `Office_2038` |
| 2039 | Open office | `ADMIN_F2_2039` | `Open_Office_2039` |
| 2039A | Office | `ADMIN_F2_2039A` | `Office_2039A` |
| 2039B | Office | `ADMIN_F2_2039B` | `Office_2039B` |
| 2040 | Office | `ADMIN_F2_2040` | `Office_2040` |
| 2041 | Lounge | `ADMIN_F2_2041` | `Lounge_2041` |
| 2043 | Restroom | `ADMIN_F2_2043` | `Restroom_2043` |
| 2044 | Meeting office | `ADMIN_F2_2044` | `Meeting_Office_2044` |
| 2045 | Restroom | `ADMIN_F2_2045` | `Restroom_2045` |
| 2047 | Office | `ADMIN_F2_2047` | `Office_2047` |
| 2047A | Waiting room | `ADMIN_F2_2047A` | `Waiting_Room_2047A` |
| ET03 | South elevator | `ADMIN_F2_ET03` | `Elevator_ET03` |
| ST09 | Arnold Terrace stair | `ADMIN_F2_ST09` | `Stairs_ST09_Arnold_Terrace` |
| OS201 | Terrace | `ADMIN_F2_OS201` | `Terrace_OS201` |
| OS203 | Terrace | `ADMIN_F2_OS203` | `Terrace_OS203` |
| OS205 | Terrace | `ADMIN_F2_OS205` | `Terrace_OS205` |
| OS206 | Terrace | `ADMIN_F2_OS206` | `Terrace_OS206` |
| OS207 | Terrace | `ADMIN_F2_OS207` | `Terrace_OS207` |
| OS209 | Roof terrace | `ADMIN_F2_OS209` | `Roof_Terrace_OS209` |
| OS210 | Roof terrace | `ADMIN_F2_OS210` | `Roof_Terrace_OS210` |
| OS213 | Terrace | `ADMIN_F2_OS213` | `Terrace_OS213` |
| OS215 | Roof terrace | `ADMIN_F2_OS215` | `Roof_Terrace_OS215` |
| OS216 | Terrace | `ADMIN_F2_OS216` | `Terrace_OS216` |
| OS217 | Terrace | `ADMIN_F2_OS217` | `Terrace_OS217` |
| OS218 | Terrace | `ADMIN_F2_OS218` | `Terrace_OS218` |
| OS219 | Bridge | `ADMIN_F2_OS219` | `Bridge_OS219` |
| OS220 | Covered terrace | `ADMIN_F2_OS220` | `Covered_Terrace_OS220` |

Door points use the drawn swings or open thresholds. Corridor points sit in front of those openings, and the inner rooms connect through their outer rooms with bends where needed. The previous 25-edge floor chain was replaced by routes around the atrium, through the office wings, and around the southwest roof skylights. The existing conference marker moved into the west aisle, and existing stair markers and waypoints moved to align with the landings. The southwest roof and service wing is reached from its stair and service elevator. All existing keys and inter-floor edges were retained.

Same-floor walking weights use 1.00 weight per plan unit, rounded to whole units. ET03 connects to `ADMIN_F1_ET03` with elevator weight 212 and accessibility 1. Plan stair ST09 connects to `ADMIN_F1_ST05` with stair weight 113 and accessibility 0.

### Left out because the plan shows no entrance

| R.NO. | Plan feature | Reason |
|---|---|---|
| OS204 | South opening beside ST02 | Enclosed by the stair, elevator lobby, and perimeter lines. No opening from those passages is drawn. |
| OS208 | Narrow opening beside OR203 | Shown with a dashed X and a continuous perimeter, without a door. |
| OS211 | West roof lattice bay | The crossed bay is inside the roof lattice. There is no drawn doorway or level opening into it. |
| OS212 | East roof lattice bay | The traced OS210 approach passes east of the lattice. Its boundary has no drawn entrance into the bay. |
| OS214 | Square roof enclosure northwest of 2021 | The inner perimeter is continuous. There is no door from 2021 or from the roof. |
| OS221 | Northeast lattice-covered enclosure | The drawn boundary has no entry from the adjacent OS220 terrace or the ST09 approach. |

No routable rooms remain to add on ADMIN_F2. SPORTS_G is next.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 26 | 25 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| After | 344 | 343 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `python tools/check_paths.py ADMIN_F2 --png --max 300` with `PYTHONPATH=tools/.pylib` and opened the before and after overlays. The three earlier FAR flags were the south conference room, south stair, and service elevator. Each now has a doorway or landing approach. Verified contiguous IDs, the original keys and inter-floor edges, all recalculated local weights, and a byte-for-byte no-op on a repeat run of `tools/E_add_admin_f2.py`.

## SPORTS_G · Phase 2 finished · 2026-11-30

### Room inventory and existing coverage

The source is page 1 of `University maps/AUC SPORTS CENTER/SPORTS BLDG - GARDEN LEVEL-Model.pdf`. PyMuPDF extracted the printed room names and 76 legacy L and P tags. Rotated page coordinates and enlarged plan crops matched those tags to the newer G, ORG, and ST tags drawn on the sheet. The tables record all room and facility matches plus the new destinations. The labeled passage L-030a / ORG05 runs past the gym and locker rooms and serves as circulation.

The graph already had these rooms, facilities and circulation spaces. Key suffixes in this table follow `SPORTS_G_`.

| Plan tag | Name or use | Existing key suffix |
|---|---|---|
| L-001 | Men's toilet | `G006` |
| L-002 | Women's toilet | `G007` |
| L-003 | Men's lockers | `G008` |
| L-003a | Women's lockers | `G009` |
| L-004 | P.C.R. room | `G010` |
| L-004a | F.C.R. room | `G010A` |
| L-005 | Office | `G011` |
| L-006 | Trash and recycling room | `G012` |
| L-006a | Loading service | `ORG01` |
| L-006b | Loading dock lobby | `ORG02` |
| L-007 | Medium-voltage electrical room | `G015` |
| L-008 | Transformer 1 electrical room | `G014` |
| L-009 | Transformer 2 electrical room | `G013` |
| L-010 | Elevator lobby | `ORG03` |
| L-010a | Main corridor | `ORG04` |
| L-011 | Low-voltage electrical room | `G016` |
| L-012 | Mechanical room | `G017` |
| L-013 | Equipment storage | `G018` |
| L-014 | Equipment storage | `G019` |
| L-015 | Athletics laundry | `G020` |
| L-015a | Main corridor | `ORG08` |
| L-016 | Pool storage | `G049` |
| L-017 | Electrical room | `G021` |
| L-018 | Showers and their entry lobby | `G028` |
| L-019 | Men's lockers | `G026` |
| L-020 | Men's toilet | `G024` |
| L-020a | Janitor closet | `G024A` |
| L-021 | Team lockers | `G022` |
| L-021a | Team lobby | `ORG06` |
| L-022 | Control room | `G052` |
| L-022a | Team corridor | `ORG07` |
| L-023 | Pool storage | `G048` |
| L-025 | Sauna | `G029` |
| L-026 | Steam room | `G030` |
| L-026a | Mechanical room | `G031` |
| L-027 | Men's lockers | `G027` |
| L-028 | Training room | `G025` |
| L-029 | Lockers | `G023` |
| L-031 | Showers | `G041` |
| L-032 | Steam room | `G043` |
| L-032a | Mechanical room | `G044` |
| L-033 | Sauna | `G042` |
| L-034 | Women's lockers | `G038` |
| L-035 | Training room | `G034` |
| L-037 | Lockers | `G032` |
| L-038 | Control room | `G040` |
| L-038a | Team corridor | `ORG09` |
| L-039 | Pool storage | `G047` |
| L-041 | Pool storage | `G046` |
| L-042 | Women's lockers | `G037` |
| L-043 | Janitor closet | `G035` |
| L-044 | Women's toilet | `G036` |
| L-045 | Team lockers | `G033` |
| L-045a | Team lobby | `ORG10` |
| L-046 | Gymnasium | `G001` |
| L-047 | Standby room | `G002` |
| L-048 | Storage | `G003` |
| L-049a | Janitor closet | `G005` |
| P-052 | Squash lobby | `G045` |
| P-054 | Pool access | `OSG01` |
| G004 | Service lobby | `G004` |
| G039 | Women's shower lobby | `G039` |
| G050 | Swimming pool control room | `G050` |
| ST01 | Northwest stair | `ST01` |
| ST04 | Squash stair, west | `ST04` |
| ST05 | Squash stair, east | `ST05` |
| ST06 | Pool control stair | `ST06` |
| ST07 | Northeast stair | `ST07` |
| Untagged | Outdoor swimming pool | `POOL01` |
| Untagged | Provisional elevator serving ORG03 | `ETX1` |

### Added destinations (20)

| Plan tag | Name or use | Key | Label | Entrance |
|---|---|---|---|---|
| L-003b | Lockers' lobby | `SPORTS_G_L003B` | `Lockers_Lobby_L003B` | Double doorway from the main corridor |
| L-010b | Electrical closet | `SPORTS_G_L010B` | `Electrical_Closet_L010B` | Double doorway from the main corridor |
| L-012a | Chair storage | `SPORTS_G_L012A` | `Chair_Storage_L012A` | Double doorway from the gym's north corridor |
| L-012b | Chair storage | `SPORTS_G_L012B` | `Chair_Storage_L012B` | Double doorway from the gym's north corridor |
| L-012c | Chair storage | `SPORTS_G_L012C` | `Chair_Storage_L012C` | Double doorway from the gym's north corridor |
| L-012d | Chair storage | `SPORTS_G_L012D` | `Chair_Storage_L012D` | Double doorway from the gym's north corridor |
| L-024 | Men's showers | `SPORTS_G_L024` | `Mens_Showers_L024` | Open threshold from G028 |
| L-026b | Men's steam-room lobby | `SPORTS_G_L026B` | `Steam_Room_Lobby_L026B` | Open passage from showers L-024 |
| L-030 | Men's showers | `SPORTS_G_L030` | `Mens_Showers_L030` | Open threshold from lockers G023 |
| L-032b | Women's steam-room lobby | `SPORTS_G_L032B` | `Steam_Room_Lobby_L032B` | Open passage from showers G041 |
| L-036 | Women's showers | `SPORTS_G_L036` | `Womens_Showers_L036` | Open threshold from lockers G032 |
| L-040 | Women's showers | `SPORTS_G_L040` | `Womens_Showers_L040` | Open threshold from lobby G039 |
| L-050 | East squash court | `SPORTS_G_L050` | `Squash_Court_L050` | South door from squash lobby G045 |
| L-051 | West squash court | `SPORTS_G_L051` | `Squash_Court_L051` | South door from squash lobby G045 |
| L-053 | Squash spectator seating | `SPORTS_G_L053` | `Squash_Spectator_Seating_L053` | Stepped approach from squash lobby G045 |
| ST02 | West courtyard stair | `SPORTS_G_ST02` | `Stairs_ST02` | South landing beside the courtyard |
| ST03 | Southwest stair | `SPORTS_G_ST03` | `Stairs_ST03` | Double doorway from the west courtyard |
| Untagged | Poolside annex | `SPORTS_G_POOL_ANNEX` | `Poolside_Annex` | South double doorway from the pool deck |
| Untagged | Poolside annex south room | `SPORTS_G_POOL_ANNEX_S` | `Poolside_Annex_South_Room` | West doorway from the annex apron |
| Untagged | Poolside annex east room | `SPORTS_G_POOL_ANNEX_E` | `Poolside_Annex_East_Room` | Shared doorway from the main annex room |

The chair stores and electrical closet branch from the existing north corridor. The inner shower spaces and steam-room lobbies use their shared openings. The squash courts open from G045, and the spectator approach uses the steps shown above that lobby. The west stairs use the courtyard doors and landings. The poolside annex labels describe positions because the plan gives the three rooms neither numbers nor names.

Six existing corridor edges were split at nine approach points. New walking lengths use the measured main-corridor scale of 1.06 weight per plan unit, rounded to integers. Split segments use the scale of their original edge. Stair flights and the stepped spectator approach have accessibility 0.

### Rooms left out

No routable Garden-level rooms remain. The unnumbered stair outline below G002 has continuous enclosing lines and no Garden-level entrance. ST02 and ST03 now have Garden-level destinations and approaches. Their vertical links are pending the matching Plaza nodes, which do not yet exist in the graph. SPORTS_P is next.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 679 | 678 | 75 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 774 | 773 | 75 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `python tools/check_paths.py SPORTS_G --png --max 300` with `PYTHONPATH=tools/.pylib` before and after. Inspected both checker images and enlarged doorway overlays. All 75 WALL warnings matched the baseline exactly. Verified contiguous IDs and all original location rows and inter-floor edges. Repeating `tools/E_add_sports_g.py` left the source files byte-for-byte identical.

## SPORTS_P · Phase 2 finished · 2026-12-04

### Plan inventory and existing coverage

Source page 1 of `University maps/AUC SPORTS CENTER/SPORTS BLDG - PLAZA LEVEL-Model.pdf`. PyMuPDF's word coordinates were transformed to the displayed orientation. The newer R.NO. tags were read from enlarged plan crops and matched to the legacy P-numbers by location. For example, P-022 is the squash spectator area labeled P023 in the newer numbering, and P-023 is the southeast squash court. The existing graph keys are recorded below.

| Plan tag | Name or use | Existing key or segment |
|---|---|---|
| P-001 / P001 | Security control | `SPORTS_P_P001` |
| P-003 / P007 | Trash chute room | `SPORTS_P_P007` |
| P-004 / P008 | Free weights | `SPORTS_P_P008` |
| P-005 / P010 | Private exercise | `SPORTS_P_P010` |
| P-006 / P009 | Electrical closet | `SPORTS_P_P009` |
| P-007 / P011 | Exercise studio | `SPORTS_P_P011` |
| P-008 / P012 | Aerobics studio | `SPORTS_P_P012` |
| P-011 / P014 | West instruction room | `SPORTS_P_P014` |
| P-012 / P018 | Storage | `SPORTS_P_P018` |
| P-013 / P017 | F.C.R. | `SPORTS_P_P017` |
| P-014 / P015 | Electrical closet | `SPORTS_P_P015` |
| P-015 / P016 | Northeast instruction room | `SPORTS_P_P016` |
| P-016 / P019 | Southeast instruction room | `SPORTS_P_P019` |
| P-017 / P020 | Women's toilet | `SPORTS_P_P020` |
| P-018 / P022 | Men's toilet | `SPORTS_P_P022` |
| P-019 / P021 | Janitor closet | `SPORTS_P_P021` |
| P-022 / P023 | Squash spectators | `SPORTS_P_P023` |
| P-025 / P024 | Equipment storage | `SPORTS_P_P024` |
| P-026 / P013 | Teaching gymnasium | `SPORTS_P_P013` |
| P-028 / P002 | North toilet by multipurpose room | `SPORTS_P_P002` |
| P-029 / P003 | South toilet by multipurpose room | `SPORTS_P_P003` |
| P-030 / P004 | West storage | `SPORTS_P_P004` |
| P-031 / P005 | West electrical closet | `SPORTS_P_P005` |
| P-032 / P006 | Multipurpose room | `SPORTS_P_P006` |
| P-002a | Reception corridor | `SPORTS_P_W01` to `SPORTS_P_W02` |
| P-009, printed twice | Studio corridor | `SPORTS_P_W03` to `SPORTS_P_W05` |
| P-0010a | Courtyard corridor | `SPORTS_P_W06` and adjoining waypoints |
| P-0011a | Instruction-room corridor | `SPORTS_P_W07` to `SPORTS_P_W08` |
| Untagged | Northwest stair by security | `SPORTS_P_ST01` |
| Untagged | West stair by the squash block | `SPORTS_P_ST04` |
| Untagged | East stair by the squash block | `SPORTS_P_ST05` |
| Untagged | East stair by the instruction rooms | `SPORTS_P_ST06` |
| Untagged | Aerobics / courtyard stair | `SPORTS_P_ST07` |
| Untagged | Elevator beside P-004a | `SPORTS_P_ETX1` |
| Untagged | Outdoor swimming pool | `SPORTS_P_POOL01` |
| Untagged | North reception and south pool-side entrances | `SPORTS_P_EN01`, `SPORTS_P_EN02` |

### Added destinations (17)

| Plan tag | Name or use | Key | Label | Entrance |
|---|---|---|---|---|
| P-002 | Reception | `SPORTS_P_P002_LEGACY` | `Reception_P002_Legacy` | Open approach from P-002a, between the planters |
| P-004a | Elevator lobby | `SPORTS_P_P004A` | `Elevator_Lobby_P004A` | Open threshold north of the studio corridor |
| P-010 | Courtyard | `SPORTS_P_P010_LEGACY` | `Courtyard_P010_Legacy` | Open approach along the aisle between the courtyard tables |
| P-0017a | Women's restroom lobby | `SPORTS_P_P017A` | `Womens_Restroom_Lobby_P017A` | West door from the teaching-gym passage |
| P-0018a | Men's restroom lobby | `SPORTS_P_P018A` | `Mens_Restroom_Lobby_P018A` | West door from the teaching-gym passage |
| P-028a | West restroom lobby | `SPORTS_P_P028A` | `Restroom_Lobby_P028A` | Shared opening from the P-028b lobby |
| P-028b | West stair lobby | `SPORTS_P_P028B` | `Stair_Lobby_P028B` | Double door and steps from the reception corridor |
| P-029b | Multipurpose-room side lobby | `SPORTS_P_P029B` | `Multipurpose_Lobby_P029B` | Short exterior flight from the reception corridor |
| P-020 | Northeast squash court | `SPORTS_P_P020_LEGACY` | `Squash_Court_Northeast_P020_Legacy` | Glass door from the spectator aisle |
| P-021 | Northwest squash court | `SPORTS_P_P021_LEGACY` | `Squash_Court_Northwest_P021_Legacy` | Glass door from the spectator aisle |
| P-023 | Southeast squash court | `SPORTS_P_P023_LEGACY` | `Squash_Court_Southeast_P023_Legacy` | Glass door from the spectator aisle |
| P-024 | Southwest squash court | `SPORTS_P_P024_LEGACY` | `Squash_Court_Southwest_P024_Legacy` | Glass door from the spectator aisle |
| P-027 | Terrace | `SPORTS_P_P027_LEGACY` | `Terrace_P027` | East double door from the teaching-gym passage |
| Plaza counterpart to Garden ST02 | West courtyard stair | `SPORTS_P_ST02` | `Stairs_ST02` | North landing beside the multipurpose room |
| Plaza counterpart to Garden ST03 | Southwest stair | `SPORTS_P_ST03` | `Stairs_ST03` | West landing along the south side of the multipurpose room |
| Untagged | Stair beside the west electrical closet | `SPORTS_P_ST_WEST_SERVICE` | `Stairs_West_Service` | South landing off the west apron |
| Untagged | Stair at the west end of the gym block | `SPORTS_P_ST_WEST_CORRIDOR` | `Stairs_West_Corridor` | West landing off the reception corridor |

Four existing corridor edges were split. A new passage between the teaching gym and the squash block reaches the restroom lobbies, the spectator aisle, and the terrace. In the spectator aisle, the PDF's `A-CLNG-HIDE` layer identifies the overhead lines, and the court short lines are in `A-FLOR-STRP`. The court paths use the four drawn glass doors and stay clear of the seating. Split lengths use their original corridor scale. Other new walking lengths use the measured main-corridor factor of 1.060 per plan unit, rounded to integers. The new ST02 and ST03 inter-floor edges use the existing Garden–Plaza stair weight of 113 and accessibility 0. The two untagged flights have Plaza approaches. The plans provide no confirmed corresponding Garden destinations for them.

### Rooms left out

No routable Plaza rooms remain. The main arena is drawn as an opening to the Garden-level gymnasium. The crossed areas south of the Plaza squash block show the lower-level seating and courts. The small shafts and the untagged rectangular enclosure at the southeast pool boundary have continuous outlines and no drawn Plaza entrance. The open pool deck and bleachers are exterior circulation around the existing pool. SPORTS_F1 is next.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 259 | 258 | 20 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 341 | 341 | 20 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `python tools/check_paths.py SPORTS_P --png --max 300` with `PYTHONPATH=tools/.pylib` before and after and inspected both images and enlarged plan crops. All 20 WALL warnings matched the baseline, including the legacy approaches through the squash block. Verified contiguous IDs, the original location rows and inter-floor edges, and the new stair pairings. A repeat run of `tools/E_add_sports_p.py` left both SPORTS data files byte-for-byte identical.

## SPORTS_F1 · Phase 2 finished · 2026-12-04

### Plan inventory and existing coverage

The source is page 1 of `University maps/AUC SPORTS CENTER/SPORTS BLDG - FIRST FLOOR LEVEL-Model.pdf`. Extracted the legacy F-numbers and names with PyMuPDF's word coordinates in the displayed orientation, then checked the newer R.NO. tags, doors, and landings in enlarged plan crops. The lounge furniture and game tables inside F-017 are within the existing roof terrace.

| Plan tag | Name or use | Existing key or segment |
|---|---|---|
| F-002 / 1008 | Director office | `SPORTS_F1_1008` |
| F-003 / 1006 | Department office | `SPORTS_F1_1006` |
| 1006A | Meeting room | `SPORTS_F1_1006A` |
| 1006B | Department office B | `SPORTS_F1_1006B` |
| 1006C | Department office C | `SPORTS_F1_1006C` |
| 1006D | Department office D | `SPORTS_F1_1006D` |
| F-004 / 1004 | Trash chute room | `SPORTS_F1_1004` |
| F-005 / 1007 | Kitchenette | `SPORTS_F1_1007` |
| F-006 / 1009 | West storage and workroom | `SPORTS_F1_1009` |
| F-007 / 1010 | East storage and workroom | `SPORTS_F1_1010` |
| F-010 / 1011 | Electrical closet | `SPORTS_F1_1011` |
| F-011 | Main corridor | `SPORTS_F1_W02` to `SPORTS_F1_W05` |
| F-011a / 1005 | Running track | `SPORTS_F1_1005` |
| F-012 / 1012 | Table tennis room | `SPORTS_F1_1012` |
| F-013 / 1001 | North west-wing toilet | `SPORTS_F1_1001` |
| F-014 / 1002 | South west-wing toilet | `SPORTS_F1_1002` |
| F-016 / 1003 | Coffee shop kiosk | `SPORTS_F1_1003` |
| F-017 / 1015 | Roof terrace | `SPORTS_F1_1015` |
| F-018 / 1013 | North southeast toilet | `SPORTS_F1_1013` |
| F-020 / 1014 | South southeast toilet | `SPORTS_F1_1014` |
| Untagged | North stair in the spiral enclosure | `SPORTS_F1_ST01` |
| Untagged | Stair beside the table tennis room | `SPORTS_F1_ST07` |
| Untagged | Elevator beside F-008 | `SPORTS_F1_ETX1` |

The existing 1005 point lies over the gymnasium void. The existing 1001 and 1002 points are near the external R.NO. callouts. Their destinations are already represented in the graph and their old approaches belong to the baseline review.

### Added destinations (15)

| Plan tag | Name or use | Key | Label | Entrance |
|---|---|---|---|---|
| F-001 | North terrace | `SPORTS_F1_F001` | `Terrace_F001` | Open south threshold from the corridor |
| F-008 | Elevator lobby | `SPORTS_F1_F008` | `Elevator_Lobby_F008` | Open south threshold beside the elevator |
| F-018a | Smaller north toilet | `SPORTS_F1_F018A` | `Toilet_F018A` | Shared opening from F-018b |
| F-018b | North restroom lobby | `SPORTS_F1_F018B` | `Restroom_Lobby_F018B` | South door from F-019 |
| F-019 | Free space | `SPORTS_F1_F019` | `Free_Space_F019` | Open west passage beside ST04 |
| F-020a | Smaller south toilet | `SPORTS_F1_F020A` | `Toilet_F020A` | Shared opening from F-020b |
| F-020b | South restroom lobby | `SPORTS_F1_F020B` | `Restroom_Lobby_F020B` | North door from F-019 |
| F-021 | Director's terrace | `SPORTS_F1_F021` | `Director_Terrace_F021` | North door inside Director Office 1008 |
| Untagged | Coffee shop seating lounge | `SPORTS_F1_CAFE_LOUNGE` | `Coffee_Shop_Lounge` | Open threshold from the east aisle around the multipurpose-room void |
| Untagged | West service alcove | `SPORTS_F1_WEST_SERVICE_ALCOVE` | `West_Service_Alcove` | Double door from the passage between toilets 1001 and 1002 |
| Untagged | Outer stair around the spiral enclosure | `SPORTS_F1_ST_NORTH_OUTER` | `Stairs_North_Terrace` | West opening from F-001 to the outer landing |
| Plaza west service stair counterpart | West service stair | `SPORTS_F1_ST_WEST_SERVICE` | `Stairs_West_Service` | Door from the coffee lounge |
| Plaza ST04 counterpart | West stair beside the southeast rooms | `SPORTS_F1_ST04` | `Stairs_ST04` | South landing beside the F-019 opening |
| Plaza ST05 counterpart | East stair beside the southeast rooms | `SPORTS_F1_ST05` | `Stairs_ST05` | North exterior landing |
| Untagged | Southeast apron stair | `SPORTS_F1_ST_SOUTHEAST_APRON` | `Stairs_Southeast_Apron` | East end of the short flight, reached from the ST05 landing |

Five original corridor edges were split. F-019's routes use the west passage around the interior partition. The east stair and the short apron flight share an exterior landing reached from Plaza ST05. The First–Plaza links for ST04, ST05, and the west service stair follow the paired stair footprints on both plans. Their weight is 113 and accessibility is 0, consistent with the existing inter-floor stairs. The separate outer north landing and apron flight have no confirmed additional cross-floor pairs. New walking edges use the measured main-corridor factor of 1.060 per plan unit, rounded to integers. Split edges retain their original scale.

### Rooms left out

| Plan feature | Reason |
|---|---|
| F-015 Mechanical | The crossed bay has a continuous enclosure. The double door from the toilet passage opens into the small service alcove, whose west wall is continuous across the opening. |
| F-022 Multipurpose room void | The crossed opening has a closed perimeter. The surrounding seating aisle is on the first floor. |
| Courtyard below | The crossed opening beside F-001 has no first-floor entry to its lower surface. |
| Exercise studio below | The lower studio is shown through a crossed opening with a continuous perimeter. |
| Main and teaching gymnasiums below | The crossed central areas are voids at this level. The running track lies on the perimeter of the main gymnasium. |

No rooms with a drawn first-floor entrance remain to add. PP_G is next.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 164 | 163 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| After | 214 | 212 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |

Ran `python tools/check_paths.py SPORTS_F1 --png --max 300` with `PYTHONPATH=tools/.pylib` before and after and inspected both overlays and the doorway crops. All 18 WALL flags matched the baseline. Verified contiguous IDs, original keys and inter-floor edges, new weights and stair links, and a byte-for-byte no-op when repeating `tools/E_add_sports_f1.py`.

## PP_G · Phase 2 in progress · 2026-12-04

### Plan inventory and existing coverage

Source page 1 of `University maps/PHYSICAL AND UTILITIES PLANT/PP- GARDEN-Layout1.pdf`. PyMuPDF extracted the sparse text layer with `get_text("words")`. Most legacy room names and R.NO. tags are vector outlines. They were read from enlarged thin-stroke crops in the plan's displayed orientation. Administration, plant, and yard codes repeat in different spaces. The keys below identify the wing. Several plant and yard tags carry no readable room name, so the inventory uses the plan fixtures or records the existing descriptive label.

| Wing and plan tags already represented | Use and existing keys |
|---|---|
| Administration G001–G008 | Cafeteria manager, F.C.R., two offices, trash and recycling, president's guards, security control and P.C.R. respectively. `PP_G_G001` through `PP_G_G008`. |
| Administration G010–G014 | Office, backup data center, backup data room, general conference room and storage respectively. `PP_G_G010` through `PP_G_G014`. |
| Administration G016–G021 | Storage, men's toilet, electrical room, women's toilet, dining room and cafeteria office respectively. `PP_G_G016` through `PP_G_G021`. |
| Administration G023–G024 | Catering and buffet. `PP_G_G023`, `PP_G_G024`. |
| Administration P-02, P-13, P-16, P-20, P-27 | Entrance lobby and connecting passages. Represented by the W01–W05 spine and surrounding route points. |
| Administration ST01, ST02, Elev. 1 | Two stairs and one lift with existing Plaza links. `PP_G_ST01`, `PP_G_ST02`, `PP_G_ETX1`. |
| Plant G002–G008 and G012–G023 | Furnished offices, workrooms, storage and service rooms. Existing `PP_G_Gnnn_PLANT` keys cover G002–G008, G012–G018 and G020–G023. The untagged west service bay between G018 and G020 is listed separately below. |
| Plant G009–G011 | Service closet, lockers and restroom. `PP_G_G009_PLANT`, `PP_G_G010_PLANT`, `PP_G_G011_PLANT`. |
| Plant G025–G035 | Equipment, work and office rooms around the west open area. `PP_G_G025_PLANT` through `PP_G_G035_PLANT`. |
| Plant G036–G046 | Workrooms, storage, offices and larger work halls west of G090. `PP_G_G036_PLANT` through `PP_G_G046_PLANT`. |
| Plant G047–G054 | Service room, washroom suites, workrooms and offices on both sides of the main corridor. `PP_G_G047_PLANT` through `PP_G_G054_PLANT`. |
| Plant G055–G061, G063–G070 | Southern plant service, office, work and washroom spaces. The existing G065 key is in the small room off G054 on the southwest projection. |
| Plant G071–G072, G075–G078 | Work and food-service spaces, interior service room and storage. These codes have existing `PP_G_Gnnn_PLANT` keys. Several markers and printed tags in this cluster need rechecking because their positions disagree. |
| Plant G081–G089 | Equipment and service space under the east overhead outline, plus the eastern rooms and north-corridor sanitary rooms. These codes have existing `PP_G_Gnnn_PLANT` keys. The G081 marker is west of the tagged enclosure. |
| Yard G001–G012 | Offices G001–G004, common area G005, lounge G006, office G007, workroom G008, toilets G009, lockers G010, showers G011 and room G012. Existing `PP_G_Gnnn_YARD` keys. |
| Yard G091 and G096 | The two named areas of the same open warehouse. `PP_G_G091_YARD`, `PP_G_G096_YARD`. |

### Added destinations (49)

| Plan feature | Key | Label |
|---|---|---|
| Utility P-03 pump room | `PP_G_U_P03` | `Pump_Room_P03` |
| Utility P-06 chiller room | `PP_G_U_P06` | `Chiller_Room_P06` |
| Utility P-07 outdoor corridor | `PP_G_U_P07` | `Outdoor_Corridor_P07` |
| Utility P-08 boiler room | `PP_G_U_P08` | `Boiler_Room_P08` |
| Utility P-09 transformer room | `PP_G_U_P09` | `Transformer_Room_P09` |
| Utility P-09a transformer room | `PP_G_U_P09A` | `Transformer_Room_P09A` |
| Utility P-10 transformer room | `PP_G_U_P10` | `Transformer_Room_P10` |
| Utility P-10a transformer room | `PP_G_U_P10A` | `Transformer_Room_P10A` |
| Utility P-11 voltage regenerator | `PP_G_U_P11` | `Voltage_Regenerator_Room_P11` |
| Utility P-12 outdoor corridor | `PP_G_U_P12` | `Outdoor_Corridor_P12` |
| Utility P-13 diesel generator room | `PP_G_U_P13` | `Diesel_Generator_Room_P13` |
| Utility P-14 transformer corridor | `PP_G_U_P14` | `Transformer_Corridor_P14` |
| Utility P-15 transformer room | `PP_G_U_P15` | `Transformer_Room_P15` |
| Utility P-16 transformer room | `PP_G_U_P16` | `Transformer_Room_P16` |
| Utility P-17 transformer room | `PP_G_U_P17` | `Transformer_Room_P17` |
| Utility P-18 transformer room | `PP_G_U_P18` | `Transformer_Room_P18` |
| Utility P-19 service corridor | `PP_G_U_P19` | `Service_Corridor_P19` |
| Utility P-20 medium-voltage room | `PP_G_U_P20` | `Medium_Voltage_Room_P20` |
| Utility P-21 electrical workshop | `PP_G_U_P21` | `Electrical_Workshop_P21` |
| Utility P-22 mechanical workshop | `PP_G_U_P22` | `Mechanical_Workshop_P22` |
| Utility P-23 lockers | `PP_G_U_P23` | `Lockers_P23` |
| Utility P-24 janitor room | `PP_G_U_P24` | `Janitor_Room_P24` |
| Utility P-25 W.C.s | `PP_G_U_P25` | `Utility_Toilets_P25` |
| Utility P-23 showers, separately labeled | `PP_G_U_P23_SHOWERS` | `Showers_P23` |
| Utility south janitor room, unnumbered | `PP_G_U_JANITOR_SOUTH` | `Utility_South_Janitor_Room` |
| Utility P-26 main low-voltage room | `PP_G_U_P26` | `Low_Voltage_Room_P26` |
| Utility south stair | `PP_G_U_ST_SOUTH` | `Stairs_Utility_South` |
| Utility north stair at P-07 | `PP_G_U_ST_P07` | `Stairs_Utility_North` |
| Plant west service room between G018 and G020 | `PP_G_PLANT_WEST_SERVICE` | `Plant_West_Service_Room` |
| Plant G024 equipment hall | `PP_G_G024_PLANT` | `Plant_Hall_G024` |
| Plant unnumbered inner room off G061 | `PP_G_G061_PLANT_INNER` | `Plant_Inner_Service_Room_G061` |
| Plant G065 washroom adjoining G066 | `PP_G_G065_PLANT_WASH` | `Plant_Washroom_G065` |
| Plant G090 northeast hall | `PP_G_G090_PLANT` | `Plant_Hall_G090` |
| Plant G091 service room | `PP_G_G091_PLANT` | `Plant_Service_Room_G091` |
| Plant G092 washroom | `PP_G_G092_PLANT` | `Plant_Washroom_G092` |
| Plant G093 service room | `PP_G_G093_PLANT` | `Plant_Service_Room_G093` |
| Plant G094 washroom | `PP_G_G094_PLANT` | `Plant_Washroom_G094` |
| Plant G095 service room | `PP_G_G095_PLANT` | `Plant_Service_Room_G095` |
| Plant northwest stair near G018 | `PP_G_ST_PLANT_NW` | `Stairs_Plant_Northwest` |
| Plant north corridor stair near G005 | `PP_G_ST_PLANT_NC` | `Stairs_Plant_North_Corridor` |
| Plant west stair opposite G021 | `PP_G_ST_PLANT_W` | `Stairs_Plant_West` |
| Plant northeast stair at G090 | `PP_G_ST_PLANT_NE` | `Stairs_Plant_Northeast` |
| Plant south stair at G054 | `PP_G_ST_PLANT_S` | `Stairs_Plant_South` |
| Administration G009 / P-24 restroom | `PP_G_G009` | `Restroom_G009` |
| Administration P-33 janitor and mop-sink room | `PP_G_ADMIN_P33` | `Mop_Sink_Room_P33` |
| Administration G022 kitchen service | `PP_G_G022` | `Kitchen_Service_G022` |
| Administration P-07 cafeteria terrace | `PP_G_ADMIN_P07` | `Cafeteria_Terrace_P07` |
| Administration P-15 open court | `PP_G_ADMIN_P15` | `Open_Court_P15` |
| Yard G026 / P-37 toilet | `PP_G_G026_YARD` | `Yard_Toilet_G026` |

The utility block connects to the existing warehouse apron. Five north-corridor plant service rooms share the existing main corridor with G090. Room branches use door swings or open thresholds, and the larger rooms use bends around fixtures. New edge weights use the median of four main-corridor segments, 3.247 weight per plan unit. Split edges use the original segment factor. Stair flights and the stepped transformer landings have accessibility 0.

### Remaining for the next PP_G turn

| Plan feature | What remains |
|---|---|
| Yard G014 guard room near (460, 286) | The booth has a south door. Its exterior approach crosses the drawn site-fence boundary unless it uses the yard gate. The pedestrian gate connection remains to be traced. |
| Yard G025 / P-38 covered playing area near (392, 270) | The north edge has a gate-like symbol. Confirm whether it denotes an accessible opening through the covered area's perimeter. |
| Plant south bays at about (682, 190) and (698, 190), between G067 and G083 | Two north door symbols are present. Verify the edge of the main passage and the internal bay divider before adding separate points. |
| Plant central-west switchback near (527, 153), below G034 and G035 | The stair is drawn. Confirm whether the Garden entry is from the west landing or through the east door, then connect to the matching approach. |
| Plant east landing near (687, 202), along the G081 outline | Confirm the lower approach and whether the short drawn flight is a separate Garden stair. The existing G081 marker is west of the outline. |
| Administration P-11 monumental stair flights along the west façade | Determine which landings the existing ST01 represents and whether the lower flights need separate Garden destinations. |
| Unnumbered outbuildings near (483, 252) and (660, 555–582) | Verify which outlines enclose rooms with a pedestrian entry and which are exterior structures. No room numbers were readable in those outlines. |
| Plant sequence around G057–G078 | Reconcile the obscured tags near (615, 212), (633, 196) and (574, 225) with the existing G059, G061, G065 and G075–G077 keys. G062, G073, G074, G079 and G080 have no confirmed separate room in the inspected crops. |

The storage water tanks P-01 and P-02, irrigation tanks P-04 and P-05, and remote chiller water tank P-27 have continuous perimeters with no drawn room entrance. They were left out. The new local stairs have Garden approaches. Additional vertical pairs remain to be confirmed from the matching landings. Continue PP_G before PP_P.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 420 | 419 | 36 | 6 | 0 | 0 | 0 | 0 | 2 |
| After | 609 | 608 | 36 | 6 | 0 | 0 | 0 | 0 | 2 |

Ran `python tools/check_paths.py PP_G --png --max 300` with `PYTHONPATH=tools/.pylib` and inspected both overlays and enlarged doorway crops. The affected keys match the baseline for all 44 warnings. The two FAR messages still refer to the same warehouse points and distances. Their reported floor extent changed from 465 to 468 after adding the east apron. Verified contiguous IDs, preserved location keys, unchanged off-floor edge rows, and a byte-for-byte no-op on a repeat run of `tools/E_add_pp_g.py`.

## PP_G · Phase 2 finished · 2026-12-04

The preceding PP_G entry inventories the tagged spaces and the 49 destinations already added. This pass resolved the remaining entrances using enlarged crops of page 1 and the PDF's wall, fence, gate, stair and overhead drawing layers. It adds nine destinations, bringing the Garden Phase 2 total to 58.

| Plan feature | Key | Label | Entrance |
|---|---|---|---|
| Yard G014 guard room | `PP_G_G014_YARD` | `Yard_Guard_Room_G014` | Access lane through the west double gate, then the booth's south door. |
| Yard G025 / P-38 covered playing area | `PP_G_G025_YARD` | `Covered_Playing_Area_G025` | Wide stepped threshold in the north parapet. |
| Unnumbered west plant bay between G067 and G083 | `PP_G_PLANT_SOUTH_BAY_W` | `Plant_South_West_Bay` | West double door from the main passage. |
| Unnumbered east plant bay between G067 and G083 | `PP_G_PLANT_SOUTH_BAY_E` | `Plant_South_East_Bay` | East double door from the main passage. A drawn fence separates the bays. |
| Unnumbered central-west stair lobby beside G034 | `PP_G_PLANT_CW_STAIR_LOBBY` | `Plant_Central_West_Stair_Lobby` | G034's south door, short risers and the lobby's double door. |
| Unnumbered central-west switchback below G034 and G035 | `PP_G_ST_PLANT_CW` | `Stairs_Plant_Central_West` | East stair door off the longitudinal aisle. The marked lines over the aisle are on the overhead drawing layer. |
| Unnumbered east loading stair beside G081 | `PP_G_ST_PLANT_E` | `Stairs_Plant_East_Loading` | East bay's south double gate and the adjacent equipment apron. |
| Administration P-11 monumental stair lower landing | `PP_G_ST_ADMIN_P11` | `Monumental_Stairs_P11` | West façade door off the entrance lobby. The existing `PP_G_ST01` represents the upper run. |
| Unnumbered north outbuilding near (483, 252) | `PP_G_YARD_NORTH_OUTBUILDING` | `Yard_North_Outbuilding` | East wall opening, reached around the south end from the yard lane. |

Moved `PP_G_G081_PLANT` into the tagged equipment enclosure and connected it through the east bay's south gate. The G057–G078 review found the overlapping tags account for the existing G059, G061, G065 and G075–G077 spaces, including the G061 inner service room and G065 washroom added in the preceding pass. The inspected plan shows no separate rooms for the gaps G062, G073, G074, G079 and G080. Existing Garden–Plaza links are preserved. Additional vertical stair pairs depend on confirming the corresponding landings on PP_P.

### Rooms and structures left out

| Plan feature | Reason |
|---|---|
| P-01 and P-02 storage water tanks, P-04 and P-05 irrigation tanks, P-27 remote chiller water tank | Continuous outlines with no drawn room entrance. |
| Untagged southeast site outlines near (660, 555–582) and (680, 535) | The drawing shows exterior outlines and fencing, with no room doorway. |

No Garden rooms with a drawn entrance remain pending. PP_P is next.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 609 | 608 | 36 | 6 | 0 | 0 | 0 | 0 | 2 |
| After | 673 | 672 | 36 | 6 | 0 | 0 | 0 | 0 | 2 |

Ran `python tools/check_paths.py PP_G --png --max 300` with `PYTHONPATH=tools/.pylib` before and after. Inspected the overlays and the enlarged gate, stair and doorway crops. All 44 warning messages match the baseline. New walking weights use 3.247 per plan unit, derived from the main passage. Split segments retain their original length factors, and stepped edges have accessibility 0. Verified contiguous IDs, preserved keys, unchanged off-floor data, a byte-identical rebuild from the original Garden data, and a byte-for-byte no-op on a repeat run of `tools/E_add_pp_g.py`.

## PP_P · Phase 2 finished · 2026-12-05

Page 1 of `PP- PLAZA-Layout1.pdf` shows Administration room tags P001–P038 and Plant room tags P001–P028. PyMuPDF extracted 20 text-layer words, all drawing annotations. Enlarged renders and the PDF's vector layers supplied the room numbers, physical partitions and door swings. The plan repeats two Plant tags, described below. The graph already represented 51 room, stair and elevator destinations. This pass added 28 destinations across the two blocks, including the separately drawn lobby, vestibule, court and stairs.

### Plan destinations already represented (51)

| Block and tags | Plan destinations with existing keys |
|---|---|
| Administration P001–P006 | Campus director office, office P002, contract manager office, EHS office, chief engineer reception, chief engineer office |
| Administration P010, P013, P015–P016 | Kitchenette, first-aid office, safety director office, safety manager files |
| Administration P018–P021 | Men's restroom, women's restroom, controller reception, secretary office |
| Administration P023–P029 | P023 director office, P024 executive office, P025 maintenance accounting and warehouse office, P026 maintenance director office, P027 administration file/workroom, P028 maintenance workroom, P029 maintenance office |
| Administration P033–P035, P037–P038 | P033 and P034 administration and finance offices, P035 service kitchenette, P037 and P038 electrical rooms |
| Administration ST01, ST02, ELV 1 | West exterior stair, main interior stair and elevator `PP_P_ETX1` |
| Plant P002–P003, P005–P011 | Electrical room P002, office P003, family office P005, paint-shop office P006, offices P007 and P008, store P009, men's toilet P010, women's toilet P011 |
| Plant P013–P019 | Control room P013, expansion office P014, engineering office P015, offices P016–P018, security office P019 |
| Plant P020–P025 | Security office P020, offices P021–P023, northern office P024, northern expansion office P025 |

### Destinations added (28)

| Plan destination | Key | Label |
|---|---|---|
| Administration P007 safety maintenance supervisor | `PP_P_P007_ADMIN` | `Safety_Maintenance_Supervisor_P007` |
| Administration P008 safety assistant director | `PP_P_P008_ADMIN` | `Safety_Assistant_Director_P008` |
| Administration P009 safety files and workroom | `PP_P_P009_ADMIN` | `Safety_Files_Workroom_P009` |
| Administration P011 office | `PP_P_P011_ADMIN` | `Office_P011` |
| Administration P012 first-aid rest room | `PP_P_P012_ADMIN` | `First_Aid_Rest_Room_P012` |
| Administration P014 safety office | `PP_P_P014_ADMIN` | `Safety_Office_P014` |
| Administration P017 safety supervisor office | `PP_P_P017_ADMIN` | `Safety_Supervisor_Office_P017` |
| Administration F47 janitor room | `PP_P_JANITOR_F47_ADMIN` | `Janitor_Room_F47` |
| Administration P022 manager office | `PP_P_P022_ADMIN` | `Administration_Manager_Office_P022` |
| Administration P030 requests office | `PP_P_P030_ADMIN` | `Requests_Office_P030` |
| Administration P031 maintenance office | `PP_P_P031_ADMIN` | `Maintenance_Office_P031` |
| Administration P032 personnel director office | `PP_P_P032_ADMIN` | `Personnel_Director_Office_P032` |
| Administration P036 contract manager office | `PP_P_P036_ADMIN` | `Contract_Manager_Office_P036` |
| Administration F02 entrance lobby | `PP_P_F02_ADMIN` | `Entrance_Lobby_F02` |
| Administration F01 entrance vestibule | `PP_P_F01_ADMIN` | `Entrance_Vestibule_F01` |
| Administration F14 open court | `PP_P_COURT_F14_ADMIN` | `Open_Court_F14` |
| Administration interior stair 03 | `PP_P_ST03_ADMIN` | `Stairs_Administration_03` |
| Administration exterior stair 04 | `PP_P_ST04_ADMIN` | `Exterior_Stairs_Administration_04` |
| Plant P001 engineering support office | `PP_P_P001_PLANT` | `Engineering_Support_Office_P001` |
| Plant P004 office | `PP_P_P004_PLANT` | `Office_P004_Plant` |
| Plant P012 janitor room | `PP_P_P012_PLANT` | `Janitor_Room_P012_Plant` |
| Plant P026 office expansion | `PP_P_P026_PLANT` | `Office_Expansion_P026_Plant` |
| Plant P027 office expansion | `PP_P_P027_PLANT` | `Office_Expansion_P027_Plant` |
| Plant P028 office expansion | `PP_P_P028_PLANT` | `Office_Expansion_P028_Plant` |
| Plant stair 01 | `PP_P_ST01_PLANT` | `Stairs_Plant_01` |
| Plant stair 02 | `PP_P_ST02_PLANT` | `Stairs_Plant_02` |
| Plant stair 04 | `PP_P_ST04_PLANT` | `Stairs_Plant_04` |
| Plant stair 05 | `PP_P_ST05_PLANT` | `Stairs_Plant_05` |

F47 opens from the shared restroom vestibule. F01 opens from F02, whose approach bends around the lobby seating. The Plant additions connect to the passages around the central void and the shared northern expansion hall. Reattached the existing Administration P010, P015, P016 and P033 and Plant P002 and P003 to their own thresholds. The former P033 marker and branch led into P032. New walking weights use the median of four existing Plaza corridor edges, 3.233 per plan unit. Split segments use their original ratios.

The Garden and Plaza column grids align with a 30-point x translation. Linked Plant stairs 01, 02, 04 and 05 to Garden `PP_G_ST_PLANT_W`, `PP_G_ST_PLANT_CW`, `PP_G_ST_PLANT_NW` and `PP_G_ST_PLANT_NC`, respectively. The new vertical links use the existing Garden–Plaza stair weight of 113 and accessibility 0. Administration stairs 03 and 04 have Plaza approaches. The available Garden plan shows no matching landing for either. The exterior stair approach uses the common paved apron south of Administration, drawn on both sheets. An accessible WALKWAY edge with weight 1 joins the two representations of that spot.

### Plan features left out

| Plan feature | Reason |
|---|---|
| Eastern Plant P025 tag near (685, 152) | The tag repeats the number of the northern expansion office. The eastern mark is in the roof and void drawing beside an area annotation. The plan shows no room enclosure or entrance there. |
| Second Plant P008 tag near (536, 168) | The mark lies within the existing P006 paint-shop office. Both marks share one open footprint and the plan shows no separate P008 entrance there. The distinct P008 office farther west already has its own key. |
| Roof areas, shafts, voids and southeast site outlines | The building plan shows these as roof, opening or site geometry with no drawn room entrance. |

No PP_P room with a drawn entrance remains to add.

### Checker

| Run | Points | Same-floor edges | WALL | SCALE | CUT | ALONE | STACK | OFF | FAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 161 | 160 | 13 | 0 | 0 | 0 | 0 | 0 | 1 |
| After | 300 | 304 | 12 | 0 | 0 | 0 | 0 | 0 | 1 |

Ran `python tools/check_paths.py PP_P --png --max 300` with `PYTHONPATH=tools/.pylib` on the source files before and after, and inspected both overlays and the door and stair crops. The P033 doorway correction cleared one WALL flag. The other 12 WALL edges and the P018 FAR flag are from the baseline. All 28 additions retain a campus connection when the 12 remaining Plaza WALL edges are excluded from the graph. Verified contiguous IDs, preserved keys and Garden records, a byte-identical rebuild from the baseline, and a byte-for-byte no-op on a repeat run of `tools/E_add_pp_p.py`.
