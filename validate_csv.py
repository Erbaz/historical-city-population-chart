"""Integrity checks for research/historical_city_population_timeline.csv and the derived grids.
Run: python validate_csv.py
Fails on: field-count drift, duplicate/alias cities, cities carried outside their
documented lifetimes, numeric/prose mismatches, malformed URLs, unexplained >20% drops,
missing first-listed area/density, compilation-only citations for the first-listed estimate, unmapped
flag countries, and on the two period grids: an unlabelled interpolation, a spliced-in series phrase,
a blank cell with no reason, an exit reason about another city, an unlabelled anchor-year proxy, or a
grid that disagrees with trajectories.
Also fails when a city dossier in research/cities/ is stale, oversized, or drops one of its causes.
"""
import csv, io, os, re, sys

from audit_values import DP
from build_audited_csv import HEADER, anchor_label

BASE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.path.join(BASE, "research")
FLAGS_TS = os.path.join(BASE, "src", "utils", "flags.ts")
with open(os.path.join(RESEARCH, "historical_city_population_timeline.csv"),
          encoding="utf-8-sig", newline="") as fh:
    rows = list(csv.reader(fh))
h = rows[0]
errors = []

CANON = {"Nagar (Tell Leilan)": "Tell Leilan", "Shahr-e Sukhteh": "Shahr-i Sokhta",
         "Kosambi": "Kaushambi", "Patna": "Pataliputra (Patna)",
         "Pataliputra": "Pataliputra (Patna)", "Lagash": "Lagash-Girsu",
         "Girsu": "Lagash-Girsu", "Byzantium": "Constantinople",
         # The modern aliases this study deliberately does not carry separately: each trajectory runs on
         # one canonical name, so a row that slips an alias in is the same city listed twice, not a new one.
         "Istanbul": "Constantinople", "Edo": "Tokyo", "Peking": "Beijing", "Canton": "Guangzhou",
         "Hangchow": "Hangzhou", "Calcutta": "Kolkata", "Batavia": "Jakarta", "Saigon": "Ho Chi Minh City",
         "Tenochtitlan": "Mexico City", "Hanyang": "Seoul", "al-Qahira": "Cairo", "Al-Qahira": "Cairo",
         "Moskva": "Moscow", "Leningrad": "Saint Petersburg", "Petrograd": "Saint Petersburg",
         "New Delhi": "Delhi", "Bombay": "Mumbai", "Kiangling": "Nanjing", "Chugoku": "Chongqing"}

# Signed-year windows in which each city is defensibly occupiable at >=10,000 people.
# Two windows for Carthage: Punic (destroyed 146 BCE) and Roman (refounded c. 29 BCE,
# conquered 698 CE). Cities not listed here have no upper bound.
WINDOWS = {
    "Carthage": [(-814, -146), (-29, 697)],
    "Xianyang": [(-1000, -206)], "Ctesiphon": [(-250, 762)], "Seleucia": [(-305, 221)],
    "Nineveh": [(-3000, -612)], "Haojing": [(-3000, -771)], "Pi-Ramses": [(-1300, -1100)],
    "Avaris": [(-1650, -1530)], "Mari": [(-3000, -1763)], "Mohenjo-daro": [(-2600, -1700)],
    "Mycenae": [(-3000, -1200)], "Tiryns": [(-3000, -1200)], "Hattusa": [(-3000, -1190)],
    "Knossos": [(-2000, -1200)], "San Lorenzo": [(-1500, -900)], "El Mirador": [(-400, 150)],
    "Anyang": [(-1250, -1046)], "Zhengzhou": [(-1600, -1400)], "Erlitou": [(-1900, -1500)],
    "Akkad": [(-2340, -2154)], "Ebla": [(-2500, -2240)], "Shahr-i Sokhta": [(-2500, -1800)],
    "Isin": [(-2400, -1700)], "Larsa": [(-2500, -1700)], "Nimrud": [(-879, -600)],
    # Nippur and Uruk survive the Sealand dynasty: Kassite royal inscriptions continue at
    # the Ekur and at the Inanna temple. They leave the ten-city selection only after c. 1155 BCE.
    "Nippur": [(-3000, -1155)], "Shuruppak": [(-3000, -1600)], "Umma": [(-3000, -1600)],
    "Veii": [(-1000, -396)], "Taranto": [(-700, -272)], "Xiadu": [(-700, -226)],
    "Kaushambi": [(-700, -200)], "Linzi": [(-700, 200)], "Alexandria": [(-331, 9999)],
    "Constantinople": [(330, 9999)], "Jiankang": [(-3000, 589)], "Teotihuacan": [(-100, 650)],
    # The modern cases: a city cannot enter the selection before its own foundation as a counted place. Edo is
    # carried under Tokyo from the 1603 shogunal settlement, Saint Petersburg from Peter's 1703 fortress,
    # Chicago from the 1833 town charter, Mexico City on the basin city that outlived Tenochtitlan.
    "Tokyo": [(1603, 9999)], "Saint Petersburg": [(1703, 9999)], "Chicago": [(1833, 9999)],
    "Berlin": [(1237, 9999)], "Mexico City": [(1325, 9999)], "Philadelphia": [(1682, 9999)],
    "Tikal": [(400, 950)], "Kannauj": [(606, 9999)], "Fustat": [(641, 9999)],
    "Baghdad": [(762, 9999)], "Kyoto": [(794, 9999)], "Cordoba": [(756, 9999)],
    "Pataliputra (Patna)": [(-324, 637)], "Chang'an": [(-202, 904)], "Rhodes": [(-408, -100)],
    "Shuruppak": [(-3000, -1600)], "Umma": [(-3000, -1600)],
    "Lagash-Girsu": [(-3000, -1600)], "Ur": [(-2600, -500)], "Ecbatana": [(-678, 9999)],
}
REBA = "10.1038/sdata.2016.34"

