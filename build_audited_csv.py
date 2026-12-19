"""Regenerates the audited timeline dataset from one spec (audit_values.py).

Outputs, all written under research/ and derived from the same spec so they cannot disagree:
  * research/historical_city_population_timeline.csv   (one row per anchor x 62 cols, CRLF, QUOTE_MINIMAL)
  * research/city_population_trajectories.csv          (real published ranges, no synthetic bands)
  * research/datapoint_XX.md                           (anchor research note template, < 200 lines)

`build_by_period.py` and `build_city_notes.py` run at the end of main(), so this one command
regenerates every derived file in research/.

Run:  python build_audited_csv.py            (write)
      python build_audited_csv.py --dry      (report only)
"""
import csv
import io
import math
import os
import sys

from audit_refs import CITE, COUNTRY, NAME_FOR_ISO
from audit_values import DP, META, PERIODS, EVENTS, cause_for, exit_note

BASE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.path.join(BASE, "research")
TIMELINE = os.path.join(RESEARCH, "historical_city_population_timeline.csv")
TRAJECTORIES = os.path.join(RESEARCH, "city_population_trajectories.csv")

HEADER = (
    ["start_of_period_BCE", "end_of_period_BCE", "era"]
    + [f"rank_{i}_city" for i in range(1, 11)]
    + [f"rank_{i}_modern_country" for i in range(1, 11)]
    + [f"rank_{i}_population_estimate" for i in range(1, 11)]
    + [f"rank_{i}_give_or_take" for i in range(1, 11)]
    + [f"rank_{i}_citations" for i in range(1, 11)]
    + ["summary", "small_description", "description", "population_estimate_basis",
       "urban_area_estimate_km2", "density_estimate_per_km2", "confidence",
       "methodology_notes", "image_reference_search_terms"]
)

COMMA = lambda n: f"{int(n):,}"
SIGNED = lambda start, era: int(start) if era == "CE" else -int(start)


def _one_sig(value):
    """Round a positive number to one significant figure (half up)."""
    step = 10 ** int(math.floor(math.log10(value)))
    return int(math.floor(value / step + 0.5)) * step


def give_or_take(it):
    """One coarse margin: the larger side of the published range, rounded to the nearest power of ten.

    The range ends are themselves estimates, so an order-of-magnitude figure is as much precision
    as a reader can use; the exact range stays in the row description and in the datapoint's
    Scholarly Range column. The margin is capped at half the estimate so the band never reaches
    below zero, and a capped value takes one significant figure instead (e.g. \u00b140,000).
    """
    margin = max(it["pop"] - it["low"], it["high"] - it["pop"])
    if margin <= 0:
        return "\u00b10"
    margin = 10 ** int(round(math.log10(margin)))
    cap = it["pop"] // 2
    if margin > cap:
        margin = _one_sig(cap)
    return f"\u00b1{COMMA(margin)}"


def refs_text(keys):
    """Join citation keys/urls into one cell; keep cells compact."""
    out = []
    for k in keys:
        out.append(CITE.get(k, k))
    return " ; ".join(out)


def country_name(city):
    iso = COUNTRY.get(city)
    if not iso:
        raise KeyError(f"missing COUNTRY entry for {city!r}")
    return NAME_FOR_ISO[iso]


def signed_label(start, era):
    return f"{start} {era}"


def anchor_label(spec):
    """The '3000 BCE' form used in messages, dossier headings and grid columns."""
    return signed_label(spec["start"], spec["era"])


def period_label(start, end, era):
    return f"{start}\u2013{end} {era}"


def carried_labels(it):
    a, b = it["carried_from"]
    return anchor_label(DP[a - 1]), anchor_label(DP[b - 1])


def carried_basis_text(it):
    a, b = carried_labels(it)
    return (f"Linear interpolation between the dated anchors {a} and {b}, not a source estimate; "
            f"published range at this anchor was {COMMA(it['published_low'])}\u2013{COMMA(it['published_high'])}; "
            f"original basis: {it['basis']}")


