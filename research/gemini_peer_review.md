# Gemini Peer Review: Historical City Population Timeline

*Framing note: this file is a historical peer-review record preserved verbatim apart from this note. References to rankings, "Top 10" positions and similar ordering language reflect the project's earlier framing; the current presentation treats ordering as a display convention and studies each city's population density and inferred range on the evidence.*

**Reviewed artifacts:**
- `historical_city_population_timeline.csv` (25 datapoints: `3000 BCE` – `900 CE`)
- `_final_audit.py`
- `research/datapoint_01.md` (representative generated note)

---

## Executive Verdict

The dataset has a strong core concept and transparent intent (`>= 10,000` inclusion floor, anchor-year framing, sensitivity checks), **but it is currently not publication-ready from `1200 BCE` through `900 CE`**. An automated `"HOLISTIC REVISION"` / carry-forward pass altered the numeric columns (`rank_1..10_city`, `rank_1..10_population_estimate`) without updating the narrative columns (`summary`, `description`), without checking whether cities were actually destroyed or abandoned, and without consulting specialist historical, archaeological, or demographic scholarship beyond Chandler (1987) and Modelski (2003).

---

## Specific Critiques

### 1. Severe Contradictions Between Numeric Columns and Narrative Prose
Post-hoc scripts edited the ranked numbers while leaving `summary`, `small_description`, and `description` describing completely different rankings:
- **Rows 17–21 (`1 CE – 499 CE`)**: Every narrative column states **Rome** is Rank 1 at `800,000–1,200,000`, yet **Rome does not appear anywhere in `rank_1..10_city`** for five consecutive centuries. Instead, Rome is relegated to `methodology_notes` as `"Continuing but unranked: Rome 100000"` (a leftover `300 BCE` value), while `Carthage` holds Rank 1 (`1 CE`) or Rank 2 (`100–400 CE`) at `500,000`.
- **Row 16 (`200–1 BCE`)**: `summary` says `"Alexandria peaks at ~600,000 in 200 BCE"`, while the numeric columns place **Carthage** at #1 (`500,000`) and **Alexandria** at #5 (`300,000`).
- **Row 13 (`600–401 BCE`)**: `summary` says `"Babylon reaches ~200,000"`, while the numeric columns put `Xiadu` (`100,000`) and `Linzi` (`100,000`) ahead of `Babylon` (`80,000`).
- **Row 14 (`400–301 BCE`)**: `description` cites `Xiadu 320,000` and `Babylon 150,000–200,000`, yet numeric columns drop `Xiadu` to #8 (`100,000`) and omit `Babylon` from the top 10 entirely (`80,000` in notes).
- **Rows 10–12 (`1200–601 BCE`)**: Numeric values for Thebes (`80,000`), Babylon (`80,000`), Memphis (`32,000`), and Haojing (`100,000`) directly contradict the figures quoted in `summary` and `description` (`120,000`, `100,000`, `35,000`, `125,000`).
- **Row 8 (`1600–1401 BCE`)**: Ranks 8–10 are blank (`7` cities listed), yet `description` still reads `"Only five settlements... Ranks 6-10 are blank"` from before Babylon and Thebes were carried forward.