# The on-screen card must describe the period, not the dataset or its ordering. These are the
# meta/statistical phrasings the reviewer rejected.
META_WORDS = ("ranking", "dataset", "the data", "rank 1", "rank 10", "top-10", "estimate",
              "survey", "interpolat", "threshold", "at most", "on plan", "residential",
              "minimalist", "reading", "clear 10,000", "cap ", "capped")


def signed(year, era):
    return int(year) if era == "CE" else -int(year)


def flags_map():
    """Lowercased city keys the renderer can resolve a flag for (quoted or bare identifiers)."""
    if not os.path.exists(FLAGS_TS):
        return set()
    src = io.open(FLAGS_TS, encoding="utf-8").read()
    body = src.split("CITY_COUNTRY: Record<string, string> = {", 1)
    if len(body) < 2:
        return set()
    out = set()
    for line in body[1].split("};", 1)[0].splitlines():
        m = re.match(r'\s*(?:"([^"]+)"|\'([^\']+)\'|([A-Za-z0-9_\'\-\ .]+))\s*:\s*"[A-Z]{2}"', line)
        if m:
            out.add(next(g for g in m.groups() if g).strip().lower())
    return out


FLAGS = flags_map()


def has_flag(city):
    """Mirror of countryForCity(): full key, base name, then parenthesised alias."""
    key = city.strip().lower()
    if key in FLAGS:
        return True
    if key.split(" (")[0] in FLAGS:
        return True
    inner = re.search(r"\((.*?)\)", key)
    return bool(inner and inner.group(1) in FLAGS)

if len(rows) != len(DP) + 1:
    errors.append(f"expected {len(DP)} data rows, got {len(rows)-1}")
for i, r in enumerate(rows):
    if len(r) != len(HEADER):
        errors.append(f"row {i}: {len(r)} fields, expected {len(HEADER)}")

