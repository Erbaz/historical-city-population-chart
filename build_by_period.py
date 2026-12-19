"""Regenerates the wide city x period matrix from the audited spec.

  * research/city_population_by_period_explained.csv  one row per city carried at an anchor,
                                                      one range per anchor, with one evidence note beside every range

Every cell is resolved in one order, and the note names the kind: an anchor range recorded in
the ten-city selection, a dated in-window `event()` figure, the spec sentence that left the
city outside the anchor's ten-city selection (blank cell), or a straight-line interpolation
between the city's own dated anchors. Nothing is carried forward silently and no note is cut
mid-sentence.

Run:  python build_by_period.py        (write)
      python build_by_period.py --dry  (report only)
"""
import os
import re
import sys

from audit_values import CAUSES, DP, EVENTS, cause_for, exit_note, phase_note
from build_audited_csv import (RESEARCH, SIGNED, anchor_label, build_trajectories, COMMA,
                               country_name, sentence, write_csv)

EXPLAINED = os.path.join(RESEARCH, "city_population_by_period_explained.csv")
RANKED = {s["dp"]: {it["city"]: it for it in s["items"]} for s in DP}


def cities():
    """Every city carried at an anchor, in first-appearance order."""
    out = []
    for spec in DP:
        for it in spec["items"]:
            if it["city"] not in out:
                out.append(it["city"])
    return out


def interpolated_index():
    """(city, signed year) -> interpolated trajectory row, for cells no anchor covers."""
    return {(r[0], int(r[2])): r for r in build_trajectories()[1:]
            if r[9] == "interpolated" and r[2] != ""}


def last_ranked_dp(city):
    dps = [s["dp"] for s in DP if city in RANKED[s["dp"]]]
    return dps[-1] if dps else 0


def departure_clause(city, nxt, note_len):
    """Why the city is gone at the next anchor, written into the cell that ends its run.

    The reader meets the last column carrying a figure first, so the dated event belongs there. Pointing at the
    next column instead left 77 cells ending in a method note plus a cross-reference, which is what a
    reviewer of the Pi-Ramses row objected to. The exit sentence is the summary the cell prints, since
    the blank cell below carries the registered cause in full and a row that says one sentence twice
    reads as filler; the cause stands in only where the spec left a bare name as the exit sentence.
    """
    base = city.split(" (")[0]
    lead = f". No estimate follows at the {nxt['start']} {nxt['era']} anchor. "
    got = exit_note(city, nxt["dp"])
    bucket = got[1].strip() if got else ""
    cause = cause_for(city, SIGNED(nxt["start"], nxt["era"])) or ""
    reason = bucket if bucket.rstrip(".") != base and has_event(bucket) else (cause or bucket)
    if not reason:
        if got is None:
            return (f". No estimate follows at the {nxt['start']} {nxt['era']} anchor, which carries no "
                    f"published figure for {base} at or above the 10,000 threshold")
        reason = bucket
    if reason.rstrip(".") == base:
        reason = f"{base} has no published figure at that anchor"
    room = 860 - note_len - len(lead)
    if len(reason) > room:
        # The validator forbids an ellipsis, so keep only the leading sentences that fit.
        kept = ""
        for part in reason.split(". "):
            candidate = f"{kept}{part}".rstrip(".") + "."
            if len(candidate) > max(room, 0):
                break
            kept = candidate
        reason = kept or f"{base} has no figure here."
    return lead + (reason if reason.endswith(".") else reason + ".")


def add_sentence(text, extra):
    if not extra:
        return text
    text = text.rstrip()
    if text and not text.endswith("."):
        text += "."
    return f"{text} {extra}".strip()


def carried_sentence(it):
    if not it.get("is_carried"):
        return ""
    a, b = it["carried_from"]
    return (f"Linear interpolation between the dated anchors {anchor_label(DP[a - 1])} and {anchor_label(DP[b - 1])}, "
            f"not a source estimate; the published range at this anchor was "
            f"{COMMA(it['published_low'])}\u2013{COMMA(it['published_high'])}")


