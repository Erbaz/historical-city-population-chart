"""Regenerates the per-city research folder: research/cities/<City>.md plus INDEX.md

Every city that carries data in the spec - those with an anchor figure and those surveyed only in the
notes around the figures - gets a file with the same five parts:

  * the ledger line: country, anchor span, peak band, and the anchors where the city carries the
    highest inferred estimate in the ten-city selection
  * the arc: a written historical narrative from city_arcs.ARCS
  * the anchor-by-anchor record, one line per column that carries a figure, whose evidence prose is
    taken verbatim from build_by_period.city_cells(), i.e. from the explained grid itself; consecutive
    anchors that repeat the same band and evidence are folded into one line
  * the material changes: every recorded rise, fall and gap, with the cause sentence attached
  * the sources: every reference the city's rows and the spec cite, resolved through audit_refs

INDEX.md collects the same ledger lines for the whole roster. Because the dossiers come from the
same `city_cells()` call that writes the grid, a dossier and the CSV cannot drift, and `drift()`
counts the causes per city to prove none went missing; `validate_csv.py` runs it on every check.
The arc text is the one part written by hand, so the builder refuses to run while a city has none.

Run:  python build_city_notes.py          (write)
      python build_city_notes.py --check  (fail if on disk != regenerable)
"""
import os
import re
import sys

from audit_refs import CITE
from audit_values import DP, META
from build_audited_csv import RESEARCH, SIGNED, anchor_label, country_name
from build_by_period import RANKED, city_cells, cities, interpolated_index
from city_arcs import ARCS

CITIES_DIR = os.path.join(RESEARCH, "cities")
LIMIT = 200
COMMA = lambda n: f"{int(n):,}"
SPLIT = " What happened: "


def label(spec):
    return anchor_label(spec)


def slug(city):
    out = re.sub(r"\s*\((?:[^)]*)\)\s*", "", city).strip()
    out = re.sub(r"[^A-Za-z0-9]+", "-", out).strip("-")
    return out[0].upper() + out[1:]


def unranked_as(city):
    """Where the spec names the city in the notes beside the figures."""
    out = []
    for spec in DP:
        for entry in spec.get("unranked", []):
            if entry.split(" (")[0].strip() == city.split(" (")[0].strip():
                out.append((label(spec), entry))
    return out


def stats(city, cells):
    """Span, peak, first-listed anchors and gaps, from the same cells the grid publishes."""
    anchors = [(DP[j], v) for j, (v, _) in enumerate(cells)
               if v and (not v.startswith("~") or city in RANKED[DP[j]["dp"]])]
    ranked = [(spec, v) for spec, v in anchors if city in RANKED[spec["dp"]]]
    proxy = [spec for spec, v in anchors if city not in RANKED[spec["dp"]]]
    out = {"ranked": ranked, "proxy": len(proxy), "never": not ranked, "rank1": [],
           "low": 0, "high": 0, "peak": "", "exits": [], "first": "", "last": ""}
    if not ranked:
        return out
    out["first"], out["last"] = label(ranked[0][0]), label(ranked[-1][0])
    out["low"], out["high"], where = max(
        [(int(v.lstrip("~").split("-")[0]), int(v.lstrip("~").split("-")[1]), spec) for spec, v in ranked],
        key=lambda x: (x[0], x[1]))
    out["peak"] = label(where)
    out["rank1"] = [label(s) for s, _ in ranked if s["items"][0]["city"] == city]
    out["exits"] = [label(DP[j]) for j, (v, _) in enumerate(cells) if not v and j and cells[j - 1][0]]
    return out


def ledger(city, st):
    """The bold header lines under a dossier title."""
    if st["never"]:
        return [f"**Anchors** none of the {len(DP)} carries a published estimate for this city; it is "
                f"named in the notes around the figures."]
    lines = [f"**Anchors** {len(st['ranked'])} of {len(DP)}, {st['first']} to {st['last']}"
             + (f"; {st['proxy']} further dated figures" if st["proxy"] else ""),
             f"**Peak band** {COMMA(st['low'])}-{COMMA(st['high'])} at {st['peak']}"]
    if st["rank1"]:
        lines.append("**Highest inferred estimate in selection at** " + ", ".join(st["rank1"]))
    return lines