def build_row(spec):
    start, end, era = spec["start"], spec["end"], spec["era"]
    items = spec["items"]  # list of dicts: city, pop, low, high, basis, refs
    pops = [it["pop"] for it in items]
    if pops != sorted(pops, reverse=True):
        raise ValueError(f"DP{spec['dp']}: estimates not in descending order")
    if any(p < 10000 for p in pops):
        raise ValueError(f"DP{spec['dp']}: population below the 10,000 threshold")
    names = [it["city"] for it in items]
    if len(names) != len(set(names)):
        raise ValueError(f"DP{spec['dp']}: duplicate city in one row")

    row = [str(start), str(end), era]
    row += [n for n in names] + [""] * (10 - len(names))
    row += [country_name(n) for n in names] + [""] * (10 - len(names))
    row += [str(it["pop"]) for it in items] + [""] * (10 - len(items))
    row += [give_or_take(it) for it in items] + [""] * (10 - len(items))
    row += [refs_text(it["refs"]) for it in items] + [""] * (10 - len(items))

    r1 = items[0]
    summary = (
        f"At the {signed_label(start, era)} anchor {r1['city']} ({country_name(r1['city'])}) "
        f"is estimated at {COMMA(r1['pop'])}, followed by "
        + ", ".join(f"{it['city']} at {COMMA(it['pop'])}" for it in items[1:3])
        + "."
    )
    if spec.get("summary_tail"):
        summary += " " + spec["summary_tail"]
    interp_top = [it["city"] for it in items[:3] if it.get("is_carried")]
    if interp_top:
        subj = interp_top[0] if len(interp_top) == 1 else ", ".join(interp_top[:-1]) + " and " + interp_top[-1]
        summary += (f" {subj} {'is a linear interpolation between neighbouring anchors' if len(interp_top) == 1 else 'are linear interpolations between neighbouring anchors'}, "
                    f"{'not a source estimate' if len(interp_top) == 1 else 'not source estimates'}.")

    ranked = "; ".join(
        f"{i + 1}. {it['city']} ({country_name(it['city'])}) {COMMA(it['pop'])} "
        + (f"({carried_basis_text(it)})" if it.get("is_carried") else
           f"(published range {COMMA(it['low'])}\u2013{COMMA(it['high'])}; {it['basis']})")
        for i, it in enumerate(items)
    )
    description = (
        f"Anchor-year reconstruction for {period_label(start, end, era)}. Inferred estimates in the "
        f"ten-city selection (ordered by point estimate as a presentation convention): {ranked}. "
        + spec.get("description_tail",
                  "Every figure is tied to the specialist source named for that city in the citation columns.")
    )

    notes = [f"Anchor-year values, not continuous dominance across {start}-{end} {era}."]
    if spec.get("entrants"):
        notes.append("New entrants: " + ", ".join(spec["entrants"]) + ".")
    if spec.get("exits"):
        notes.append("Exits: " + ", ".join(spec["exits"]) + ".")
    if spec.get("declines"):
        notes.append("Justified declines: " + "; ".join(spec["declines"]) + ".")
    if spec.get("holds"):
        notes.append("Retroactive re-estimates / holds: " + "; ".join(spec["holds"]) + ".")
    if spec.get("unranked"):
        notes.append("Recorded in the notes but outside this anchor's ten-city selection: "
                     + ", ".join(spec["unranked"]) + ".")
    notes.append(f"Threshold: only cities with a published estimate of at least 10,000 are carried in the "
                 f"ten-city selection; trailing places are left blank rather than padded "
                 f"({len(items)} cities recorded at this anchor).")
    if spec.get("notes_extra"):
        notes.append(spec["notes_extra"])
    carried = [it for it in items if it.get("is_carried")]
    if carried:
        bits = []
        for it in carried:
            a, b = carried_labels(it)
            bits.append(f"{it['city']} {COMMA(it['pop'])} from the {a} and {b} anchors "
                        f"(published range {COMMA(it['published_low'])}\u2013{COMMA(it['published_high'])})")
        notes.append("Interpolated here between neighbouring dated anchors, not source estimates: "
                     + "; ".join(bits) + ".")
    methodology = " ".join(notes)

    area_km2 = r1.get("area")
    if area_km2:
        area = (f"{area_km2} ({r1['city']}: {r1['area_src']})" if r1.get("area_src")
                else f"{area_km2} ({r1['city']})")
        density = (f"{COMMA(round(r1['pop'] / float(area_km2)))} (derived from "
                   f"{COMMA(r1['pop'])} / {area_km2}; {r1.get('dens_note', 'boundary-dependent')})")
    else:
        area = spec["area_note"]
        density = "n/a (no surveyed area for the first-listed estimate at this anchor)"

    search_terms = spec.get("search") or "; ".join(
        f"{it['city']} {country_name(it['city'])} ancient city archaeological site"
        for it in items[:5]
    )

    row += [summary, spec["small_description"], description, spec["basis"], area,
            density, spec["confidence"], methodology, search_terms]
    if len(row) != len(HEADER):
        raise ValueError(f"DP{spec['dp']}: built {len(row)} fields, expected {len(HEADER)}")
    return row


