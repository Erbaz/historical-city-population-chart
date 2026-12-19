# Historical city population — research viewer and dataset

A standalone viewer and sourced research dataset for studying inferred population ranges and
urban densities for a working selection of major cities from **3000 BCE to 2025 CE**. Each city
is treated as an isolated study on its own evidence; the ten cities shown at each anchor come
from the researchers' prior understanding of the historical record, and their order at an anchor
is a presentation convention, not a ranking the dataset establishes. The UI is plain HTML, CSS
and JavaScript - no React, Remotion, npm or web server is required.

## Synopsis

- **What it is**: a sourced research dataset of inferred population ranges across 39 anchor years
  from 3000 BCE to 2025 CE - a working ten-city selection at each anchor (379 anchor-range
  entries across 87 cities), 105 city dossiers, 570 long-form trajectory rows and an 87 x 82
  explained period grid.
- **Isolated study**: each dossier follows one city's arc, inferred ranges, area/density
  evidence, uncertainties and sources on that city's own terms. The ten cities per anchor come
  from the researchers' prerequisite knowledge of the record; the repository does not claim to
  establish a definitive top-ten list, and entries are ordered by point estimate at each anchor
  only so the figures are readable. Where a surveyed urban area exists, its density derivation
  is recorded beside the population range.
- **How estimates are built**: every anchor figure carries a point estimate, a published range
  and its primary basis (area x density, text/register, or model), with citations. The 31 anchors
  across 17 cities that carry an earlier published estimate forward are interpolated by a
  year-weighted linear fit between the nearest non-carried anchors, rounded to whole thousands
  and flagged with `~`; rows are ordered on the fitted value as a presentation convention.
- **Give-or-take**: each anchor estimate has one coarse `±` margin taken from the larger side of
  its published range, rounded to the nearest power of ten and capped at half the estimate (a
  capped value uses one significant figure). The exact published range stays beside it in the
  datapoint notes and the period grid.
- **Provenance and sync**: `audit_values.py` is the single source of truth; the builders
  regenerate the CSVs, notes, grids and dossiers, and `validate_csv.py` gates them. The shared
  research data matches the video project's research outputs; the standalone viewer omits the
  video-only `depiction_images`, `spotlight_image` and `spotlight_fact` columns. Technical
  identifiers such as the `rank_i_*` columns retain their original schema names for compatibility;
  they index the presentation order described above.

## View it

Open `index.html` in any browser, or serve the folder with GitHub Pages. Plotly and the
Markdown renderer are vendored under `vendor/`, so the viewer also works offline.

For a reliable local preview, run the included server:

```bash
python serve.py
# then open http://localhost:8000/
```

It serves the folder and also answers `/health` with `200`. Some browser and
dev-tool integrations probe that path when opening a localhost URL; a stock
`python -m http.server` returns 404 for it, which can look like the page itself
is missing. `serve.py` avoids that confusion.

## Interactions

- **Click a legend city** — isolate its line and open its Markdown dossier in the right column.
- **Compare cities** — opens the left column with a searchable checkbox list; check as many
  cities as you want for side-by-side comparison. The search box filters by city or country.
  All 87 lines are visible by default.
- **Click a data point** — pins its range and source note in the card under the chart. The card
  keeps that text until another point is clicked; no tooltip floats over the plot.
- **Show ranges / Hide ranges** — toggle uncertainty bands around the range midpoints.
- **Linear scale** — switch the logarithmic Y axis to linear.

## Project layout

The viewer is split into maintainable source files. Only the two data files are generated;
the markup, styles and logic are edited directly.

| Path | Purpose |
| :-- | :-- |
| `index.html` | Markup and script/style includes |
| `assets/styles.css` | Parchment theme and layout |
| `assets/js/store.js` | Shared selection and open-dossier state with subscribers |
| `assets/js/chart.js` | Plotly traces, layout, responsive sizing, ranges and log toggle |
| `assets/js/compare.js` | Compare column, search/country filter and checkboxes |
| `assets/js/dossier.js` | Markdown dossier column |
| `assets/js/card.js` | Click-pinned detail card |
| `assets/js/toolbar.js` | Top controls and Escape handling |
| `assets/js/main.js` | Entry point that mounts and wires the components |
| `assets/data.js` | **Generated** — `window.CHART_DATA` (anchors + city series) |
| `assets/dossiers.js` | **Generated** — `window.CITY_DOSSIERS` (105 Markdown dossiers) |
| `build_chart_data.py` | Builds the two generated data files from the research artifacts |
| `serve.py` | Local preview server; also answers `/health` |
| `vendor/plotly-2.35.2.min.js` | Vendored charting library |
| `vendor/marked-12.0.2.min.js` | Vendored Markdown renderer |
| `research/city_population_by_period_explained.csv` | One row per city; 39 anchor columns, each with a value and a source note |
| `research/cities/*.md` | 105 city dossiers; `INDEX.md` maps display names to filenames |
| `research/datapoint_XX.md` | 39 anchor-year research notes |
| `research/city_population_trajectories.csv` | Long-form numeric estimates (`range_low`, `range_high`) |
| `research/historical_city_population_timeline.csv` | 39 x 62 anchor snapshot dataset |
| `audit_values.py`, `audit_refs.py`, `city_arcs.py` | The single source-of-truth spec (values, citations, historical arcs) |
| `build_audited_csv.py` | Regenerates the timeline, trajectories, notes, grids and dossiers from the spec |
| `build_by_period.py`, `build_city_notes.py` | Grid and dossier generators called by `build_audited_csv.py` |
| `validate_csv.py` | Integrity gate for all generated artifacts |
| `tests/csv_roundtrip.py` | Byte-identical CSV writer check |
| `src/utils/flags.ts` | Country-flag key map used only by `validate_csv.py` |
| `research/specialist_population_sources.md` | Reference library and provenance |
| `research/research_shopping_list.md` | Outstanding specialist-source leads |
| `research/peer_review_*.md`, `research/gemini_peer_review.md` | Review records |

The files in `assets/js/` are ordinary classic scripts loaded in order. Each one registers a
factory on `window.ChartApp`, and `main.js` mounts them, so the source stays split without a
bundler or npm step and the viewer still works from `file://` as well as GitHub Pages.

## Rebuild

```bash
python build_audited_csv.py        # regenerate every research artifact from the spec
python validate_csv.py             # should print VALIDATION PASSED
python tests/csv_roundtrip.py      # should print ROUND-TRIP OK
python build_chart_data.py         # regenerate assets/data.js and assets/dossiers.js
```

`build_chart_data.py` only reads the research data and rewrites the two generated JS files.
It does not download anything or touch the hand-maintained UI files.

## Data notes

- Values are published ranges parsed to their midpoint; a leading `~` means the anchor is an
  interpolation. Blank cells mean no anchor or interpolated estimate is recorded for that period.
- The basis is urban agglomeration throughout, but the carrier changes: archaeology and
  registers to 1750, Chandler class-C built-up readings for 1800-1900, UN WUP 2018 File 11a
  administrative agglomerations for 1950, and UN WUP 2025 File 19 DEGURBA footprints for
  2000 and 2025. The 1950/2000 definition breaks are described in the cell notes.
- Cities outside an anchor's ten-city selection have their absence explained in the grid note
  and in the dossier.
- Edit the spec, never the generated CSVs, notes or `assets/data.js`; rerun the builders to
  keep prose and numbers in sync.
