# Ingested Specialist Population Source Collection (`3000 BCE – 900 CE`, plus the 1000–2025 CE extension evidence)

Purpose: Verified historical, archaeological, and demographic estimates digested from `research_shopping_list.md` and additional specialist literature. Use this collection to replace synthetic `±20%` bands in `city_population_trajectories.csv`, populate `urban_area_estimate_km2` / `density_estimate_per_km2`, and align all 25 datapoints (`3000 BCE – 900 CE`) with real scholarly ranges and dated trajectory events.

---

## 1. Mesopotamia & Anatolia (`3000 BCE – 762 CE`)

### Uruk (Iraq)
- **Peak / Anchors**: `3000–2800 BCE` (Late Uruk / Early Dynastic I).
- **Area & Density**:
  - Matthews & Richardson (2019, `doi:10.1080/00438243.2019.1592018`): **~250 ha (2.5 km²)** at 3200 BCE; **~600 ha (6.0 km²)** in Jemdet Nasr / ED I.
  - Adams (1981, *Heartland of Cities*): **~400 ha (4.0 km²)** in ED I at **100–125 persons/ha** → **40,000–50,000**.
- **Population Estimates**:
  - Adams (1981): **40,000–50,000** (ED I).
  - Sandeford (2018, `doi:10.1098/rsos.171137`): archaeological range **54,070–108,140**, model estimate **59,441** (ca. 4000–3000 BCE).
  - Modelski (2003): **45,000–80,000** (at ~200/ha on 400 ha).
- **Trajectory Notes**: Peak in ED I; declines relative to rival Sumerian city-states (Lagash-Girsu, Umma) by `2500 BCE` following regional warfare and shifting Euphrates channels.