def block(city, spec, value, note, rank_of):
    """One line for one anchored figure: band, evidence, cause if it has one."""
    lo, hi = value.lstrip("~").split("-")
    band = f"{COMMA(lo)}-{COMMA(hi)}"
    if city in RANKED[spec["dp"]]:
        head = band
    elif value.startswith("~"):
        head = f"interpolated figure, {band}"
    else:
        head = f"dated in-window figure, not an anchor, {band}"
    ev, cause = note.split(SPLIT, 1) if SPLIT in note else (note, None)
    text = f"{head}. {ev.strip()}".rstrip()
    if cause:
        text += f"{SPLIT}{cause.strip()}"
    return text, cause


def anchor_lines(city, cells, rank_of):
    """The anchor-by-anchor section: one line per figure, identical consecutive figures merged.

    A city carried at forty anchors needs this section compact to stay under the line limit, and a
    run of anchors carrying the same band and evidence says nothing new after the first one.
    Causes are keyed to a year, so a cell that carries one is never folded into the line above it.
    """
    out = []
    for j, (value, note) in enumerate(cells):
        if not value:
            continue
        text, cause = block(city, DP[j], value, note, rank_of)
        if out and not cause and out[-1][0] == text:
            out[-1][1].append(label(DP[j]))
            continue
        out.append((text, [label(DP[j])]))
    return [f"- **{', '.join(labels)}** - {text}" for text, labels in out]


def turns(city, cells):
    """Recorded rises, falls and gaps, each with the cause the grid carries."""
    out = []

    def band(v):
        lo, hi = v.lstrip("~").split("-")
        return f"{COMMA(lo)} to {COMMA(hi)}"

    for j, (value, note) in enumerate(cells):
        if not j or SPLIT not in note:
            continue
        prev = cells[j - 1][0]
        cause = note.split(SPLIT, 1)[1].strip()
        what = ("figure ends" if not value else
                "figure begins" if not prev else
                "falls" if int(value.lstrip("~").split("-")[0]) < int(prev.lstrip("~").split("-")[0])
                else "rises")
        out.append(f"- **{label(DP[j])}, {what}** "
                   f"({'-' if not prev else band(prev)}"
                   f" -> {band(value) if value else 'no figure'}): {cause}")
    return out


def sources(city):
    keys = list(dict.fromkeys(META.get(city, {}).get("refs", [])))
    for spec in DP:
        for it in spec["items"]:
            if it["city"] == city:
                keys += [k for k in it["refs"] if k not in keys]
    return [CITE.get(k, k) for k in keys]


def build_note(city, cells, st):
    rank_of = {s["dp"]: {it["city"]: i + 1 for i, it in enumerate(s["items"])} for s in DP}
    lines = ledger(city, st)
    basis = META.get(city, {}).get("basis") or ""
    head = [f"# {city} ({country_name(city)})", "", "\n".join(lines)]
    if basis:
        head.append(f"**How the estimate is made** {basis}")
    out = head + ["", "## The arc", "", ARCS[city].strip(), ""]
    if any(v for v, _ in cells):
        out += ["## Anchor by anchor", ""] + anchor_lines(city, cells, rank_of) + [""]
    outside = [(DP[j], note) for j, (value, note) in enumerate(cells)
               if not value and note and not note.startswith("No estimate yet")]
    if outside:
        out += ["## Columns without a figure", ""]
        for spec, note in outside:
            out.append(f"- **{label(spec)}** - {note.strip()}")
        out.append("")
    ms = turns(city, cells)
    if ms:
        out += ["## Material changes", ""] + ms + [""]
    un = unranked_as(city)
    if un:
        out += [f"## Named in the anchor notes ({len(un)})", ""]
        out += [f"- **{lab}** - {entry}" for lab, entry in un] + [""]
    out += ["## Sources", ""] + [f"- {s}" for s in sources(city)] + [""]
    return "\n".join(out)


