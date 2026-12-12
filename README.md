# Historical city population — interactive chart

A standalone, self-contained viewer of estimated populations for the world's largest
cities from **3000 BCE to 2025 CE**. No React, Remotion, npm or web server is required.

## View it

Open `city_population_chart.html` in any browser. Plotly and the Markdown renderer are
embedded in the file, so it works offline and can also be served directly from GitHub Pages.

## Interactions

- **Click a legend city** — isolate its line and open its Markdown dossier in the right column.
- **Compare cities** — opens the left column with a searchable checkbox list; check as many
  cities as you want for side-by-side comparison. All 87 lines are visible by default.
- **Click a data point** — pins its range and source note in the card under the chart. The card
  keeps that text until another point is clicked; no tooltip floats over the plot.
- **Show ranges / Hide ranges** — toggle uncertainty bands around the range midpoints.
- **Linear scale** — switch the logarithmic Y axis to linear.

## Files

| Path | Purpose |
| :-- | :-- |
| `city_population_chart.html` | Generated, self-contained viewer (committed so it can be opened directly) |
| `build_population_chart.py` | Builds the HTML from the grid and the city dossiers |
| `research/city_population_by_period_explained.csv` | One row per city; 39 anchor columns, each with a value and a source note |
| `research/cities/*.md` | 105 city dossiers; `INDEX.md` maps display names to filenames |
| `research/datapoint_XX.md` | 39 anchor-year research notes |
| `research/city_population_trajectories.csv` | Long-form numeric estimates (`range_low`, `range_high`) |
| `research/historical_city_population_timeline.csv` | 39 x 52 ranked snapshot table |
| `audit_values.py`, `audit_refs.py`, `city_arcs.py` | The single source-of-truth spec (values, citations, historical arcs) |
| `build_audited_csv.py` | Regenerates the timeline, trajectories, notes, grids and dossiers from the spec |
| `build_by_period.py`, `build_city_notes.py` | Grid and dossier generators called by `build_audited_csv.py` |
| `validate_csv.py` | Integrity gate for all generated artifacts |
| `tests/csv_roundtrip.py` | Byte-identical CSV writer check |
| `src/utils/flags.ts` | Country-flag key map used only by `validate_csv.py` |
| `research/specialist_population_sources.md` | Reference library and provenance |
| `research/research_shopping_list.md` | Outstanding specialist-source leads |
| `research/peer_review_*.md`, `research/gemini_peer_review.md` | Review records |

## Rebuild

```bash
python build_audited_csv.py        # regenerate every research artifact from the spec
python validate_csv.py             # should print VALIDATION PASSED
python tests/csv_roundtrip.py      # should print ROUND-TRIP OK
python build_population_chart.py   # regenerate the HTML viewer
```

`build_population_chart.py` downloads Plotly and `marked` on build and inlines them into the
HTML. If a download fails it falls back to CDN script tags, so the regenerated file still
works online.

## Data notes

- Values are published ranges parsed to their midpoint; a leading `~` means the anchor is an
  interpolation. Blank cells mean no ranked or interpolated estimate exists for that period.
- The basis is urban agglomeration throughout, but the carrier changes: archaeology and
  registers to 1750, Chandler class-C built-up readings for 1800-1900, UN WUP 2018 File 11a
  administrative agglomerations for 1950, and UN WUP 2025 File 19 DEGURBA footprints for
  2000 and 2025. The 1950/2000 definition breaks are described in the cell notes.
- Cities that leave the ten have their departure explained in the grid note and in the dossier.
- Edit the spec, never the generated CSVs or notes; rerun the builders to keep prose and
  numbers in sync.