def ranked_note(city, spec, extra=""):
    year = SIGNED(spec["start"], spec["era"])
    note = phase_note(city, year)
    proxy = spec.get("proxy") or ""
    if proxy and city.split(" (")[0] in proxy:
        note = f"Within-window proxy for this column: {proxy}. {note}"
    if extra:
        note = add_sentence(note, extra)
    if last_ranked_dp(city) == spec["dp"]:
        if spec["dp"] == len(DP):
            note += (f". This series ends at the {spec['start']} {spec['era']} anchor: the years after it are "
                     "outside its scope, not evidence of decline")
        else:
            note += departure_clause(city, DP[spec["dp"]], len(note))
    return note


def event_at(city, spec):
    year = SIGNED(spec["start"], spec["era"])
    return next((e for e in EVENTS.get(city, []) if e[0] == year), None)


LEADS = ("No estimate yet at this anchor", "No estimate at this anchor", "No estimate in this column",
         "Still no estimate at this anchor")
ABSENT_WORDS = ("absent", "gone", "destroyed", "abandon", "exits", "leaves", "falls out", "not yet",
                "no longer", "never", "ended", "razed", "sacked", "conquest", "depopulated")


def exit_lead(city, spec, got):
    """Which of the four LEADS a blank cell takes, from the city's own position in the series."""
    reason = got[1].strip().lower()
    dps = [s["dp"] for s in DP if city in RANKED[s["dp"]]]
    if dps and spec["dp"] < min(dps):
        return LEADS[0]
    ranked_previous = spec["dp"] > 1 and city in RANKED[spec["dp"] - 1]
    if not ranked_previous:
        return LEADS[3]
    if got[0] in ("unranked", "holds") \
            and not any(w in reason for w in ABSENT_WORDS):
        return LEADS[1]
    return LEADS[2]


def cell(city, spec, interp):
    """(range_text, note) for one city in one period column."""
    it = RANKED[spec["dp"]].get(city)
    if it:
        extra = carried_sentence(it)
        prefix = "~" if it.get("is_carried") else ""
        return f"{prefix}{it['low']}-{it['high']}", sentence(ranked_note(city, spec, extra))

    ev = event_at(city, spec)
    if ev:
        return f"{ev[2]}-{ev[3]}", sentence(f"Dated in-window figure, not an interpolation: {ev[4]}")

    got = exit_note(city, spec["dp"])
    if got:
        base = city.split(" (")[0]
        reason = got[1].strip()
        lead = exit_lead(city, spec, got)
        if reason.rstrip(".") == base:
            reason = (f"{base} is listed in this row with no estimate yet" if lead == LEADS[0] else
                      f"{base} is listed in this row without a published figure")
        return "", sentence(f"{lead}. {reason}")

    year = SIGNED(spec["start"], spec["era"])
    row = interp.get((city, year))
    if row:
        return f"~{row[7]}-{row[8]}", sentence(row[10])

    return "", ""


def material(prev, val):
    """Whether a cell moves enough that the reader has to be told what happened.

    An entry is not material: the columns before it already carry why the city is absent,
    while a departure has no other explanation anywhere in the row.
    """
    if bool(prev) != bool(val):
        return bool(prev)
    if not prev:
        return False
    a = int(prev.lstrip("~").split("-")[0])
    b = int(val.lstrip("~").split("-")[0])
    return b < 0.8 * a or b > 1.25 * a


def repeats(note, why):
    """Whether a blank cell's exit reason already says the cause that follows it.

    The spec carries both a bucket sentence and a registered cause, and for many departures they are
    the same sentence. The validator needs the cause attached with its marker, so the reason is folded
    to a subject line rather than printed twice in one cell. A fold never removes an era-dated year the
    cause leaves out, so a bucket that alone records when the city died keeps its wording.
    """
    tail = set(re.findall(r"[a-z]{5,}", why.lower()))
    above = set(re.findall(r"[a-z]{5,}", note.lower()))
    if not tail or len(tail & above) / len(tail) <= 0.45:
        return False
    return not set(re.findall(r"\d{3,4}\s*(?:BCE|CE)", note)) - set(re.findall(r"\d{3,4}\s*(?:BCE|CE)", why))