prev = None
for n, r in enumerate(rows[1:], 1):
    lo = signed(r[0], r[2])
    hi = signed(r[1], r[2])
    cities = [r[3+i] for i in range(10) if r[3+i]]
    canon = [CANON.get(c, c) for c in cities]
    if len(canon) != len(set(canon)):
        errors.append(f"DP{n}: duplicate canonical city")
    for c in cities:
        w = WINDOWS.get(CANON.get(c, c))
        if w and not any(a <= hi and b >= lo for a, b in w):
            errors.append(f"DP{n}: {c} carried outside its documented window {w}")
        if FLAGS and not has_flag(c):
            errors.append(f"DP{n}: {c} has no entry in src/utils/flags.ts (flag will not render)")
    pops = [int(r[23+i]) for i in range(10) if r[23+i]]
    if pops != sorted(pops, reverse=True):
        errors.append(f"DP{n}: estimates not in descending order")
    if any(p < 10000 for p in pops):
        errors.append(f"DP{n}: population below 10,000")
    summary = r[h.index("summary")]
    description = r[h.index("description")]
    notes = r[h.index("methodology_notes")]
    small = r[h.index("small_description")].lower()
    hit = [w for w in META_WORDS if w in small]
    if hit:
        errors.append(f"DP{n}: small_description talks about the data, not the period ({', '.join(hit)})")
    if cities and cities[0] not in summary:
        errors.append(f"DP{n}: first-listed city absent from summary")
    if cities and f"{int(pops[0]):,}" not in summary:
        errors.append(f"DP{n}: first-listed population absent from summary")
    for c in cities:
        if c not in description:
            errors.append(f"DP{n}: {c} absent from description")
    for cell in r:
        if "https:/" in cell and "https://" not in cell:
            errors.append(f"DP{n}: malformed URL")
    # a first-listed estimate must be anchored by something other than the compilation index
    c1 = r[h.index("rank_1_citations")]
    if REBA in c1 and len(c1.replace(REBA, "").strip(" ;0123456789.")) < 20:
        errors.append(f"DP{n}: first-listed estimate cited only to the Reba/Chandler/Modelski index")
    area = r[h.index("urban_area_estimate_km2")]
    dens = r[h.index("density_estimate_per_km2")]
    if not area.startswith("Not established") and not re.match(r"^[\d.]+", area):
        errors.append(f"DP{n}: urban_area_estimate_km2 not numeric: {area[:40]}")
    if not area.startswith("Not established") and not re.match(r"^[\d,]+", dens):
        errors.append(f"DP{n}: area given but density is not numeric")
    # A city may only sit outside the ten-city selection if the tenth-listed estimate is at least
    # as large: otherwise the working selection, not the evidence, is what excluded it.
    unseg = notes.split("Recorded in the notes but outside this anchor's ten-city selection: ", 1)
    if len(unseg) > 1:
        for name, val in re.findall(r"(?:^|, )([A-Z][A-Za-z. -]{1,22}) (~?\d{1,3},\d{3})",
                                    unseg[1].split(" Threshold:", 1)[0]):
            if int(val.replace(",", "").lstrip("~")) >= (pops[-1] if pops else 0):
                errors.append(f"DP{n}: note-only city {name.strip()} at {val} is at or above the "
                              f"tenth-listed estimate ({pops[-1]:,})")
    # an exit above the next row's tenth-listed value needs a dated event in the next row's notes
    if prev:
        pm = {prev[3+i]: int(prev[23+i]) for i in range(10) if prev[3+i]}
        cm = {r[3+i]: int(r[23+i]) for i in range(10) if r[3+i]}
        for c in sorted(set(pm) - set(cm)):
            if pops and pm[c] >= pops[-1]:
                base = CANON.get(c, c).split(" (")[0]
                if base not in notes or not re.search(r"\d{3,4} (BCE|CE)", notes):
                    errors.append(f"DP{n}: {c} exits at {pm[c]:,} above the new tenth-listed estimate "
                                  f"with no dated event in that row")
        for c in set(pm) & set(cm):
            if pm[c] > 0 and cm[c] < 0.8 * pm[c] and CANON.get(c, c).split(" (")[0] not in notes:
                errors.append(f"DP{n}: {c} drops >20% without a dated justification in methodology_notes")
    prev = r

# ---- the two wide city x period matrices -------------------------------------------------
# These were spliced by hand, which is how nine interpolated cells got the label "estimate
# taken from the compiled historical urban-population series", how one static city note ended
# up in all twenty-five columns, and how a city's departure could be explained by another
# city's fate. build_by_period.py now generates the grid from the same spec; these checks hold it.
EXPL = os.path.join(RESEARCH, "city_population_by_period_explained.csv")
TRJ = os.path.join(RESEARCH, "city_population_trajectories.csv")
LEADS = ("No estimate yet at this anchor", "No estimate at this anchor", "No estimate in this column",
         "Still no estimate at this anchor")
BANNED = ("estimate taken from the compiled", "compiled historical urban-population series",
          "No later published estimate appears", "the spec carries no subject sentence")