### 2. Implausible Multi-Century "Zombie Cities" from Blind Carry-Forwards
Applying a mechanical "no-unexplained-decline" carry-forward froze cities long after documented destruction, conquest, or abandonment:
- **Carthage** is held at `500,000` from `300 BCE` through `800 CE` and `300,000` in `900 CE` — surviving both Rome's total destruction of Punic Carthage in **146 BCE** and the Umayyad/Arab conquest in **698 CE** (even though `methodology_notes` itself cites `698 CE` as Carthage's end!).
- **Xianyang** (burned by Xiang Yu in **206 BCE** and replaced by nearby Han Chang'an) is carried forward at `300,000` for **1,100+ years** (`200 BCE` through `900 CE`).
- **Ctesiphon** is carried forward at `250,000` through `900 CE`, well after its abandonment following the Muslim conquest and the founding of **Baghdad** (762 CE).
- **Rhodes** (`200,000`, `300 BCE–400 CE`) and **Seleucia** (`200,000`, `200 BCE–500 CE`) stay frozen centuries after the 226 BCE earthquake, Roman/Parthian shifts, and Avidius Cassius's sack of Seleucia (165 CE).

### 3. Duplicate City Entities Under Variant Names
- **Pataliputra + Patna simultaneously (Rows 23–26, `600–999 CE`)**: `Pataliputra` (`500,000`) and `Patna` (`300,000`) are ranked as **two separate cities in the same Top 10** for four consecutive centuries. They are the same city, and archaeological/textual evidence (e.g., Xuanzang, c. 637 CE) shows Pataliputra was largely in ruins by this period.
- **Name splits across rows**: `Kosambi` (Row 13) vs. `Kaushambi` (Rows 14–15); `Nagar (Tell Leilan)` (Row 2) vs. `Tell Leilan` (Row 5); `Shahr-e Sukhteh` (Row 2) vs. `Shahr-i Sokhta` (Row 5); `Lagash` (Rows 2, 4, 6, 7) vs. `Girsu` (Row 5) treated inconsistently as either the same complex or distinct entries.

### 4. Over-Reliance on Two Compilations & Zero Area/Density Data After 2500 BCE
- From **Row 10 (`1200 BCE`) through Row 26 (`900 CE`)**, virtually every `rank_*_citations` cell lists **only** `https://doi.org/10.1038/sdata.2016.34` (Reba et al. 2016, a digitization of Chandler 1987 and Modelski 2003).
- Specialist historians, historical demographers, and archaeologists are absent for well-studied periods:
  - **Rome**: No Morley, Storey, Scheidel, Lo Cascio, Hopkins, or Bowman & Wilson (grain *annona*, *Regionaries*, intramural density).
  - **Han/Tang China**: No Bielenstein, Ge Jianxiong, Victor Xiong (Tang Chang'an ~84 km² walled plan), or *Hanshu* / *Hou Hanshu* / *Xin Tangshu* household registers.
  - **South Asia**: No Erdosy, Chakrabarti, or Allchin on Gangetic urbanization (`Pataliputra`, `Kaushambi`).
  - **Mesoamerica**: Major Classic-era metropolises like **Teotihuacan** (c. `100,000–150,000+` across ~20 km² in `200–550 CE`, Millon / Cowgill / Robertson) are completely missing, while `El Mirador` appears only once in `1 CE`.
  - **Islamic World**: No Lassner, Kennedy, or Bulliet for Baghdad, Cordoba, or Fustat.
- **Missing physical metrics**: `urban_area_estimate_km2` and `density_estimate_per_km2` are `"Not established..."` / `"n/a"` for **23 consecutive rows** (Rows 4–26), even where walled/built-up areas are standard textbook archaeology.

### 5. Unjustified Drops Patched Post-Hoc Instead of Re-Estimated
- In Rows 4–7 (`2500–1601 BCE`), switching between Modelski's 1997 and 2003 tables caused sharp drops (e.g., Kish `40,000 -> 25,000 -> 10,000`, Umma `20,000 -> 10,000 -> 20,000`, Lagash `60,000 -> 30,000 -> 10,000`) with no historical cause.
- Rather than reconciling the underlying method (area × consistent density) across all affected rows, `methodology_notes` mixes contradictory revision logs (e.g., Row 4 states both `"Kish is restored at 25,000"` and `"Kish is held at 40,000"` in the same paragraph).

### 6. Template Boilerplate in `research/*.md` and `_final_audit.py`
- `_final_audit.py` generates `datapoint_01.md`..`datapoint_25.md` from a static 1-line `CITY` lookup dictionary and repetitive phrasing (`"enters this ranking at X"`, `"held at X after reconciliation of an unexplained fall"`). It does not surface scholarly ranges, site area/density, or period-specific evidence, and leaves `research/*.md` disconnected from real academic verification.
- Minor hygiene bug: several `web.archive.org` URLs in Rows 2–8 are malformed (`https:/faculty.washington.edu/...` with one slash instead of two).

---

## Specific Suggestions to Fix the Dataset & Workflow

1. **Re-build `1200 BCE – 900 CE` (Rows 10–26) from Specialist Literature First**
   - Treat Reba et al. (2016) / Chandler / Modelski as a **candidate list only**.
   - For every city in Rows 10–26, establish population from peer-reviewed historians, historical demographers, and archaeologists (e.g., Storey / Scheidel / Morley for Rome; Bielenstein / Xiong for Chang'an and Luoyang; Cowgill / Millon for Teotihuacan; Lassner / Kennedy for Baghdad; Erdosy / Allchin for Pataliputra/Kaushambi).
   - Fill `urban_area_estimate_km2` and `density_estimate_per_km2` for Rank 1 (and in `datapoint_XX.md` tables) whenever archaeological survey areas exist.

2. **Enforce a Longitudinal Trajectory Audit Per City**
   - Before finalizing the CSV, pivot the dataset **by city across all 25 periods** (`3000 BCE -> 900 CE`) and inspect each city's time series:
     - Every **decline or exit** must cite a dated historical/archaeological cause (conquest, sack, capital relocation, hydrological shift, collapse, survey contraction).
     - If no cause exists and the dip was caused by switching models/compilations, **re-estimate the entire city series retroactively** using one coherent density/area or fiscal methodology—never patch a single cell with a blind carry-forward.

3. **Run an Entity-Canonicalization Pass**
   - Standardize one canonical name per city across all rows (`Kaushambi`, `Tell Leilan`, `Shahr-i Sokhta`, `Pataliputra (Patna)`), and explicitly decide whether `Lagash` and `Girsu` are tracked as one urban complex (`Lagash-Girsu`) or separate settlements.
   - Remove `Pataliputra`/`Patna` double-counting in Rows 23–26 and retire `Carthage` (post-146 BCE Punic destruction, only re-entering at Roman Colonia scale if justified), `Xianyang` (post-206 BCE), and `Ctesiphon` (post-762 CE).

4. **Add an Automated CSV–Prose & Citation Integrity Check**
   - Replace `_final_audit.py`'s blind generation with a validator script that **fails** if:
     - `rank_1_city` or `rank_1_population_estimate` disagrees with `summary` or `description`.
     - The same city appears twice in one row (including known alias pairs).
     - Any city drops `>20%` between consecutive rows without a cited historical event or a logged retroactive re-estimation.
     - Malformed URLs (`https:/` instead of `https://`) exist.

5. **Upgrade `research/datapoint_XX.md` Files Using the New `researcher` Skill**
   - Keep each file `< 200` lines, but include a **Top 10 Ranking table** (`Estimate`, `Scholarly Range`, `Primary Basis`), specialist citations per rank, and a **Cross-Period Trajectory & Reconciliation** section explaining every rise, justified decline, and retroactive re-estimate.
