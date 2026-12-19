# Peer Review: `city_population_by_period_explained.csv`

*Framing note: this file is a historical peer-review record preserved verbatim apart from this note. References to rankings, "Top 10" positions and similar ordering language reflect the project's earlier framing; the current presentation treats ordering as a display convention and studies each city's population density and inferred range on the evidence.*

**Reviewed files:**
- `city_population_by_period_explained.csv` (54 cities × 25 period estimates + 25 note columns)
- Upstream sources checked: `city_population_trajectories.csv` (411 lines), `historical_city_population_timeline.csv` (25 datapoints), `build_audited_csv.py`, and `validate_csv.py`

---

## Overall Verdict

**Substantial progress — this is now a real, research-backed dataset, though still carrying mechanical script artifacts that need cleanup.**

Comparing this against earlier iterations, it would be unfair to dismiss the underlying work: the synthetic `±20%` bands are completely gone, major missing metropolises (**Rome**, **Teotihuacan**, **Tikal**, **Baghdad**, **Fustat**, **Cordoba**, **Kyoto**) are properly integrated, and historical "zombie" plateaus (**Carthage** past 146 BCE / 439 CE, **Xianyang**, **Seleucia**, **Ctesiphon**, **Pataliputra** past 637 CE) have been resolved. However, generating `city_population_by_period_explained.csv` mechanically from `city_population_trajectories.csv` and `timeline.csv` introduced **four concrete classes of error** — including one serious historical regression caused by blind linear interpolation (`Luoyang` at `400 CE`).

---

## What Improved Significantly