def sentence(text):
    """One clean note sentence: inner whitespace collapsed, capitalised, terminated.

    The spec stores reasons as bare clauses so they can be composed into different cells; this
    is the only place they get sentence case, and it never lowercases a character.
    """
    out = " ".join(str(text).split())
    if not out:
        return ""
    out = out[0].upper() + out[1:]
    return out if out.endswith(".") else out + "."


def trim(text, limit=340):
    """Cut a long note at the last sentence or word boundary that still fits."""
    if len(text) <= limit:
        return text
    head = text[:limit]
    for sep in (". ", "; ", ", ", " "):
        cut = head.rfind(sep)
        if cut > limit * 0.6:
            return head[:cut + (1 if sep != " " else 0)].rstrip() + ("..." if sep == " " else "")
    return head.rstrip() + "..."


def departure_rows():
    """Rows marking where a city leaves the ten-city selection, each carrying its own spec sentence.

    These rows hold no number, which is the point: the wide-matrix builder reads them as the
    explanation for a blank cell, and the interpolator reads them as a hard stop, so a city
    that is documented outside the selection or gone is never smoothed back into existence.
    """
    rows = []
    for a, b in zip(DP, DP[1:]):
        gone = {it["city"]: it["pop"] for it in a["items"]}
        still = {it["city"] for it in b["items"]}
        for city, last in sorted(gone.items()):
            if city in still:
                continue
            got = exit_note(city, b["dp"])
            if got is None:
                raise ValueError(
                    f"DP{b['dp']}: {city} leaves the ten-city selection with no subject-first reason. Add a "
                    f"sentence to exits/declines/holds/unranked/notes_extra that begins with '{city}'.")
            reason = sentence(got[1])
            lead = ("continues outside the ten-city selection here" if got[0] in ("unranked", "holds")
                    else "leaves the ten-city selection here")
            why = cause_for(city, SIGNED(b["start"], b["era"]))
            rows.append([city, country_name(city), str(SIGNED(b["start"], b["era"])), b["era"],
                         str(b["start"]), str(b["dp"]), "", "", "", "exit",
                         trim(f"Last recorded at {last:,} in the {a['start']} {a['era']} anchor; {lead}: {reason}"
                              + (f" What happened: {why}" if why else ""), 700)])
    return rows


def event_rows():
    """Dated in-window figures from the spec, used as real anchors instead of interpolations."""
    rows = []
    for city, evs in EVENTS.items():
        for year, est, low, high, note in evs:
            era = "CE" if year > 0 else "BCE"
            dp = next((s["dp"] for s in DP if SIGNED(s["start"], s["era"]) == year), "")
            rows.append([city, country_name(city), str(year), era, str(abs(year)), str(dp),
                         str(est), str(low), str(high), "event",
                         trim(sentence(f"Dated in-window figure, not an interpolation: {note}"))])
    return rows