def fold_lead(lead, base):
    """The subject line that replaces a reason the cause is about to state."""
    if lead == LEADS[0]:
        return f"{lead}. {base} is not yet in the record."
    if lead == LEADS[1]:
        return f"{lead}. {base} is not carried here."
    return f"{lead}. {base} drops out here."


def city_cells(city, interp):
    """One (value, note) pair per anchor for one city, each material change carrying its cause."""
    cells = [cell(city, spec, interp) for spec in DP]
    out = []
    for j, (val, note) in enumerate(cells):
        if j:
            got = cause_for(city, SIGNED(DP[j]["start"], DP[j]["era"]))
            if got:
                if not val and note and repeats(note, got):
                    note = fold_lead(note.split(". ", 1)[0], city.split(" (")[0])
                out.append((val, f"{note} What happened: {got}" if note else f"What happened: {got}"))
                continue
        out.append((val, note))
    return out


def missing_causes():
    """(city, column, kind) for every material change the spec leaves without a cause."""
    interp = interpolated_index()
    out = []
    for city in cities():
        cells = city_cells(city, interp)
        for j, (val, note) in enumerate(cells):
            if j and material(cells[j - 1][0], val) and "What happened:" not in note:
                out.append((city, f"{DP[j]['start']}_{DP[j]['era']}", "departure" if not val else "change"))
    return out


# A downfall counts as justified when the column the reader is looking at names something that was done
# to the city, by whom, and when. Words that only restate the drop ("contraction", "decline", "it fell")
# are deliberately absent: they tell the reader the number moved, not why it moved.
EVENTS_WORDS = ("sack", "captur", "conque", "raze", "burn", "destroy", "destruct", "abandon", "plunder",
                "massacre", "revolt", "rebellion", "siege", "besieg", "war", "battle", "raid", "invad",
                "expel", "deport", "resettl", "settl", "flood", "inundat", "silt", "drought", "earthquake",
                "canal", "qanat", "irrigat", "desiccat", "salin", "plague", "epidemic", "pestil", "famine",
                "migrat", "colon", "collapse", "empire", "capital", "court", "crown", "dynasty", "king",
                "sultan", "emperor", "caliph", "republic", "state", "administra", "bureaucra", "tax",
                "tribute", "census", "register", "trade", "market", "merchant", "harbour", "port",
                "railway", "railroad", "industry", "industrial", "factory", "mine", "treaty", "decree",
                "policy", "reform", "nationalis", "privatis", "border", "boundary", "reorganis",
                "agglomeration", "suburban", "metro", "housing", "slum", "clearance", "fire", "eruption",
                "hurricane", "storm", "typhoon", "persecut", "pogrom", "genocid", "partition",
                "independen", "revolution", "unific", "found", "grow", "overtake", "surpass", "exceed",
                "occup", "deindustrial", "supplant", "replac", "move", "divert", "redirect", "drain",
                "desert", "disperse", "cut off", "closur", "closed", "founding", "built", "murder",
                "unravel", "split", "ceded", "cession", "annex", "secede", "famine")
METHOD_WORDS = ("no rigorous published figure", "no residential density", "no census", "not surveyed",
                "no settlement-area estimate", "compilation-derived", "below the tenth", "below the ten",
                "outside the ten-city selection", "the selection avoids", "no published figure",
                "no headcount", "estimate is contested", "no town figure", "outside the ten",
                "no residential survey", "no residential estimate", "no estimate", "no count")


def has_event(text):
    """Whether a sentence names something that happened to the city, as opposed to how it was counted."""
    low = text.lower()
    return any(w in low for w in EVENTS_WORDS)