1. **Real Scholarly Ranges & Citations**: `city_population_by_period_explained.csv` reflects genuine specialist ranges (e.g., Rome `450,000–1,200,000` spanning Storey 1997 vs. the *annona* consensus; Avaris `28,800–34,600` from Forstner-Müller 2012; Hattusa `10,000–20,000` referencing Seeher 2011; Teotihuacan `60,000–140,000` from Smith et al. 2019; Baghdad `280,000–900,000` from Lassner/Kennedy).
2. **Coherent Trajectory Logic**: Documented collapses and capital shifts are now modeled across time (e.g., Seleucia after `165 CE`, Luoyang after `190/311 CE` and `755 CE`, Pataliputra by `637 CE`, Constantinople contracting in `700–800 CE` before recovering, Chang'an dipping in `100–400 CE` and collapsing after `880–904 CE`).
3. **Clear Wide Matrix Format**: Pairing every `YYYY_BCE/CE` range column with a `YYYY_BCE/CE_note` column makes longitudinal comparison across the 54 tracked cities easy to audit at a glance.

---

## Specific Critiques

### 1. Blind Linear Interpolation Erased a Documented Sack (`Luoyang 400_CE`) and Mislabeled 9 Gap Cells
In `city_population_trajectories.csv` (lines 294–411), unranked gap years are filled via linear interpolation and honestly labeled `basis = interpolated` with `"linear interpolation between dated anchors ...; not a source estimate"`. However, two bugs occur when those cells enter `city_population_by_period_explained.csv`:

- **Historical contradiction on `Luoyang` at `400_CE` (Row 30)**:
  - `city_population_by_period_explained.csv` gives `Luoyang` **`~250000-400000`** at `400_CE` (interpolated linearly between `300 CE` [`200k–300k`] and `500 CE` [`300k–500k`]).
  - Yet `historical_city_population_timeline.csv` (Row 21 `methodology_notes`) explicitly states: **`"Luoyang 90,000 between the 311 CE sack and the Northern Wei refoundation of 493 CE"`** (and Row 30's own `900_CE_note` references the `311 CE` sack!).
  - Linearly interpolating across a documented destruction and abandonment gap produces a phantom peak (`~250k–400k`) right when the city was devastated.
- **Misleading source attribution on all 9 interpolated cells**:
  - In `city_population_by_period_explained.csv`, all 9 interpolated cells (`Memphis 400_BCE`, `Memphis 300_BCE`, `Nippur 2300_BCE`, `Nineveh 1200_BCE`, `Nineveh 1000_BCE`, `Luoyang 200_BCE`, `Luoyang 400_CE`, `Rome 800_CE`, `Teotihuacan 300_CE`) replace `"linear interpolation... not a source estimate"` with **`"estimate taken from the compiled historical urban-population series."`**
  - That label is false—figures like `~66600-149800` (`Luoyang 200_BCE`) or `~11700-23300` (`Nineveh 1200_BCE`) are arithmetic interpolations from `trajectories.csv`, not values from a historical compilation.

### 2. Anchor-Year Anachronisms (`Alexandria` and `Pataliputra` at `400 BCE`, `Constantinople` at `300 CE`)
Several entries place cities into an anchor year **decades before they were founded or became capitals**, using the 100-year window `[start, end]` without flagging a proxy year:
- **Row 39 (`Alexandria`), `400_BCE = 100000-250000`**: Alexandria was founded by Alexander in **331 BCE**—in `400 BCE` only the village of Rhakotis existed. Placing Alexandria at #2 (`200,000`) in the `400 BCE` anchor (`timeline.csv` Row 14 `summary`: `"At the 400 BCE anchor... followed by Alexandria at 200,000"`) is anachronistic by 69 years.
- **Row 38 (`Pataliputra`), `400_BCE = 150000-300000`**: `timeline.csv` Row 14 justifies #1 Pataliputra (`200,000`) via Chandragupta's Mauryan Empire (c. **324–321 BCE**), 75+ years after `400 BCE` (pre-Mauryan Nanda/Shishunaga Pataliputra was growing, not yet the Mauryan imperial apex).
- **Row 47 (`Constantinople`), `300_CE = 300000-400000`**: Constantinople was dedicated in **330 CE** (at `300 CE`, Byzantium was a minor provincial town of ~20,000).
- *Why it happened*: `validate_csv.py` (`WINDOWS`) checks whether a city's lifetime overlaps `[start, end]` (`-331 <= -301`, `330 <= 399`), which lets late-century events pass as if they happened at the `start` anchor (`400 BCE`, `300 CE`).

### 3. Static City Notes Copy-Pasted Across Every Period Create Self-Contradictions
Each city in `city_population_by_period_explained.csv` reuses a single static note across all of its active columns. As a result, many cells cite physical areas or texts from a completely different millennium than the population number next to them:
- **Uruk (Row 2, `1600_BCE`–`1200_BCE`)**: The range is `15000-30000`, yet the note still says `"400 ha x 100-125/ha (Adams 1981); Sandeford's independent model gives 59,441"` (`40k–50k`), contradicting the `15k–30k` figure without noting Kassite-era contraction.
- **Babylon (Row 18, `1800_BCE`–`200_BCE`)**: Every cell repeats `"850-900 ha walled under Nebuchadnezzar II; the Old Babylonian town was far smaller"` without stating the Old/Middle Babylonian area. *(Related upstream bug in `historical_city_population_timeline.csv` Rows 7–8 `urban_area_estimate_km2`: `"5.6 (Babylon: ~56 ha attested..."` — `56 ha` is **0.56 km²**, not `5.6 km²`, a 10× unit conversion error!)*
- **Luoyang (Row 30, `1000_BCE`–`900_CE`)**: Every period across 1,900 years cites `"~200,000 intramural and ~500,000 for greater Luoyang in the Later Han (Bielenstein 1976)"`, even for Western Zhou (`1000 BCE`), Northern Wei (`500 CE`), and Tang (`600–900 CE`).
- **Chang'an (Row 43, `200_BCE`–`900_CE`)**: Every period repeats `"aD 2 register: 246,200 intramural, 682,468 in Jingzhao; Tang outer wall ~84 km2"`, conflating Western Han Chang'an (`200 BCE–1 CE`, ~36 km²) with Sui–Tang Daxing/Chang'an (`~84 km²`, `742 CE` census).
- **Rome (Row 36, `600_BCE`–`900_CE`)**: Every cell from `600 BCE` (`25,000–50,000`) to `900 CE` (`20,000–40,000`) cites the `"13.86 km2 Aurelian area"` (built `271–275 CE`).
- **Nineveh (Row 26, `1400_BCE`, `800_BCE`)**: Repeats `"~750 ha inside the 12 km wall only after Sennacherib (705-690 BCE); provincial before that"` without giving the pre-705 BCE area.
- **Pataliputra (Row 38, `400_BCE`–`300_CE`)**: Repeats `"Xuanzang in 637 CE saw ~1,000 houses in its ruins"` inside its Mauryan/Gupta peak cells.

### 4. Broken Exit-Note Splicing & String-Formatting Bugs
In `city_population_by_period_explained.csv`, exit notes appended to the final non-blank cell show mechanical truncation, missing verbs, and case-conversion bugs:
- **Truncated / meaningless exit text**:
  - Row 8 (`Shuruppak`, `2500_BCE_note`): `"last estimate here because Shuruppak."` (cuts off with no reason).
  - Row 7 (`Memphis`, `1_CE_note`): `"last estimate here because Memphis 60,000."` (stale fragment from `timeline.csv` `unranked` list; does not explain why Memphis drops out of the Top 10 in `100 CE`).
  - Row 2 (`Uruk`, `1200_BCE_note`) & Row 9 (`Nippur`, `1200_BCE_note`): ends abruptly with `"...before the Neo-Babylonia."`
  - Row 4 (`Umma`, `2300_BCE_note`) & Row 5 (`Tell Brak`, `2800_BCE_note`): missing main clause after `because <City> (...)`.
- **Confusing `900_CE` exit notes**: Nine cities active at `900 CE` (`Luoyang`, `Chang'an`, `Kannauj`, `Fustat`, `Guangzhou`, `Constantinople`, `Baghdad`, `Kyoto`, `Cordoba`) say `"last estimate here because No later published estimate appears in the compiled sources."` In reality, `900 CE` is simply the **end of the dataset's scope** (e.g., Cordoba's 10th-century caliphal boom is well documented after 900 CE).
- **Lowercasing artifact**: An automatic first-letter lowercasing pass turned proper nouns/acronyms into `"aD 2"`, `"mardikh IIIB"`, `"olmec"`, `"kanyakubja"`, `"round City"`, `"heian-kyo"`, `"southern Dynasties"`, and `"late Preclassic"`.
- **Multi-city leaks**: Row 23 (`Hattusa`) and Row 25 (`Mycenae`) say `"because Mycenae, Tiryns, Hattusa, Knossos and Zhengzhou all absent after the collapse"`, referencing `Tiryns` which does not appear in `by_period_explained.csv`.

### 5. Remaining `Chandler 1987`-Only Entries & Minor Inconsistencies
- Several Bronze Age / Aegean entries (`Kish`, `Shuruppak`, `Nippur`, `Akkad`, `Shahr-i Sokhta`, `Knossos`, `Mycenae`, `Ur`, `Isin`) still cite `Chandler 1987` as their primary reference in `trajectories.csv` / `timeline.csv`, even where the note explicitly mentions modern excavations (e.g., LMU Munich for `Isin`, Woolley for `Ur`).
- **Missing transition note on `Carthage 1_CE`**: Row 34 (`Carthage`) jumps from `50000-200000` (`200_BCE`) to blank (`1_CE`) to `60000-200000` (`100_CE`) without an in-cell note at `1_CE` explaining the `146 BCE` destruction and `29 BCE` Roman refoundation.

---

## Specific Suggestions for the Next Pass

1. **Fix `Luoyang 400_CE` and Stop Linearly Interpolating Across Documented Sacks**
   - Replace `Luoyang 400_CE = ~250000-400000` with its actual post-`311 CE` sack estimate (`50,000–120,000` / `~90,000` as already stated in `timeline.csv` Row 21).
   - For the remaining 8 interpolated cells, change the note in `city_population_by_period_explained.csv` back to **`"linear interpolation between dated anchors; not a source estimate"`** so interpolated bands are never misrepresented as compilation data.

2. **Make Period Notes Period-Specific (Not One Static City String)**
   - Split multi-era city notes in `audit_values.py` so each phase cites its own morphology and source:
     - **Chang'an**: Western Han (~36 km², *Hanshu* 2 CE `246,200` / `682,468`) vs. Sui–Tang (~84 km², Xiong 2000, `742 CE` register).
     - **Luoyang**: Zhou (`1000–300 BCE`) vs. Later Han (Bielenstein 1976) vs. Northern Wei / Tang (`500–800 CE`).
     - **Babylon**: Old/Middle Babylonian (`~0.56 km²` / `56 ha`—and fix the `5.6` vs. `56 ha` 10× error in `timeline.csv` Rows 7–8!) vs. Neo-Babylonian (`850–900 ha`, Van De Mieroop 1997).
     - **Rome**: Republican Servian scale (`600–200 BCE`) vs. Imperial Aurelian scale (`1–400 CE`) vs. Early Medieval contraction (Wickham 2005).
     - **Carthage**: Punic (`800–200 BCE`, Lancel/Hoyos) vs. Roman Colonia (`100–400 CE`, Wilson) plus an explicit gap note at `1_CE`.

3. **Resolve Anchor-Year vs. Within-Period Proxy Mismatches**
   - Either explicitly mark `Alexandria (400 BCE)` / `Pataliputra (400 BCE)` / `Constantinople (300 CE)` as **within-interval proxies** (e.g., `Proxy: 320 BCE`, `Proxy: 330 CE`) in `summary`, `methodology_notes`, and `by_period_explained.csv`, **or** keep strict `400 BCE` / `300 CE` start-anchor values (meaning Alexandria enters at `300 BCE`, and Constantinople enters at `400 CE`).

4. **Clean Up Exit Notes, Capitalization, and End-of-Series Labels**
   - Fix truncated exit strings (`Shuruppak`, `Memphis`, `Uruk`, `Nippur`, `Umma`, `Tell Brak`).
   - For `900_CE`, replace `"because No later published estimate appears in the compiled sources"` with `"End of dataset timeline (900 CE scope cutoff)"`.
   - Remove the automatic first-character `.lower()` transform so `AD 2`, `Mardikh IIIB`, `Olmec`, `Kanyakubja`, `Round City`, `Heian-kyo`, and `Southern Dynasties` render cleanly.

5. **Replace Remaining `Chandler 1987` Placeholders with Site Reports**
   - Swap in the underlying excavation publications already referenced in the prose (e.g., Hrouda/LMU Munich for `Isin`, Woolley for `Ur`, Gibson for `Nippur`, Salvatori/Tosi for `Shahr-i Sokhta`, Whitelaw for `Knossos`).