def roster():
    """Cities with an anchor figure first (appearance order), then those surveyed in the notes."""
    return cities() + sorted(set(META) - set(cities()))


def notes():
    """Every dossier plus the index that lists them, keyed by the path they will be written to."""
    interp = interpolated_index()
    out, rows = {}, []
    for city in roster():
        cells = city_cells(city, interp)
        st = stats(city, cells)
        out[os.path.join(CITIES_DIR, slug(city) + ".md")] = build_note(city, cells, st)
        rows.append((city, st))
    out[os.path.join(CITIES_DIR, "INDEX.md")] = index(rows)
    return out


def index(rows):
    """research/cities/INDEX.md: the roster with its span, peak band and sources."""
    ranked = [(c, st) for c, st in rows if not st["never"]]
    rest = [(c, st) for c, st in rows if st["never"]]
    out = [f"# City dossiers ({len(rows)})", "",
           "One file per city in `audit_values.py`: the arc, the anchor-by-anchor record, the"
           " columns without a figure and why, and the sources. Written by `build_city_notes.py`, so the"
           " figures and prose are the ones in the CSV, not a paraphrase of them.", "",
           "## Cities with an anchor estimate", "",
           "| city | country | anchors | span | peak band |", "| :-- | :-- | --: |"
           " :-- | :-- |"]
    for city, st in ranked:
        out.append(f"| [{city}]({slug(city)}.md) | {country_name(city)} | {len(st['ranked'])} "
                   f"| {st['first']} - {st['last']} | {COMMA(st['low'])}-{COMMA(st['high'])} at"
                   f" {st['peak']} |")
    out += ["", "## Surveyed without an anchor estimate", ""]
    for city, st in rest:
        mentions = len(unranked_as(city))
        how = (f"named in the anchor notes at {mentions} anchor{'s' if mentions != 1 else ''}" if mentions else
               "kept in the reference material only, with no anchor estimate to place")
        out.append(f"- [{city}]({slug(city)}.md) ({country_name(city)}) - {how}; the dossier says what"
                   " the sources do and do not establish")
    out += ["", "Datapoint notes: `research/datapoint_XX.md`. Grids: the CSVs beside this"
            " folder. Reference library: `../specialist_population_sources.md` and"
            " `../research_shopping_list.md`.", ""]
    return "\n".join(out)


def drift():
    """(files, problems): what is regenerable, and everything that says it is not honest yet.

    The dossier count, the per-city cause count and the line limit are all checked here so the
    same rules apply whether the files are being written or merely audited.
    """
    files = notes()
    interp = interpolated_index()
    problems = []
    for city in roster():
        path = os.path.join(CITIES_DIR, slug(city) + ".md")
        want = sum(1 for _, n in city_cells(city, interp) if SPLIT in n)
        got = files[path].count("What happened: ")
        if got != want:
            problems.append(f"{slug(city)}.md carries {got} of the {want} causes in the grid for {city}")
    for path, text in files.items():
        n = len(text.splitlines())
        if n >= LIMIT:
            problems.append(f"{os.path.basename(path)}: {n} lines (limit {LIMIT})")
        on_disk = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if on_disk != text:
            problems.append(f"{os.path.basename(path)}: on disk differs from the regenerated dossier")
    return files, problems


def main():
    missing = [c for c in roster() if not ARCS.get(c, "").strip()]
    if missing:
        raise SystemExit(f"{len(missing)} cities have no arc text in city_arcs.py: {', '.join(missing)}")
    files, problems = drift()
    if "--check" in sys.argv:
        if problems:
            for x in problems:
                print(" -", x)
            raise SystemExit(f"CITY DOSSIERS BROKEN: {len(problems)} problems in {len(files)} files")
        print(f"CITY DOSSIERS CURRENT: {len(files)} files match the spec")
        return
    os.makedirs(CITIES_DIR, exist_ok=True)
    for path, text in files.items():
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    longest = max(len(t.splitlines()) for t in files.values())
    print(f"wrote {len(files) - 1} city dossiers and INDEX.md to research/cities/ "
          f"(longest {longest} lines; limit {LIMIT})")


if __name__ == "__main__":
    main()