if os.path.exists(EXPL) and os.path.exists(TRJ):
    from audit_values import CAUSES
    from build_by_period import missing_causes

    expl = list(csv.reader(io.open(EXPL, encoding="utf-8-sig", newline="")))
    traj = {(r[0], int(r[2])): r for r in list(csv.reader(io.open(TRJ, encoding="utf-8-sig", newline="")))[1:]
            if r[9] in ("ranked", "event")}
    want = [f"{s['start']}_{s['era']}" for s in DP]
    if expl[0] != sum([["city", "modern_country"]] + [[c, c + "_note"] for c in want], []) + \
            ["unexplained_turns", "downfall_audit"]:
        errors.append("explained header is not value/note pairs on the same anchors plus the audit columns")

    for e in expl[1:]:
        city, base = e[0], e[0].split(" (")[0]
        for j, col in enumerate(want):
            val, note = e[2 + 2 * j], e[2 + 2 * j + 1]
            year = -int(col[:-4]) if col.endswith("BCE") else int(col[:-3])
            src = traj.get((city, year))
            if note and any(b in note for b in BANNED):
                errors.append(f"{city} {col}: note uses a spliced-in phrase ({note[:60]}...)")
            if note and ("..." in note or len(note) > 860 or not note.endswith(".")
                         or note[0].islower()):
                errors.append(f"{city} {col}: note is truncated, over-long or malformed")
            if val.startswith("~") and "not a source estimate" not in note:
                errors.append(f"{city} {col}: interpolated value is not labelled as one")
            if val and not re.match(r"^~?\d+-\d+$", val):
                errors.append(f"{city} {col}: range {val!r} is not low-high")
            if val and src is not None and f"{src[7]}-{src[8]}" != val.lstrip("~"):
                errors.append(f"{city} {col}: grid range {val} disagrees with the trajectory {src[7]}-{src[8]}")
            if val and src is not None and src[9] == "ranked" and j == len(want) - 1 and "series ends" not in note:
                errors.append(f"{city} {col}: the {anchor_label(DP[-1])} column must say the series scope ends here")
            if val and src is not None and "Within-window proxy" not in note:
                spec = DP[j]
                proxy = spec.get("proxy") or ""
                if base in proxy:
                    errors.append(f"{city} {col}: the anchor year predates the city's documented start "
                                  f"({proxy}) but the note carries no proxy label")
            if not val and not note:
                filled = [k for k in range(len(want)) if e[2 + 2 * k]]
                if filled and min(filled) < j < max(filled):
                    errors.append(f"{city} {col}: blank cell inside the city's own span with no reason given")
            if not val and note.startswith(LEADS):
                reason = note.split(". ", 1)[1] if ". " in note else ""
                if not reason.startswith(base):
                    errors.append(f"{city} {col}: the exit note explains somebody else "
                                  f"({reason[:40]}...)")
            if not val and src is not None:
                errors.append(f"{city} {col}: the trajectory carries this city here but the grid cell is blank")

    # ---- every material change in the matrix must say what happened to the city ------------
    # A phase note explains how a figure was derived; it is not an answer to "why did this city
    # halve, or vanish, between two anchors?". missing_causes() is the same rule the builder uses.
    if os.path.exists(EXPL):
        for city, col, kind in missing_causes():
            errors.append(f"{city} {col}: {kind} with no historical cause given")
        attached = {(r[0], want[j]) for r in expl[1:] for j in range(len(want))
                    if r[2 + 2 * j + 1] and "What happened:" in r[2 + 2 * j + 1]}
        col_year = {c: signed(int(c[:-4]), "BCE") if c.endswith("BCE") else signed(int(c[:-3]), "CE")
                    for c in want}
        for (city, year) in sorted(CAUSES):
            col = next((c for c, y in col_year.items() if y == year), None)
            if col and (city, col) not in attached:
                errors.append(f"{city} {col}: a cause is registered but never attached to a cell")

    # ---- the audit columns must match what the spec can actually justify ---------------------
    # unexplained_turns/downfall_audit are the research queue: a turn whose own column names a
    # measurement or ordering note instead of something that happened to the city. Recomputed here so
    # the list cannot drift from the notes the same build wrote beside it.
    from build_by_period import city_cells, cities, interpolated_index, turn_audit
    audit_interp = interpolated_index()
    stated = {r[0]: (r[-2], r[-1]) for r in expl[1:]}
    for city in cities():
        turns = [f"{label} {kind} ({state})" for label, kind, state in
                 turn_audit(city, city_cells(city, audit_interp)) if state != "shown"]
        want = (str(len(turns)) if turns else "", "; ".join(turns))
        if stated.get(city, ("", "")) != want:
            errors.append(f"{city}: the downfall audit column is stale, not what the notes justify")

    # ---- every collected city has a dossier, and the dossier is the grid ------------------
    # research/cities/<City>.md is generated from the same cell() output as the matrices, so a
    # stale file means somebody edited a note instead of the spec, and a cause count that does not
    # match means a departure lost its explanation on the way to the reader.
    import build_city_notes
    dossier_files, dossier_problems = build_city_notes.drift()
    for p in dossier_problems:
        errors.append(f"city dossier: {p}")
    if len(dossier_files) - 1 < len(build_city_notes.roster()):
        errors.append(f"city dossier: {len(build_city_notes.roster())} cities have data but only "
                      f"{len(dossier_files) - 1} dossiers exist")

if errors:
    print("VALIDATION FAILED")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"VALIDATION PASSED: {len(DP)} rows x {len(HEADER)} fields; estimates in descending order and >=10,000;"
      " no duplicate, alias or out-of-window cities; prose synced with numbers; every >20% drop logged;"
      " first-listed area/density and non-compilation citations present; flags mapped;"
      " fact cards describe the period, not the study; the period grid matches the trajectories, labels "
      "every interpolation, keep each exit reason on its own subject and mark the anchor-year proxies;"
      f" {len(dossier_files) - 1} city dossiers in research/cities/ carry every cause in the grid")