def turn_audit(city, cells):
    """(anchor, kind, state) for every downfall or fall of one city, judged from the cell it lands in.

    A fall is explained where the number changes, because city_cells() attaches `What happened:` to it.
    An exit is not: the bar stops in the last column carrying a figure while the cause is printed in
    the blank column after it. Four states come out, and the last two are the research work:

      shown      the column where the change lands names a historical event.
      elsewhere  an exit whose own column is a phase label; the event sits one column later.
      method     neither column names an event, only how the city was counted or selected.
      none       the spec registers no cause for the turn at all.
    """
    out = []
    for j, (val, note) in enumerate(cells):
        if not val:
            continue
        spec = DP[j]
        label = f"{spec['start']} {spec['era']}"
        ending = (note.split("leaves the ten-city selection here", 1)[1]
                  if "leaves the ten-city selection here" in note else "")
        if j + 1 < len(cells) and not cells[j + 1][0]:
            cause = cells[j + 1][1].split("What happened:", 1)[1] if "What happened:" in cells[j + 1][1] else ""
            if has_event(ending):
                state = "shown"
            elif not cause:
                state = "none"
            elif has_event(cause):
                state = "elsewhere"
            else:
                state = "method"
            out.append((label, "exit", state))
        if j and cells[j - 1][0]:
            a = int(cells[j - 1][0].lstrip("~").split("-")[0])
            if int(val.lstrip("~").split("-")[0]) < 0.8 * a:
                why = note.split("What happened:", 1)[1] if "What happened:" in note else ""
                out.append((label, "fall", "shown" if has_event(why) else
                            "none" if not why else "method"))
    return out


def gap_report():
    """(city, ["2000 BCE exit: method only", ...]) for the downfalls nothing in the row explains."""
    interp = interpolated_index()
    out = []
    for city in cities():
        turns = [f"{label} {kind}: {state}" for label, kind, state in
                 turn_audit(city, city_cells(city, interp))
                 if state in ("none", "method")]
        if turns:
            out.append((city, turns))
    return out



def build():
    interp = interpolated_index()
    header = ["city", "modern_country"]
    for spec in DP:
        header += [f"{spec['start']}_{spec['era']}", f"{spec['start']}_{spec['era']}_note"]
    header += ["unexplained_turns", "downfall_audit"]
    rows = [header]
    fills = {"ranked": 0, "event": 0, "exit": 0, "interp": 0, "blank": 0}
    for city in cities():
        line = [city, country_name(city)]
        cells = city_cells(city, interp)
        for j, spec in enumerate(DP):
            value, note = cells[j]
            fills["ranked" if RANKED[spec["dp"]].get(city) else
                  "event" if event_at(city, spec) else
                  "exit" if exit_note(city, spec["dp"]) else
                  "interp" if value else
                  "blank"] += 1
            line += [value, note]
        gaps = [f"{label} {kind} ({state})" for label, kind, state in turn_audit(city, cells)
                if state != "shown"]
        line += [str(len(gaps)) if gaps else "", "; ".join(gaps)]
        rows.append(line)
    return rows, fills


def main():
    dry = "--dry" in sys.argv
    explained, fills = build()
    gaps = missing_causes()
    if dry:
        print(f"{len(explained)-1} cities x {len(DP)} columns; fills={fills}; causes={len(CAUSES)} missing={len(gaps)}")
        for city, col, kind in gaps:
            print(f"  MISSING {kind:9} {city} {col}")
        for city, turns in gap_report():
            print(f"  UNEXPLAINED {city}: {'; '.join(turns)}")
        return
    write_csv(EXPLAINED, explained)
    print(f"wrote {os.path.basename(EXPLAINED)} ({len(explained)-1}x{len(explained[0])}); fills={fills}; "
          f"causes={len(CAUSES)} missing={len(gaps)}")


if __name__ == "__main__":
    main()