def build_trajectories():
    rows = [["city", "modern_country", "year_signed", "era", "year", "datapoint",
             "estimate", "range_low", "range_high", "basis", "note"]]
    for spec in DP:
        for it in spec["items"]:
            years = SIGNED(spec["start"], spec["era"])
            if it.get("is_carried"):
                note = sentence(
                    f"{carried_basis_text(it)}. "
                    f"{CITE.get(it['refs'][0], it['refs'][0]) if it['refs'] else ''}")
                note = trim(note, 520)
            else:
                note = sentence(f"Published range {it['low']}\u2013{it['high']}; basis: {it['basis']}. "
                                f"{CITE.get(it['refs'][0], it['refs'][0]) if it['refs'] else ''}")
                note = trim(note)
            rows.append([it["city"], country_name(it["city"]), str(years), spec["era"],
                         str(spec["start"]), str(spec["dp"]), str(it["pop"]),
                         str(it["low"]), str(it["high"]), "ranked", note])
    rows += event_rows()
    stops = departure_rows()
    rows += stops

    by_city = {}
    for r in rows[1:]:
        by_city.setdefault(r[0], []).append(r)
    # linear interpolation between a city's consecutive dated anchors
    extra = []
    for city, anchors in by_city.items():
        numeric = sorted((r for r in anchors if r[6]), key=lambda r: int(r[2]))
        blocked = sorted(int(r[2]) for r in anchors if not r[6])
        for a, b in zip(numeric, numeric[1:]):
            ya, yb = int(a[2]), int(b[2])
            if any(ya < y < yb for y in blocked):
                continue
            step = 100 if yb > ya else -100
            y = ya + step
            while (y - yb) * step < 0:
                if y == 0:           # no year zero in this calendar
                    y += step
                    continue
                t = (y - ya) / (yb - ya)
                interp = lambda k: int(round(int(a[k]) + (int(b[k]) - int(a[k])) * t, -2))
                era = "BCE" if y < 0 else "CE"
                why = (f"Linear interpolation between the dated anchors {a[4]} {a[3]} and {b[4]} {b[3]}; "
                       "not a source estimate, and no published figure exists at this year")
                extra.append([city, a[1], str(y), era, str(abs(y)), "", str(interp(6)),
                              str(interp(7)), str(interp(8)), "interpolated", sentence(why)])
                y += step
    rows += sorted(extra, key=lambda r: (r[0], int(r[2])))
    return rows


MD_TEMPLATE = """# Datapoint {dp:02d} \u2014 {period}

**Anchor Year:** {anchor} (Proxy: {proxy}) | **Confidence:** {confidence}
**First-listed estimate:** {r1} ({r1c}) \u2014 {r1p} | **Area / Density:** {area} km² / {dens} per km²
**Headline:** {headline}
**On-screen card:** {small}

## Inferred Estimates at This Anchor

| Order | City | Country | Estimate | Give or take | Scholarly Range | Primary Basis (Area/Text/Model) |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- |
{table}

## Evidence by City

{evidence}

## Cross-Period Trajectory & Reconciliation

- **Rises / New Entrants**: {entrants}
- **Justified Declines / Exits**: {declines}
- **Retroactive Re-estimates / Holds**: {holds}
- **Outside the Ten-City Selection**: {unranked}

## Row-level basis (CSV `population_estimate_basis`)

{basis}

## Sources

{sources}

## Validation
- [x] No Wikipedia/blog-only claims; specialist citations per city.
- [x] Every decline justified by a dated event or reconciled across the series.
- [x] Canonical city names, no aliases duplicated in one row.
- [x] CSV order, prose and this note generated from the same spec.
- [x] File length < 200 lines.
"""