### Lagash–Girsu & Umma (Iraq)
- **Area & Population**:
  - Girsu (Telloh) and Lagash (Tell al-Hiba) sit ~25 km apart; treat **Lagash–Girsu** explicitly as a dual-core polity or separate sites (avoid splitting inconsistently across rows).
  - Penn Lagash Archaeological Project & Hritz (2021, *The Umma–Lagash Border Conflict*): documents the ~150-year water/canal war (Eannatum's Stele of the Vultures, c. 2450 BCE) explaining Umma and Lagash fluctuations.

### Isin & Larsa (Iraq)
- **Isin**: LMU Munich excavations: **~150 ha (1.5 km²)** ruin field. At 133–200/ha → **20,000–30,000** (conservative **20,000** after losing Ur c. 1923 BCE and canal access c. 1900–1800 BCE, captured by Rim-Sin I c. 1793 BCE).
- **Larsa**: Darras & Vallet (2021, `ArcheoSciences` 45-1:51–54): **~200 ha (2.0 km²)** established via geophysics → **20,000–40,000** (at 100–200/ha; **40,000** at Modelski's 200/ha aligns with Rim-Sin I peak c. 1822–1763 BCE). Absorbed by Babylon c. 1763 BCE.

### Mari & Tell Brak (Syria)
- **Mari**: Margueron (2004, *Mari, métropole de l'Euphrate*) & Fleming: **100–150 ha (1.0–1.5 km²)**; destroyed by Hammurabi of Babylon in **1763 BCE** (hard exit after `1800 BCE`).
- **Tell Brak (Nagar)**: Oates & Oates (1994, `doi:10.2307/4200394`); Sołtysiak (2015, `doi:10.1016/j.jchb.2014.09.003`): **13,000–20,000** (Late Chalcolithic / 3rd millennium peak).

### Hattusa (Turkey)
- **Area & Trajectory**: Bryce (*The Kingdom of the Hittites*) & Schachner (*Hattusa*): Hittite imperial capital destroyed/abandoned **c. 1200 BCE** (Bronze Age collapse).

### Nineveh (Iraq)
- **Area & Population**: Stronach & Reade: Neo-Assyrian capital under Sennacherib enclosed **~750 ha (7.5 km²)** inside a ~12 km wall. Supports peak Assyrian-era scale (`700–612 BCE`) before its **612 BCE** sack and destruction by Babylonians and Medes (hard exit before `600 BCE`).

### Babylon (Iraq)
- **Area & Population**: Van De Mieroop (1997, *The Ancient Mesopotamian City*), Radner (2020, *A Short History of Babylon*, doi:10.5040/9781350138292), Marchetti et al. (2024, *JRA* 33, doi:10.1007/s10814-024-09197-3): under Nebuchadnezzar II (`605–562 BCE`), the walled city covered **850–900 ha (8.5–9.0 km²)** across both banks of the Euphrates. Widely modeled around **~200,000** (scholarly range **150,000–200,000**; vs. lower `80,000` in earlier Kassite/Middle Babylonian phases).
- **Corrected 2026-12-11**: the earlier ledger entries "George 2021, *Babylon* (Reaktion Books)", "Baker 2014, 'The Population of Neo-Assyrian Kalhu'" and "Marchetti et al. 2025, PLOS ONE 20(1):e0314857" could not be resolved on Crossref, Open Library or a publisher record — and that PLOS DOI belongs to an unrelated marine-acoustics paper. They are removed from `audit_refs.py`; the Babylon claims now rest on Radner (2020) and Marchetti et al. (2024), and the Kalhu destruction layers on Mallowan (1966, *Nimrud and its Remains*).

### Seleucia-on-the-Tigris & Ctesiphon (Iraq)
- **Area**: Adams (1965, *Land Behind Baghdad*) & Simpson:
  - **Seleucia**: **~550 ha (5.5 km²)**; Hellenistic/Parthian peak **50,000–200,000** (literary claims higher; severely damaged by Avidius Cassius's sack in **165 CE**).
  - **Ctesiphon** & **Al-Madā'in** conurbation (including Veh Ardashir, Aspanabr, Weh-Antiok-Khosrow): Ctesiphon core **~540 ha**; combined Sasanian conurbation **>1,500 ha (15 km²)**; **100,000–400,000** at Sasanian peak (`300–600 CE`).
- **Trajectory Notes**: Sacked in **637 CE** (Muslim conquest) and eclipsed/abandoned after the founding of **Baghdad (762 CE)** — must exit after `700 CE`.

---

## 2. Egypt & Levant (`3000 BCE – 900 CE`)

### Memphis, Thebes, Amarna & Pi-Ramesses (Egypt)
- **General Egyptian Urban Density**: Hassan (1993) & Kemp (Amarna household method): standard Egyptian town estimates **20,000–40,000**; Amarna **20,400–28,790**.
- **Memphis**: Love (2003, `doi:10.5334/pia.201`): urban boundaries disputed; Early Dynastic/Old Kingdom estimates of `30,000` are upper-end compilation figures.
- **Avaris (Tell el-Dabʿa)**: Bietak (2010) & Forstner-Müller (2014): **250–260 ha (2.5–2.6 km²)** at Hyksos peak (`1640–1530 BCE`); Forstner-Müller derives **28,800–34,600** (much lower than Chandler's `100,000`!). Abandoned/ended as Hyksos capital **c. 1530 BCE**.
- **Pi-Ramesses (Qantir)**: OEAI Tell el-Dabʿa project: Ramesside delta capital (`1200 BCE` peak); abandoned **c. 1100 BCE** due to Pelusiac Nile branch silting (move to Tanis).
- **Thebes**: New Kingdom peak (`1400–1200 BCE`); suffered Assyrian sack in **663 BCE** and political eclipse by Alexandria under Ptolemies (do not freeze at `80,000` down to `600 BCE` without noting sack/decline).

### Alexandria (Egypt)
- **Area**: Classical urban footprint **~920–1,000 ha (9.2–10 km²)** (Wilson / Hanson / Scheidel; ~30 × 10 stadia).
- **Population Estimates**:
  - Delia (1988, *TAPA* 118) & Scheidel (2004, *"Creating a Metropolis"*): **300,000–500,000** at Ptolemaic/Roman peak (`200 BCE – 200 CE`), second to Rome in the Mediterranean; Scheidel notes growth was bounded by Egyptian *chora* demographic capacity.
  - Haas (1997, *Alexandria in Late Antiquity*): gradual late-antique contraction (`300–600 CE`), sharper decline after **641 CE** Arab conquest and shift of administrative capital to **Fustat**.

### Jerusalem (Israel)
- **Iron Age**: Mazar (*The Archaeology of the Land of the Bible*) & Finkelstein/Geva archaeological surveys: walled Iron Age II peak (8th–7th c. BCE) much smaller in hectares than Chandler/Modelski's `40,000` (check site area ~50–65 ha before keeping `40,000` at `1000–800 BCE`); destroyed by Babylon **586 BCE**.

---

## 3. Mediterranean / Roman World (`300 BCE – 900 CE`)

### Rome (Italy)
- **Area**: **13.86 km² (1,386 ha)** inside the Aurelian Walls.
- **Population Estimates (Two Competing Specialist Schools)**:
  - **Minimalist / Archaeological Density School — Storey (1997, *Antiquity* 71:966–978, `doi:10.1017/S0003598X00085859`)**: Applying Pompeii/Ostia residential densities (**31,700 persons/km²** on 13.86 km²) yields **~450,000** (range **400,000–500,000**).
  - **Maximalist / Annona & Demographic Consensus — Lo Cascio, Scheidel, Morley (*Metropolis and Hinterland*), Oates (1934)**: **800,000–1,000,000** (`1 CE – 200 CE`), based on *annona* grain recipients (~200,000 adult male citizens), multi-story *insulae*, and regional urbanization ratios of Roman Italy.
- **Trajectory (`300 BCE – 500 CE`)**:
  - `300 BCE`: ~100,000–150,000; `200 BCE`: ~150,000–250,000.
  - `1 CE – 200 CE`: **450,000–1,000,000** (within the ten-city selection; usually the highest inferred estimate).
  - `300 CE – 400 CE`: declining after 3rd-century crisis and Constantine's transfer of capital (330 CE) → **~500,000–800,000** in `300–400 CE`, dropping sharply after Visigoth (410 CE) and Vandal (455 CE) sacks to **<100,000** by `500 CE`.

### Carthage (Tunisia)
- **Punic Era (`300–146 BCE`)**:
  - Lancel (1995, *Carthage: A History*); Hoyos (*The Carthaginians*); Niemeyer/Docter: core walled city **~300 ha (3.0 km²)** (plus Megara/suburbs). Realistic modern consensus: **100,000–250,000** (`300–200 BCE`), NOT `500,000` (and weakened after Zama in **202 BCE**).
  - **Hard Exit**: Destroyed and razed by Rome in **146 BCE**.
- **Roman Colonia (`1 CE – 698 CE`)**:
  - Wilson (*Carthage Papers*): Refounded under Caesar/Augustus; Roman civic core **~200–235+ ha**. Grew into a major western Mediterranean metropolis (**~200,000–400,000** in `200–400 CE`, second only to Rome in the West). Declined after Vandal/Byzantine shifts and ended as a major capital after the Arab conquest of **698 CE** (replaced by Kairouan/Tunis).

### Antioch (Turkey)
- **Area & Population**: Downey (1961), Liebeschuetz (1972, *Antioch*), De Giorgi (2016):
  - Walled enclosure **~1,750–2,100 ha (17.5–21.0 km²)** (~10 km perimeter, including open slopes/gardens).
  - Imperial / 4th-century CE peak: **150,000–250,000** (Liebeschuetz estimates **~200,000** in 4th c. CE). Declined after 526/528 CE earthquakes, Justinianic Plague (541 CE), and Persian sacks (540 / 611 CE).

### Constantinople (Turkey)
- **Area & Population**:
  - Mango (*Development of Constantinople as an Urban Centre*): **~350,000** by mid-5th century CE (`400–450 CE`); *Notitia urbis Constantinopolitanae* (c. 425 CE).
  - Ward-Perkins (*Constantinople, Imperial Capital*): **~500,000** (`500–540 CE`, with upper scholarly claims up to 600,000 before the Plague of Justinian in 541–542 CE).
  - Mango (1990) & Magdalino / Kaldellis (2022, *Cambridge Companion to Constantinople*): Sharp contraction in **7th–8th centuries CE** (plague, loss of Egyptian grain 619/641 CE, Arab sieges) down toward **40,000–150,000**, recovering later (`900–1200 CE` ~150,000–300,000; reduced to **40,000–50,000** by 1453).

---

## 4. China & East Asia (`1800 BCE – 900 CE`)

### Early Capitals: Anyang / Yinxu, Warring States (`Linzi`, `Xiadu`, `Xinzheng`)
- **Anyang (Yinxu, Late Shang `1200 BCE`)**: Liu & Chen (2012, *The Archaeology of China*); Campbell: core settlement network **~3,000 ha (30 km²)**; scattered workshop/lineage clusters rather than dense contiguous metropolis (caution against treating all 30 km² at 200/ha). Ended with Zhou conquest **c. 1046 BCE**.
- **Warring States Capitals (`400–300 BCE`)**: von Falkenhausen (2006) & Shelach (2015):
  - **Linzi (Qi)**: **900–1,500 ha (9–15 km²)** walled; textual *Shiji* boasts 70,000 households (~350,000), modern archaeological scaling **100,000–250,000+**. Declined after Qin conquest (221 BCE) and Eastern Han/Three Kingdoms wars (do not freeze at `350,000` through `200 CE`!).
  - **Xiadu (Yan)** & **Xinzheng (Zheng/Hann)**: **~900–1,500+ ha** enclosures (including foundries/open zones); archaeological scaling **100,000–200,000**.

### Chang'an (China)
- **Western Han (`200 BCE – 1 CE`)**: Bielenstein (1947, *BMFEA* 19:125–163) & *Chang'an 26 BCE* (Univ. of Washington Press) from *Hanshu* AD 2 census:
  - Walled city proper: **246,200** individuals (**~80,000 households**).
  - Jingzhao metropolitan commandery: **682,468** individuals (**195,702 households**).
  - **Critical Trajectory Events**: Burned/sacked during the fall of Wang Mang / Red Eyebrows (**23 CE**); lost imperial capital status to Luoyang in Eastern Han (`25–220 CE`) and shrank sharply until Sui/Tang refoundation! (Do not keep at `400,000` from `100–400 CE`).
- **Sui–Tang Chang'an (`600–900 CE`)**:
  - Xiong (2000, *Sui-Tang Chang'an: A Study in the Urban History of Late Medieval China*): outer walled area **~84 km² (8,400 ha)**.
  - *Xin Tangshu* 742 CE census / Benn / Xiong: **~800,000–1,000,000** inside the city & immediate suburbs (Jingzhao prefecture **1,960,188**).
  - **Critical Decline**: Damaged by An Lushan rebellion (`755–763 CE`), sacked by Huang Chao (`880–881 CE`), and **abandoned as capital in 904 CE** (cannot stay flat at `600,000` in `900 CE`).

### Luoyang (China)
- **Eastern Han (`100–200 CE`)**: Bielenstein (1947; 1976, *Lo-yang in Later Han Times*): **~200,000** intramural; **~500,000** Greater Luoyang (before Dong Zhuo burned it in **190 CE**!).
- **Northern Wei (`500 CE`) & Sui–Tang (`600–800 CE`)**: Rebuilt as Northern Wei capital (`493–534 CE`, ~500,000 peak before 534 CE split/devastation), then Sui/Tang Eastern Capital (`600–800 CE`, **~300,000–500,000**).

### Jiankang / Nanjing (China)
- **Southern Dynasties (`400–589 CE`)**: Chittick (*The Jiankang Empire in Chinese and World History*, OUP) & Ge Jianxiong (*Zhongguo renkou shi*): expanded heavily via northern refugee migration; **~300,000–500,000** at 6th-century Liang peak before Sui conquest and razing in **589 CE**.

### Heian-kyō / Kyoto (Japan)
- **Classical Peak (`800–900 CE`)**: Founded **794 CE**; McCullough (*Cambridge History of Japan* vol. 2): **100,000–150,000** in 9th–10th centuries CE (with *Ukyō* western half depopulating toward *Sakyō*).

---

## 5. South & Southeast Asia (`2500 BCE – 900 CE`)

### Mohenjo-daro (Pakistan)
- **Area & Population**: Kenoyer (1998) & Jansen: **240–300 ha (2.4–3.0 km²)** planned urban area (`2500–2000 BCE`); conservative consensus **20,000–40,000+** (higher estimates exist depending on lower-town mound density). Post-urban decline c. `1900 BCE`.

### Pataliputra / Patna (India)
- **Mauryan–Gupta Peak (`400 BCE – 300 CE`)**:
  - Erdosy (1985, *JESHO* 28:1): **~1,200 ha (12 km²)** fortified area c. 300 BCE (outlier mega-site in the Ganges valley); *Cambridge World History* ch. 19 places imperial peak `2nd c. BCE – 3rd c. CE` (**~200,000–400,000** scholarly range).
- **Post-Gupta Decline (`400–900 CE`)**:
  - Singh (1975, *PIHC* 36) & Xuanzang (637 CE): River shifts (Son/Ganges), floods, and political decentralization reduced Pataliputra to **ruins / a small walled town of ~1,000 houses (~5,000–10,000 people)** by the 7th century CE. **Must leave the ten-city selection after `400–500 CE`** (cannot stay at `500,000` in `600–900 CE`).

### Kaushambi (India)
- **Area & Trajectory**: Erdosy (1985/1988) & Smith (2006, `doi:10.1007/s10814-006-9002-7`): grew `12 -> 50 -> 200 -> 226 ha` across NBPW/Early Historic phases (~**50,000–100,000** at ~200–226 ha; `180,000` is an aggressive upper bound). 2023 GPR confirms later abandonment.

### Angkor (Cambodia)
- **Trajectory Warning (`900 CE` vs. `1200 CE`)**: Klassen, Evans et al. (2021, *Science Advances*) & Evans et al. (2013): Greater Angkor (~1,000 km² hydraulic core / ~3,000 km² complex) reached **700,000–900,000** in the **13th century CE**. At **900 CE** (early Yasodharapura foundation under Yasovarman I), it was in its early growth phase and far below its 13th-century peak.

---

## 6. Islamic World (`641 – 999 CE`)

### Baghdad (Iraq)
- **Area & Population**:
  - Lassner (1970, *The Topography of Baghdad*; 1980, `doi:10.1515/9781400886364`): Round City **453 ha**; Greater Baghdad **~7,000 ha (70 km²)** (modern range **4,500–7,000 ha** per Kennedy).
  - Population Estimates: Lassner **~560,000** (bath-count/area method); scholarly consensus range **280,000–900,000** (IROWS "Baghdad Problem" compares Chandler `700,000–900,000` vs. Modelski `175,000` vs. Lassner `560,000`). Founded **762 CE**; peak c. `800–900 CE` (declining during Samarra period 836–892 CE and 10th-century Buyid instability).

### Fustat (Egypt) & Cordoba (Spain)
- **Fustat**: Kubiak (1987, *Al-Fustat*): founded after **641 CE**; grew to **100,000–150,000** in the early/mid-Islamic era (up to ~200,000 before 1168 CE).
- **Cordoba**: Torres Balbás (1971, *Ciudades hispanomusulmanas*) & Glick (1979): 10th-century Umayyad peak (`900–1000 CE`) estimated by moderate urban historians at **100,000–250,000** (vs. Chandler's high-end `450,000` at 1000 CE; `~160,000` at 800 CE is high for pre-Caliphate Cordoba).

---

## 7. Mesoamerica (`1000 BCE – 900 CE`)

### El Mirador (Guatemala)
- **Peak & Exit**: Hansen (Mirador Basin Project) & Canuto et al. (2018, *Science* 361:eaau0137, `doi:10.1126/science.aau0137`): Late Preclassic metropolis (`~300 BCE – 150 CE`) estimated at **100,000–200,000** (note: regional Mirador Basin estimates are higher, city core contested); abandoned **c. 150 CE**.

### Teotihuacan (Mexico)
- **Area**: **~20 km² (2,000 ha)** mapped by the Teotihuacan Mapping Project (Millon 1970, `doi:10.1126/science.170.3962.1077`).
- **Population Estimates (Critical Missing City for `100–600 CE`!)**:
  - Cowgill (1997; 2015, *Ancient Teotihuacan*): **60,000–80,000** by 100 CE; long plateau around **85,000–100,000**.
  - Smith, Chatterjee, Huster et al. (2019, *Ancient Mesoamerica*, `doi:10.1017/S0956536118000573`): refined TMP compound/household analysis → **100,000** (range **60,000–140,000**) for Xolalpan–Metepec (`350–550 CE`).
  - Millon (1970) / Met Museum: **75,000–125,000** (upper bounds 125,000–200,000).
- **Trajectory**: Collapsed **c. 550–650 CE** (burning of ceremonial core) to **≤30,000**.

### Tikal (Guatemala)
- **Peak (`600–800 CE`)**: Culbert et al. & Canuto et al. (2018, `doi:10.1126/science.aau0137`): Late Classic urban core + immediate periphery **60,000–90,000** (core lower ~10k–45k, wider zone higher) before 9th-century Classic Maya collapse.

---

## 8. The modern extension (1000–2025 CE): what the statistical series publish

### 8.1 UN World Urbanization Prospects 2025 (retrieved 2026-12-11)
- **File**: `https://population.un.org/wup/assets/Publications/undesa_pd_2025_wup2025_summary_of_results_final.pdf` — HTTP 200, 37,678,803 bytes, 124 pages, read with `pypdf`.
- **Table A4** (printed pp. 107–108): "Population size and ranking of cities with more than 5 million inhabitants as of 1 July 2025", with 2000 / 2025 / 2050 population in thousands, the rank in each year, and the 2000–2025 annual rate. This is the publication's only city-level table and **it starts at 2000**: a full-text search for `1950` across all 124 pages returns only global urban-share sentences and a GHSL dataset citation, never a city figure.
- **The 2025 ten as printed**: Jakarta 41,914 · Dhaka 36,585 · Tokyo 33,413 · New Delhi 30,222 · Shanghai 29,559 · Guangzhou 27,563 · Cairo 25,566 · Manila 24,735 · Kolkata 22,550 · Seoul 22,490. Just outside: Karachi 21,423 · Mumbai 20,203 · São Paulo 18,950 · Bangkok 18,180 · Mexico City 17,734 · Beijing 17,013.
- **The 2000 ten as printed**: Tokyo 30,303 · Jakarta 25,592 · Guangzhou 18,970 · Seoul 18,963 · Kolkata 18,355 · New Delhi 17,969 · Manila 17,799 · Mexico City 17,598 · Dhaka 17,435 · São Paulo 16,702. Just outside: Mumbai 15,953 · Cairo 15,677 · Osaka 14,488 · Los Angeles 11,196 · Moscow 11,195.
- **Narrative** (printed p. 25): nine of the ten in 2025 are in Asia and Cairo is the exception; Mexico City and São Paulo were in the ten in 2000 and had been displaced by 2010; Tokyo fell from first in 2000 to third in 2025 and is projected to shrink to 30.7 million by 2050. Figure 2.2 covers 2000–2050 only.
- **The definition break** (Box 2.2, printed p. 33): the 2018 revision took city boundaries "mostly according to country-specific definitions utilized by Governments", while the 2025 revision applies the harmonized **Degree of Urbanization** — a city is a contiguous high-density built-up grid cluster of at least 50,000 inhabitants, counted identically everywhere. Table 2.2 prints both readings for the 2025 ten: Jakarta 42 vs 12 million (rank 1 vs 30), Guangzhou 28 vs 15 (6 vs 20), Seoul 22 vs 10 (10 vs 37), Kolkata 23 vs 16 (9 vs 17), Manila 25 vs 15 (8 vs 19), Dhaka 37 vs 25 (2 vs 4), Tokyo 33 vs 37 (3 vs 1), New Delhi 30 vs 35 (4 vs 2), Shanghai 30 vs 30 (5 vs 3), Cairo 26 vs 23 (7 vs 5).
- **Consequence for this study**: the harmonized definition is the only city-level series WUP 2025 publishes for 2000 and 2025, and because it is applied identically to every country it is the closest thing to an "urban agglomeration throughout" series at the modern end. It is **not** continuous with the pre-1950 figures, which are footprint and register readings, and it reorders the UN's classic list (Tokyo 1st→3rd, Jakarta 30th→1st). That break has to be stated in the anchor `basis`, the `methodology_notes`, the trajectory rows and every affected dossier, the way the 900 CE scope note is stated now.

### 8.2 What could not be retrieved (so the search is not repeated)
- WUP 2025 machine-readable city files: `https://population.un.org/wup/downloads/` links only four country-level Degree-of-Urbanization workbooks (F01–F04, "Countries and Aggregates"). No city or agglomeration file is linked, and the probed paths (`assets/Download/Urban%20Agglomerations/WUP2025-F03-Urban_Agglomerations.xlsx`, `…/Cities/…`, `assets/Download/WUP2025-F03-…`) all return 404; `main-*.js` on that page 404s too, so the list cannot be read out of the app bundle.
- WUP 2018: `population.un.org/wup/Publications/Files/WUP2018-Report.pdf`, `…/wup2018/Publications/Files/…` and `/wup/Download/` all 404; the GMU mirror serves an identical 1,749-byte soft-404 page for every path; `www.un.org/development/desa/pd/sites/…/wup2018_report.pdf` 403 then 404 with a browser agent.
- Crossref: the 2018 revision has a book DOI (`10.18356/b9e995fe-en` → "World Urbanization Prospects: The 2018 Revision", UN, 2019 ✓). No DOI for the 2025 revision was found on 2026-12-11, so the 2025 evidence is cited by the PDF URL above.
- OWID's copy of the agglomeration series: `ourworldindata.org/grapher/urban-agglomerations-with-populations-above-10k.csv` → `{"status":404}`; `catalog.ourworldindata.org/api/v1/charts` → 404; the raw GitHub dataset path → 404.
- `api.openlibrary.org` was unreachable (curl exit, HTTP 000) during this pass; `openlibrary.org/search.json` works and is what verified the ISBNs below.

### 8.3 Early-modern specialist sources, identifiers re-checked on 2026-12-11
Each row was resolved live; the text after `→` is what the resolver returned, not what was hoped for.

| Claim | Source | Identifier | Resolver result |
| :-- | :-- | :-- | :-- |
| London 1550–1700 ~200,000 | Harding 1990, *London Journal* 15(2):111–128 | `doi:10.1179/ldn.1990.15.2.111` | Crossref → "The Population of London, 1550–1700: a review of the published evidence", Informa, 1990 ✓ |
| London 1580–1650, walls only 110–130k | Finlay 1981, *Population and Metropolis* (CUP) | ISBN 0521225353 | Open Library → "Population and metropolis", Roger Finlay, CUP, 1981 ✓ |
| Ottoman registers undercount | Karpat 1978, *IJMES* | `doi:10.1017/s0020743800000088` | Crossref → "Ottoman Population Records and the Census of 1881/82–1893", CUP, 1978 ✓ |
| Istanbul neighbourhood book counts | Behar 2003 (SUNY via Project MUSE) | `doi:10.1353/book4653` | Crossref → "Neighborhood in Ottoman Istanbul…", 2003 ✓ |
| Istanbul households | Duben & Behar 1992 | `doi:10.2307/1533925` | Crossref → "Istanbul Households-Marriage and Fertility, 1880-1940", JSTOR, 1992 ✓ |
| Cairo 1798 French quarter enumeration | Raymond 1984, *The Great Arab Cities* (NYU) | ISBN 0814773915 | Open Library → André Raymond, New York University Press, 1984 ✓ |
| Cairo/Aleppo 18th-c. networks | Raymond, ch. in *Arab Cities in the Ottoman Period* | `doi:10.4324/9781003556572-7` | Crossref → "Urban Networks and Popular Movements: in Cairo and Aleppo", Routledge, 2024 reissue ✓ |
| Edo commoner + samurai counts (Sekiyama) | Saito, RCESR DP 15-E-003 | `risk.ier.hit-u.ac.jp/Japanese/pdf/dp15-3_rcesr.pdf` | PDF retrieved; figures legible in the extract, not machine-parsed |
| Tokugawa/Qing city systems | Rozman 1974, *Urban Networks in Ch'ing China and Tokugawa Japan* | ISBN 9781400870936 | Open Library → Gilbert Rozman, Princeton UP, first published 1973 ✓ |
| European cities 1500–1800 | de Vries 1984, *European Urbanization 1500–1800* (Methuen) | ISBN 0416362907 | Open Library → Jan de Vries, Methuen, 1984 ✓ |
| the same series as data | Lincoln & de Vries, **europop** CRAN package | `doi:10.32614/cran.package.europop` | Crossref → "europop: Historical Populations of European Cities, 1500-1800", R Foundation, 2017 ✓ (DESCRIPTION states the data are de Vries 1984) |
| European cities 700–2000 | Buringer et al. 2021, *RDJ HSS* | `doi:10.1163/24523666-06010003` | Crossref → "The Population of European Cities from 700 to 2000", IIASA, 2021 ✓ |
| Isfahan's 18th-century collapse | Matthee 2011, *Persia in Crisis* (I.B.Tauris) | ISBN 9781845117450 | Open Library → Rudi Matthee, I.B. Tauris, 2011 ✓ |
| Isfahan 1722, Chardin's >80,000 lost | Foran 1992, *Iranian Studies* | `jstor.org/stable/164299` | stable URL retrieved ✓ (single-source figure, flag as such) |
| Hankou near-miss case | Rowe 1984, *Hankow* (Stanford UP) | ISBN 0804715416 | Open Library → William T. Rowe, Stanford UP, 1984 ✓ — **carries no 1600–1700 population estimate** |
| long-run city series, cross-check | McEvedy & Jones 1978, *Atlas of World Population History* | ISBN 9780140510768 | Open Library → Colin McEvedy, Penguin, 1978 ✓ |
| Mexico City epidemic sequence | McCaa, "The Peopling of Mexico from Origins to Revolution" (draft ch.) | `users.pop.umn.edu/~rmccaa/mxpoprev/cambridg3.htm` | retrieved ✓ for the epidemics; **not** for the 1790 total |
| 1950-era global city sizes, cross-check | Bairoch 1988, *Cities and Economic Development* | ISBN 0226034658 | Open Library → Paul Bairoch, University of Chicago Press, 1988 ✓ |

### 8.4 Rejected in that pass — do not cite- **Tang on Suzhou** (*Modern China*): the DOI in the research brief resolves to another author's article and Crossref's 1994–95 *Modern China* contents contain no Tang article. Unusable.
- **"Mexico City 1790 = 112,916"**: attributed everywhere to the Revillagigedo census but absent from the retrieved McCaa draft. Provisional until Arrom 1985 (Stanford UP) or the census itself is checked.
- **Vågene et al. 2018** (1545 *cocoliztli*, *Salmonella* Paratyphi C, *Nature Ecology & Evolution* 2:552): real per secondary citation; no DOI verified, and the guessed 2023 follow-up DOI returns "Resource not found". Cite without an identifier or not at all.
- **Bakewell on Potosí**: no title verifiable in that pass; the 1611 "160,000" is a topos repeated in secondary literature, not a count.
- **Chandler's China and Islamic mega-figures** (Beijing, Suzhou, Hangzhou, Canton, Istanbul): multiplier-dependent, no verified specialist series, so those bands stay wide and explicitly flagged.
- **Calcutta 1800**: no verifiable count — footnote band only, never a carried estimate in the ten-city selection.
- **Travel/chronicle topoi** already labelled in the pass: Potosí 160k, Isfahan 400–600k, Naples 300–500k, Constantinople 600–700k (Cinucî), Beijing "1M including suburbs" (Ricci-derived), Marco Polo's Hangzhou, the "80,000 slain" at Yangzhou.

## 9. The carriers used for the 1000–2025 CE extension

### 9.1 Identifiers, as recorded in `audit_refs.py`
| Key | What it is | Resolved address |
| :-- | :-- | :-- |
| `wup2018f11a` | UN DESA, WUP 2018 **File 11a**, "The 30 Largest Urban Agglomerations Ranked by Population Size at Each Point in Time, 1950-2035" (POP/DB/WUP/Rev.2018/1/F11a, CC BY 3.0 IGO). The only official agglomeration series that reaches 1950; the per-city definition notes are printed in the file itself. | read from the machine table inside `https://population.un.org/wup/assets/Download/Archive/WUP2018-Excel-files.zip` (fetched 2026-12-11) |
| `wup2025f19` | UN DESA, WUP 2025 **File 19**, "Time Series of the 100 Largest Cities in 2025" (POP/DB/WUP/Rev.2025/F19) — thousands, 1975–2050, DEGURBA cities, with `Land_area_km2` and `Built-up_area_km2` columns. File 18 is the same 100 ranked by year. | `https://population.un.org/wup/assets/Download/Cities/WUP2025-F19-DEGURBA-100_Largest_Cities_in_2025_by_time.xlsx` (fetched 2026-12-11) |
| `chandlerV2` | Chandler 1987 as transcribed in Reba, Reitsma & Seto 2016, table "Chandler Population Data" (class-C built-up). Chandler's own definition, quoted in the paper: "an urban area including suburbs lying outside of the municipal area, and omitting farmland lying within the municipality". | `https://doi.org/10.6084/m9.figshare.2059494`, file at `https://ndownloader.figshare.com/files/5407640` |
| `farr1853` | Farr 1853, *Vital Statistics: A Memorial Volume … of the Registrar-General* (London: Charles and William Blackwell) — prints London "Population enumerated 1851: 2,362,236". | `https://archive.org/download/b20417020/b20417020_djvu.txt` |
| `census1901` | Census of England and Wales 1901, *Summary Tables. Area, Houses and Population* — 4,536,541 for the Administrative County, a county figure and not a built-up one. | `https://archive.org/download/cu31924030462117/` |
| `nycensus1901` | US Census Office, **Bulletin 38 of the Twelfth Census**: Population of New York by Counties and Minor Civil Divisions (1901) — p.19 prints 696,115 (1850) and 3,437,202 (1900) for the city as consolidated in 1898, i.e. the five-borough area retro-applied. | `https://www2.census.gov/library/publications/decennial/1900/bulletins/demographic/38-population-ny.pdf` |
| `dyb1955` | UN *Demographic Yearbook* 1955, cities of 100,000 or more (class A = city proper on each country's own rule). Held to show why it cannot stand in for an agglomeration series. | `https://archive.org/download/united-nations-demographic-yearbook_1955/` |
| `inegi1790` | *Primer Censo de la Nueva España 1790: Censo de Revillagigedo, "Un Censo Condenado"* (INEGI/Sistema de México), the facsimile edition carrying the casta tables. | key in `audit_refs.py`; table 78 is the one cited |
| `xu2018` | Xu, van Leeuwen & van Zanden 2018, "Urbanization in China, ca. 1100-1900", *Frontiers of Economics in China* 13(3):322-368, Table 12. **No DOI is registered**; open-access PDF via the authors' KNAW repository record. | `https://pure.knaw.nl/portal/en/publications/urbanization-in-china-ca-11001900` |
| `cao2022` | Cao, Dong & von Glahn 2022, "Population Change", in Brand/Frank/Takeda eds, *The Cambridge Economic History of China* I (CUP). | `https://doi.org/10.1017/9781108587334.010` |
| `cao2024` | Cao Shuji 2024, *China: A Demographic History* (Brill). | `https://doi.org/10.1163/9789004688933` |
| `yi2019` | Yi 2019, "Istanbul, 15th-19th centuries", *Radovi* 51:117-144. | `https://doi.org/10.17234/RadoviZHP.51.7` |
| `bosker2013` | Bosker, Buringh & van Zanden 2013, "From Baghdad to London", *REStat*. | `https://doi.org/10.1162/rest_a_00284` |
| `blanchet1999` | Blanchet & Biraben 1999, "Essay on the Urban Population of France…", *Population* 54(1). | `https://doi.org/10.3917/popu.p1999.11n1.0188` |
| `lazzari2020` | Lazzari, Colavizza et al. 2020, "A digital infrastructure for six millennia of European urban history", *Scientific Reports*. | `https://doi.org/10.1038/s41598-020-74775-6` |
| `muto2013` | Muto, "Urban Structures and Population", in *A Companion to Napoleonic Naples* (Brill) — the chapter that contests the "largest city of Italy" topos. | `https://doi.org/10.1163/9789004251830_004` |
| `bakewell1984` | Bakewell 1984, *Miners of the Red Mountain* — **publisher corrected in this pass to University of New Mexico Press**, ISBN 0826307698; the source of the 1572 Toledo census and the 1611 Potosí report. | — |
| `saito2015` | Saito & Takashima 2015 (RCESR DP 15-E-003): adds hatamoto, gokenin, stationed and sankin-kōtai retainers to the *Suijinroku* commoner surveys → 1,138,500 for 1721 and 1,076,500 for 1804. | `https://risk.ier.hit-u.ac.jp/Japanese/pdf/dp15-3_rcesr.pdf` |
| `hallCHJ4`, `leupp1992` | Hall (ed.) 1991, *Cambridge History of Japan* IV; Leupp 1992, *Servants, Shophands and Laborers in the Cities of Tokugawa Japan*. Used for the Edo social composition behind the counts, not for totals. | — |

### 9.2 Refused during this extension
- **Mantran's ~700,000 for Istanbul c. 1600** — rejected in favour of Toprak's register-based 300,000–400,000; the larger figure is a topos of the older French synthesis.
- **Any Isfahan figure above 100,000 as a carried estimate** — the traveler counts differ by a factor of four and Matthee keeps the range open, so the city stays outside the ten-city selection and unnumbered.
- **Chandler's 688,000 for Edo** — a full-city count would need the warrior half, which the shogunate never enumerated; Saito & Takashima's reconstruction is used instead.
- **"Mexico City 1790 = 112,916"** — still not asserted (see §8.4); the INEGI facsimile's own table is what is cited.
- **`philbr`, `carroll1966`, `laurissen`, `bull38`** — keys that appeared in earlier drafts and do **not** exist in `audit_refs.py`; nothing cites them.

### 9.3 Left UNVERIFIED — described in the dossiers, never printed as a figure
1801 London 959,310 · Great Kantō earthquake death totals · the 1906 and 1910 San Francisco enumeration prints · 1900 Berlin 1,890,000 · the Paris commune and Seine counts behind the 1900 row · the 1837, 1865 and 1901 Calcutta prints · 1950 Chicago 3,621,000 · 1951 Calcutta 4,400,000 · 2025 Istanbul ~15.5 million · the 25 km²/6.5 km² Edo-zumi area claims for Ming Beijing.