def build_markdown(spec):
    items = spec["items"]
    r1 = items[0]

    def table_range(it):
        if it.get("is_carried"):
            return (f"~{COMMA(it['low'])}\u2013{COMMA(it['high'])} "
                    f"(published {COMMA(it['published_low'])}\u2013{COMMA(it['published_high'])})")
        return f"{COMMA(it['low'])}\u2013{COMMA(it['high'])}"

    table = "\n".join(
        f"| {i + 1} | {it['city']} | {country_name(it['city'])} | "
        f"{'~' if it.get('is_carried') else ''}{COMMA(it['pop'])} | "
        f"{give_or_take(it)} | "
        f"{table_range(it)} | {it['basis']} |"
        for i, it in enumerate(items)
    )
    evidence = "\n".join(
        f"- **{i + 1}. {it['city']} ({country_name(it['city'])}) \u2014 "
        f"{'~' if it.get('is_carried') else ''}{COMMA(it['pop'])}**: "
        f"{it.get('why', it['basis'])}"
        + (f" {carried_basis_text(it)}." if it.get("is_carried") else "")
        + f" Sources: {refs_text(it['refs'])}"
        for i, it in enumerate(items)
    )
    srcs = []
    for it in items:
        for k in it["refs"]:
            v = CITE.get(k, k)
            if v not in srcs:
                srcs.append(v)
    join = lambda lst: "; ".join(lst) if lst else "none"
    return MD_TEMPLATE.format(
        dp=spec["dp"],
        period=period_label(spec["start"], spec["end"], spec["era"]),
        anchor=signed_label(spec["start"], spec["era"]),
        proxy=spec.get("proxy", "None"),
        confidence=spec["confidence"],
        r1=r1["city"], r1c=country_name(r1["city"]), r1p=COMMA(r1["pop"]),
        area=r1.get("area") or spec.get("area_note", "not established"),
        dens=(COMMA(round(r1["pop"] / float(r1["area"]))) if r1.get("area") else "not established"),
        headline=spec["headline"],
        small=spec["small_description"],
        basis=spec["basis"],
        table=table, evidence=evidence,
        entrants=join(spec.get("entrants", [])),
        declines=join(spec.get("declines", [])) + "." if spec.get("declines") else
                 "none \u2014 no city falls without a dated event in this row",
        holds=join(spec.get("holds", [])) or "all values re-derived from one coherent area/density or fiscal method",
        unranked=join(spec.get("unranked", [])) or "none",
        sources="\n".join(f"- {s}" for s in srcs),
    )


def write_csv(path, rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\r\n", quoting=csv.QUOTE_MINIMAL).writerows(rows)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(buf.getvalue())


COMPILATIONS = {"chandler1987", "reba2016", "modelski2003"}


def check_citations():
    """No city carried at an anchor may rest on the compilations alone: each needs one specialist source."""
    for city, d in sorted(META.items()):
        ranked = any(city in {it["city"] for it in s["items"]} for s in DP)
        if ranked and all(r in COMPILATIONS for r in d["refs"]):
            raise SystemExit(f"{city}: cited only to compilation indexes {d['refs']}")


def main():
    dry = "--dry" in sys.argv
    if [s["dp"] for s in DP] != list(range(1, len(DP) + 1)):
        raise SystemExit(f"spec dp numbers must run 1..{len(DP)} with no gaps or repeats")
    years = [SIGNED(s["start"], s["era"]) for s in DP]
    if years != sorted(years):
        back = next(f"{DP[j]['start']} {DP[j]['era']}" for j in range(1, len(DP)) if years[j] < years[j - 1])
        raise SystemExit(f"spec anchors are out of time order at {back}")
    check_citations()
    rows = [HEADER] + [build_row(s) for s in DP]
    traj = build_trajectories()
    for spec, row in zip(DP, rows[1:]):
        if spec["start"] != int(PERIODS[spec["dp"] - 1][0]):
            raise SystemExit(f"DP{spec['dp']} start mismatch with period list")
    if dry:
        for spec in DP:
            md = build_markdown(spec)
            print(f"DP{spec['dp']:02d} {spec['start']}{spec['era'][:1]}: "
                  f"{len(spec['items'])} cities, md {len(md.splitlines())} lines")
        print(f"rows={len(rows)-1} cols={len(rows[0])} trajectory_rows={len(traj)-1}")
        import build_by_period
        explained, fills = build_by_period.build()
        print(f"period grid={len(explained)-1}x{len(explained[0])} fills={fills}")
        return
    os.makedirs(RESEARCH, exist_ok=True)
    write_csv(TIMELINE, rows)
    write_csv(TRAJECTORIES, traj)
    for spec in DP:
        md = build_markdown(spec)
        lines = len(md.splitlines())
        if lines >= 200:
            raise SystemExit(f"datapoint_{spec['dp']:02d}.md is {lines} lines (limit 200)")
        with open(os.path.join(RESEARCH, f"datapoint_{spec['dp']:02d}.md"), "w",
                  encoding="utf-8", newline="\n") as fh:
            fh.write(md)
    import build_by_period
    build_by_period.main()
    import build_city_notes
    build_city_notes.main()
    print(f"wrote {os.path.basename(TIMELINE)} ({len(rows)-1}x{len(rows[0])}), "
          f"{os.path.basename(TRAJECTORIES)} ({len(traj)-1} rows), "
          f"{len(DP)} research notes")


if __name__ == "__main__":
    main()
