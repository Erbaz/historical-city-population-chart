"""Audited datapoint spec (research pass of 2026-12-10).

Every city carried in the ten-city selection has a published range and at least one specialist citation, or is
explicitly labelled compilation-derived. Sources: `specialist_population_sources.md` plus
four web research passes (Rome/Italy, Egypt-Mesopotamia, China/India, late-antique
Mesoamerica/Islamic world). `dp()` sorts items by population, so the order is always
descending; equal estimates keep the authored order.
"""
from audit_refs import CITE, COUNTRY

META = {}


def meta(city, basis, refs, area=None, area_src=None, why=None, dens_note=None):
    META[city] = dict(basis=basis, refs=refs, area=area, area_src=area_src,
                      why=why or basis, dens_note=dens_note)


def item(city, pop, low, high, **kw):
    d = META[city]
    out = dict(city=city, pop=pop, low=low, high=high,
               basis=kw.get("basis", d["basis"]), refs=kw.get("refs", d["refs"]),
               why=kw.get("why", d["why"]), area=kw.get("area", d["area"]),
               area_src=kw.get("area_src", d["area_src"]),
               dens_note=kw.get("dens_note", d["dens_note"]))
    if pop < low or pop > high:
        raise ValueError(f"{city}: point estimate {pop} outside range {low}-{high}")
    return out


# --------------------------------------------------------------------------------------
# City metadata: default basis string, citation keys, surveyed area where one exists.
# --------------------------------------------------------------------------------------
meta("Uruk", "400 ha x 100-125/ha (Adams 1981); Sandeford's independent model gives 59,441",
     ["adams1981", "sandeford2018", "matthews2019", "knott2016", "reba2016"],
     area=4.0, area_src="~400 ha at ED I, ~600 ha by the Jemdet Nasr maximum (Matthews & Richardson 2019)",
     dens_note="mound plus lower town; highly boundary-dependent")
meta("Kish", "urban extent from the Kish expedition's surface survey (Gibson 1972); the headcount itself still "
     "rides on the compilation, since no residential excavation report publishes one",
     ["gibson1972", "chandler1987", "reba2016"])
meta("Umma", "compilation-derived; area never systematically surveyed (its border war with Lagash is documented)",
     ["hritz2021", "almamori2014", "bartash2015", "chandler1987", "reba2016"])
meta("Lagash-Girsu", "Telloh mound plus lower town; no site-specific population study, so capped below the compilation",
     ["hritz2021", "chandler1987", "reba2016"])
meta("Shuruppak", "Fara-period archive town, excavated for the OGD in 1902-03 (Heinrich & Andrae 1931); the "
     "headcount is still compilation-derived", ["heinrich1931", "schmidt1931", "chandler1987", "reba2016"])
meta("Nippur", "compilation-derived; religious charter city with no residential survey",
     ["chandler1987", "reba2016", "knott2016", "brinkman1968"])
meta("Ur", "~60 ha walled sacred precinct plus lower town; Ur III royal capital",
     ["chandler1987", "marchetti_jra", "reba2016"])
meta("Mari", "100-150 ha walled town plus lower town (Margueron 2004)",
     ["margueron2004", "chandler1987", "reba2016"])
meta("Ebla", "Mardikh IIIB archive city; compilation-derived town figure",
     ["marchetti_jra", "chandler1987", "reba2016"])
meta("Akkad", "capital of the Akkadian state; Agade has never been located (Weiss 1975), so no area scaling is "
     "possible", ["weiss1975", "chandler1987", "reba2016"])
meta("Isin", "~150 ha ruin field before the Ninurta temple, from the Munich excavations (Hrouda ed. 1981) "
     "x 133-200/ha", ["hrouda1981", "chandler1987", "reba2016"])
meta("Larsa", "~200 ha established by geophysics (Darras & Vallet 2021) x 100-200/ha",
     ["darras2021", "reba2016"])
meta("Babylon", "the ~850-900 ha walled area is Nebuchadnezzar II's; no areal figure exists for the earlier town, "
     "because the Old Babylonian levels lie under a high water table (Van De Mieroop 1997; Radner 2020)",
     ["vanmieroop1997", "marchetti_jra", "radner2020", "reba2016"],
     area=None, area_src=None,
     dens_note="no attested area before the Neo-Babylonian walls, so no density derivation is honest here")
meta("Nineveh", "~750 ha inside the 12 km wall only after Sennacherib (705-690 BCE); provincial before that",
     ["parpola2020", "reade2000", "reba2016"])
meta("Nimrud", "~360 ha x 150-220 persons/ha (Reade; Parpola)", ["mallowan1966", "reade2000", "reba2016"],
     area=3.6, area_src="~360 ha walled Kalhu, capital of Assyria 879-706 BCE")
meta("Tell Brak", "upper plus lower town; 13,000-20,000 (Soltysiak 2015); the ancient Nagar",
     ["soltyysiak2015", "oates1994", "reba2016"])
meta("Seleucia", "~550 ha planned Greek capital (Adams 1965); sacked by Avidius Cassius 165 CE",
     ["adams1965", "reba2016"])
meta("Ctesiphon", "royal residence core ~540 ha; the al-Mada'in conurbation exceeded 1,500 ha (Adams 1965)",
     ["adams1965", "reba2016"])
meta("Baghdad", "Round City 453 ha, Greater Baghdad ~4,500-7,000 ha; Lassner's bath-count estimate 560,000",
     ["lassner1970", "lassner1980", "kennedy2004", "irows", "reba2016"],
     area=45.0, area_src="~4,500-7,000 ha Greater Baghdad (Lassner 1970; Kennedy 2004)",
     dens_note="conurbation-wide average; the 453 ha Round City alone was much denser")
meta("Memphis", "footprint disputed; the compilation's 30,000 is an upper-end reading (Love 2003)",
     ["love2003", "kemp2006", "reba2016"])
meta("Thebes", "no per-century specialist figure exists; method-derived from the temple-city footprint (Kemp's household method)",
     ["kemp2006", "hassan1993", "reba2016"])
meta("Avaris", "250-260 ha x 115-135/ha = 28,800-34,600 (Forstner-Muller 2012)",
     ["forstnermueller2012", "bietak2010", "reba2016"],
     area=2.6, area_src="250-260 ha at the Hyksos peak (Bietak; Forstner-Muller 2012)")
meta("Pi-Ramses", "no rigorous published figure; ~3 km2 of imaged palace/temple zone x 100-150/ha",
     ["franzmeier2018", "pichon2019", "reba2016"])
meta("Alexandria", "920-1,000 ha (30 x 10 stadia); 300,000-500,000 at the Ptolemaic and Roman peak",
     ["delia1988", "scheidel2004", "haas1997", "reba2016"],
     area=9.5, area_src="~920-1,000 ha classical footprint (Wilson; Hanson; Scheidel 2004)",
     dens_note="bounded by the chora's carrying capacity (Scheidel 2004)")
meta("Hattusa", "~180 ha, but much of it temples, granaries and open ground (Seeher 2011: 2,300-20,000)",
     ["seeher2011", "bryce2005", "schachner2021"])
meta("Mycenae", "citadel plus lower town as mapped in the site guide (French 2002); compilation headcount, no "
     "density calibration", ["french2002", "chandler1987", "reba2016"])
meta("Tiryns", "citadel and lower settlement, from the Tiryns excavation reports (Kilian 1981); compilation "
     "headcount", ["kilian1981", "chandler1987", "reba2016"])
meta("Athens", "pre-5th-century figures are household-count models against the Attic demic registers "
     "(Hansen 1991), not surveys", ["hansen1991", "chandler1987", "reba2016"])
meta("Knossos", "palace plus town; Whitelaw's house-count estimate for Neopalatial Knossos is the only "
     "site-specific population argument (Whitelaw 2004)", ["whitelaw2004", "chandler1987", "reba2016"])
meta("Rhodes", "walls enclose ~440 ha but much is non-residential; 60,000-100,000 at the Hellenistic peak",
     ["fairbank2008", "gabrielsen2001", "reba2016"])
meta("Carthage", "Punic core ~300-325 ha plus Megara (Lancel 1995; Hoyos 2011); Roman colony ~200-320 ha",
     ["lancel1995", "hoyos2011", "carthagepapers", "reba2016"],
     area=3.0, area_src="~300 ha walled Punic core plus the Megara suburb",
     dens_note="multi-storey housing on the Byrsa; the ancient 400,000-700,000 claims are siege-refugee figures")
meta("Rome", "13.86 km2 Aurelian area; Storey's density method gives 450,000, the annona consensus 800,000-1,000,000",
     ["storey1997", "locascio1994", "morley1996", "wickham2005", "cornell1995"],
     area=13.86, area_src="13.86 km2 inside the Aurelian wall (Regionaries; Storey 1997)",
     dens_note="mixed-school estimate: the point value follows the annona consensus, the range spans Storey's minimum")
meta("Cerveteri", "urban plateau ~135-200 ha x 100-150/ha (Coldstream; Stoddart)", ["coldstream1995", "stoddart2025"])
meta("Veii", "~190 ha walled x 100-150/ha; destroyed and abandoned in 396 BCE", ["coldstream1995", "stoddart2025"])
meta("Taranto", "walled Tarentum ~40-90 ha; the 150,000 figure traces to Beloch-tradition army tallies",
     ["stagno2021", "reba2016"])
meta("Antioch", "walls 17.5-21 km2 including open slopes and gardens; ~200,000 in the 4th century CE (Liebeschuetz)",
     ["liebeschuetz1972", "downey1961", "degiorgi2016", "reba2016"])
meta("Constantinople", "~600 ha Theodosian core; 320,000-480,000 in the 5th-6th centuries, 40,000-150,000 in the 7th-8th",
     ["mango1959", "mango1990", "wardperkins2007", "bassett2022", "kaldellis2022", "reba2016"],
     area=6.0, area_src="~600 ha inside the Theodosian walls (Mango; Notitia urbis c.425)",
     dens_note="intramural ground partly cultivated from the 7th century onward")
meta("Fustat", "garrison-city sprawl after 641 CE; no register survives (Kubiak's excavation report)", ["kubiak1987"])
meta("Cordoba", "emiral capital from 756 CE; the 10th-century caliphal boom is later (Torres Balbas; Brill 2023)",
     ["torresbalbas1971", "brillcordoba2023"])
meta("Chang'an", "AD 2 register: 246,200 intramural, 682,468 in Jingzhao; Tang outer wall ~84 km2",
     ["bielenstein1947", "xiong2000", "nylan2015", "reba2016"],
     area=84.0, area_src="~84 km2 Sui-Tang outer wall (Xiong 2000)",
     dens_note="the walled area includes imperial parks, markets and under-built wards")
meta("Luoyang", "~200,000 intramural and ~500,000 for greater Luoyang in the Later Han (Bielenstein 1976)",
     ["bielenstein1976", "bielenstein1947", "reba2016"])
meta("Jiankang", "Southern Dynasties capital; registered households only, no walled-area census (Chittick 2020)",
     ["chittick2020", "ge1986", "reba2016"])
meta("Linzi", "900-1,500 ha walled; the Shiji's 70,000 households versus archaeological scaling",
     ["falkenhausen2006", "shelach2015", "reba2016"])
meta("Xiadu", "~900-1,500 ha Yan enclosure including foundry quarters and open zones",
     ["falkenhausen2006", "reba2016"])
meta("Shangqiu", "textual and compilation-derived; no area-based study", ["falkenhausen2006", "reba2016"])
meta("Xinzheng", "~900-1,500 ha Zheng/Han enclosure; archaeological scaling", ["falkenhausen2006", "reba2016"])
meta("Qufu", "textually derived; the Lu capital footprint was never surveyed", ["falkenhausen2006", "reba2016"])
meta("Erlitou", "~300 ha at phases III-IV x ~80/ha; peak c. 1750-1600 BCE", ["allan2007", "liu2012", "li2010"])
meta("Zhengzhou", "inner city ~300 ha (Erligang); declines after c. 1400 BCE", ["liu2012", "allan2007"])
meta("Anyang", "core network ~3,000 ha, but as scattered lineage and workshop clusters rather than a solid grid",
     ["liu2012", "xu1996", "reba2016"])
meta("Haojing", "no walls or large enclosure identified at Fenghao; the compilation figure is unsupported",
     ["liu2012", "chandler1987", "reba2016"])
meta("Guangzhou", "no census; 9th-century Arab merchant accounts only", ["abuzayd851", "skinner1977"])
meta("Kyoto", "Heian-kyo, founded 794 CE; no census survives (McCullough in CHJ vol. 2)", ["mccullough1999"])
meta("Pataliputra (Patna)", "~1,200 ha fortified rectangle (Erdosy 1985); Xuanzang in 637 CE saw ~1,000 houses in its ruins",
     ["erdosy1985", "cambridgepw19", "singh1975", "reba2016"],
     area=12.0, area_src="~1,200 ha Mauryan fortified rectangle (Erdosy 1985)",
     dens_note="timber-and-brick capital; intramural density unknown")
meta("Kaushambi", "12 -> 50 -> 200 -> 226 ha across the NBPW phases, giving 50,000-100,000",
     ["smith2006", "erdosy1985", "reba2016"])
meta("Kannauj", "Kanyakubja rises under Harsha (606-647 CE); no register survives", ["sharma1987"])
meta("Mohenjo-daro", "240-300 ha planned urban area; consensus 20,000-40,000",
     ["kenoyer1998", "jansen1996", "reba2016"])
meta("Shahr-i Sokhta", "Period II-III occupation and the graveyard excavation report (Sajjadi et al. 2003); "
     "no residential density calibration published",
     ["sajjadi2003", "chandler1987", "reba2016"])
meta("Teotihuacan", "~20 km2 mapped by the Teotihuacan Mapping Project; the 100,000 plateau (Smith et al. 2019: 60,000-140,000)",
     ["millon1970", "cowgill1997", "smith2019"],
     area=20.0, area_src="~2,000 ha of apartment-block compounds inside the ~20 km2 mapped city (Millon 1970)",
     dens_note="low-rise apartment compounds: about 5,000/km2 average")
meta("El Mirador", "Late Preclassic Mirador basin metropolis; the 100,000-200,000 core estimate is contested",
     ["canuto2018", "hansen2020", "reba2016"])
meta("Tikal", "core ~45,000 plus periphery toward 90,000 across a 160 km2 built environment",
     ["lentz2014", "canuto2018", "culbert1993"])
meta("San Lorenzo", "San Lorenzo Tenochtitlan at its Formative apogee: the excavated terraced platform complex "
     "and its lower town, sized by house-count models over the surveyed occupation (Hirth & Cyphers 2020). The "
     "depopulation of the heartland belongs to the following phase, not to these cells",
     ["hirthcyphers2020", "reba2016", "chandler1987"])


# --------------------------------------------------------------------------------------
# Period-specific evidence.
#
# One `basis` sentence per city reads as a contradiction when the same words sit beside
# 25,000 and beside 900,000, so `phase()` binds a morphology to a signed-year window and
# the wide-matrix builder prefers it over the city default. `event()` pins a dated figure
# the spec already asserts somewhere, so a documented sack is not smoothed into a
# straight line between its neighbours.
# --------------------------------------------------------------------------------------
PHASES = {}
EVENTS = {}


def phase(city, lo, hi, note):
    if city not in META:
        raise KeyError(f"phase() for a city with no meta(): {city!r}")
    if lo >= hi:
        raise ValueError(f"{city}: empty phase window {lo}..{hi}")
    PHASES.setdefault(city, []).append((lo, hi, note))


def event(city, year, est, low, high, note):
    if city not in META:
        raise KeyError(f"event() for a city with no meta(): {city!r}")
    if not low <= est <= high:
        raise ValueError(f"{city} {year}: estimate {est} outside {low}-{high}")
    EVENTS.setdefault(city, []).append((year, est, low, high, note))


def exit_note(city, after_dp):
    """The spec sentence that puts `city` outside the ten-city selection at `after_dp`.

    Returns (bucket, line) or None. Only a sentence whose subject is this city counts, so
    a note in the matrix never explains somebody else's departure.
    """
    spec = next((s for s in DP if s["dp"] == after_dp), None)
    if spec is None:
        return None
    base = city.split(" (")[0]
    for bucket in ("exits", "declines", "holds", "unranked", "notes_extra"):
        value = spec.get(bucket)
        for raw in ([value] if isinstance(value, str) else value or []):
            line = raw.strip()
            if line == base:
                return bucket, line
            if line.startswith(base) and not line[len(base)].isalpha():
                return bucket, line
    return None


def phase_note(city, year_signed):
    """Narrowest phase window covering the anchor year, else the city's default basis."""
    hits = [p for p in PHASES.get(city, []) if p[0] <= year_signed <= p[1]]
    if not hits:
        return META[city]["basis"]
    return min(hits, key=lambda p: p[1] - p[0])[2]


# --- Mesopotamia and the Levant -------------------------------------------------------
phase("Uruk", -3100, -2101,
      "Uruk IV-III maximum: about 400 ha of contiguous temple-and-town at Early Dynastic I and ~600 ha by the "
      "Jemdet Nasr horizon (Adams 1981; Matthews & Richardson 2019); Sandeford's independent model gives 59,441")
phase("Uruk", -2100, -1156,
      "Old Babylonian to Kassite Uruk: the occupied city contracts onto the Eanna and Kullaba quarters, and the "
      "second-millennium figures follow the Kassite royal inscriptions at the Inanna sanctuary rather than any "
      "residential survey (Knott 2016; Adams 1981)")
phase("Nineveh", -1450, -706,
      "Middle Assyrian Nineveh: a provincial town on the twin mounds of Nabi Yunus and Kuyumjik around the Ishtar "
      "temple, rebuilt under Mitanni and then Assyrian patronage. The ~750 ha inside the 12 km wall is "
      "Sennacherib's construction (705-690 BCE), so no Bronze Age figure rests on a city plan (Parpola 2020; Reade 2000)")
phase("Babylon", -1900, -1596,
      "Old Babylonian Babylon: a First-Dynasty town of temple quarters and residential blocks known from texts and "
      "soundings, not from a plan. The 850-900 ha walled area belongs to Nebuchadnezzar II, so this figure is not an "
      "area scaling (Van De Mieroop 1997; Radner 2020)")
phase("Babylon", -1595, -627,
      "Kassite and Middle Babylonian Babylon: a royal residence and cult centre between the Euphrates branches, "
      "still without a surveyable plan for the phase (Radner 2020; Van De Mieroop 1997)")
phase("Babylon", -626, -312,
      "Neo-Babylonian and early Persian Babylon: ~850-900 ha inside Nebuchadnezzar II's inner walls with the "
      "Processional Way, Etemenanki and the river gate, with the density debated at 150-250 persons/ha "
      "(Van De Mieroop 1997; Radner 2020)")

# --- Egypt ----------------------------------------------------------------------------
phase("Memphis", -3100, -2101,
      "Early Dynastic to Old Kingdom Memphis: the walled Ineb-hedj, the pyramid towns and the Ptah priesthood along "
      "the Saqqara-Giza desert edge. The settlement lies under Mit Rahina and a high water table, so no surveyed "
      "area exists for any phase (Love 2003; Kemp 2006)")
phase("Memphis", -2100, -1551,
      "Middle Kingdom Memphis: the residential and administrative focus moves north to Itj-tawy at the Faiyum mouth, "
      "leaving Memphis its cemeteries, its temples and its nome apparatus (Kemp 2006)")
phase("Memphis", -1550, -333,
      "New Kingdom Memphis: an imperial residence with a workshop suburb, the Serapeum and foreign quarters, whose "
      "footprint is still disputed and where the compilation's 30,000 is an upper-end reading (Love 2003; Kemp 2006)")
phase("Memphis", -332, 640,
      "Ptolemaic and Roman Memphis: the nome capital of Lower Egypt and the city of the Ptah priesthood, now "
      "administratively shadowed by Alexandria. No per-century figure exists, so the range scales the temple economy "
      "rather than a house count (Kemp 2006; Love 2003)")
phase("Thebes", -2100, -1551,
      "Middle Kingdom and Second Intermediate Period Thebes: a nome capital and Karnak temple town under the Theban "
      "dynasties, small before the New Kingdom's temple economy and still a provincial city while the Hyksos held the "
      "delta (Kemp 2006)")
phase("Thebes", -1550, -1070,
      "New Kingdom Thebes: Karnak, Luxor, the royal necropolis and their temple estates and workforce villages. The "
      "figure is a temple-economy scaling, not a house census (Kemp 2006)")
phase("Thebes", -1069, -332,
      "Third Intermediate Period to Late Dynastic Thebes: the Amun priesthood's city under the 21st-23rd Dynasties, "
      "smaller after the Assyrian sack of 663 BCE and under Persian rule; no per-century specialist figure exists "
      "(Kemp 2006)")

# --- Aegean, Italy, North Africa ------------------------------------------------------
phase("Rome", -753, -201,
      "Republican Rome before the imperial build-out: the Servian enclosure takes in roughly 4 km2 of the slopes and "
      "the pomerium, so regal and mid-Republican figures scale households and the Servian census rather than a "
      "wall-to-wall survey (Cornell 1995)")
phase("Rome", -200, 13,
      "late Republican Rome: the city fills the Servian line with the Caesar- and Augustan building programmes. "
      "The Augustan census figures count citizens across Italy, not households in the city (Scheidel 2004; Cornell 1995)")
phase("Rome", 14, 270,
      "early Imperial Rome: the fourteen Augustan regiones inside the old Servian line plus the extramural strip. "
      "Storey's density method gives 450,000 against the annona consensus of 800,000-1,000,000, which is why the range "
      "is so wide (Storey 1997; Lo Cascio 1994; Morley 1996)")
phase("Rome", 271, 476,
      "late Antique Rome behind the Aurelian Wall, built 271-275 CE and enclosing 13.86 km2 including the imperial "
      "estates and the Trastevere. The mid-4th-century Regionary Catalogues count the insulae and households that "
      "support a population near a million while the state annona still runs (Storey 1997; Wickham 2005)")
phase("Rome", 477, 900,
      "sub-imperial Rome: the annona ends and the population contracts onto the riverside and the Leonine core inside "
      "the Aurelian circuit, with the Forum and the hills largely given over to vineyards and ruins "
      "(Wickham 2005; Liebeschuetz 2001)")
phase("Carthage", -814, -147,
      "Punic Carthage: the Byrsa and the inner city at ~300-325 ha plus the Megara suburb and the circular ports; the "
      "large literary numbers are Appian's and Diodorus' siege armies, not residents (Lancel 1995; Hoyos 2011)")
phase("Carthage", -146, -31,
      "no Punic city after 146 BCE: the site was razed and lay under the ager publicus until the refoundation "
      "(Lancel 1995)")
phase("Carthage", -30, 439,
      "Roman Carthage: Colonia Iulia Concordia Carthago from 29 BCE, the capital of Africa proconsularis and the port "
      "of the African annona, rebuilt on ~200-320 ha re-using the Punic street grid (Wilson in Grocock & Wilson 1998; "
      "Lancel 1995)")

# --- East Asia and South Asia ---------------------------------------------------------
phase("Chang'an", -200, 25,
      "Western Han Chang'an, built from 200 BCE as the Han capital: about 36 km2 of walls, palace enclosures and wards. "
      "The 2 CE Han shu register gives 246,200 intramural households and 682,468 for the whole Jingzhao commandery, so "
      "the city figure and the region figure are often conflated (Nylan 2015; Bielenstein 1947)")
phase("Chang'an", 26, 189,
      "Eastern Han Chang'an: a western capital secondary to Luoyang, sized from the 140 CE commandery "
      "registers rather than any city census (Bielenstein 1947; Nylan 2015)")
phase("Chang'an", 190, 580,
      "the reduced city: after Dong Zhuo's burning of 190 CE, Chang'an spends the Cao Wei, Jin and Sixteen-Kingdom "
      "centuries as a prefectural town inside the damaged Han walls, with no surviving register "
      "(Bielenstein 1947; Liu & Chen 2012)")
phase("Chang'an", 581, 880,
      "Sui Daxing and Tang Chang'an: the new outer wall planned by Wen Shu from 582 CE encloses ~84 km2, and the 742 CE "
      "register counts the capital region rather than the wards (Xiong 2000; Bielenstein 1947)")
phase("Chang'an", 881, 900,
      "the emptied capital: Huang Chao took Chang'an in 880 CE and the court demolished the walls and moved the "
      "population to Luoyang in 904 CE, so the surviving 900 CE figure is a rump inside the Sui-Tang outline "
      "(Xiong 2000)")
phase("Luoyang", -1046, -771,
      "Western Zhou Luoyang: the Chengzhou garrison founded after the conquest, the eastern half of the twin-capital "
      "pair with Haojing. No household source exists for the Zhou city, so the figure scales the excavated Zhou "
      "enclosures of the Luoyang basin (Shelach 2015; Liu & Chen 2012)")
phase("Luoyang", -770, -256,
      "Eastern Zhou Luoyang: the royal Wangcheng and Chengzhou after 770 BCE, an administrative and ceremonial capital "
      "of the Luoyang basin rather than a commercial one; sized from the Zhou city walls (Liu & Chen 2012)")
phase("Luoyang", -255, 189,
      "Qin and Western Han Luoyang: a commandery city of the eastern plain with the imperial workshops and granaries. "
      "The 2 CE figures are for the commandery, not for the town (Bielenstein 1947; Nylan 2015)")
phase("Luoyang", 190, 493,
      "the damaged centuries: Dong Zhuo's evacuation and burning of 190 CE, Liu Cong's sack of 311 CE and the Later Qin "
      "fighting leave no register for the fourth century, and the Northern Wei court only returns in 493 CE "
      "(Bielenstein 1976)")
phase("Luoyang", 494, 755,
      "Northern Wei and Sui-Tang Luoyang: Yang Xuanzhi's Luoyang qielan ji, written 547 CE, describes the walled city's "
      "wards, markets and monasteries, and under the Tang the city is the eastern capital with its own registered "
      "households (Bielenstein 1976; Bielenstein 1947)")
phase("Luoyang", 756, 900,
      "late Tang Luoyang: the eastern capital after the An Lushan devastation of 755-763 CE and Huang Chao's capture in "
      "880 CE, with the Tang registers under-counting garrison troops and refugee inflows (Bielenstein 1947)")
phase("Pataliputra (Patna)", -410, -322,
      "pre-Mauryan Pataliputra at the Sone-Ganga confluence: a fortified Ganga crossing under the Shishunaga and Nanda "
      "kings, growing but not yet an imperial capital. The 400 BCE cell is a within-window proxy for c. 324 BCE "
      "(Erdosy 1985; Singh 1975)")
phase("Pataliputra (Patna)", -321, 319,
      "Mauryan and post-Mauryan Pataliputra: the ~1,200 ha fortified timber-and-brick rectangle of the second "
      "urbanisation, known from well and borehole sections under the modern city rather than an excavated plan "
      "(Erdosy 1985; Allchin & Erdosy 1995)")
phase("Pataliputra (Patna)", 320, 600,
      "Gupta Pataliputra: still an imperial centre when Fa-Hien described its great walls and gardens in 405 CE, on the "
      "same ~1,200 ha early historic outline (Singh 1975; Allchin & Erdosy 1995)")

# --- Eastern Mediterranean ------------------------------------------------------------
phase("Alexandria", -410, -332,
      "Rhakotis and the pre-foundation harbour village: the grid, the Heptastadion and the Brucheion quarter belong "
      "to the years after 331 BCE, so this column carries the Ptolemaic planning scale read back through the "
      "founder's first decade, not an urban mass that existed in 400 BCE (Fraser 1972)")
phase("Alexandria", -331, -31,
      "Ptolemaic Alexandria: the 920-1,000 ha grid laid out in 30 by 10 stadia with the Brucheion palaces, the Mouseion "
      "and the moled harbour quarters. The 300,000-500,000 ceiling belongs to the Roman imperial peak, not to the "
      "founding generation (Fraser 1972; Delia 1988)")
phase("Alexandria", -30, 640,
      "Roman Alexandria: the empire's second city and the grain-egress port, damaged by the 115-117 CE Diaspora revolt "
      "and by the siege of 297-298 CE. The evidence is papyrological, cemetery-based and rhetorical, never a census "
      "(Delia 1988; Haas 1997)")
phase("Babylon", -311, 99,
      "Seleucid and early Parthian Babylon: the city keeps its quarters and the Esagila priesthood, but the "
      "royal foundation of Seleucia on the Tigris (c. 305 BCE) and the shifting Euphrates channel drain its "
      "population; the figures are temple-and-text based, not a survey (Van De Mieroop 1997; Radner 2020)")
phase("Constantinople", -657, 329,
      "as Byzantium: a Greek colonial town on the Golden Horn with a few tens of hectares behind Hellenistic walls and "
      "no provincial-capital status before 330 CE. The ~600 ha core used for the later cells is Theodosian, so the "
      "pre-330 CE figure is a different city (Mango 1959; Kaldellis in Bassett 2022)")
phase("Constantinople", 330, 900,
      "Constantinople after the refoundation of 330 CE: the walls of Constantine enclose ~200 ha and the Theodosian "
      "walls ~600 ha; 320,000-480,000 in the fifth and sixth centuries, falling to 40,000-150,000 through the plague "
      "years and the Arab sieges of the seventh and eighth (Mango 1959; Mango 1990; Kaldellis in Bassett 2022)")

# --- Dated in-window figures that must not be interpolated ----------------------------
event("Luoyang", 400, 90000, 50000, 120000,
      "the post-sack figure stated in the 400-499 CE anchor's own reconciliation: 200,000 falls to 90,000 after Liu "
      "Cong's capture of the Western Jin court in 311 CE and the Later Qin fighting, before the Northern Wei "
      "refoundation of 493 CE (Bielenstein 1976)")


# --------------------------------------------------------------------------------------
# City metadata for the 1000-2025 CE extension. Each basis string names the definition
# class the figure belongs to, because that is what makes a Song register comparable (or
# not comparable) with an Angkor mound count or a UN agglomeration.
# --------------------------------------------------------------------------------------
meta("Kaifeng", "Northern Song register city: the Kaifeng fu counts of 260,000-466,000 hu for 1078-79 turn on "
     "whether guard households are inside, and Song hu are fiscal registrations rather than resident families "
     "(Smith, CHC 5.1). Shiba counts the canal suburbs and the garrison wards and reads a million-class city; "
     "the figures here sit between the two readings",
     ["deblasi2016", "jiutangshu", "yuanhetuzhi", "shiba1969", "hartwell2008", "ge1986", "smithCHC5", "chandler1987", "reba2016"],
     area=30.0, area_src="the walled inner city of ~17 km2 plus the outer wall ring of 1066-69 to ~30-34 km2",
     why="the Song capital from 960 CE, fed by four canal grain routes and registered at 260,000-466,000 households "
         "in 1078-79",
     dens_note="wall-plus-suburb average; the ward grid inside the inner city ran far higher")
meta("Angkor", "LiDAR mound model of the civic-ceremonial core: Klassen et al. 2021 estimate 89,137 for 770-888, "
     "76,796 for 889-1001, 117,288 for 1002-1112, 122,534 for 1113-1180 and 159,852 for 1181-1300 at 14-38 "
     "persons/ha; the ~3,000 km2 region around it is agro-urban hinterland at ~1.7/ha and is not counted as the city",
     ["klassen2021", "carter2021", "carter2019", "evans2013", "reba2016"],
     area=42.1, area_src="civic-ceremonial core: 3,200-8,498 ha by period (Klassen et al. 2021, Table 1), 4,207 ha "
         "at the 1181-1300 apogee",
     why="the Khmer capital's civic core, dated by temple and reservoir chronology rather than by any register",
     dens_note="core only; the ~3,000 km2 region around it averages ~1.7 persons/ha")
meta("Hangzhou", "Southern Song Lin'an fu: register households multiplied by an assumed family size, with Gernet "
     "reading the literati descriptions up to 1.5 million and the modern consensus treating those as topoi. The "
     "bands here keep the register-based reading and the suburban doubt visible",
     ["shiba1969", "gernet1962", "ge1986", "smithCHC5", "chandler1987", "reba2016"],
     why="the Southern Song capital after 1138, whose canal-and-lake footprint the Arabic and Chinese geographers "
         "describe as the greatest market city of the age")
meta("Cairo", "the Fatimid walled city of 969 CE read together with Fustat across the river: Creswell's measured "
     "fabric and al-Maqrizi's market topography give the extent, but no register survives, so every medieval "
     "figure is a topos-scaled reading and is labelled CONTESTED",
     ["creswell1932", "belleten2017", "morgan1986", "chandler1987", "reba2016"],
     why="al-Mansur's walled Cairo of 969 CE plus the older garrison town of Fustat, counted as the single "
         "Egyptian capital conurbation from this anchor")

meta("Merv", "the geographers' description of a ten-part city behind outer walls enclosing several hundred "
     "hectares of mounds; Barthold's Turkestan is the historical spine and no excavation publishes a headcount",
     ["barthold1977", "morgan1986", "chandler1987", "reba2016"])

meta("Nishapur", "the Samanid and Ghaznavid twin towns of Nishapur and Kanarudih, known from the geographers and "
     "from surface survey rather than excavation; CONTESTED",
     ["barthold1977", "morgan1986", "chandler1987", "reba2016"])

meta("Paris", "the 1292 and 1300 taille rolls and the later hearth counts, as digitised with a wall-breach density "
     "correction by Cesaretti et al. 2016; Dupquier's PUF series is the French-demography frame for the early "
     "modern centuries",
     ["cesaretti2016", "dupaquier1988", "chandler1987", "reba2016"])
meta("Venice", "church-hearth enumerations and the Russell series digitised by Cesaretti et al. 2016, anchored to "
     "the Rialto-and-San-Marco built-up islands",
     ["cesaretti2016", "chandler1987", "reba2016"])

meta("Vijayanagara", "the Vijayanagara Metropolitan Survey pedestal map: a core zone of ~25 km2 inside walls of "
     "some 16 km circuit inside a metropolitan region of several hundred km2, read with epigraphy and the "
     "foreign residents' accounts. The headcount is survey-scaled and CONTESTED",
     ["sinopoli2007", "chandler1987", "reba2016"])
meta("Beijing", "Yuan Dadu, abandoned after 1368 and rebuilt as the Ming capital from 1421: the size rests on the "
     "Fudan Qing and Ming volumes and on Naquin's quarter-by-quarter reading of temple, garrison and market space, "
     "with Elliott-Campbell-Lee supplying the banner half of the Qing city. Chandler's million-class figures are "
     "multiplier-dependent and are labelled CONTESTED",
     ["naquin2000", "elliott2016", "ge1986", "chandler1987", "reba2016"],
     why="the Ming capital after the 1421 transfer and the Qing city of the Forbidden City, the banner garrison and "
         "the outer merchant town")
meta("Nanjing", "Ming capital from 1368 to 1421, whose some 35 km wall circuit with thirteen gates is measurable "
     "but whose population is a register-and-topos reading; CONTESTED",
     ["ge1986", "skinner1977", "chandler1987", "reba2016"])
meta("Delhi", "the successive Delhi-Tughluqabad-Firozabad settlements of the Sultanate: no pre-modern count "
     "survives, so the figures scale the walled circuits against the chronicles and are CONTESTED",
     ["morgan1986", "chandler1987", "reba2016"])
meta("London", "the parish and mortality-bill series: Finlay 1981 for the years around 1600, Harding 1990 for "
     "1550-1700, and the polls and hearth data behind Campbell and Bartley 2006 for the medieval centuries",
     ["harding1990", "finlay1981", "campbell2006", "cesaretti2016", "chandler1987", "reba2016"])
meta("Isfahan", "the Safavid capital from 1598: the Allahverdi Khan and Chardin traveler figures differ by a "
     "factor of four, and Matthee's crisis study keeps the range open. CONTESTED by construction",
     ["matthee2011", "iranicaIsfahan", "foran1992", "chandler1987", "reba2016"])
meta("Tokyo", "the shogunate never counted its samurai: Saito and Takashima 2015 add the hatamoto, gokenin, "
     "stationed and sankin-kotai retainers to the Suijinroku commoner surveys and get 1,138,500 for 1721 and "
     "1,076,500 for 1804. The modern column is the UN agglomeration, which is a different city definition",
     ["saito2015", "rozman1974", "chandler1987", "reba2016"],
     why="Edo, the Tokugawa name of this city, whose warrior households were never in the surveys the compilation numbers use")
meta("Osaka", "the tenka no aidokoro market city under direct shogunal control: Sekiyama's and Saito's commoner "
     "surveys cover the town magistrate's districts only, so the city figure is a bounded estimate",
     ["saito2015", "rozman1974", "chandler1987", "reba2016"])
meta("Suzhou", "the Yangzi delta manufacturing city read through the Fudan Ming and Qing volumes and Li Bozhong's "
     "regional work; no English-language DOI carries a city total, so CONTESTED",
     ["ge1986", "skinner1977", "chandler1987", "reba2016"])
meta("Naples", "Muto's chapter on the Neapolitan demographic debate inside the Brill companion; the topos of "
     "'the largest city of Italy' is explicitly contested there, which is why the band is wide",
     ["muto2013", "devries1984", "europop2017", "chandler1987", "reba2016"])
meta("Mexico City", "Tenochtitlan from 1325, New Spain's capital after 1521: the 1790 Revillagigedo census prints "
     "the city's casta table (INEGI facsimile, table 78) and McCaa's chapter carries the epidemic collapses. The "
     "UN agglomeration figure for 1950 onward is a third definition again",
     ["inegi1790", "mccaaDraft", "steckelhaines", "chandler1987", "reba2016"],
     why="the Aztec capital's lake basin, the viceregal city built inside it, and the modern agglomeration, counted "
         "as one trajectory")
meta("Potosí", "the mining ville of the Cerro Rico: the 1572 Toledo census near 120,000 and the 1611 report near "
     "160,000 with its component breakdown come from Bakewell's study of the mita. Eighteenth-century figures are "
     "compilation-only and CONTESTED",
     ["bakewell1984", "chandler1987", "reba2016"])
meta("Jakarta", "the Sunda Kelapa-Batavia trajectory on the UN's current agglomeration definition, which is why "
     "Jakarta's place in the UN table moves from 30th to 1st across the 2000-2025 break (Box 2.2 of the WUP 2025 summary)",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Dhaka", "the UN agglomeration series for Bengal, with the 1947 partition and the 1971 war as the political "
     "breaks behind the curve; no pre-modern count survives the Arakanese and Mughal periods",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Manila", "the UN agglomeration series, with the Manila-Bay of Manila conurbation as the reporting unit; the "
     "Spanish-era intramural city was much smaller and is counted separately in the 1600-1800 columns",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Seoul", "the UN agglomeration for the Han river metropolis; Hanyang-Seoul's Joseon walls held far fewer, and "
     "the Korean series is one of those Box 2.2 shows the definition change most",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Kolkata", "the UN agglomeration on the north-east bank; the colonial city's corporation area was a fraction "
     "of it, which is why Calcutta's nineteenth-century figures are not comparable with these",
     ["wup2025", "wup2018", "rowe1984", "chandler1987", "reba2016"])
meta("Karachi", "the UN agglomeration, with the 1947 partition migration as the step change in its curve",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Lagos", "the UN agglomeration for the islands and mainland of Lagos, which Nigeria's own census commissions "
     "have never agreed a figure for; the national series is the only citable one",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("New York", "the UN urban agglomeration; the 1790 and 1850 figures are for the city proper, which is a "
     "different and much smaller unit",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Chicago", "the UN urban agglomeration, whose whole trajectory is post-1833 and post-railway",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Los Angeles", "the UN urban agglomeration for the basin, not the incorporated city",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("São Paulo", "the UN urban agglomeration for the Paulista macro-metropolis",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Buenos Aires", "the UN agglomeration for the capital federal plus the conurbano",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Shanghai", "the UN agglomeration, with the treaty-port and Yangzi-delta hinterland inside it",
     ["wup2025", "wup2018", "ge1986", "chandler1987", "reba2016"])
meta("Tianjin", "the UN agglomeration for the Haihekou city between the Beijing prefecture and the gulf",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Mumbai", "the UN agglomeration for the seven islands and their suburban rail belt",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Moscow", "the UN agglomeration, whose Soviet growth was an administrative project as much as an economic one",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Lahore", "the UN agglomeration for the Punjab capital",
     ["wup2025", "wup2018", "chandler1987", "reba2016"])
meta("Kinshasa", "the UN agglomeration for the Congo-Zaire capital", ["wup2025", "wup2018", "chandler1987", "reba2016"])

# --- the cities the 1600-2025 anchors add -------------------------------------------------
# No national census exists before the eighteenth century for any of these, and no primary print
# of one is held in audit_refs, so each basis says which series carries the figure and where that
# series' city boundary is drawn.
meta("Saint Petersburg", "Peter I's foundation of 1703 CE on the Neva: Chandler's class-C conurbation carries "
     "1750-1950 and the UN agglomeration - printed as Leningrad until 1991 - carries 1950 onward. No Russian "
     "print is held here, which is why the bands are wide",
     ["chandlerV2", "wup2018f11a", "wup2025f19", "reba2016"],
     why="a planned imperial capital raised on swamp ground by forced labour, renamed Petrograd in 1914 CE and "
         "Leningrad in 1924 CE, and counted after 1950 as one agglomeration that had survived a 872-day siege")
meta("Berlin", "de Vries's 1500-1800 European series for the Hohenzollern residence, Chandler's class-C "
     "conurbation for the railway and factory decades, and the UN agglomeration from 1950; the commune count was "
     "always smaller and Greater Berlin is a law of 1920 CE",
     ["devries1984", "europop2017", "chandlerV2", "wup2018f11a", "wup2025f19", "reba2016"],
     why="the garrison town of the Great Elector, the customs junction of the Zollverein railways, and after "
         "1871 CE the capital of a united Germany whose factories drew in Silesia and Brandenburg")
meta("Vienna", "de Vries and Chandler for the Habsburg residence before the 1850s, Chandler's class-C series for "
     "the suburbs that replaced the bastions after 1857 CE, and the UN agglomeration for 1950; the Stadt and the "
     "incorporated Vorstadte were different polities until the two were counted together",
     ["devries1984", "europop2017", "chandlerV2", "wup2018f11a", "reba2016"],
     why="the imperial capital of the Habsburgs, fed by the Danube trades and by a Bohemian and Hungarian "
         "in-migration that made it the largest German-speaking city until 1918 CE")
meta("Manchester", "the cotton parish and its mill towns: Chandler's class-C definition counts Salford and the "
     "surrounding townships as one urban area, and the UN entry for the same ground is the wider county "
     "agglomeration; the county-borough count was always a fraction of either",
     ["chandlerV2", "wup2018f11a", "reba2016"],
     why="the warehouse city of the cotton trades, whose mills, canals and railway terminuses were counted "
         "together long before any local government was")
meta("Philadelphia", "Chandler's class-C series for the city and its contiguous districts; the federal census "
     "prints the smaller incorporated city, and the UN entry from 1950 is the Delaware valley agglomeration. "
     "No primary print for Philadelphia is held in the reference file",
     ["chandlerV2", "wup2018f11a", "reba2016"],
     why="the statehouse and port city of the 1790s capitals, then the rolling-mill, locomotive and shipyard "
         "belt of the lower Delaware")


def dp(n, start, end, era, items, small, headline, basis, confidence, **kw):
    spec = dict(dp=n, start=start, end=end, era=era,
                items=sorted(items, key=lambda it: -it["pop"]),
                small_description=small, headline=headline, basis=basis, confidence=confidence)
    spec.update(kw)
    return spec


COMPI = ("Reba, Reitsma & Seto 2016 (doi:10.1038/sdata.2016.34) as the ordering index, "
         "with specialist archaeology and historical demography per city in the citation columns.")

NO_AREA = {}

DP = [
    dp(1, 3000, 2801, "BCE",
       [item("Uruk", 40000, 40000, 50000),
        item("Kish", 20000, 15000, 30000),
        item("Umma", 20000, 15000, 25000),
        item("Tell Brak", 20000, 13000, 20000),
        item("Lagash-Girsu", 15000, 10000, 20000),
        item("Memphis", 15000, 10000, 30000),
        item("Shuruppak", 15000, 10000, 20000)],
       "Uruk's temple estates run on the world's first written accounts, inventing the true city.",
       "Adams' 400 ha x 100-125 persons/ha gives 40,000-50,000 at Early Dynastic I; Sandeford's independent model lands at 59,441.",
       COMPI,
       "Low-to-moderate; the first-listed estimate is cross-checked by two independent models, the next six are compilation-derived site-scale estimates",
       holds=["Uruk, Umma and Lagash-Girsu are re-scaled once for the whole series with area x 100-125/ha instead of mixing Modelski's 1997 and 2003 tables"],
       unranked=["Mohenjo-daro (urban only from c. 2600 BCE)", "Tell Leilan (urban only 2600-2200 BCE, Weiss 1993)",
                 "Shahr-i Sokhta (urban only from c. 2500 BCE)"],
       notes_extra="Abydos, Suheri, Bad-tibira, Adab, Zabalam, Anshan and Nekhen are removed from this and every later row: their figures trace only to rank-size modelling, not to excavated area or registers.",
       search="Uruk Warka ancient Sumerian city reconstruction; Tell Brak Syria archaeological mound; Umma Iraq ancient city; Lagash Girsu Telloh; Memphis Egypt Mit Rahina"),

    dp(2, 2800, 2501, "BCE",
       [item("Uruk", 60000, 50000, 100000, area=6.0,
             why="~600 ha at the Jemdet Nasr/ED I maximum (Matthews & Richardson 2019); Sandeford's model estimate is 59,441"),
        item("Kish", 30000, 20000, 40000),
        item("Umma", 26000, 20000, 30000),
        item("Lagash-Girsu", 20000, 15000, 30000),
        item("Tell Brak", 20000, 13000, 20000),
        item("Memphis", 20000, 15000, 30000),
        item("Shuruppak", 15000, 10000, 20000),
        item("Nippur", 15000, 10000, 20000)],
       "Uruk raises its great mudbrick wall circuit, the one later epic will credit to Gilgamesh.",
       "Sandeford's archaeological range for Uruk is 54,070-108,140; the point estimate sits on the model value.",
       COMPI, "Low-to-moderate; the first-listed estimate has two independent estimates, the next seven are compilation-derived",
       holds=["Uruk 40,000 -> 60,000 on the ~600 ha Jemdet Nasr expansion (Matthews & Richardson 2019)"],
       unranked=["Mohenjo-daro (the planned Indus city is laid out from c. 2600 BCE; before that the Ravi-phase settlement is sub-urban)",
                 "Ur (the Royal Cemetery mounds are a funerary complex, not a town figure, before the Ur III dynasty from c. 2112 BCE)",
                 "Ebla (Mardikh II is a village and temple settlement; the archive city expands c. 2500-2400 BCE)",
                 "Mari (still a settlement, not yet a royal city)"]),

    dp(3, 2500, 2301, "BCE",
       [item("Uruk", 60000, 50000, 100000, area=6.0),
        item("Kish", 40000, 25000, 50000),
        item("Lagash-Girsu", 40000, 30000, 60000,
             why="capped at 40,000: no site-specific population study exists for Telloh, so the compilation's 60,000 is not carried"),
        item("Mohenjo-daro", 40000, 20000, 40000),
        item("Memphis", 30000, 20000, 40000),
        item("Ebla", 30000, 20000, 40000),
        item("Shuruppak", 30000, 20000, 35000),
        item("Umma", 30000, 20000, 35000),
        item("Mari", 25000, 15000, 30000),
        item("Nippur", 20000, 15000, 25000)],
       "Sumer's city-states peak as the Indus builds planned cities and Ebla begins archiving.",
       "Lagash-Girsu is capped for lack of excavated density; Mari is re-scaled from Margueron's 100-150 ha walled area.",
       COMPI, "Low-to-moderate; the first three are well documented, the rest mix excavation totals with compilation figures",
       holds=["Uruk held at 60,000 (continuity of the ED I-III occupation is not contested)",
              "Mari reduced from the compilation's 50,000 to 25,000 on Margueron's 100-150 ha walled area"],
       unranked=["Tell Brak (its Khabur urban peak 2600-2200 BCE puts it at the same scale as the lowest figure in the ten-city selection, so it stays outside rather than forcing a tie)", "Urkesh (Tell Mozan)",
                 "Tell Leilan 15,000 (Khabur triangle urban peak 2600-2200 BCE, Weiss 1993)"],
       search="Lagash Girsu Telloh reconstruction; Mari Tell Hariri Syria; Uruk Eanna temple; Mohenjo-daro Indus citadel; Ebla Tell Mardikh"),

    dp(4, 2300, 2001, "BCE",
       [item("Uruk", 60000, 50000, 100000, area=6.0),
        item("Lagash-Girsu", 50000, 40000, 60000),
        item("Akkad", 40000, 30000, 50000),
        item("Kish", 40000, 25000, 50000),
        item("Mohenjo-daro", 40000, 20000, 40000),
        item("Memphis", 30000, 20000, 40000),
        item("Ebla", 30000, 20000, 40000),
        item("Mari", 25000, 15000, 35000),
        item("Umma", 25000, 20000, 30000),
        item("Shahr-i Sokhta", 20000, 15000, 30000)],
       "Sargon of Akkad conquers Sumer and founds the first empire, with Akkad as its capital.",
       "Tell Brak (Nagar) and Tell Leilan both continue in the Khabur but fall outside the ten-city selection here.",
       COMPI, "Low-to-moderate; Akkad's site is unidentifiable, so its figure is capital-scale inference only",
       entrants=["Akkad (Sargon's capital, c. 2340-2154 BCE)", "Shahr-i Sokhta at its Period II-III maximum"],
       declines=["Umma 30,000 -> 25,000 after Lagash's victory under Lugalanda (Stele of the Vultures, c. 2400 BCE)",
                 "Shuruppak falls outside the ten-city selection here: the Ur III level at Fara is the site's last stratum, "
                 "considerably smaller than the Early Dynastic town and ending with the dynasty's catastrophic "
                 "fall c. 2004 BCE (Schmidt 1931)"],
       holds=["Lagash-Girsu 40,000 -> 50,000 during the Early Dynastic III temple-building boom"],
       unranked=["Tell Brak (still a Mitanni administrative town, outside the ten-city selection)", "Tell Leilan 15,000",
                 "Nippur (the Ekur keeps its charter under Akkad and Ur III patronage, but no surveyed residential estimate exists for the town)"]),

    dp(5, 2000, 1801, "BCE",
       [item("Uruk", 50000, 40000, 60000, area=5.0,
             area_src="~500 ha occupied through the Ur III period (Eanna rebuildings)"),
        item("Kish", 40000, 30000, 50000),
        item("Mohenjo-daro", 40000, 25000, 40000),
        item("Larsa", 30000, 20000, 40000),
        item("Memphis", 30000, 20000, 40000),
        item("Ur", 25000, 20000, 35000),
        item("Lagash-Girsu", 25000, 20000, 30000),
        item("Isin", 25000, 20000, 30000),
        item("Nippur", 20000, 15000, 25000),
        item("Mari", 20000, 15000, 30000)],
       "The Akkadian empire collapses c. 2154 BCE and Isin and Larsa fight over its inheritance.",
       "Isin's 150 ha ruin field supports 20,000-30,000; the point estimate is conservative after it lost Ur c. 1923 BCE.",
       COMPI, "Low-to-moderate; Ur III and Isin-Larsa values combine compilation figures with surveyed mound areas",
       entrants=["Ur (Ur III royal capital from c. 2112 BCE)", "Isin (dynasty founded c. 2017 BCE)", "Larsa",
                 "Nippur returns to the ten-city selection: Ur-Namma and Shulgi rebuilt the Ekur and took their legitimacy from it"],
       declines=["Uruk 60,000 -> 50,000 as political weight shifted to Ur and Isin",
                 "Lagash-Girsu 50,000 -> 25,000 after the Elamite sack of c. 2005 BCE ended Ur III patronage",
                 "Akkad abandoned after the collapse of the Akkadian state (c. 2154 BCE)",
                 "Ebla gone after the Akkadian destruction c. 2240 BCE and never re-urbanised at scale"],
       unranked=["Shahr-i Sokhta 15,000 (Phase IV contraction after c. 2000 BCE)",
                 "Umma (Jokha) keeps its role as an Ur III province whose grain and livestock passed through "
                 "the royal ration depot at Drehem (Puzrish-Dagan), one of the largest archives the period left "
                 "(Bartash 2015; Van De Mieroop 1997)",
                 "Tell Brak on the Khabur keeps its Early Dynastic Nagar footprint as a Middle Bronze town "
                 "after the Ur III withdrawal from the steppe, outside the ten-city selection (Soltysiak 2015)",
                 "Namazga-tepe (no defensible Bronze Age estimate exists: removed for good)"],
       notes_extra="Namazga-tepe is dropped from the dataset: its 14,000 was a compilation placeholder.",
       search="Ur Royal Cemetery ziggurat Iraq; Isin Iraq ancient city; Larsa Senkereh; Uruk Eanna temple; Mohenjo-daro aerial"),

    dp(6, 1800, 1601, "BCE",
       [item("Babylon", 60000, 40000, 80000,
             why="Hammurabi's capital (1792-1750 BCE); the Old Babylonian footprint is contested, giving 40,000-80,000"),
        item("Mohenjo-daro", 30000, 20000, 40000,
             why="Late Harappan Period 9-10: the integrated urban system collapses c. 1900 BCE, but the settlement persists at reduced scale to c. 1700 BCE (Kenoyer 1998)"),
        item("Thebes", 40000, 25000, 50000),
        item("Kish", 40000, 25000, 50000),
        item("Uruk", 40000, 30000, 50000),
        item("Larsa", 30000, 20000, 40000),
        item("Mari", 30000, 25000, 40000,
             why="Zimri-Lim's archive city (c. 1780-1762 BCE) on a 100-150 ha footprint; destroyed by Hammurabi's successor in 1763 BCE"),
        item("Ur", 20000, 15000, 30000),
        item("Memphis", 20000, 15000, 30000),
        item("Nippur", 20000, 15000, 25000,
             why="the Isin and Larsa kings kept the Ekur endowed and used Nippur's religious charter until the canal shift c. 1800-1700 BCE")],
       "Hammurabi makes Babylon the seat of a kingdom that briefly holds all of Sumer.",
       "Erlitou's maximum is c. 1750-1600 BCE, so it is carried at the 1600 BCE anchor rather than here.",
       COMPI, "Low-to-moderate; Mari and Larsa are anchored by excavation, Babylon's Old Babylonian footprint is debated",
       entrants=["Babylon (Hammurabi, 1792 BCE)", "Thebes (12th-Dynasty reunification)"],
       declines=["Memphis 30,000 -> 20,000 as the 12th-Dynasty court concentrated on the Fayum rather than the old capital",
                 "Mohenjo-daro 40,000 -> 30,000 with the Late Harappan deurbanisation (c. 1900 BCE); it is gone by the next anchor",
                 "Isin 25,000 -> 20,000 after losing Ur c. 1923 BCE and its canals c. 1900-1800 BCE (captured by Rim-Sin I c. 1793 BCE), and it leaves the ten-city selection at this anchor"],
       holds=["Larsa held at 30,000 on the way to its Rim-Sin I peak (1763-1740 BCE)",
              "Nippur held at 20,000 on the Ekur's endowments rather than on a residential survey",
              "Umma falls outside the ten-city selection: the Ur III administration that made the province visible in the "
              "archives ended with the Elamite overthrow of Ur c. 2004 BCE, and in the same region "
              "Umm al-Aqarib was abandoned when its channel shifted and the neighbouring land turned to "
              "swamp, leaving mounds no expedition has areally surveyed (Almamori 2014b; Bartash 2015)",
                  "Lagash-Girsu falls outside the ten-city selection: the Elamite sack c. 2005-2004 BCE ended the Ur III royal "
                  "endowments and the Isin-Larsa canal wars contracted the southern irrigation network, so the "
                  "mound stayed occupied but below town scale (Marchetti et al. 2024; Van De Mieroop 1997)"],
       area_note="Not established for Babylon at this anchor: the Old Babylonian levels lie under the modern "
           "water table, and the ~850-900 ha walled area is Nebuchadnezzar II's, six centuries later",
       search="Babylon Iraq Hammurabi stele; Mari Tell Hariri palace archive; Thebes Egypt 12th dynasty; Larsa Senkereh; Mohenjo-daro granary"),

    dp(7, 1600, 1401, "BCE",
       [item("Babylon", 40000, 25000, 60000,
             why="the Hittite sack of 1595 BCE falls inside this period, so Babylon sits below its Hammurabi-era peak"),
        item("Avaris", 30000, 28800, 34600),
        item("Thebes", 30000, 20000, 40000),
        item("Uruk", 25000, 15000, 30000,
             why="contracted from the Old Babylonian 40,000 but re-endowed by the Kassites: Karaindash rebuilt the Inanna temple at Uruk, whose fired-brick facade is in the Iraq Museum (Knott 2016)"),
        item("Erlitou", 25000, 20000, 30000),
        item("Knossos", 20000, 15000, 25000),
        item("Nippur", 20000, 12000, 25000,
             why="the Ekur shows no break through the Kassite period; the dynasty took its legitimation from Nippur and the Kassite royal inscriptions there continue (Brinkman 1968; Knott 2016)"),
        item("Memphis", 20000, 15000, 30000),
        item("Kish", 15000, 10000, 25000,
             why="reduced from the Old Babylonian 40,000: no Middle Babylonian survey supports the earlier figure and Kish is a Kassite provincial town, not a royal seat"),
        item("Hattusa", 15000, 10000, 20000,
             why="Seeher's estimate for Hattusa III is 20,000 at the ceiling: the 180 ha enclosure is largely temples, granaries and open ground")],
       "Kassite kings overthrow the last Sealand dynasty and re-endow the temple cities of Sumer.",
       "Forstner-Muller's 28,800-34,600 replaces the compilation's 100,000 for Avaris; the southern cities decline rather than vanish.",
       COMPI + " The Egyptian sequence is calibrated by Kemp's household method (Amarna: 20,400-28,790).",
       "Low; several entries rest on palatial rather than residential evidence, and second-millennium Egyptian towns lack density calibrations",
       entrants=["Avaris (Hyksos capital, c. 1640-1530 BCE)", "Erlitou at its phase III-IV maximum",
                 "Hattusa (early Hittite capital)", "Knossos (the New Palace rebuilt after c. 1700 BCE)"],
       declines=["Babylon 60,000 -> 40,000 after the Hittite sack of 1595 BCE and the Kassite takeover",
                 "Thebes 40,000 -> 30,000 as the 13th Dynasty fragmented",
                 "Uruk 40,000 -> 25,000: the Sealand era lost the canals, then Karaindash re-built the Inanna temple mid-15th century BCE",
                 "Kish 40,000 -> 15,000 as Babylon's kings from Hammurabi (1792 BCE) and then the Kassite court "
                 "drew off the region's administrative population",
                 "Larsa exits: Babylon took the town c. 1740 BCE and occupation contracted onto the Ebabbar temple precinct at Senkereh",
                 "Ur exits: the Euphrates channel and the shoreline silted away from its harbour after c. 1800 BCE, leaving the ziggurat mound (Woolley's Ur excavations)",
                 "Isin and Mari are already gone (canals cut c. 1900-1800 BCE; sacked 1763 BCE)"],
       holds=["Mari absent throughout: destroyed in 1763 BCE and never re-urbanised at scale",
              "Mohenjo-daro absent: the Indus urban system ends between c. 1900 and 1700 BCE (Kenoyer 1998)",
              "Nippur held at 20,000: the Kassite royal inscriptions from the Ekur continue without a break"],
       unranked=["Nekhen (a minor New Kingdom provincial town; its peak was c. 3400-3200 BCE)",
                 "Ur and Larsa (both continue as Kassite temple towns - Kassite royal inscriptions record work at the ziggurats - but no published second-millennium town estimate puts either above the 10,000 line, so they are absent for lack of a figure rather than for lack of life)",
                 "Nineveh: the Ishtar temple is rebuilt under Mitanni overlordship, but the town around it stays "
                 "outside the ten-city selection until the 1400 BCE anchor",
                 "Shangqiu: no excavated Shang enclosure estimate exists at this anchor",
                 "Lachish and Hazor (Levantine walled towns below the 10,000 floor)"],
       notes_extra="Avaris 100,000 -> 30,000 and the removal of Nekhen are the two largest single changes in the Bronze Age half of the dataset. The southern Mesopotamian cities are kept in the ten-city selection as declining entries rather than deleted, because Kassite temple building at Uruk and Nippur is attested throughout this window.",
       area_note="Not established for Babylon at this anchor: the Old Babylonian levels lie under the modern "
           "water table, and the ~850-900 ha walled area is Nebuchadnezzar II's, six centuries later",
       search="Tell el-Daba Avaris Egypt Hyksos; Babylon ruins Iraq; Erlitou China palace foundation; Knossos Crete palace; Hattusa Bogazkale Lion Gate; Warka Uruk Inanna temple Kassite"),

    dp(8, 1400, 1201, "BCE",
       [item("Thebes", 60000, 50000, 80000),
        item("Babylon", 40000, 30000, 50000),
        item("Memphis", 30000, 20000, 40000),
        item("Zhengzhou", 25000, 20000, 30000),
        item("Mycenae", 25000, 15000, 35000,
             why="the shaft-grave principality of c. 1600-1500 BCE grows into a town behind the citadel; the figure is a footprint estimate, not a register"),
        item("Uruk", 25000, 15000, 30000),
        item("Knossos", 20000, 15000, 25000),
        item("Nippur", 20000, 12000, 25000),
        item("Nineveh", 15000, 10000, 20000),
        item("Hattusa", 15000, 10000, 20000)],
       "Ahmose I takes Avaris and expels the Hyksos c. 1530 BCE, ending the delta dynasty.",
       "No per-century Egyptian population figures exist, so Thebes and Memphis are method-derived from footprint, not sourced totals.",
       COMPI + " Egyptian values are derived with Kemp's household method; Avaris is excluded because the Hyksos expulsion c. 1530 BCE ended it.",
       "Low-to-moderate; the Egyptian sequence is method-derived, the Shang and Aegean values rest on excavated footprints",
       entrants=["Zhengzhou (Erligang/Shang walled city, inner town ~300 ha)",
                 "Nineveh returns with the Middle Assyrian restoration of the Ishtar temple under Ashur-uballit I (c. 1363-1328 BCE)",
                 "Mycenae (carried from this anchor on the late 16th-15th century citadel build-out)"],
       declines=["Avaris gone after the Hyksos expulsion (c. 1530 BCE)",
                 "Erlitou exits: it loses its elite functions c. 1530-1500 BCE as Zhengzhou takes over",
                 "Kish exits with no figure of its own at this anchor: the new Kassite royal city drew off the "
                 "region's royal role, leaving Kish a temple town (Knott 2016)",
                 "Shangqiu falls out: no excavated Shang enclosure supports a town here once Zhengzhou is counted",
                 "Tiryns and Athens are not counted: each is a citadel of a few hectares at this anchor, so the compilation's 10,000-15,000 is not carried"],
       holds=["Babylon held at 40,000 through the Kassite period",
              "Uruk held at 25,000 and Nippur at 20,000 on the Kassite temple endowments (Karaindash at the Inanna temple; the Ekur at Nippur)",
              "Thebes 30,000 -> 60,000 on the 18th-Dynasty temple economy (method-derived and disclosed)"],
       area_note="Not established for Thebes at this anchor: the Waset temple-city footprint has no surveyed residential area",
       search="Thebes Luxor Karnak Amenhotep III; Zhengzhou Shang walled city Erligang; Mycenae Lion Gate; Hattusa Bogazkale; Knossos throne room"),

    dp(9, 1200, 1001, "BCE",
       [item("Thebes", 60000, 50000, 80000),
        item("Anyang", 50000, 50000, 150000,
             why="Yinxu's ~3,000 ha is a scattered network of lineage and workshop clusters; 50,000 is the conservative floor, well below the 100,000-200,000 that naive area scaling would produce"),
        item("Babylon", 50000, 30000, 60000),
        item("Pi-Ramses", 45000, 30000, 70000),
        item("Memphis", 30000, 20000, 40000),
        item("Mycenae", 25000, 15000, 35000),
        item("Uruk", 25000, 15000, 30000),
        item("Nippur", 20000, 12000, 25000),
        item("Hattusa", 15000, 10000, 20000),
        item("San Lorenzo", 15000, 10000, 20000)],
       "Egypt's court moves to the delta at Pi-Ramses as the eastern Mediterranean starts to unravel.",
       "Pi-Ramses 160,000 was a compilation figure; the Qantir magnetometry supports 30,000-70,000.",
       COMPI + " Pi-Ramses follows the OEAI Qantir reports (Franzmeier; Pichon 2019).",
       "Low-to-moderate; Anyang and Pi-Ramses are both highly uncertain, and Hattusa is destroyed within this window",
       entrants=["Pi-Ramses (Ramesside capital from c. 1270 BCE)", "San Lorenzo (Olmec, final occupation)"],
       declines=["Babylon 40,000 -> 50,000 under the early Kassite building programme (Kurigalzu)",
                 "Knossos destroyed c. 1380-1200 BCE and no longer qualifies",
                 "Zhengzhou declined after c. 1400 BCE in favour of Anyang",
                 "Nineveh exits: Tukulti-Ninurta I (1243-1207 BCE) moved the royal residence to Kar-Tukulti-Ninurta, leaving Nineveh a temple quarter below this line"],
       holds=["Hattusa held at 15,000 at the 1200 BCE anchor; the city is burnt and abandoned c. 1190-1180 BCE, so it is absent from every later row",
              "Uruk held at 25,000 and Nippur at 20,000 on continuing Kassite royal inscriptions at both sanctuaries",
              "Anyang's end (Zhou conquest, c. 1046 BCE) falls just outside this window, so this is its last appearance"],
       area_note="Not established for Thebes at this anchor: no surveyed residential area for the Waset temple city",
       proxy="1046 BCE for Anyang's fall; 1190 BCE for Hattusa's destruction",
       search="Pi-Ramses Qantir Egypt temple; Anyang Yinxu oracle bones; Thebes Karnak Ramesses; Babylon Kassite brickwork; San Lorenzo Olmec colossal heads"),

    dp(10, 1000, 801, "BCE",
       [item("Babylon", 50000, 30000, 70000, area=8.5,
             area_src="850-900 ha walled (Van De Mieroop 1997), largely unoccupied until the 7th century BCE",
             dens_note="Iron Age II occupation covered only part of the walled area"),
        item("Thebes", 50000, 30000, 60000),
        item("Memphis", 40000, 30000, 50000),
        item("Luoyang", 30000, 20000, 50000,
             why="Western Zhou Luoyang (the Chengzhou/Loucheng remains, ~6 km2, most of it non-residential): 30,000 is deliberately below the compilation's 50,000"),
        item("San Lorenzo", 13000, 10000, 15000)],
       "After the Bronze Age collapse, Sumerian city populations disperse into smaller towns while Babylon strengthens.",
       "Five published figures instead of ten is a deliberate result - the missing entries are left blank rather than padded with guesses.",
       COMPI + " Anyang and Pi-Ramses are excluded because their documented ends (c. 1046 and c. 1100 BCE) precede this anchor.",
       "Low; this is the dataset's least documented century, with no registers and few excavated town plans",
       declines=["Pi-Ramses abandoned c. 1100 BCE when the Pelusiac branch of the Nile silted up (the court moved to Tanis)",
                 "Anyang exits with the Zhou conquest c. 1046 BCE",
                 "Thebes 60,000 -> 50,000 with the end of the New Kingdom",
                 "Nineveh shrinks to a town below the threshold during the Assyrian dark age (c. 1050-883 BCE)",
                 "Uruk 25,000 exits: Aramaean and Sutaean pressure after the fall of Kassite Babylonia "
                 "(c. 1155 BCE) contracted the old Sumerian cities to their temple mounds, and no town scale "
                 "returns before the Neo-Babylonian kings (Brinkman 1968)",
                 "Nippur 20,000 exits: Kassite rule collapsed c. 1155 BCE, and Aramaean tribal settlement with the "
                 "decay of the central Babylonian canals emptied the Middle Babylonian quarters, though the Ekur "
                 "kept its priests and royal inscriptions into the post-Kassite centuries "
                 "(Brinkman 1968; Knott 2016)"],
       holds=["Mycenae is absent here: the palace and lower town go out of use c. 1200 BCE and the site "
              "continues only as a small settlement (French 2002)",
              "Tiryns is absent here: the citadel and Lower Town are abandoned with the palatial system "
              "c. 1200 BCE (Kilian 1981)",
              "Hattusa is absent here: burnt and abandoned c. 1190-1180 BCE, the mound stays essentially "
              "unoccupied until the Phrygian re-settlement (Seeher 2011)",
              "Knossos is absent here: the Last Palace burns c. 1200 BCE and the tell never becomes a town "
              "again (Whitelaw 2004)",
              "Zhengzhou is absent here: eclipsed by Anyang after c. 1400 BCE and never re-urbanised at "
              "scale (Liu & Chen 2012)"],
       unranked=["Qiyi (no specialist estimate exists at all: removed from the dataset)",
                 "Jerusalem (~2,000 in the Iron I phase, below threshold: removed from this row)",
                 "Susa (weakened after the Babylonian counter-strikes c. 1025 BCE)", "Haojing"],
       notes_extra="Haojing's 100,000 is removed: no walls or large enclosure have been identified at the Fenghao sites, so the figure rests on nothing.",
       search="Babylon Iron Age ruins; Thebes Egypt 21st dynasty; Memphis Egypt Saqqara; Luoyang Western Zhou Loucheng; San Lorenzo Olmec"),

    dp(11, 800, 601, "BCE",
       [item("Nimrud", 70000, 50000, 80000),
        item("Babylon", 60000, 40000, 80000),
        item("Memphis", 48000, 30000, 50000),
        item("Thebes", 40000, 30000, 50000),
        item("Linzi", 30000, 20000, 50000),
        item("Kaushambi", 30000, 20000, 40000),
        item("Luoyang", 30000, 20000, 40000),
        item("Nineveh", 20000, 15000, 30000,
             why="still a provincial town: Nineveh only becomes a metropolis after Sennacherib makes it capital in 705 BCE"),
        item("Carthage", 20000, 10000, 30000,
             why="foundation tradition 814 BCE; a Phoenician trading settlement of this scale is the defensible start point"),
        item("Xiadu", 20000, 15000, 30000)],
       "Assyria rebuilds Kalhu as an arsenal city, stocked by mass deportation from conquered lands.",
       "Nineveh stays modest here because its 750 ha Neo-Assyrian peak begins only after 705 BCE.",
       COMPI + " Nimrud, Nineveh and Kalhu follow Reade and Parpola; Carthage follows Lancel's excavation sequence.",
       "Low-to-moderate; the Assyrian and Babylonian entries are survey-anchored, the Greek and Indian ones are area models",
       entrants=["Nimrud (Assyrian capital from 879 BCE)", "Carthage (Phoenician foundation, tradition 814 BCE)",
                 "Nineveh re-enters at 20,000 as Assyrian power recovers", "Linzi, Xiadu and Kaushambi enter as the Chinese and Gangetic urban network re-expands"],
       declines=["Thebes 50,000 -> 40,000 under the fragmented 22nd-23rd Dynasties",
                 "San Lorenzo exits: the Olmec heartland is depopulated by c. 900 BCE"],
       holds=["Haojing is gone with the end of Western Zhou in 771 BCE", "Memphis 40,000 -> 48,000 as the Saite dynasty approaches"],
       unranked=["Jerusalem (10,000-20,000 in Iron Age II; the compilation's 40,000 exceeds what ~50-65 ha of walled ground supports)",
                 "Susa (revived c. 770-750 BCE under Shutruk-Nahhunte II, just outside this window)"],
       search="Nimrud Kalhu palace reliefs; Babylon walls; Memphis Egypt; Thebes Karnak 22nd dynasty; Carthage Tunisia topheth"),

    dp(12, 600, 401, "BCE",
       [item("Babylon", 175000, 150000, 200000, area=8.5,
             why="Nebuchadnezzar II's 850-900 ha walled city at 150-250 persons/ha gives 150,000-200,000 (Van De Mieroop 1997; Baker; George)"),
        item("Linzi", 80000, 60000, 150000),
        item("Carthage", 80000, 50000, 150000),
        item("Xiadu", 60000, 40000, 100000),
        item("Kaushambi", 60000, 40000, 80000),
        item("Thebes", 40000, 20000, 40000,
             why="reduced from 50,000: the Assyrian sack of Thebes in 663 BCE ended the city's primacy"),
        item("Memphis", 40000, 30000, 50000),
        item("Luoyang", 40000, 30000, 50000),
        item("Rome", 35000, 25000, 50000,
             why="Cornell's reading of Regal/early Republican Rome: one of the largest settlements in Italy after the forum was drained c. 600 BCE, but far below the medieval compilations' claims"),
        item("Veii", 25000, 20000, 30000)],
       "Nebuchadnezzar II rebuilds Babylon into the largest walled city the world had yet seen.",
       "Babylon's first-listed estimate now rests on the 850-900 ha walled area, not on a compilation table alone.",
       COMPI + " Babylon: Van De Mieroop 1997 with the JRA footprint survey; Rome: Cornell 1995.",
       "Low-to-moderate; Babylon and the Yan/Qi capitals have surveyed areas, the Italian and Egyptian values are modelled",
       entrants=["Rome enters the ten-city selection at 35,000 - it was absent from the earlier rows of the dataset",
                 "Veii and the Etruscan cities at their maximum", "Marib removed: no peer-reviewed estimate supports 45,000",
                 "Jerusalem removed: destroyed by Nebuchadnezzar in 586 BCE and largely unoccupied through this period"],
       declines=["Nineveh exits: sacked and destroyed in 612 BCE by the Babylonians and Medes",
                 "Nimrud exits with the same sack of 612 BCE: Kalhu was burnt and never re-urbanised, shrinking to a village on the mound",
                 "Thebes 40,000 held after the 663 BCE sack, then declines at the next anchor",
                 "Xiadu 20,000 -> 60,000 (a rise, logged here as the anchor moves) as Yan's southern seat consolidates "
                 "after the partition of Jin in 453 BCE; King Zhao's patronage, 311-279 BCE, belongs to the "
                 "next columns"],
       holds=["Kaushambi held at 60,000 as the leading Kuru-Panchala city before Pataliputra overtakes it"],
       unranked=["Cerveteri 20,000 (outside the ten-city selection)", "Susa", "Marib"],
       search="Babylon Ishtar gate reconstruction; Linzi Qi wall foundations; Carthage ancient harbours; Xiadu Yan capital; Rome Servian wall"),

    dp(13, 400, 301, "BCE",
       [item("Pataliputra (Patna)", 200000, 150000, 300000,
             why="scaled from Erdosy's ~1,200 ha Mauryan fortified rectangle, not from the compilation's 400,000"),
        item("Alexandria", 200000, 100000, 250000,
             why="founded 331 BCE: the grid and royal quarter were laid out, but the population build-up takes the whole Ptolemaic century"),
        item("Linzi", 200000, 150000, 250000),
        item("Carthage", 120000, 80000, 200000),
        item("Xiadu", 100000, 80000, 150000),
        item("Babylon", 100000, 80000, 175000),
        item("Rome", 80000, 60000, 100000),
        item("Kaushambi", 80000, 60000, 100000),
        item("Luoyang", 80000, 60000, 100000),
        item("Taranto", 60000, 40000, 80000)],
       "Chandragupta founds the Mauryan empire at Pataliputra as Alexander's generals carve up Egypt.",
       "Alexandria enters the ten-city selection with a deliberately low founding value rather than the compilation's 300,000-500,000.",
       COMPI + " Pataliputra: Erdosy 1985 and the Cambridge World History regional study; Alexandria: Fraser 1972.",
       "Low-to-moderate; the Chinese and Indian entries rest on surveyed enclosure areas, the Mediterranean ones partly on texts",
       entrants=["Pataliputra (Mauryan capital from c. 324 BCE)", "Alexandria (founded 331 BCE)",
                 "Taranto (Tarentum at its Magna Graecia peak)"],
       declines=["Memphis falls outside the ten-city selection: the Ptolemaic court ruled from Alexandria and the Delta, "
                 "and the old capital's residential mass is not attested at this anchor",
                 "Thebes falls outside the ten-city selection: Ashurbanipal sacked it in 663 BCE, the Saite court then ruled "
                 "from Sais and the Persian satrap from Memphis, so Karnak kept its temple economy while the "
                 "administrative population went north (Hassan 1993)",
                 "Babylon 175,000 -> 100,000 after Xerxes damaged the temples (484 BCE) and Seleucus I moved the regional population to Seleucia (c. 305 BCE)",
                 "Veii gone: Rome took the Faliscan city in 396 BCE and its territory",
                 "Athens stays outside the ten-city selection here: the attested figures count Attica's adult citizens, metics and "
                 "slaves rather than a walled urban footprint, so they are not comparable with this row's "
                 "town estimates (Hansen 1991)"],
       holds=["Xiadu 100,000 as Yan's northern capital", "Rome 35,000 -> 80,000 through the early Republican consolidation of Latium (Cornell 1995)"],
       unranked=["Cerveteri", "Syracuse (its claimed size rests on Diodorus' army tallies, not on any surveyed footprint)", "Xinzheng", "Shangqiu"],
       proxy="331 BCE for Alexandria's founding; c. 324 BCE for Mauryan Pataliputra",
       search="Pataliputra Kumhrar pillared hall; Alexandria Egypt grid plan; Linzi Qi ruins; Carthage Punic walls; Xiadu Yan foundry quarters"),

    dp(14, 300, 201, "BCE",
       [item("Alexandria", 300000, 200000, 400000),
        item("Pataliputra (Patna)", 300000, 200000, 400000),
        item("Linzi", 250000, 150000, 300000),
        item("Carthage", 200000, 100000, 250000,
             why="the Punic core of ~300-325 ha (Lancel) supports 100,000-250,000; the widely quoted 500,000 is a siege-refugee figure from Appian"),
        item("Rome", 120000, 80000, 150000),
        item("Antioch", 100000, 60000, 150000,
             why="one of the four Seleucid capitals, laid out on ~17.5-21 km2 of walled ground including open slopes"),
        item("Seleucia", 100000, 50000, 200000, why="Seleucus I's Tigris capital, ~550 ha (Adams 1965)"),
        item("Luoyang", 80000, 50000, 100000),
        item("Xiadu", 80000, 50000, 100000),
        item("Babylon", 80000, 50000, 120000)],
       "The First Punic War opens the contest between Rome and Carthage for the western Mediterranean.",
       "Carthage's 500,000 is replaced by the 100,000-250,000 archaeological consensus (Lancel; Hoyos).",
       COMPI + " Carthage: Lancel 1995, Hoyos 2011; Seleucia: Adams 1965.",
       "Low-to-moderate; Carthage, Rome and Alexandria are well cited, the Chinese entries use upper bounds",
       entrants=["Antioch and Seleucia (Seleucid foundations, c. 300 BCE)"],
       declines=["Babylon 100,000 -> 80,000 as Seleucus I moved the court's population to Seleucia (c. 305 BCE)",
                 "Xiadu 100,000 -> 80,000 as Warring States fortifications were redrafted",
                 "Kaushambi falls outside the ten-city selection with no published figure at this anchor: the compilation's "
                 "180,000 is an aggressive upper bound the excavated mounds at Kosam do not support "
                 "(Smith 2006; Erdosy 1985)"],
       holds=["Rhodes excluded from this point onward: its walls enclose ~440 ha but much is non-residential, and the 200,000 flat line was never supported (Fairbank; Gabrielsen)",
             "Taranto 60,000 -> removed after Rome's submission of the city in 272 BCE"],
       unranked=["Rhodes 60,000 (outside the ten-city selection)", "Kaushambi 60,000", "Qufu", "Shangqiu", "Taranto 55,000",
                 "Memphis recovers as a Ptolemaic nome capital under the early Ptolemies, but stays under the "
                 "line until it re-enters the ten-city selection at the 200 BCE anchor"],
       search="Alexandria Egypt Brucheion; Pataliputra Mauryan palisade; Linzi Qi walls; Carthage Tophet; Rome republican walls"),

    dp(15, 200, 1, "BCE",
       [item("Alexandria", 300000, 200000, 500000),
        item("Pataliputra (Patna)", 300000, 200000, 400000),
        item("Rome", 200000, 150000, 250000,
             why="Rome overtakes every rival as the republican conquest state funnels tribute, slaves and grain into the city"),
        item("Linzi", 200000, 150000, 250000),
        item("Chang'an", 200000, 150000, 250000,
             why="Western Han capital re-established 202-200 BCE; the population only reaches the AD 2 register figure of 246,200 gradually"),
        item("Seleucia", 200000, 50000, 200000),
        item("Carthage", 150000, 50000, 200000,
             why="the Punic city on the eve of the Third Punic War; destroyed in 146 BCE, so this is its final appearance"),
        item("Antioch", 150000, 100000, 250000),
        item("Memphis", 100000, 60000, 150000,
             why="re-enters under the Ptolemies: still Egypt's second city and the religious capital before Alexandria's monopoly tightened"),
        item("Babylon", 100000, 60000, 120000)],
       "Carthage burns in 146 BCE while the Han court rebuilds Chang'an as China's imperial capital.",
       "Carthage's 150,000 here is Punic, before the 146 BCE destruction; the site is then outside the ten-city selection for 117 years.",
       COMPI + " Xianyang is excluded: it was burnt in 206 BCE, before this anchor, and its population is inseparable from Chang'an.",
       "Low-to-moderate; the Roman, Egyptian and Babylonian entries are best supported, the Indian one is interpolated between Mauryan and Gupta peaks",
       entrants=["Chang'an (as the Han western capital)", "Memphis re-enters at 100,000 under Ptolemaic and then Roman Egypt"],
       declines=["Carthage 200,000 -> 150,000 across the Second Punic War (Zama, 202 BCE), then destroyed in 146 BCE",
                 "Luoyang leaves the ten-city selection: the Han court moved west to Chang'an in 202 BCE and the city kept only its commandery-administration scale",
                 "Pataliputra held at 300,000 only until the Mauryan collapse c. 185 BCE",
                 "Xiadu, Xinzheng and Shangqiu all exit with the Qin conquests (230-221 BCE)",
                 "Xianyang never appears: burnt by Xiang Yu in 206 BCE"],
       holds=["Rome 120,000 -> 200,000 as the imperial tribute economy forms", "Seleucia 200,000 at its Parthian peak"],
       unranked=["Kaushambi abandoned after the Mauryan collapse c. 185 BCE; Linzi continues at its Qi-era scale in the ten-city selection",
                 "Rhodes (a Roman-era town of 15,000-30,000)", "Qufu",
                 "Taranto (Hannibal held the town from 212 BCE until Fabius Maximus retook it for Rome in 209 BCE, and the damage to its Sallentine plain kept it outside the ten-city selection in the second century BCE)"],
       search="Rome republican forum; Alexandria Egypt royal quarter; Chang'an Han foundations; Seleucia Tell Umar; Babylon Ishtar gate"),

    dp(16, 1, 99, "CE",
       [item("Rome", 600000, 450000, 800000),
        item("Alexandria", 450000, 300000, 500000),
        item("Pataliputra (Patna)", 300000, 200000, 400000),
        item("Chang'an", 250000, 200000, 350000,
             why="the AD 2 Hanshu register gives 246,200 people inside the walls and 682,468 for the Jingzhao metropolitan commandery"),
        item("Linzi", 200000, 100000, 250000),
        item("Luoyang", 200000, 100000, 250000),
        item("Seleucia", 200000, 50000, 200000),
        item("Antioch", 150000, 100000, 250000),
        item("El Mirador", 150000, 100000, 200000),
        item("Memphis", 80000, 50000, 120000,
             why="Egypt's second city under the Principate: the Ptah temple economy and the nome archive centre outlive Alexandria's monopoly")],
       "Augustus finds Rome brick and leaves it marble, with a state grain dole feeding the capital.",
       "Rome's range spans Storey's 450,000 to the annona-based 800,000; Chang'an uses the AD 2 census register.",
       COMPI + " Rome: Storey 1997 for the floor, Lo Cascio 1994 and Morley 1996 for the ceiling; Chang'an: Bielenstein 1947.",
       "Moderate for the first four entries (documented registers and grain lists); low for the Mesoamerican and Indian entries",
       entrants=["Memphis re-enters the ten-city selection as the Roman nome capital of Lower Egypt",
                 "El Mirador (Late Preclassic Maya lowlands)",
                 "Teotihuacan is first carried at the next anchor: its grid appears in the 1st century CE"],
       declines=["Babylon falls outside the ten-city selection: c. 305-300 BCE Seleucus I moved the region's administration "
                 "and court to his new Seleucia on the Tigris, and the lower Euphrates channel began shifting "
                 "across the old city (Appian, Syr. 57-58; Van De Mieroop 1997)",
                 "Memphis 100,000 -> 80,000 as Alexandria takes the royal residence, the customs and the grain fleet",
                 "Xianyang gone since 206 BCE"],
       holds=["Rhodes dropped from every row from here on: after Delos became a free port in 167 BCE it was no longer a metropolis"],
       unranked=["Carthage after the 146 BCE destruction: nothing fills the Punic shells until the Augustan refoundation of c. 29 BCE, and the colony only re-enters the ten-city selection in the 2nd century CE",
                 "Babylon 50,000", "Jiankang (still a county town, not yet a capital)"],
       notes_extra="The old file kept Carthage at 500,000 through this anchor even though it recorded the 146 BCE destruction in its own notes; the city is now absent from 146-29 BCE and re-enters at colonial scale.",
       search="Rome Augustan marble city; Alexandria Egypt royal quarter; Chang'an Han Weiyang palace; El Mirador Mirador basin; Carthage Roman baths"),

    dp(17, 100, 199, "CE",
       [item("Rome", 1000000, 450000, 1200000,
             why="the first city anywhere past a million on the annona reading; Storey's density method still allows 450,000, shown as the range floor"),
        item("Alexandria", 500000, 300000, 500000),
        item("Pataliputra (Patna)", 350000, 200000, 400000,
             why="Cambridge World History places the imperial peak between the 2nd century BCE and the 3rd century CE"),
        item("Luoyang", 300000, 200000, 500000,
             why="Later Han capital from 25 CE: ~200,000 intramural and ~500,000 for greater Luoyang (Bielenstein 1976)"),
        item("Antioch", 250000, 150000, 250000),
        item("Chang'an", 150000, 100000, 250000,
             why="sacked in 23 CE during the fall of Wang Mang and reduced to a regional city once the court moved to Luoyang in 25 CE"),
        item("Linzi", 150000, 100000, 200000,
             why="Emperor Wu's transfers of wealthy households to Chang'an and the imperial mausoleum towns drained the old Qi capital"),
        item("Seleucia", 150000, 50000, 200000),
        item("Carthage", 100000, 60000, 200000),
        item("Teotihuacan", 70000, 60000, 80000,
             why="the grid and Pyramid of the Sun appear in the 1st century CE; the 100,000 plateau comes later")],
       "Trajan's Rome is the first city anywhere to reach a million, fed by Egypt's state grain fleet.",
       "The 1,000,000 figure is the annona-based consensus; Storey's household-density method is retained as the range floor.",
       COMPI + " Rome: Storey 1997 versus Lo Cascio 1994 and Morley 1996 (both schools kept in the range).",
       "Moderate for the first four entries; low for Teotihuacan and the Indian entries, where no register survives",
       entrants=["Teotihuacan enters - the previous dataset omitted one of the Americas' largest pre-industrial cities entirely",
                 "Carthage re-enters at 100,000: the colony filled out through the Julio-Claudian and Flavian grain trade"],
       declines=["Chang'an 250,000 -> 150,000 after the 23 CE sack and the loss of capital status",
                 "Linzi 200,000 -> 150,000 through the Han population transfers",
                 "Seleucia 200,000 -> 150,000 on the way to its destruction by Avidius Cassius in 165 CE"],
       holds=["Alexandria held at its Delia/Scheidel ceiling of 500,000", "El Mirador absent: abandoned c. 150 CE inside this window"],
       unranked=["El Mirador (abandoned c. 150 CE)",
                 "Babylon 40,000 continues outside the ten-city selection: the drain of people and administration to Seleucia and "
                 "then Sasanian Ctesiphon left it a temple town (Adams 1965; Van De Mieroop 1997)",
                 "Memphis 60,000 stays outside the ten-city selection: under Roman rule Egypt's administration, tax and grain "
                 "export ran through Alexandria, leaving Memphis a nome town with its Ptah and Apis cults "
                 "(Bagnall & Frier 1994)"],
       search="Rome Trajan's Forum and markets; Luoyang Han capital; Alexandria Serapeum; Teotihuacan Pyramid of the Sun; Antioch Turkey mosaics"),

    dp(18, 200, 299, "CE",
       [item("Rome", 1000000, 450000, 1200000),
        item("Alexandria", 400000, 300000, 500000),
        item("Pataliputra (Patna)", 350000, 200000, 400000),
        item("Luoyang", 250000, 200000, 500000,
             why="burnt and evacuated by Dong Zhuo in 190 CE; the Jin reunification (265 CE) restores it as capital"),
        item("Antioch", 250000, 150000, 250000),
        item("Carthage", 180000, 100000, 250000,
             why="Septimius Severus' patronage (after 193 CE) made African Carthage the empire's second western city"),
        item("Ctesiphon", 150000, 100000, 400000,
             why="the Parthian, then Sasanian, royal residence on the Tigris; its al-Mada'in conurbation exceeded 1,500 ha (Adams 1965)"),
        item("Chang'an", 100000, 50000, 150000),
        item("Teotihuacan", 85000, 60000, 100000),
        item("Seleucia", 60000, 50000, 150000,
             why="never recovered from the 165 CE sack and was absorbed into the Ctesiphon conurbation")],
       "Septimius Severus' patronage turns Carthage into the grain capital of the Latin West.",
       "Roman Carthage reaches 100,000-300,000 (Grocock & Wilson, Carthage Papers), second only to Rome in the West.",
       COMPI + " Roman Carthage: Grocock & Wilson in Carthage Papers (JRA Suppl. 28); Ctesiphon: Adams 1965.",
       "Low-to-moderate; several entries use published upper bounds, Seleucia sits deliberately inside its post-165 CE decline",
       entrants=["Ctesiphon (Parthian royal residence, then Sasanian capital from 226 CE)"],
       declines=["Seleucia 150,000 -> 60,000: sacked in 165 CE and again under Septimius Severus (c. 194 CE)",
                 "Chang'an 150,000 -> 100,000 after Dong Zhuo's evacuation of the court in 190 CE",
                 "Alexandria 500,000 -> 400,000 after the suppressions of the 270s (Zenobia's revolt, Domitius Domitianus)"],
       holds=["Rome held at 1,000,000 through the Severan age - the regionary building counts of c. 312 CE support the plateau"],
       unranked=["Linzi falls out as an ordinary commandery town with no figure reaching the ten-city selection at this "
                 "anchor (Bielenstein 1947; Beck 1986)",
                 "Babylon 30,000 continues outside the ten-city selection, emptied toward Seleucia and Ctesiphon while the "
                 "Euphrates channel shifted across its quarters (Adams 1965; Van De Mieroop 1997)",
                 "Memphis 50,000 stays outside the ten-city selection as the Roman administration and the Nile grain trade ran "
                 "through Alexandria (Bagnall & Frier 1994)",
                 "Kaushambi stays outside the ten-city selection: the Mauryan court moved to Pataliputra c. 300 BCE and the "
                 "Yamuna's floods cut into the old town, leaving a cult site marked by Ashoka's pillar "
                 "(Smith 2006; Erdosy 1985)"],
       search="Rome Severan era; Carthage Antonine baths; Luoyang Eastern Han; Teotihuacan Avenue of the Dead; Ctesiphon Taq Kasra"),

    dp(19, 300, 399, "CE",
       [item("Rome", 900000, 650000, 1100000,
             why="the Regionary Catalogues (c. 312 CE) count 46,392 insulae against 1,797 domus - the base of both the minimalist and maximalist readings"),
        item("Constantinople", 320000, 300000, 400000,
             why="Constantine's refoundation (330 CE) plus the Notitia urbis (c. 425) give ~320,000-350,000 by mid-century (Mango)"),
        item("Alexandria", 300000, 200000, 450000,
             why="contraction after Diocletian's siege of 297-298 CE and the diversion of grain to the new capital"),
        item("Pataliputra (Patna)", 300000, 200000, 400000),
        item("Carthage", 250000, 150000, 300000),
        item("Luoyang", 250000, 200000, 300000,
             why="Western Jin capital 265-311 CE; sacked in 311 during the War of the Eight Princes"),
        item("Jiankang", 200000, 100000, 300000,
             why="Eastern Jin capital from 317 CE: the northern refugee migrations turned the Yangzi town into a real city"),
        item("Antioch", 200000, 120000, 250000),
        item("Ctesiphon", 150000, 100000, 400000),
        item("Chang'an", 100000, 50000, 150000)],
       "Constantine refounds Byzantium in 330 CE with its own senate, and the new Rome fills in a generation.",
       "Constantinople's 320,000 is a mid-century value: Byzantium before 330 CE is the same entity, not a second city.",
       COMPI + " Constantinople: Mango 1959 with Ward-Perkins' comparison against Rome; Jiankang: Chittick 2020.",
       "Low-to-moderate; the Roman and Egyptian entries are the best documented, Antioch and Ctesiphon are area-scaled",
       entrants=["Constantinople (refounded 330 CE)", "Jiankang (Eastern Jin capital, 317 CE)"],
       declines=["Seleucia exits permanently: destroyed after 165 CE and absorbed by Ctesiphon - the old dataset froze it at 200,000 for 240 more years",
                 "Rome 1,000,000 -> 900,000 after the 3rd-century crisis and the 330 CE capital transfer",
                 "Alexandria 400,000 -> 300,000 after the 297-298 CE siege"],
       holds=["Carthage 180,000 -> 250,000 as the African grain capital", "Antioch 200,000 (Liebeschuetz's 4th-century figure)"],
       unranked=["Teotihuacan 95,000 (outside the ten-city selection here; returns at the next anchor)", "Pataliputra, at 300,000, is carried in the ten-city selection",
                 "Linzi (an ordinary commandery town since the Han deported Qi's households west, with no Jin-period count of its own)",
                 "Babylon under the Sasanians: a small town among the temple ruins, outside the ten-city selection (Radner 2020)"],
       proxy="330 CE for Constantinople's refoundation; 361 CE for the Ammianus figure",
       search="Rome Regionary catalogues; Constantinople Theodosian walls; Alexandria late antique; Ctesiphon Sasanian palace; Jiankang Nanjing Six Dynasties"),

    dp(20, 400, 499, "CE",
       [item("Rome", 700000, 400000, 800000,
             why="the annona entitlement list still runs to ~800,000 (John of Antioch), but the 410 CE Visigothic sack begins a steep contraction"),
        item("Constantinople", 480000, 350000, 600000,
             why="Theodosius II's walls (413-414 CE) and the doubling of the dole under Valens: ~480,000-500,000 before the 440s"),
        item("Jiankang", 350000, 200000, 500000),
        item("Carthage", 300000, 200000, 400000),
        item("Alexandria", 250000, 150000, 400000),
        item("Pataliputra (Patna)", 250000, 150000, 350000),
        item("Ctesiphon", 200000, 100000, 400000),
        item("Antioch", 200000, 120000, 250000),
        item("Teotihuacan", 100000, 60000, 140000,
             why="the Xolalpan-Metepec plateau: ~2,000 ha of apartment compounds (Smith et al. 2019: 100,000, range 60,000-140,000)"),
        item("Chang'an", 100000, 50000, 200000,
             why="a divided northern China's regional city until the Sui refoundation of 582-600 CE")],
       "Rome's grain dole still feeds hundreds of thousands when Alaric sacks the city in 410 CE.",
       "Rome's 5th-century figure is the last century of annona-scale provisioning; it collapses after the 537-540 Gothic war.",
       COMPI + " Rome: Wickham 2005 on the 5th-century dole; Constantinople: Mango; Teotihuacan: Smith et al. 2019.",
       "Low-to-moderate; the Roman and Byzantine figures are the most contested, Antioch and Ctesiphon are area-scaled",
       entrants=["Teotihuacan re-enters at its 100,000 plateau"],
       declines=["Rome 900,000 -> 700,000 after the Visigothic sack of 410 CE and the loss of African grain",
                 "Luoyang 200,000 -> 90,000 after the 311 CE sack and the Later Qin warfare, dropping it outside the ten-city selection; the Northern Wei court declares it the new capital in 493 CE",
                 "Pataliputra 300,000 -> 250,000 with the late Gupta contraction"],
       holds=["Constantinople 320,000 -> 480,000 (Theodosian walls, dole expansion)",
             "Alexandria 300,000 -> 250,000 continuing the post-298 contraction"],
       unranked=["Luoyang 90,000 between the 311 CE sack and the Northern Wei refoundation of 493 CE", "Ephesus", "Trier", "Mediolanum"],
       search="Rome 5th century; Constantinople Theodosius II; Jiankang Liang dynasty; Carthage late Roman; Teotihuacan Xolalpan compounds"),

    dp(21, 500, 599, "CE",
       [item("Constantinople", 480000, 400000, 600000,
             why="Ward-Perkins: ~500,000 between 500 and 540 CE, with scholarly claims to 600,000 before the Justinianic Plague of 541-542"),
        item("Jiankang", 450000, 300000, 500000,
             why="the Liang peak under northern refugee migration (Chittick 2020; Ge Jianxiong's register-based estimates)"),
        item("Luoyang", 400000, 300000, 500000,
             why="Northern Wei capital 493-534 CE: a genuine revival, not a carry-forward, ending with the 534 CE split"),
        item("Ctesiphon", 250000, 100000, 400000),
        item("Alexandria", 200000, 150000, 300000),
        item("Antioch", 150000, 100000, 250000,
             why="after the 526 and 528 CE earthquakes and the 540 CE Persian sack"),
        item("Chang'an", 150000, 50000, 200000),
        item("Rome", 100000, 30000, 150000,
             why="below 100,000 by 500 CE: the 455 CE Vandal sack cut the grain supply and the 537-540 Gothic war emptied the suburbs"),
        item("Teotihuacan", 100000, 60000, 140000),
        item("Pataliputra (Patna)", 100000, 50000, 250000,
             why="the Gupta state's collapse and the Hun incursions c. 500 CE ended the city's imperial role")],
       "Justinian's Constantinople is at its height when the plague of 541 arrives.",
       "The old file's five-way 500,000 tie is replaced by ordered, individually sourced estimates.",
       COMPI + " Constantinople: Ward-Perkins 2007 and Mango; Jiankang: Chittick 2020; Rome: Wickham 2005.",
       "Low-to-moderate; the first two entries are well argued, the Indian and Mesoamerican entries are inferences",
       entrants=["Luoyang re-enters at 400,000 as the Northern Wei capital (493-534 CE)", "Kannauj absent here: Kanyakubja only rises under Harsha (606-647 CE)"],
       declines=["Rome 700,000 -> 100,000: the 455 CE Vandal sack and the 537-540 Gothic war ended annona-scale provisioning",
                 "Carthage exits: captured by the Vandals in 439 CE and reduced under Vandal and later Byzantine rule (the 533-534 reconquest did not restore its 300,000)",
                 "Alexandria 250,000 -> 200,000 (Haas: late-antique contraction)",
                 "Antioch 200,000 -> 150,000 (earthquakes of 526/528 CE, the 540 CE Persian sack)",
                 "Pataliputra 250,000 -> 100,000 (Gupta collapse, Hun incursions c. 500 CE)"],
       holds=["Jiankang 350,000 -> 450,000 before the Hou Jing rebellion's devastation (548-552 CE)",
             "Constantinople at its Justinianic ceiling, bounded above by the plague"],
       unranked=["Kannauj (Kanyakubja is not a royal seat until Harsha takes it c. 606 CE)",
                 "Beth Lapat/Gundeshapur (Sasanian war-prison camp town; no survey of its residential area)",
                 "Fustat (founded 641 CE, so absent)"],
       area_note="Not established beyond the ~600 ha Theodosian core used for the density column",
       search="Constantinople Hagia Sophia Justinian; Jiankang Nanjing Six Dynasties; Luoyang Yongning temple; Ctesiphon al-Mada'in; Rome 6th century"),

    dp(22, 600, 699, "CE",
       [item("Luoyang", 400000, 300000, 500000,
             why="Sui Yangdi's Eastern Capital (from 605 CE), filled by forced resettlement from the south and the canal network"),
        item("Ctesiphon", 300000, 100000, 400000,
             why="the Sasanian royal residence at its greatest extent just before the 637 CE Arab conquest"),
        item("Chang'an", 300000, 250000, 400000,
             why="Sui Daxing, founded 582-600 CE outside the Han ruin field; the 639 CE Tang register shows it still filling its 84 km2"),
        item("Constantinople", 220000, 150000, 300000,
             why="plague, the loss of Egyptian grain after 619/641 CE and the Arab sieges drive the 7th-century contraction"),
        item("Alexandria", 170000, 150000, 200000),
        item("Antioch", 100000, 60000, 250000,
             why="the 540 and 611 CE sacks and the 637 CE Arab conquest reduced it to a provincial town"),
        item("Tikal", 50000, 45000, 90000),
        item("Kannauj", 50000, 30000, 80000),
        item("Rome", 50000, 30000, 100000,
             why="a papal and Lombard-town landscape: Wickham puts early medieval Rome at 30,000-50,000"),
        item("Teotihuacan", 35000, 20000, 40000,
             why="collapse c. 550-650 CE: the administrative core was burnt and the population fell to 30,000 or fewer")],
       "The Sui sack Jiankang in 589 CE and rebuild China around the Grand Canal; Teotihuacan's era is over.",
       "Constantinople is no longer frozen at 400,000: the 7th-century evidence shows real contraction to 150,000-300,000.",
       COMPI + " Constantinople's contraction: Mango 1990, Magdalino, and Kaldellis in Bassett ed. 2022; Tikal: Lentz et al. 2014.",
       "Low-to-moderate; several Chinese estimates are rounded, Teotihuacan's terminal value is a modelled collapse range",
       entrants=["Tikal (Late Classic Maya peak, 600-800 CE)", "Kannauj (Harsha's capital, 606-647 CE)"],
       declines=["Jiankang exits: the Sui razed the southern capital in 589 CE, reducing it to a garrison town",
                 "Constantinople 480,000 -> 220,000 (plague 541-542, the Persian wars, the loss of the Egyptian dole in 619/641 CE)",
                 "Antioch 150,000 -> 100,000 (the 540 and 611 CE sacks, the 637 CE conquest)",
                 "Teotihuacan 100,000 -> 35,000 across the burning of its administrative core",
                 "Rome 100,000 -> 50,000 under Lombard pressure and the shrinking papal estate",
                 "Pataliputra exits: Xuanzang in 637 CE recorded about 1,000 houses inside the ruins of the Mauryan walls",
                 "Carthage survives until 698 CE but falls outside the ten-city selection under Vandal and Byzantine rule"],
       holds=["Chang'an 150,000 -> 300,000 on the Sui-Tang refoundation", "Luoyang's 400,000 is a new Sui figure, not a carry-forward"],
       area_note="Not established for Luoyang at this anchor: the Sui Eastern Capital's walled area has no single published survey figure",
       proxy="605 CE for Sui Luoyang; 589 CE for Jiankang's destruction; 606 CE for Harsha's accession at Kannauj",
       search="Luoyang Sui Eastern Capital; Ctesiphon fall of 637; Chang'an Sui Daxing plan; Constantinople Heraclius; Teotihuacan burning"),

    dp(23, 700, 799, "CE",
       [item("Chang'an", 600000, 500000, 1000000, area=84.0,
             why="the High Tang capital: ~1,900,000 people were registered in Jingzhao fu in 742, with 800,000-1,000,000 in the city and its suburbs"),
        item("Luoyang", 400000, 300000, 500000),
        item("Kannauj", 120000, 80000, 200000),
        item("Alexandria", 110000, 100000, 150000,
             why="the post-641 contraction after the Arab administrative capital moved to Fustat"),
        item("Fustat", 100000, 100000, 150000,
             why="the Arab garrison foundation of 641 CE; Kubiak's excavation-based estimate is 100,000-150,000"),
        item("Constantinople", 70000, 40000, 150000,
             why="the plague-era contraction consensus: intramural cultivation replaced most quarters before the 9th-century recovery"),
        item("Tikal", 60000, 45000, 90000),
        item("Antioch", 60000, 30000, 150000,
             why="a provincial town of the caliphate after 637/638 CE, its garrison and mint gone and the Abbasid frontier reorganisation in northern Syria drawing off its trade"),
        item("Rome", 50000, 30000, 80000),
        item("Guangzhou", 50000, 30000, 100000)],
       "Tang Chang'an becomes the world's greatest city as the Umayyads install themselves at Fustat.",
       "Constantinople's 70,000 replaces the old frozen 400,000 and follows the archaeological contraction consensus.",
       COMPI + " Chang'an: Xiong 2000 on the 742 CE register; Fustat: Kubiak 1987; Tikal: Lentz et al. 2014.",
       "Low-to-moderate; Tang and Islamic entries rest on registers and excavation, Mesoamerican ones on LiDAR scaling",
       entrants=["Fustat (the first Muslim capital of Egypt, after 641 CE)", "Guangzhou (maritime trade quarter under the Tang)"],
       declines=["Ctesiphon absent: conquered in 637 CE and eclipsed by Baghdad's foundation in 762 CE - the old file carried it at 250,000 through 900 CE",
                 "Alexandria 170,000 -> 110,000 once the Arab administration moved Egypt's capital to Fustat (641 CE)",
                 "Constantinople 220,000 -> 70,000 (plague, the 715-716 and 717-718 sieges, loss of the African dole)",
                 "Antioch 100,000 -> 60,000 as a provincial town of the caliphate after the 637/638 CE conquest, with the Abbasid frontier reorganisation in northern Syria drawing off what was left",
                 "Teotihuacan gone: below 10,000 by c. 700 CE after the terminal burnings"],
       holds=["Chang'an 300,000 -> 600,000 across the High Tang", "Luoyang held at 400,000 as the Tang eastern capital"],
       unranked=["Kha'kh/Baghdad not yet founded", "Medina", "Damascus (Umayyad capital, no register)"],
       search="Chang'an Tang dynasty plan; Constantinople 8th century; Fustat Cairo excavations; Tikal Temple I; Kannauj north India"),

    dp(24, 800, 899, "CE",
       [item("Chang'an", 800000, 500000, 1000000),
        item("Baghdad", 500000, 280000, 900000,
             why="the IROWS 'Baghdad Problem' spans Chandler's 700,000-900,000, Modelski's 175,000 and Lassner's 560,000 bath-count estimate"),
        item("Angkor", 90000, 60000, 120000,
             why="the 770-888 CE core estimate is 89,137 at 15.2 persons/ha; the ~3,000 km2 region's 248,696 "
                 "is agro-urban hinterland, not the city"),
        item("Kannauj", 180000, 100000, 250000),
        item("Luoyang", 200000, 150000, 300000,
             why="devastated when the An Lushan rebellion captured it in 756 CE; never regained its 742 CE scale"),
        item("Guangzhou", 150000, 60000, 200000,
             why="the Tang maritime trade port; the 879 CE Huang Chao massacre ends its first golden age"),
        item("Fustat", 130000, 100000, 150000),
        item("Constantinople", 110000, 100000, 150000,
             why="recovery under the Phrygian and Macedonian dynasties toward 100,000-150,000"),
        item("Kyoto", 80000, 50000, 150000,
             why="Heian-kyo, founded 794 CE: the western half (Ukyo) was already depopulating toward the Sakyo (McCullough, CHJ vol. 2)"),
        item("Tikal", 60000, 45000, 90000)],
       "Harun al-Rashid's Baghdad and Tang Chang'an are the great capitals, and the Japanese court moves to Heian-kyo in 794.",
       "Baghdad's compilation peak of 700,000 is replaced by Lassner's method with the whole debate shown as a "
       "range; Angkor's civic core enters the ten-city selection.",
       COMPI + " Baghdad: Lassner 1970/1980 with the IROWS comparison table; Cordoba: Torres Balbas 1971 and "
       "the Brill companion; Angkor: Klassen et al. 2021 with the Carter et al. 2021 summary range.",
       "Moderate for the Tang and Abbasid capitals; low for the Mesoamerican, Indian and Guangzhou entries and "
       "for the modelled Angkor core",
       entrants=["Baghdad (founded 762 CE)", "Kyoto (Heian-kyo, founded 794 CE)",
                 "Angkor (the civic-ceremonial core of the Roluos-to-Yasodharapura mound grid)"],
       declines=["Antioch exits: the 526 CE earthquake and Khosrow I's sack of 540 CE, which deported much of the population to Persia, left it a regional town (Downey 1961)",
                 "Luoyang 400,000 -> 200,000 after the An Lushan rebellion (755-763 CE)",
                 "Carthage absent: the Umayyad conquest of 698 CE ended the city, and Tunis took over (the old file still carried it at 500,000)"],
       holds=["Chang'an at the High Tang plateau of 800,000", "Constantinople 70,000 -> 110,000 on the 9th-century recovery"],
       unranked=["Cordoba 40,000, outside the ten-city selection after Angkor's entry",
                 "Rome 30,000 inside the Aurelian wall with the annona long gone",
                 "Kaifeng (Bianzhou) 55,000, the Xuanwu military commission's canal port behind Li Mian's 781 "
                 "wall, an 8.34 km2 garrison town rather than the 577,507 mouths the 742 register gives for "
                 "the whole of Chenliu commandery", "Alexandria (still Egypt's port, but its population and customs were drawn off to Fustat after 641 CE and no early-Islamic estimate keeps it in the ten-city selection)",
                 "Nishapur (the twin towns of Nishapur and Kanarudih are described by the geographers, but the count that makes them a city is the Samanid tax book of 1015-16 CE, not the 8th century)",
                 "Merv (ten quarters behind walls of several hundred hectares, described and surveyed but never counted before the Seljuq era; the Abbasid garrison town of Khurasan has no published headcount)"],
       search="Baghdad Round City 762; Chang'an Tang market wards; Kyoto Heian-kyo Suzaku gate; Cordoba emiral; Fustat arcades"),

    dp(25, 900, 999, "CE",
       [item("Baghdad", 320000, 150000, 400000,
             why="the Samarra relocation (836-892 CE) and Buyid instability cut the city well below its early-Abbasid peak"),
        item("Angkor", 75000, 50000, 100000,
             why="the 889-1001 CE core estimate is 76,796 at 13.8 persons/ha; the ~3,000 km2 region's 525,313 "
                 "is agro-urban hinterland, not the city"),
        item("Kannauj", 200000, 100000, 250000,
             why="the Pratihara imperial seat from c. 816 CE: Mahendrapala I holds north India from the city until "
                 "his death c. 910, and Indra III's Rashtrakutas sack it in 916, inside this window"),
        item("Chang'an", 150000, 100000, 200000,
             why="sacked by Huang Chao in 880-881 CE and formally dismantled as a capital in 904 CE, when the population was relocated to Luoyang"),
        item("Fustat", 150000, 100000, 200000),
        item("Guangzhou", 150000, 60000, 200000),
        item("Constantinople", 130000, 100000, 150000),
        item("Kyoto", 120000, 80000, 150000),
        item("Luoyang", 100000, 50000, 150000,
             why="devastated in the same 880-881 CE fighting that took Chang'an, then briefly repopulated as the forced relocation arrived"),
        item("Cordoba", 80000, 50000, 100000)],
       "Tang China falls in 907 as the Abbasids fragment; Cordoba's emirs flourish and the Khmer capital moves to Yasodharapura.",
       "Chang'an's frozen 600,000 is replaced by the documented post-880 collapse; Baghdad falls from 500,000 "
       "to 320,000.",
       COMPI + " Baghdad: Lassner; Kyoto: McCullough in CHJ vol. 2; Angkor: Klassen et al. 2021 core model; "
       "Rome: Wickham 2005.",
       "Low-to-moderate; the 10th-century transition is the least documented end of the series",
       entrants=["Angkor (the civic core, 76,796 in 889-1001 CE)"],
       declines=["Baghdad 500,000 -> 320,000 (Samarra 836-892 CE, then Buyid fragmentation)",
                 "Chang'an 800,000 -> 150,000 (the Huang Chao sack of 880-881 CE, the 904 CE abandonment)",
                 "Luoyang 200,000 -> 100,000 (devastated 880-881 CE)",
                 "Tikal exits: the last dated monument is 869 CE and the site is abandoned in the following decades"],
       holds=["Constantinople recovers slowly toward 130,000",
              "Angkor 90,000 -> 75,000 as the model moves from the 770-888 to the 889-1001 period, while Yasovarman I moved the capital to Yasodharapura",
             "Pataliputra is outside the ten-city selection here: the Gupta capital had shrunk to a river-eroded town since the 6th century CE and the road of empire ran west to Kannauj",
             "Ctesiphon is outside the ten-city selection here: the Arab capture of al-Mada'in in 637 CE and the garrison foundation of Kufa in 638 CE moved the population across the Tigris, leaving the royal city a ruin field",
             "Carthage is outside the ten-city selection here: the Umayyad conquest of 698 CE ended the walled city and its harbour trade passed to Tunis",
             "Alexandria stays outside the ten-city selection at ~80,000 after the shift of power to Fustat/Cairo"],
       unranked=["Rome 25,000, outside the ten-city selection after Angkor's entry rather than because of any loss",
                 "Kaifeng (Bianzhou) 70,000, Zhu Quanzhong's Xuanwu base and the canal entrepot the Five "
                 "Dynasties take as their capital"],
       search="Baghdad Samarra 9th century; Chang'an Huang Chao sack; Kyoto Heian period; Fustat Cairo; "
              "Cordoba Mezquita early; Kannauj Pratihara brick temples Ganges"),

    # ---- the 1000-2025 CE extension ------------------------------------------------
    # Definition classes change twice inside this block: once at 1800, when the counts move from
    # the walled or register city to the built-up agglomeration, and again at 1950, when the UN
    # harmonized series takes over. Both breaks are named in every affected basis cell.
    dp(26, 1000, 1099, "CE",
       [item("Kaifeng", 550000, 400000, 700000),
        item("Angkor", 75000, 50000, 100000,
             why="the 889-1001 CE core estimate is 76,796, unchanged from 900 CE; the region's 525,313 is "
                 "agro-urban hinterland"),
        item("Cordoba", 300000, 200000, 450000,
             why="the caliphate proclaimed in 929 CE, Madinat al-Zahra from 936 CE and the court, factory and "
                 "guard corps they carried into the city"),
        item("Constantinople", 250000, 200000, 300000,
             why="the Macedonian restoration: the dole and the walls manned again after the 9th-century low point"),
        item("Hangzhou", 220000, 180000, 350000),
        item("Baghdad", 200000, 100000, 250000,
             why="the Buyid emirs' capital, still the Iraq money-market and book trade but no longer the court city "
                 "of the early Abbasids"),
        item("Kannauj", 180000, 100000, 250000),
        item("Cairo", 175000, 120000, 250000),
        item("Kyoto", 140000, 100000, 200000),
        item("Guangzhou", 130000, 60000, 200000,
             why="the Song maritime trade office of 971 CE kept the southern port inside the Chinese system")],
       "Song canal-boats feed Kaifeng while the Khmer kings cut Angkor's reservoirs and the Fatimids wall their new "
       "capital at Cairo.",
       "Kaifeng first carries the highest inferred estimate in this selection: the Song court made it the eastern capital in 960 CE and fed it by four "
       "canal grain routes, which is the mechanism behind a city of unprecedented scale.",
       COMPI + " Kaifeng and Hangzhou: Shiba 1969 with Hartwell 2008's register critique and Smith's fiscal-unit "
       "warning in CHC 5.1; Angkor: Klassen et al. 2021's core model; Cairo: Creswell's measured fabric and the "
       "al-Maqrizi market topography.",
       "Low-to-moderate; no medieval city in this row has a headcount, and the Chinese entries are register "
       "multiplied by a disputed household size",
       entrants=["Kaifeng (the Song eastern capital from 960 CE, fed by the Bian, Jin, Cai and Guang canals)",
                 "Cairo (the Fatimid walled city of 969 CE, counted together with Fustat from this anchor)"],
       declines=["Chang'an gone: sacked by Huang Chao in 880-881 CE, its walls dismantled and its people moved to "
                 "Luoyang in 904 CE, and never rebuilt as a capital under the Five Dynasties (Xiong 2000)",
                 "Fustat absorbed: the Fatimid walled Cairo of 969 CE took Egypt's court, garrison and "
                 "administration, so the two are counted as one conurbation from this anchor (Creswell 1932-60)",
                 "Luoyang continues outside the ten-city selection here: the Song made Kaifeng the capital in 960 CE and left "
                 "Luoyang a secondary Western Capital without its Tang granary administration (Bielenstein 1947)",
                 "Rome continues outside the ten-city selection here: the city of the papal aristocracy stayed at 20,000-30,000, "
                 "below every figure in this row (Wickham 2005)",
                 "Baghdad 320,000 -> 200,000: the Buyid brother-wars of the 970s and 980s, the destruction of the "
                 "caliphal palaces and the salinisation of the Sawad grain lands cut the city back (Kennedy 2004; "
                 "Morgan 1986)"],
       holds=["Cordoba 80,000 -> 300,000 between the emiral and the caliphal city, the only European entry above "
              "200,000 in this row",
              "Constantinople 130,000 -> 250,000 on the 9th- and 10th-century Macedonian recovery",
              "Kannauj at 180,000 while the Pratihara state still held Kanauj against the Palas",
              "Guangzhou held near 130,000 as the southern port of the Song tribute and shipbuilding system"],
       unranked=["Merv and Nishapur (Samanid Khurasan, described by the geographers but never counted)",
                 "Fez, the Idrisid twin towns under the Kalbids", "Aleppo", "Rayy", "Ghazni", "Anhilwara Patan"],
       search="Kaifeng Song canal grain; Angkor baray reservoir LiDAR; Cairo al-Azhar 970; Cordoba Madinat al-Zahra; "
              "Fustat Cairo excavations"),

    dp(27, 1100, 1199, "CE",
       [item("Angkor", 115000, 80000, 150000,
             why="the 1002-1112 CE core estimate is 117,288 at 36.7 persons/ha; the region's 761,663 is "
                 "agro-urban hinterland"),
        item("Kaifeng", 600000, 500000, 800000),
        item("Constantinople", 300000, 250000, 400000,
             why="the Komnenian peak, with the Italian merchant quarters outside the walls along the Golden Horn"),
        item("Hangzhou", 300000, 250000, 450000),
        item("Cairo", 190000, 120000, 250000),
        item("Merv", 180000, 150000, 250000,
             why="the Seljuk residence and the largest of the Khurasan oasis cities, described by Yaqut before 1221"),
        item("Baghdad", 170000, 100000, 200000),
        item("Kannauj", 140000, 80000, 200000),
        item("Kyoto", 130000, 100000, 200000),
        item("Guangzhou", 125000, 60000, 200000)],
       "Emperor Huizong's Kaifeng, the Komnenian restoration at Constantinople and Seljuk Merv flourish.",
       "Kaifeng carries the highest inferred estimate on the Song registers, with Constantinople and Hangzhou tied behind it.",
       COMPI + " Angkor: Klassen et al. 2021 (doi:10.1126/sciadv.abf8441) core model; Kaifeng: Shiba 1969 with "
       "the 1102 guard-unit and grain-transport figures; Merv: Barthold 1977 on Seljuk Khurasan.",
       "Low; the Khmer core is modelled and the Khurasan entries rest on geographers' descriptions",
       entrants=["Merv (the Seljuk capital of Khurasan, at the head of the oasis canal system)"],
       declines=["Cordoba gone: the fitna of 1009-1031 and the abolition of the caliphate in 1031 broke the city "
                 "into taifa factions, and Alfonso VI took Toledo in 1085 with Cordoba next (Collins; the Brill "
                 "companion)",
                 "Kannauj 180,000 -> 140,000 as the Pratihara order dissolved into the Rajput kingdoms before "
                 "Mahmud of Ghazni's sack of 1018 CE",
                 "Baghdad 200,000 -> 170,000 under Seljuk military government, the court at Isfahan rather than on "
                 "the Tigris"],
       holds=["Constantinople 250,000 -> 300,000 across the Komnenian restoration (Mango 1990)",
              "Angkor 76,796 -> 117,288 as the 11th-century temple foundations expanded the civic core",
              "Hangzhou 220,000 -> 300,000 as the Song southern prefecture grew toward its capital role",
              "Cairo held near 190,000 after the famine years of al-Mustansir",
              "Kaifeng at 600,000 with the Wang Anshi reforms' registers and the 1102 guard musters"],
       unranked=["Tula, the Toltec capital on the Mesquita plain, surveyed rather than counted",
                 "Damascus and Aleppo under the Burids and Zengids",
                 "Nishapur (Sanjar held Khurasan from Merv as its governor from c. 1105 CE, so the court, the mint and the caravan traffic stayed with the sultan's residence rather than with Nishapur)",
                 "Rayy", "Ghazni", "Tiflis"],
       search="Angkor Wat bas-reliefs city; Kaifeng Along the River during Qingming; Merv Seljuk oasis; Constantinople Komnenian; Cordoba taifa"),

    dp(28, 1200, 1299, "CE",
       [item("Angkor", 160000, 110000, 210000,
             why="Jayavarman VII's rebuilding after the 1177 Cham sack raises the 1181-1300 core estimate to "
                 "159,852; the region's 903,811 is agro-urban hinterland"),
        item("Kaifeng", 450000, 400000, 700000,
             why="the Jin capital of Kaifeng fu after 1127, whose northern registers Hartwell reads as overstating "
                 "surviving urban population"),
        item("Hangzhou", 400000, 300000, 500000,
             why="the Southern Song capital from 1138, the Lin'an palace city and its canal suburbs"),
        item("Constantinople", 320000, 250000, 400000,
             why="its widest extent before the Fourth Crusade took it in 1204"),
        item("Cairo", 195000, 150000, 250000,
             why="the Ayyubid building programme after the Fatimid caliphate fell in 1171: the Citadel on the "
                 "Muqattam begun 1176-83 and carried on under al-Adil I (1200-1207), the unified wall joining Cairo "
                 "to Fustat, and the roofed markets and crowded streets Ibn Jubayr described in 1183-84"),
        item("Merv", 190000, 150000, 250000),
        item("Guangzhou", 180000, 80000, 250000,
             why="the Yuan maritime trade office and the Muslim merchant quarter of the fanfang"),
        item("Nishapur", 160000, 100000, 200000),
        item("Kyoto", 150000, 100000, 250000),
        item("Baghdad", 130000, 80000, 150000,
             why="the caliph al-Nasir rebuilt the Ridwan-street core, but the city was no longer the capital of a "
                 "united caliphate")],
       "Jayavarman VII rules from Angkor Thom while Song Hangzhou and Jin Kaifeng flourish, on the eve of the Mongol conquests.",
       "Constantinople's 320,000 is the pre-1204 ceiling; the sack that follows is the sharpest documented "
       "collapse in the whole series.",
       COMPI + " Khurasan: Barthold 1977 and Morgan 1986 on the 1220-21 destructions; Guangzhou: Chaffee 2018 on "
       "the Muslim merchant quarter; Hangzhou: Gernet 1962 read against the register critique.",
       "Low-to-moderate; the Khurasan entries are the best-documented pre-Mongol figures in the series and the "
       "post-Mongol ones are archaeology, not text",
       entrants=["Nishapur (the twin towns of Nishapur and Kanarudih under the Khwarezmshahs)",
                 "Baghdad re-enters at 130,000, the smallest figure in the row"],
       declines=["Kannauj gone: the Ghurids took and sacked the city in 1192-94 CE, and the Muslim governors of "
                 "the Ganga-Yamuna doab made Lahore and then Delhi their seats instead of Kanauj (the Chand and "
                 "Kalhana chronicles as read in the Cambridge histories)",
                 "Kaifeng 600,000 -> 450,000: the Jin capture of 1126-27 CE carried off the court, the artisans and "
                 "the libraries, and the 1128-1142 resettlement left the city a northern provincial capital",
                 "Cairo 190,000 -> 195,000 is a hold, not a rise: the Ayyubid building programme after 1176 CE "
                 "offset the last Fatimid contraction"],
       holds=["Angkor at 160,000 across the 1181-1300 core estimate (Klassen et al. 2021)",
              "Constantinople 300,000 -> 320,000 on the Angelos-era Italian trade quarters",
              "Hangzhou 300,000 -> 400,000 as the Southern Song court, army and mint concentrated after 1138 CE"],
       unranked=["Tabriz, the Ilkhanid capital only after 1258 CE", "Damascus and Aleppo under the Ayyubids",
                 "Chengdu and Suzhou on Song registers alone", "Anhilwara Patan after the Chalukya fall",
                 "Venice and Florence below 100,000 before the taille rolls"],
       search="Angkor Jayavarman VII Ta Prohm; Kaifeng Jin capital; Hangzhou Southern Song Lin'an; Merv Khwarezmshah; Baghdad Nasir; "
              "Cairo Ayyubid citadel 1176 al-Adil; Ibn Jubayr Cairo roofed markets 1184"),

    dp(29, 1300, 1399, "CE",
       [item("Angkor", 160000, 110000, 210000,
             why="the 1181-1300 core estimate is 159,852, held from 1200 CE; the region's 903,811 is "
                 "agro-urban hinterland"),
        item("Hangzhou", 450000, 300000, 600000,
             why="the Yuan Lin'an lu registers and Marco Polo's description of a city of ten-thousand bridges"),
        item("Beijing", 300000, 200000, 400000,
             why="Kublai Khan's Dadu, walled from 1267-72, supplied by the reopened Grand Canal from 1289 CE"),
        item("Paris", 225000, 200000, 250000,
             why="the 1292 and 1300 taille rolls, read with a household size of four to five"),
        item("Cairo", 220000, 150000, 300000),
        item("Kaifeng", 200000, 100000, 300000),
        item("Constantinople", 180000, 100000, 250000,
             why="Michael VIII's restored city after 1261 CE, which Pachymeres describes as largely empty inside "
                 "the walls"),
        item("Guangzhou", 160000, 80000, 250000),
        item("Kyoto", 150000, 100000, 250000),
        item("Venice", 85000, 60000, 100000,
             why="the church-hearth enumerations behind the Russell series as digitised by Cesaretti et al. 2016")],
       "Marco Polo's Hangzhou, Mamluk Cairo and Philip IV's Paris trade across the Mongol peace.",
       "Hangzhou and Paris trade under the Mongol peace, and Angkor's court turns to Theravada Buddhism.",
       COMPI + " Paris and Venice: Cesaretti et al. 2016 (doi:10.1371/journal.pone.0162678); Dadu/Beijing: the "
       "Fudan Yuan and Ming volumes; Cairo: the al-Maqrizi waqf and dole material; Angkor: Klassen et al. 2021.",
       "Low-to-moderate; the European entries are roll-based, the Asian ones register- and model-based",
       area_note="Not established: no published survey gives a built-up area for Hangzhou at this anchor, so no "
                 "density is derived",
       entrants=["Paris (the Capetian capital of the taille rolls, the first European city above 200,000 since "
                 "Cordoba)",
                 "Beijing as Dadu (the Yuan capital walled from 1267-72 CE)",
                 "Venice (the Rialto islands counted from hearth enumerations)"],
       declines=["Merv gone: Tolui's army sacked it in November 1221 CE after a revolt and dammed the Murghab "
                 "canals, and the oasis never recovered its urban system (Barthold 1977; Morgan 1986)",
                 "Nishapur gone with it in 1221 CE, the same destruction of the qanat network that ends Khurasan's "
                 "city network (Morgan 1986)",
                 "Baghdad gone: Hulagu took the city on 10 February 1258 CE, the caliph died in the sack and the "
                 "Tigris irrigation collapsed, leaving a provincial town (Morgan 1986)",
                 "Kaifeng 450,000 -> 200,000 under the Yuan, when the Grand Canal reroute to Hangzhou and the "
                 "1328-1332 fighting drained its canal trade (Hartwell 2008)",
                 "Cairo 195,000 -> 220,000 is a rise, not a hold: the Mamluk capital absorbed the refugee trade of "
                 "the post-1258 Near East and the sultans' waqf building"],
       holds=["Angkor 160,000 held at the 1181-1300 core estimate (Klassen et al. 2021)",
              "Hangzhou 400,000 -> 450,000 as the Yuan provincial market it remained after 1276 CE",
              "Guangzhou and Kyoto held at their 1200 CE levels",
              "Constantinople 320,000 -> 180,000: the 1204 Latin occupation, the 1235-1261 decline and the "
              "1261 recapture of a ruined city (Mango 1990; Pachymeres)"],
       unranked=["Tabriz, Ilkhanid seat after 1258 CE, without a counted figure", "Damascus and Aleppo after the "
                 "1260 Mongol raids", "Delhi under the Khaljis: the sultanate's capital since 1206 CE, but "
                 "Alauddin Khalji's accounts of 1308-1312 CE tax houses and ration the markets rather than "
                 "count inhabitants", "Quanzhou at its Yuan maritime peak",
                 "Florence outside the ten-city selection before the 1348 plague", "Tula, abandoned by c. 1150 CE"],
       search="Dadu Kublai Khan canal 1293; Paris taille roll 1292; Venice Rialto hearth counts; Angkor Thom face towers; Kaifeng Yuan decline"),

    dp(30, 1400, 1499, "CE",
       [item("Hangzhou", 350000, 250000, 450000),
        item("Nanjing", 300000, 250000, 500000,
             why="the Ming capital from 1368 CE behind some 35 km of brick wall with thirteen gates, completed in "
                 "1393 - the longest city wall circuit in the world at that date"),
        item("Cairo", 200000, 120000, 250000,
             why="the Mamluk city after the 1348-1349 plague, which the chronicles put at a third or more of "
                 "population lost"),
        item("Kyoto", 175000, 100000, 250000),
        item("Guangzhou", 160000, 80000, 250000),
        item("Paris", 125000, 100000, 150000,
             why="the trough of the Black Death and the English war years: the hearth and guild rolls of the "
                 "1380s-1420s run at half the 1300 total"),
        item("Beijing", 120000, 80000, 250000,
             why="the depopulated Yuan northern capital after the Ming capture of 1368 CE, waiting for the 1421 "
                 "transfer to refill it"),
        item("Venice", 100000, 80000, 110000),
        item("Constantinople", 90000, 50000, 120000,
             why="the Palaiologan city before the 1394-1402 Ottoman blockade, with Clavijo's 1403 embassy "
                 "describing villages inside the walls")],
       "Plague, Timur and the Ming refounding of Beijing: three ways a fifteenth-century city can lose a hundred "
       "thousand people.",
       "Beijing's 120,000 is the emptiest it ever was; the Yongle transfer will refill it by decree, not by harvest.",
       COMPI + " Venice and Paris: Cesaretti et al. 2016; Nanjing and Beijing: the Fudan Ming volume with Naquin "
       "2000 for the later city; Angkor: Carter et al. 2019 (doi:10.1073/pnas.1821879116).",
       "Low; the 14th-century European rolls are post-plague troughs and the Chinese figures are register bands",
       area_note="Not established: no published survey gives a built-up area for Hangzhou at this anchor, so no "
                 "density is derived",
       entrants=["Nanjing (the Hongwu Ming capital from 1368 CE)",
                 "Vijayanagara's survey is recorded with the cities outside the ten-city selection here, since no defensible 1400 CE count exists"],
       declines=["Kaifeng gone: the Yuan provincial downgrade, the 1344-1360 Yellow River floods and breaches and "
                 "the Ming transfer of the capital to Nanjing in 1368 CE left it a regional market town "
                 "(Hartwell 2008; the Fudan Ming volume)",
                 "Angkor 160,000 -> outside the ten-city selection as the hydraulic system of the civic-ceremonial centre was "
                 "reorganised and the court moved south to the Bassac, a gradual abandonment dated by radiocarbon "
                 "from c. 1350 CE (Carter et al. 2019; Klassen et al. 2021)",
                 "Paris 225,000 -> 125,000: the Black Death reached the city in 1348-1349 CE and the war, famine "
                 "and second plague waves of 1380-1420 held it down (Cesaretti et al. 2016; Dupquier 1988)",
                 "Beijing 300,000 -> 120,000: the Ming capture of Dadu in 1368 CE and the removal of the court and "
                 "bureaucracy to Nanjing emptied the Yuan capital for fifty years",
                 "Constantinople 180,000 -> 90,000 across the 14th-century civil wars, the 1354 Gallipoli earthquake "
                 "that opened Europe to Ottoman crossing, and the 1394-1402 blockade"],
       holds=["Hangzhou 450,000 -> 350,000 as the Ming reduced its quarter system and moved overseas trade to "
              "Ningbo and Guangzhou",
              "Cairo held at 200,000 with the Mamluk waqf economy intact after the 1348-1349 CE plague",
              "Guangzhou and Kyoto held near their 1300 CE levels",
              "Venice 85,000 -> 100,000 on the pre-plague hearth series and its recovery after 1348 CE"],
       unranked=["Florence after the 1348 CE plague, outside the ten-city selection", "Delhi after Timur's sack of 1398 CE",
                 "Damascus and Aleppo after Timur's sack of 1400-1401 CE", "Tabriz under the Qara Qoyunlu",
                 "Fez under the Marinids", "Suzhou and Quanzhou on register totals only"],
       search="Nanjing Ming city wall 1366; Angkor abandonment 1400; Constantinople Clavijo 1403; Paris 1400Enguerrand de Monstrelet; Beijing Yongle"),

    dp(31, 1500, 1599, "CE",
       [item("Beijing", 500000, 300000, 700000,
             why="the Yongle transfer of 1421 CE, the refill of the wards with forced resettlement, and the "
                 "tribute-grain and salt supplies that followed"),
        item("Hangzhou", 400000, 250000, 500000),
        item("Vijayanagara", 250000, 200000, 500000,
             why="the pedestal-mapped core of about 25 km2 inside a 16 km wall circuit, read with the foreign "
                 "residents' accounts of the early 1500s"),
        item("Cairo", 225000, 150000, 300000),
        item("Paris", 200000, 150000, 250000),
        item("Guangzhou", 175000, 80000, 250000),
        item("Kyoto", 160000, 100000, 250000),
        item("Mexico City", 150000, 60000, 300000,
             why="the island city of the Triple Alliance at contact: conquest-era accounts run from Cortes' and "
                 "Bernal Diaz's tens of thousands to Borah's millions, and the lake-bed survey sits between them"),
        item("Constantinople", 110000, 60000, 150000,
             why="Mehmed II's repopulation by forced settlement after the conquest of 1453 CE, read against the "
                 "early Ottoman tax registers"),
        item("Venice", 110000, 80000, 130000)],
       "Yongle's Beijing, the Aztec island capital and Vijayanagara's granite markets stand at their height.",
       "Tenochtitlan is deliberately given a 60,000-300,000 band, because the conquest accounts and the modern "
       "archaeology differ by a factor of five and no method closes the gap.",
       COMPI + " Beijing: the Fudan Ming volume with Naquin 2000 and Elliott-Campbell-Lee 2016 for the banner "
       "population; Vijayanagara: Sinopoli & Morrison 2007; Mexico City/Tenochtitlan: McCaa and the 1790 census "
       "facsimile for the later city, with the contact-era debate shown as a band.",
       "Low for Tenochtitlan and Vijayanagara; moderate for Ming China after the register criticism is applied",
       area_note="Not established: the Ming wall circuits of Dadu and the 1421-1440 city are measured, but no "
                 "published survey gives a built-up area for Beijing at this anchor, so no density is derived",
       entrants=["Vijayanagara (the tallest surviving count for the city of the Rayas before Talikota)",
                 "Mexico City as Tenochtitlan (the lake capital taken by the Spaniards in 1521 CE)",
                 "Constantinople re-enters after the 1453 CE conquest and Mehmed's resettlement"],
       declines=["Nanjing gone: the Yongle transfer of the court to Beijing in 1421 CE took the bureaucracy, the "
                 "guard corps and the palace economy with it, leaving Nanjing a secondary capital and a textile "
                 "market outside the ten-city selection",
                 "Angkor gone: the civic-ceremonial centre was abandoned through the 15th century and the Khmer "
                 "court sat at Longvek and Oudong, outside every countable series (Carter et al. 2019)",
                 "Kyoto 175,000 -> 160,000 across the Onin War of 1467-1477 CE, which burned the eastern half of "
                 "the grid and drove the court's craft population into the surrounding towns",
                 "Constantinople 90,000 -> 110,000 is a rise: Mehmed II's sürgün resettlements from Thrace, "
                 "Anatolia, Morea and Caffa after 1453 CE are what refilled the city"],
       holds=["Beijing 120,000 -> 500,000 on the 1421 CE capital transfer, the largest single jump in the series "
              "and the only one explained by an administrative decree",
              "Paris 125,000 -> 200,000 on the post-1450 recovery of the rolls (Cesaretti et al. 2016; Dupquier 1988)",
              "Hangzhou held near 400,000 as the Yangzi delta textile and canal market",
              "Guangzhou and Venice held at their 1400 CE levels"],
       unranked=["Isfahan, Tabriz and Samarkand after the Timurid reorganisation",
                 "Delhi and Agra: the Lodi sultans held Delhi until Babur took it after Panipat in April 1526 CE "
                 "and made Agra his base, so the surviving accounts list garrisons and households, not a town total",
                 "Florence, Seville, Milan and Lisbon outside the ten-city selection",
                 "Potosi, whose silver was not found until 1545 CE", "Suzhou and Jiaxing on Ming registers alone"],
       search="Beijing Yongle Forbidden City 1421; Tenochtitlan lake city spaniards; Vijayanagara Hampi marketplace; Nanjing 1421 capital transfer; Constantinople Mehmed repopulation"),

    # ---------------------------------------------------------------- the three counted centuries
    # 1600 and 1700 have no census anywhere; 1800 has the first enumerations in Europe and Japan
    # but not in China or the Ottomans. From 1850 the carrier is Chandler's class-C built-up series,
    # which counts a city and its contiguous suburbs - the same decision the UN series later makes,
    # at a different line on the map. Every basis below names which of these three worlds a figure
    # belongs to, because the list of 1900 is not the same object as the list of 1500.
    dp(32, 1600, 1699, "CE",
       [item("Beijing", 900000, 700000, 1240000,
             basis="late-Ming Peking before the 1644 CE fall: Chandler's class-C built-up reading is 706,000 for "
                   "1600 while Xu, van Leeuwen & van Zanden reconstruct 1,240,000 for the 1630s from grain "
                   "consumption, so the band holds both and no register survives to settle them",
             refs=["xu2018", "cao2022", "naquin2000", "ge1986", "chandlerV2", "reba2016"],
             why="the capital inside the 1553 CE outer wall, its artisan wards and the Grand Canal grain that "
                 "made a court of that size possible"),
        item("Hangzhou", 550000, 300000, 1000000,
             basis="the Yangzi delta market city: Chandler reads 270,000 for the walled fu, the rice-consumption "
                   "reconstruction of Xu et al. puts about 1,000,000 in the 1630s, and the difference is the "
                   "suburban belt the county registers never counted",
             refs=["xu2018", "cao2022", "ge1986", "chandlerV2", "reba2016"],
             why="the silk finishing and canal junction that the Qing kept as the delta's entrepot, with the "
                 "weaving quarters lying outside the Ming wall"),
        item("Osaka", 350000, 300000, 413000,
             basis="the Tenka no daidokoro, the shogunate's own rice-export town: the commoner surveys cover only "
                   "the town magistrate's districts, so Leupp's reading of the labour quarters and the 1634 CE "
                   "Jesuit letter supply the upper end",
             refs=["leupp1992", "hallCHJ4", "saito2015", "chandlerV2", "reba2016"],
             why="Ieyasu's siege of 1615 CE ended the Toyotomi line and rebuilt the castle, after which the "
                 "domain's rice, timber and marine stores moved through the town's warehouses"),
        item("Kyoto", 350000, 300000, 410000,
             basis="the imperial city inside Hideyoshi's Rakuchu-Rakugai wall: a Jesuit letter of 1634 CE counts "
                   "more than 410,000 and the Cambridge history sets 350,000 by 1700 CE after the contraction of "
                   "the 1650s, with Chandler's class-C figure at 300,000-380,000",
             refs=["hallCHJ4", "chandlerV2", "mccullough1999"],
             why="the court, the silk looms of Nishijin and the temple estates, rebuilt after the Onin War "
                 "burned the eastern half of the grid"),
        item("Constantinople", 350000, 250000, 400000,
             basis="Ottoman Istanbul read from the cizye and household registers: Toprak's 300,000-400,000 for the "
                   "seventeenth century is accepted here against Mantran's 700,000, which the register arithmetic "
                   "in Yi's study will not support, and Chandler's 700,000 is the same rejected claim",
             refs=["yi2019", "zurcher1993", "chandlerV2", "reba2016"],
             why="the Kircese water supply of the 1560s CE, Sinan's building campaigns and the growth of Galata "
                 "across the Horn turned the repopulated peninsula into a working city again"),
        item("Suzhou", 300000, 150000, 500000,
             basis="the empire's textile workshop city at the head of the canal: Chandler's 134,000 is the walled "
                   "fu, while the delta reading of roughly half a million covers the eight counties of the market "
                   "network, so the two figures are not the same place",
             refs=["cao2022", "xu2018", "skinner1977", "ge1986", "chandlerV2"],
             why="the looms, the dyeing shops and the grain boats of the lake district, which drew the surrounding "
                 "towns' production into one market"),
        item("Paris", 220000, 200000, 245000,
             basis="the baptism and burial rolls of the thirty-two parishes, modelled by Blanchet & Biraben "
                   "against the taille fragments; Chandler's 245,000 for 1600 sits at the top of that range and "
                   "de Vries's European series is the check on it",
             refs=["blanchet1999", "bosker2013", "devries1984", "dupaquier1988", "chandlerV2"],
             why="Henry IV's rebuilding after the Wars of Religion: the Pont Neuf completed in 1607, the Place "
                 "Royale from 1605, and the Faubourg Saint-Marcel textile workshops outside the walls"),
        item("London", 220000, 187000, 230000,
             basis="the Bills of Mortality parishes plus the liberties outside the walls: Chandler's 187,000 is "
                   "the floor and Harding's review of the 1550-1700 evidence puts the 1630s near a quarter "
                   "million, with the growth checked against the muster and hearth returns",
             refs=["harding1990", "finlay1981", "chandlerV2", "reba2016"],
             why="the port that took the cloth, the coal and the Irish grain, with Brick Lane and Southwark "
                 "growing outside the City's jurisdiction after 1570"),
        item("Naples", 210000, 180000, 230000,
             basis="the viceregal capital's fiscal hearth and baptism series, read through Muto's account of the "
                   "Neapolitan debate; the topos of Naples as Italy's leading city is contested there, and Chandler's "
                   "224,110 for 1600 is the ceiling used here",
             refs=["muto2013", "devries1984", "europop2017", "chandlerV2", "reba2016"],
             why="the grain monopoly of the Bay, the Piazza del Mercato quarter, and the banking and silk trades "
                 "that drew the kingdom's towns into the capital"),
        item("Cairo", 200000, 150000, 250000,
             basis="an Ottoman provincial capital counted from the waqf and tax-farming records rather than any "
                   "register: Raymond's survey of the Arab cities gives the shape and Chandler's class-C figure "
                   "of 200,000 for 1600 the scale, with Bulaq's port included",
             refs=["raymond1984", "creswell1932", "chandlerV2", "reba2016"],
             why="the coffee, textile and Red Sea transit trades that still ran through the city under the "
                 "pashas, even after the Mamluk grain apparatus was broken in 1517 CE")],
       "Edo's castle town, Osaka's rice warehouses and London's brick suburbs overtake the old Mediterranean cities.",
       "The Tokugawa peace and the Ming textile boom expanded the Yangzi delta and the Kansai while the "
       "Atlantic trades begin to pull finance away from Venice and Aleppo.",
       "No census exists for any city in this row. The figures are built-up-area and fiscal-register readings - "
       "Chandler's class-C definition of an urban area including its suburbs, cross-read against the parish rolls "
       "of London and Paris, the cizye registers of Istanbul, the commoner surveys of Japan and the "
       "grain-consumption reconstructions for China. This is a different object from the commune counts that "
       "begin in the 1800s and from the UN's DEGURBA-built agglomerations of the last two anchors.",
       "Low-to-moderate: Japan and France rest on dated counts, China on two reconstructions that differ by a "
       "factor of two, the Ottoman and Mughal cases on registers read through a chronicle",
       area_note="Not established: the Ming wall circuits of Beijing are surveyed, but no published study gives a "
                 "built-up area for the city at this anchor, so no density is derived",
       entrants=["Osaka, Suzhou and London enter on their first defensible counts",
                 "Naples enters as the hearth series of the kingdom's capital become usable"],
       exits=["Guangzhou leaves the ten-city selection at Chandler's 180,000 for 1600 CE as the Macao trade "
              "ran European traffic through Whampoa anchorage and the frontier wars of the 1620s-40s CE broke "
              "the ward counts",
              "Venice falls outside the ten-city selection at 151,000 in 1600 CE as the Atlantic trades redirect northern "
              "finance away from the Rialto, and the 1629-31 plague then takes a quarter of the city",
              "Vijayanagara is gone: the Deccan sultanates won the field of Talikota on 23 January 1565 CE, the "
              "capital was sacked for days and abandoned, and the Nayak successors ruled from smaller towns",
              "Mexico City is outside the ten-city selection at 58,500 in 1600 CE, after the cocoliztli epidemics of 1545-48 and "
              "1576-81 CE emptied the native quarters of New Spain"],
       declines=["Constantinople 110,000 -> 350,000 is the recovery of a capital, not a re-reading: the water "
                 "supply, the imperial building campaigns and the Galata suburbs of the late 1500s CE refilled "
                 "the peninsula"],
       holds=["Beijing 500,000 -> 900,000 on the completion of the outer wall in 1553 CE and the refill of the "
              "artisan wards, with the band widened to hold both modern reconstructions",
              "Kyoto 160,000 -> 350,000 on Hideyoshi's wall of the 1580s CE and the 1634 count of more than "
              "410,000, which the Cambridge history then reduces to 350,000 by 1700 CE",
              "Paris 200,000 -> 220,000 on the rolls after Henry IV's entry of 1594 CE",
              "Cairo held at 200,000 within one band as an Ottoman provincial capital whose register base is "
              "thin but continuous"],
       unranked=["Isfahan, made a Safavid capital in 1598 CE but counted only by travelers whose claims the "
                 "specialist literature labels speculation, with no quasi-official count before the 1870s",
                 "Florence, Milan, Seville and Lisbon outside the ten-city selection",
                 "Delhi and Agra: Akbar held court at Agra and then Fatehpur Sikri from 1571 CE, so Delhi stayed "
                 "a provincial town until Shah Jahan refounded it as Shahjahanabad from 1639 CE, and the Mughal "
                 "accounts give households rather than totals",
                 "Potosi, whose silver was discovered in 1545 CE and whose assize town outgrew most of Europe",
                 "Suzhou's satellite towns of Songjiang and Jiaxing on Ming registers alone"],
       search="Osaka castle siege 1615; Kyoto Rakuchu Rakugai screens Hideyoshi wall; Beijing 1553 outer wall Ming; "
              "Istanbul Kirkcese aqueduct Sinan; London bills of mortality 1630; Suzhou silk looms Grand Canal"),

    dp(33, 1700, 1799, "CE",
       [item("Tokyo", 1100000, 900000, 1250000,
             basis="Edo at the Genroku decade: Saito & Takashima add the un-surveyed samurai wards to the 1721 CE "
                   "commoner survey and get 1,138,500, and Leupp's reading of the labour quarters gives roughly a "
                   "million by 1700 CE, while Chandler's class-C figure of 688,000 counts only the merchant ground",
             refs=["saito2015", "leupp1992", "rozman1974", "chandlerV2", "reba2016"],
             why="the shogunal capital, whose daimyo households under the sankin-kotai attendance system made it "
                 "one of the world's largest consumer cities and the only one with no king in it"),
        item("Beijing", 800000, 650000, 1000000,
             basis="the Qing capital after 1644 CE, held at the bottom of the Ming band because the fall of the "
                   "city to Li Zicheng and the Manchu occupation of that year emptied wards and burned quarters; "
                   "Chandler's 650,000 for 1700 is the floor of the range",
             refs=["chandlerV2", "naquin2000", "ge1986", "cao2022", "reba2016"],
             why="the banner garrison in the inner city and the Chinese merchant wards outside it, fed by the same "
                 "canal grain as the Ming capital but under a court that spent the Kangxi decades on campaigns"),
        item("London", 600000, 550000, 680000,
             basis="the widened parish belt after the Fire: Chandler's class-C 550,000 for 1700, checked against "
                   "the Bills of Mortality whose coverage had followed the suburbs beyond the City's jurisdiction",
             refs=["chandlerV2", "harding1990", "finlay1981", "reba2016"],
             why="the rebuild after the 1666 CE Fire, the brick estates of Covent Garden and Bloomsbury, the law "
                 "suburbs of Holborn, and the East India trade's warehouses at Wapping"),
        item("Paris", 500000, 480000, 560000,
             basis="the rolls of the Chatelet parishes and de Vries's European comparison: Chandler reads 530,000 "
                   "for 1700 and the Blanchet & Biraben model gives the same order, with the Faubourg "
                   "Saint-Marcel inside the built-up figure",
             refs=["chandlerV2", "blanchet1999", "bosker2013", "devries1984", "dupaquier1988"],
             why="the workshop suburbs of Saint-Antoine and Saint-Marcel under Colbert's manufactories; the court "
                 "moved to Versailles in 1682 CE but the administration, the law and the presses stayed"),
        item("Suzhou", 450000, 300000, 650000,
             basis="the delta manufacturing city under the Qing: Chandler's 140,000 for the walled fu against the "
                   "regional reading of half a million or more for the market network, with the Kangxi-era "
                   "commercial records as the middle case",
             refs=["cao2022", "xu2018", "skinner1977", "chandlerV2"],
             why="the looms and dye-works that supplied the tribute cloth trade, and the boat traffic of the lake "
                 "district's eight counties"),
        item("Osaka", 420000, 380000, 460000,
             basis="the warehouse city at its eighteenth-century height: Chandler's 380,000 for 1700, with Leupp's "
                   "'well over 400,000' and the commoner surveys of the town magistrate's districts above it",
             refs=["leupp1992", "saito2015", "chandlerV2", "rozman1974"],
             why="the rice, oil, cotton and marine-store markets that financed Edo's surplus domain, plus the "
                 "publishing and kabuki trade of the merchant quarters"),
        item("Hangzhou", 400000, 300000, 700000,
             basis="Chandler's 303,000 for the walls against the delta reconstruction that had put the city near "
                   "a million in the 1630s; the Qing recovery after the 1640s CE war damage is what the band "
                   "tracks between those readings",
             refs=["chandlerV2", "xu2018", "cao2022", "ge1986"],
             why="the silk finishing, the canal traffic and the salt market of the lower Yangzi, which the Qing "
                 "emperor's southern tours of the 1690s CE paraded through"),
        item("Constantinople", 350000, 300000, 450000,
             basis="the 1690-91 cizye registers of 62,000 non-Muslim adult men read with Toprak's 300,000-400,000 "
                   "against Chandler's and Mantran's 700,000, which the household arithmetic rejects",
             refs=["yi2019", "zurcher1993", "chandlerV2", "reba2016"],
             why="the janissary quarters, the Galata and Eyup suburbs, and the provisioning of a capital whose "
                 "guilds supplied the army; the city's counted size is flat through the century of revolts"),
        item("Kyoto", 350000, 300000, 380000,
             basis="the Cambridge history's 350,000 for 1700 CE, down from more than 410,000 in the 1634 count, "
                   "with Chandler's 350,000 for the same year agreeing",
             refs=["hallCHJ4", "chandlerV2", "mccullough1999"],
             why="the court and the Nishijin looms, contracted after the mid-century disturbances but still the "
                 "second city of the archipelago"),
        item("Naples", 210000, 180000, 240000,
             basis="the hearth and baptism series of the viceregal and then Bourbon capital: Chandler's 207,000 "
                   "for 1700 sits inside Muto's account of the debate, which refuses the older million claims",
             refs=["chandlerV2", "muto2013", "europop2017", "devries1984", "imbruglia2000"],
             why="the port, the silk quarter of San Leucio's predecessors and the grain market of the Bay, held "
                 "flat through the 1647 revolt and the Spanish succession war")],
       "Edo passes a million without a king or a court, and London passes Paris for the first time.",
       "The Genroku culture of Edo and the post-Fire rebuild of London are the two newest great cities: neither "
       "grew from a royal court, one from the shogun's resident-lord system and one from trade and brick.",
       "Still no census anywhere. Chandler's class-C built-up series is the frame for the whole selection, cross-read against "
       "the Suijinroku commoner surveys for Edo and Osaka, the Bills of Mortality for London, the parish rolls "
       "for Paris, the cizye registers for Istanbul and the Qing commercial records for the delta cities. The "
       "Tokugawa figures count a city whose warrior households were never in the surveys the compilation uses.",
       "Moderate for Japan, England and France; low-to-moderate for the Ottoman and Chinese cases, where two "
       "modern readings still differ by a factor of two",
       area_note="Not established: Edo's castle, domain residences and reclaimed wards are mapped, but no survey "
                 "publishes a single built-up area for the city at this anchor, so no density is derived",
       entrants=["Tokyo enters as Edo, the shogunal capital whose samurai households the surveys missed",
                 "London and Paris are now counted on built-up series rather than on the walls"],
       declines=["Beijing 900,000 -> 800,000 across the 1644 CE fall of the Ming city to Li Zicheng and the Manchu "
                 "occupation, held inside the previous band because no Qing count exists for the 1650s",
                 "Hangzhou 550,000 -> 400,000 on the same conquest decade, with the Kangxi recovery only "
                 "partially visible in the registers",
                 "Cairo falls outside the ten-city selection below Naples: Ottoman Egypt's tax-farming economy shrank through the "
                 "seventeenth century and its plague returns of the 1640s-50s emptied quarters",
                 "Guangzhou stays outside the ten-city selection at about 200,000 in 1700 CE, still recovering from the 1646-50 "
                 "Qing conquest of the south and the 1661-68 coastal evacuation order"],
       holds=["Osaka 350,000 -> 420,000 as the rice and marine-store markets of the Genroku decade peaked",
              "Constantinople held at 350,000 through the Celali revolts, the 1651 and 1656 janissary coups and "
              "the provisioning of the Crete war",
              "Kyoto 350,000 held on the Cambridge reading against Chandler's identical figure",
              "Naples 210,000 held within one band as the kingdom's only primate city"],
       unranked=["Cairo outside the ten-city selection for the first time since it was walled in 969 CE",
                 "Guangzhou about 200,000 in the same class-C series",
                 "Venice outside the ten-city selection and losing population to the mainland terraferma towns",
                 "Kairouan, Fez, Marrakesh and Algiers with no usable count",
                 "Mexico City, Lima and Potosi, whose silver made two of them larger than any Spanish town"],
       search="Edo Genroku period town 1700; Edo sankin-kotai daimyo residences; London after the Great Fire "
              "brick estates; Osaka tenka no daidokoro rice warehouses; Paris Faubourg Saint-Antoine workshops"),

    dp(34, 1800, 1849, "CE",
       [item("Tokyo", 1100000, 1000000, 1300000,
             basis="Edo in the last decade before the Meiji: Saito & Takashima's reconstruction of the warrior "
                   "wards gives 1,076,500 for 1804 CE, and the band runs from that to the highest contemporary "
                   "reading of the domain residences",
             refs=["saito2015", "leupp1992", "rozman1974", "chandlerV2", "reba2016"],
             why="still the administrative capital of a shogunate whose attendances had been fixed since 1635 CE, "
                 "even as the rice markets of Osaka and the ship traffic of Nagasaki carried its trade"),
        item("Beijing", 1050000, 900000, 1200000,
             basis="the Qing capital after the White Lotus war of 1796-1804 CE was over: Chandler's 1,100,000 for "
                   "1800 against the Cao and Xu reconstructions near 987,000, with the banner garrison counted "
                   "from Elliott-Campbell-Lee's national figure",
             refs=["chandlerV2", "cao2022", "xu2018", "naquin2000", "elliott2016", "ge1986"],
             why="the court, the eight-banner garrison of the inner city and the outer-city markets, at the end of "
                 "the eighteenth-century population boom that had doubled China's counties"),
        item("London", 950000, 861000, 1000000,
             basis="Chandler's class-C 861,000 for 1800 against the first national enumeration of that same year; "
                   "the parish and rate books of the West Riding estates carry the growth between them",
             refs=["chandlerV2", "harding1990", "farr1853", "reba2016"],
             why="the wartime grain and finance boom, the speculative brick estates of Marylebone and Pimlico "
                 "after the 1774 Building Act, and the porter, sugar and rope trades of the docks built from 1800"),
        item("Guangzhou", 700000, 500000, 800000,
             basis="Canton under the Cohong monopoly of 1757 CE, which routed every European charter through one "
                   "port: Chandler's 800,000 for 1800 includes the outside-the-wall factories and the river-front "
                   "shops, the delta reading supplies the floor",
             refs=["chandlerV2", "cao2022", "schottenhammer2015", "rowe1984", "reba2016"],
             why="the thirteen merchant houses of the foreign trade, the Canton system's tea and silk exports, and "
                 "the river boat population that no wall ever enclosed"),
        item("Paris", 600000, 547000, 650000,
             basis="Chandler's 547,000 for 1800 with the Seine-department rolls above it: the Revolutionary "
                   "war and the emigration had checked the city before the Napoleonic administration rebuilt it",
             refs=["chandlerV2", "blanchet1999", "bosker2013", "devries1984", "dupaquier1988"],
             why="the capital of the Consulate and the Empire, whose prefectural counting from 1800 CE makes "
                 "Paris the first city in this series with an administrative enumeration behind it"),
        item("Suzhou", 550000, 300000, 800000,
             basis="Chandler's 243,000 for the walled fu against Cao's reading of half a million and more for the "
                   "textile market network at its Qianlong-era height; the point value sits between the two",
             refs=["cao2022", "xu2018", "skinner1977", "chandlerV2"],
             why="the imperial cloth workshops, the canal grain trade and the banking houses that financed the "
                 "delta's cotton, which made it the richest market town of the Qing"),
        item("Hangzhou", 450000, 340000, 700000,
             basis="Chandler's 387,000 for 1800 with the delta reconstruction above it, the city having recovered "
                   "the silk and canal trades it lost in the 1640s",
             refs=["chandlerV2", "cao2022", "xu2018", "ge1986"],
             why="the tea and silk mart of the canal's southern end, whose West Lake suburbs the Qianlong tours "
                 "made a show province"),
        item("Constantinople", 450000, 400000, 600000,
             basis="Chandler's 570,000 for 1800 read down against the register-based ceiling of 300,000-400,000 "
                   "for the seventeenth century, with the Nizam-i Cedid and Selim III years between them; the "
                 "city's counted population was falling by the 1807 CE janissary revolt",
             refs=["chandlerV2", "yi2019", "zurcher1993", "reba2016"],
             why="the provisioning capital of a state at war with Russia and France, whose plague cycles of "
                 "1808-1813 CE and whose troop movements both added and removed households"),
        item("Naples", 430000, 400000, 470000,
             basis="Chandler's 430,000 for 1800 inside Muto's account of the series, with the French decade of "
                   "1806-15 CE producing the first usable administrative counts in southern Italy",
             refs=["chandlerV2", "muto2013", "imbruglia2000", "europop2017", "devries1984"],
             why="the collapse of the 1799 CE republic and the rural flight into the capital, then Murat's "
                 "state-building, which made Naples pre-eminent among Italian cities before Milan or Turin"),
        item("Osaka", 400000, 383000, 450000,
             basis="Chandler's 383,000 for 1800 against the commoner surveys, which show a city checked by the "
                   "1782-88 Tenmei famines and the mint and fire magistrates of the 1790s",
             refs=["chandlerV2", "saito2015", "leupp1992", "rozman1974"],
             why="still the nation's kitchen, though its rice markets had lost ground to Edo's and its theatres "
                 "were the country's largest")],
       "Three cities pass a million at the start of the nineteenth century, and two of them had never been counted.",
       "The Canton system, the last decade of the shogunate and London's war-time brick boom produce the first "
       "million-cities outside East and South Asia in this series, and the first whose sizes can be checked "
       "against an administration's own lists.",
       "The hinge anchor: Japan has the Suijinroku surveys, France and Britain have their first national "
       "enumerations, and China and the Ottoman Empire still have none. Chandler's class-C built-up series "
       "remains the common frame, with the 1800 CE British enumeration and the 1804 CE Edo reconstruction as the "
       "dated checks. These are not the commune counts of the later nineteenth century, nor the DEGURBA "
       "agglomerations of the last two anchors.",
       "Moderate where an enumeration exists (Britain, France, Japan), low-to-moderate for Qing and Ottoman "
       "figures that are still reconstructions",
       area_note="Not established: the castle, ward and domain-residence footprint of early-nineteenth-century "
                 "Edo is mapped, but no published survey gives a single built-up area for the city at this "
                 "anchor, so no density is derived",
       entrants=["Guangzhou returns to the ten-city selection on the Cohong monopoly's single-port trade"],
       declines=["Kyoto 350,000 -> 377,000 in Chandler's own series but outside the ten-city selection in 1800 CE as Naples and "
                 "Osaka pass it; the court stayed there until 1868 CE and the city is inside the modern Kansai "
                 "measure that this series carries under Osaka",
                 "Constantinople 350,000 -> 450,000 through the provisioning boom of the wars, then checked by "
                 "the plague of 1808-13 CE and the janissary revolt of 1807"],
       holds=["Tokyo 1,100,000 held across the decade on the 1804 CE reconstruction",
              "Beijing 800,000 -> 1,050,000 on the eighteenth-century population boom, the Canton trade's silver "
              "and the completion of the garrison and temple city",
              "Paris 500,000 -> 600,000 and Suzhou 450,000 -> 550,000 inside the bands their two readings allow",
              "London 600,000 -> 950,000 on the war-grain and dock-building decades, the first doubling this "
              "series records for a European city"],
       unranked=["Cairo at Chandler's 186,000 for 1800, still outside the ten-city selection as Muhammad Ali's army and mills "
                 "concentrated the country's growth there a decade later",
                 "Venice at 146,000 under the French and Austrian administrations",
                 "Mexico City, whose 128,000 in 1800 makes it one of the largest cities of the Americas outside China's "
                 "counting",
                 "Potosi down to 15,000 after the mint, the mines and the independence wars of 1810 CE",
                 "Seoul, still inside the Joseon walls and short of 200,000"],
       search="Edo 1804 population survey; Canton Thirteen Factories Cohong; London Marylebone brick estates 1800; "
              "Naples 1799 republic fall; Beijing Qianlong population boom"),

    dp(35, 1850, 1899, "CE",
       [item("London", 2362000, 2320000, 2450000,
             basis="the Metropolitan Commission of Sewers district enumerated in 1851 and printed by Farr: "
                   "2,362,236 against Chandler's class-C 2,320,000 for 1850. This is the first figure for a first-listed city in "
                   "the series that a published census print carries",
             refs=["farr1853", "chandlerV2", "dyb1955", "reba2016"],
             why="the terminus of the railway network, the coal and cotton re-export trade, and the first city "
                 "whose water, sewage and gas undertakings made a conurbation administrable"),
        item("Beijing", 1648000, 1500000, 1800000,
             basis="Chandler's 1,648,000 for 1850, at the end of the Qing century that tripled China's cities "
                   "without a census; the band refuses the higher tradition and the lower wall-only reading",
             refs=["chandlerV2", "cao2022", "naquin2000", "elliott2016", "ge1986", "reba2016"],
             why="the banner city, the outer markets and the tribute grain of a state that had just fought the "
                 "Opium War and was about to lose the city to the Anglo-French expedition of 1860 CE"),
        item("Paris", 1400000, 1314000, 1600000,
             basis="Chandler's 1,314,000 for 1850, which counts the faubourgs beyond the octroi wall: the "
                   "administrative Seine department reached further still, and Haussmann's annexation of 1860 CE "
                   "moved the boundary over all of them",
             refs=["chandlerV2", "blanchet1999", "dupaquier1988", "bosker2013", "reba2016"],
             why="the Second Empire's boulevards, which drove the old medieval quarters out and pushed the "
                 "working population into Belleville and Vaugirard before the walls came down"),
        item("Guangzhou", 900000, 875000, 1100000,
             basis="Chandler's 875,000 for 1850 for the city and its river suburbs; the treaty port of 1844 CE "
                   "moved the foreign trade to Shanghai within a decade, which is why the upper end is a "
                   "late-century rather than an 1850 reading",
             refs=["chandlerV2", "cao2022", "schottenhammer2015", "rowe1984", "reba2016"],
             why="the boat-shops, the guild halls and the hinterland of the Pearl delta, which the opium and "
                 "gold-migration trades of the 1850s ran through San Francisco and back"),
        item("Constantinople", 800000, 785000, 950000,
             basis="Chandler's 785,000 for 1850, drawn from the Ottoman household and tax registers whose "
                   "coverage of women and the military was incomplete; the 1870s salname volumes are the next "
                   "improvement, and the 1895-1912 migration of Muslims from the Balkans is what lifts the series",
             refs=["chandlerV2", "yi2019", "zurcher1993", "reba2016"],
             why="the tram, railway and port works of the Tanzimat decades, and the refugee influxes from the "
                 "Crimean War and the 1877-78 CE Russian war"),
        item("Tokyo", 780000, 700000, 1100000,
             basis="Edo at the 1868 CE transfer of the emperor: Chandler's class-C figure falls from 780,000 to "
                   "the 1870s, and the band holds the last survey-based reading of the warrior wards above it",
             refs=["chandlerV2", "saito2015", "rozman1974", "muto2013", "reba2016"],
             why="the abolition of the domain-residence duty in 1862 CE and of the samurai stipends after 1871 CE "
                 "emptied the great households, and the court's arrival in 1869 CE refilled the city as Tokyo"),
        item("New York", 646000, 645845, 696115,
             basis="Chandler's class-C 645,845 for 1850 against the federal census of the same year, which prints "
                   "696,115 for the five-borough area retro-applied in Bulletin 38; the two agree because the "
                   "built-up edge of 1850 had barely left Manhattan",
             refs=["nycensus1901", "chandlerV2", "reba2016"],
             why="the Erie canal's grain terminus, the Irish immigration of the 1840s and the cotton brokers of "
                 "Wall Street, whose wards were enumerated by marshals rather than estimated"),
        item("Saint Petersburg", 502000, 480000, 600000,
             basis="Chandler's class-C 502,000 for 1850; no Russian print is held here, so the band runs from that "
                   "figure to the customary higher reading of the imperial capital",
             refs=["chandlerV2", "wup2018f11a", "reba2016"],
             why="the Neva capital of Nicholas I, whose factories, navy yards and the 1837 CE railway to Tsarskoe "
                 "Selo drew a literate wage labour force into the island wards"),
        item("Berlin", 450000, 446000, 550000,
             basis="Chandler's class-C 446,000 for 1850, above the commune count because the suburbs of the "
                   "customs line had grown into one built-up area before Greater Berlin in 1920 CE",
             refs=["chandlerV2", "europop2017", "devries1984", "wup2018f11a", "reba2016"],
             why="the customs union of 1834 CE, the locomotive and machine works of the Tiergarten line and the "
                 "first Prussian railway of 1838 CE, which turned a residence town into a factory capital"),
        item("Hangzhou", 434000, 400000, 600000,
             basis="Chandler's 434,000 for 1850, the last reading before the Taiping occupation of 1860-64 CE; "
                   "the city's own record of the reconquest reports a population reduced to a fraction",
             refs=["chandlerV2", "cao2022", "kuhn1970", "xu2018", "reba2016"],
             why="the silk market of the delta and the treaty-port shadow of Shanghai, whose steamship line took "
                 "the canal trade after 1840 CE")],
       "London becomes the first city counted by its own government at two million, and the first the world calls metropolis.",
       "The 1851 enumeration of the Metropolis makes London twice the size of any other city in this selection, and the "
       "Opium War's treaty ports begin to move China's commerce from Canton and the Grand Canal to the sea.",
       "The first anchor with real enumerations at the first-listed entry: Farr's printed 1851 total for London's district and the "
       "federal census for New York, against Chandler's class-C built-up series everywhere else. No national count "
       "yet exists for China or the Ottoman Empire, and Japan's figure is the fall of Edo's warrior households. "
       "These boundaries are not the UN's DEGURBA agglomerations of the last two anchors.",
       "Moderate-to-high for Britain and the United States, where printed enumerations exist; moderate for "
       "continental Europe; low for the Qing and Ottoman figures",
       area_note="Not established: the 1851 district of London is defined by its sewers commission rather than by "
                 "a built-up area, and no contemporary survey publishes one, so no density is derived",
       entrants=["New York and Saint Petersburg enter on their first industrial-decade counts",
                 "Berlin enters as the customs-union city, ahead of every German residence town"],
       exits=["Suzhou falls outside the ten-city selection at 330,000 in 1850 and is taken by the Taiping armies in 1860 CE, "
              "whose rule and the Qing reconquest of 1863-64 CE broke the delta's loom districts",
              "Naples at 413,000 is passed by Hangzhou on the same class-C series; it is the capital of the "
              "kingdom that becomes Italy's in 1861 CE, and the brigandage war of 1861-65 CE follows",
              "Osaka at 320,000 leaves the ten-city selection as the shogunate's rice markets close and Edo takes its place as "
              "the imperial capital"],
       declines=["Tokyo 1,100,000 -> 780,000 on the Meiji-era dissolution of the samurai households of "
                 "1862-71 CE, the largest fall in the series before the air war of the 1940s",
                 "Guangzhou 700,000 -> 900,000 in absolute terms while Shanghai, opened in 1843 CE, takes the "
                 "foreign trade out of the Canton system"],
       holds=["Beijing 1,050,000 -> 1,648,000 on the Qing century's urban growth, with the 1860 CE Anglo-French "
              "occupation of the parks recorded but not counted",
              "Paris 600,000 -> 1,400,000 on the faubourg population that Haussmann's Boulevard line later "
              "annexed, with cholera epidemics of 1832 and 1849 CE inside the band",
              "Constantinople 450,000 -> 800,000 on the Tanzimat public works and the Balkan refugee influxes"],
       unranked=["Cairo at 260,000 outside the ten-city selection, with the cotton and Suez works of the 1860s still ahead",
                 "Venice at 141,000 under Austrian administration",
                 "Mexico City at 170,000 and Potosi at 23,000 after the silver depletion",
                 "Kyoto, whose 323,000 in 1850 makes it Japan's second city until the court moves to Tokyo",
                 "Vienna at 426,415 and Manchester at 404,000 just outside the ten-city selection"],
       search="Metropolitan Commission of Sewers 1851 Farr; London Great Exhibition 1851; New York Erie canal "
              "grain 1850; Berlin Zollverein railway 1838; Taiping Taokang Suzhou Hangzhou 1860"),
    dp(36, 1900, 1949, "CE",
       [item("London", 4536000, 4241000, 4537000,
             basis="the 1901 census print of 4,536,541 for the Administrative County of London, against "
                   "Chandler's class-C conurbation figure of 4,241,000 for 1900; the true built-up county was "
                   "larger than either, which is why the term conurbation was coined for it in 1889 CE",
             refs=["census1901", "chandlerV2", "dyb1955", "reba2016"],
             why="the electric tube railways of the 1890s, the County of London created in 1889 CE, and the "
                 "suburban tram belt that took the working population out of the enumerators' old parishes"),
        item("New York", 3437000, 3437000, 4242000,
             basis="the Twelfth Census print of 3,437,202 for the city as consolidated in 1898 CE, five boroughs "
                   "retro-applied, against Chandler's class-C 4,242,000 which reaches into New Jersey; the band "
                   "shows exactly how far an agglomeration definition moves the order",
             refs=["nycensus1901", "chandlerV2", "dyb1955", "reba2016"],
             why="the borough consolidation of 1898 CE, the Ellis Island immigration of eight million people "
                 "before 1920 CE, and the skyline of steel frames finished after 1900"),
        item("Paris", 3330000, 3200000, 3600000,
             basis="Chandler's class-C 3,330,000 for 1900, which already counts the Seine suburban communes "
                   "beyond the Thiers wall; the commune's own count was smaller and no French print of the "
                   "banlieue is held here, so the band keeps the wider reading",
             refs=["chandlerV2", "blanchet1999", "dupaquier1988", "reba2016"],
             why="the Métro of 1900 CE, the belt of factory communes along the Seine, and the immigration from "
                 "Italy, Poland and Armenia that made up the century's French shortfall"),
        item("Berlin", 2700000, 2500000, 2900000,
             basis="Chandler's class-C 2,707,000 for 1900 for the built-up area outside the commune; Greater "
                   "Berlin was created by the 1920 CE law that merged the surrounding towns into one city, which "
                   "is the definition the later UN figures use",
             refs=["chandlerV2", "europop2017", "wup2018f11a", "reba2016"],
             why="the electrical, machine and AEG works of the wedding and Moabit quarters, the Ringbahn of the "
                 "1870s, and the capital of the customs coalition's successor empire"),
        item("Chicago", 1717000, 1600000, 1900000,
             basis="Chandler's class-C 1,717,000 for 1900; the incorporated city's own print was lower, and the "
                   "stockyards, the rail terminals and the lake-front fill made the built-up area larger again",
             refs=["chandlerV2", "dyb1955", "wup2018f11a", "reba2016"],
             why="the rail hub of the maize and pork plains, the grain elevators of the canal mouth, and the "
                 "rebuilt business district after the fire of 1871 CE"),
        item("Vienna", 1698000, 1600000, 1850000,
             basis="Chandler's class-C 1,698,000 for 1900, which counts the incorporated Vorstadte of 1890-92 CE; "
                   "the city's own enumeration of the inner districts is much smaller and is not used here",
             refs=["chandlerV2", "europop2017", "devries1984", "wup2018f11a", "reba2016"],
             why="the Ringstrasse completed after 1857 CE, the Czech and Hungarian migration of the 1890s, and a "
                 "customs union that made the imperial capital Central Europe's largest market"),
        item("Tokyo", 2000000, 1497000, 2200000,
             basis="Chandler's class-C 1,497,000 for the city proper in 1900 against the wider prefectural and "
                   "suburban readings that the 1923 CE reconstruction and the 1943 CE merger of Tokyo and its "
                   "prefecture then produced",
             refs=["chandlerV2", "saito2015", "wup2018f11a", "reba2016"],
             why="the imperial capital after 1869 CE, whose railways, textile exports and military industries "
                 "drew the countryside in faster than any Asian city before 1945 CE"),
        item("Osaka", 1100000, 970000, 1300000,
             basis="Chandler's class-C 970,000 for 1900 for the city, with the returns of the cotton-spinning, "
                   "shipping and flour mills of the 1890s supplying the upper reading; by 1925 CE he gives "
                   "2,219,000 for the same ground",
             refs=["chandlerV2", "saito2015", "wup2018f11a", "reba2016"],
             why="the Manchester of Japan: spinning mills on the Dotonbori canals, the Dojima rice exchange's "
                 "future market, and the zaibatsu houses that shipped Kobe's and Kyoto's output through it"),
        item("Saint Petersburg", 1439000, 1400000, 1600000,
             basis="Chandler's class-C 1,439,000 for 1900; no Russian print of the city's 1897 census total is "
                   "held here, so the band runs from Chandler's reading to the customary higher figure for the "
                   "imperial capital",
             refs=["chandlerV2", "wup2018f11a", "reba2016"],
             why="the Putilov and Baltic works, the railway arrivals from the black-earth provinces, and a "
                 "proletariat that filled the Vyborg side in the 1890s and 1905-17 CE revolutions"),
        item("Manchester", 1435000, 1350000, 1550000,
             basis="Chandler's class-C 1,435,000 for 1900 for the cotton conurbation, which counts Salford, "
                   "Stretford and the mill towns as one urban area; the county-borough enumeration was a fraction "
                   "of it, and the UN prints the same ground as Greater Manchester",
             refs=["chandlerV2", "wup2018f11a", "reba2016"],
             why="the re-export warehouse of the world's cotton, the Manchester Ship Canal opened in 1894 CE, and "
                 "the engineering works that supplied the mills of three continents")],
       "For the first time most cities at this anchor are counted by their own governments, and seven of them are Western.",
       "The 1890s make London and New York the twin capitals of a world trade in grain, cotton and capital, while "
       "the Meiji and Tanzimat states rebuild Tokyo and Istanbul as industrial capitals. Beijing, Guangzhou and "
       "Suzhou drop out of the ten-city selection for the first time since the fourteenth century.",
       "The first anchor in which printed national enumerations exist for most of the ten-city selection: Britain's 1901 census "
       "print for the Administrative County and the US Twelfth-Census print for the 1898-consolidated New York. "
       "Chandler's class-C conurbation figures remain the frame everywhere else, and no Russian, German, Austrian "
       "or French print of the agglomeration is held here; the definition is still the built-up area rather than "
       "the UN's DEGURBA agglomerations of the last two anchors. The list is European and North American here "
       "partly because those are the states that counted.",
       "High for Britain and the United States, moderate-to-high for continental Europe and Japan, low for the "
       "Ottoman case, whose 1900s counts are register-based",
       area_note="Not established: the 1901 Administrative County is a political boundary and Chandler's class-C "
                 "figure is a built-up reading, and no survey of 1900 publishes the conurbation's area, so no "
                 "density is derived",
       entrants=["Chicago, Vienna and Manchester enter on their first conurbation counts",
                 "Osaka returns to the ten-city selection as the Meiji mill age begins"],
       exits=["Beijing 1,648,000 -> 1,100,000 in Chandler's own series by 1900 and outside the ten-city selection: the treaty-port "
              "trade moved to Shanghai, the Taiping and Nian wars had drained the canal cities, and the court "
              "fled on 15 August 1900 CE before the allied assault",
              "Guangzhou 875,000 -> 585,000 by 1900 and outside the ten-city selection, as the 1842-44 CE treaties diverted the "
              "Canton system's trade to Shanghai and Hong Kong and the Taiping war cut the Pearl delta traffic",
              "Constantinople 785,000 -> 900,000 in absolute terms but outside the ten-city selection in 1900 CE as the Balkan "
              "wars, the 1909 CE countercoup and the 1912-13 CE loss of Rumelia stopped the refugee inflow",
              "Hangzhou 434,000 in 1850 and 350,000 by 1900, never recovered from the Taiping occupation of "
              "1860-64 CE, whose reconquest left the ward registers empty",
              "Naples 413,000 -> 563,000 by 1900 but outside the ten-city selection, as the emigration of the 1880s-1910s CE "
              "sent southern Italy's labour to the Americas instead of to its own capital"],
       declines=["Tokyo 780,000 -> 1,497,000 and then 5,300,000 by 1925: the Great Kanto earthquake of 1 September "
                 "1923 CE killed tens of thousands and the reconstruction moved the city's centre down the "
                 "prefecture",
                 "Berlin 450,000 -> 2,707,000 on the 1920 CE Greater Berlin law, which merged the surrounding "
                 "towns, estates and rural districts into one city"],
       holds=["Paris 1,400,000 -> 3,330,000 on the suburban communes inside the class-C boundary and the "
              "immigration of the Belle Epoque",
              "London 2,362,000 -> 4,536,000 on the tube-served county belt, among the largest counted cities in the "
              "world until New York passed it on area rather than on people",
              "Saint Petersburg 502,000 -> 1,439,000 through the 1905 and 1917 CE revolutions, the renaming to "
              "Petrograd in 1914 CE and the transfer of the capital to Moscow in 1918 CE, which removed the "
              "government's half of the city's growth"],
       unranked=["Philadelphia about 1,418,000 in the same series, a whisker outside the ten-city selection",
                 "Cairo outside the ten-city selection again in 1900: the British occupation after 1882 CE and the cotton boom of "
                 "1914-18 CE moved Egypt's trade and its growth to Alexandria, and no Egyptian census of the "
                 "capital's built-up area is held here",
                 "Moscow 1,120,000 before it became the Soviet capital, and 1,764,000 by 1925 CE",
                 "Calcutta 1,085,000 and Bombay 780,000, the two presidency ports of British India",
                 "Mexico City 368,000 under the Porfiriato, among the largest cities of Latin America",
                 "Shanghai at 585,000 in 1850 rising past a million by the 1900s, soon to pass Canton"],
       search="1901 census Administrative County of London; Twelve Census New York boroughs 1898 consolidation; "
              "Greater Berlin law 1920; Chicago stockyards 1900; Vienna suburbs 1890 Ringstrasse; Putilov works "
              "Saint Petersburg 1900"),

    dp(37, 1950, 1999, "CE",
       [item("New York", 12338000, 12000000, 12600000,
             basis="the UN's 1950 estimate for the New York-Newark urban agglomeration in File 11a of the 2018 "
                   "revision, printed as 12.338471 million; this is the first anchor whose figures come from an "
                   "official international series rather than from a compilation",
             refs=["wup2018f11a", "chandlerV2", "dyb1955", "reba2016"],
             why="the port of the Marshall Plan, the banking and theatre district of a superpower, and the "
                 "rail-and-subway county belt that Levitt and the parkways were turning into a region"),
        item("Tokyo", 11275000, 11000000, 11500000,
             basis="the UN's 1950 figure for the Tokyo major metropolitan area, printed with the file's own note "
                   "that the Japanese series is a metropolitan area rather than a built-up city; Chandler's 7,000,"
                   "000 for the same year counts a smaller war-damaged core",
             refs=["wup2018f11a", "chandlerV2", "saito2015", "reba2016"],
             why="the city rebuilt after the firebombing of 10 March 1945 CE and the occupation's administrative "
                 "functions, which kept the capital's population growing through the war years"),
        item("London", 8361000, 8200000, 8600000,
             basis="the UN's 1950 entry for London, printed with the file's note that it is the conurbation on a "
                   "1951 basis; the County of London enumerated 4,536,541 in 1901 and the new town programme of "
                   "1946 CE was already moving people out of it",
             refs=["wup2018f11a", "census1901", "chandlerV2", "reba2016"],
             why="the port and the City after the Blitz, with the 1944 County of London plan and the 1946 New "
                 "Towns Act beginning to trade density for distance"),
        item("Osaka", 7005000, 6900000, 7100000,
             basis="the UN's 1950 entry for the Kinki major metropolitan area, whose file note says it includes "
                   "Osaka, Kobe, Kyoto and Nara. This series keeps it under the single canonical name Osaka, "
                   "which is what the city was called in the 1600-1949 columns and what it is called in the "
                   "2000-2025 ones, so the trajectory is not broken by a boundary label",
             refs=["wup2018f11a", "chandlerV2", "saito2015", "reba2016"],
             why="the Kantai and Yawata works of the Kansai, the Kobe and Kyoto commuter lines, and the 1945 CE "
                 "area bombing that emptied the dense wooden core before the region filled again"),
        item("Paris", 6283000, 6200000, 6500000,
             basis="the UN's 1950 figure for the Paris agglomeration, which is the Seine department and beyond: "
                   "the commune counted a little under half of it, and the 1959 PADOG and 1965 SDRIF plans built "
                   "the Grands Ensembles in the interval",
             refs=["wup2018f11a", "chandlerV2", "blanchet1999", "reba2016"],
             why="the reconstruction of the 1950s, the Algerian-war migration of 1954-62 CE, and the "
                 "automobile suburbs of the Citroen and Renault plants"),
        item("Moscow", 5356000, 5300000, 5700000,
             basis="the UN's 1950 figure for Moskva, printed as the city and its immediate belt; Chandler's 5,100,"
                   "000 corroborates it. Moscow had become the capital again in 1918 CE, which is the reason the "
                   "Russian series runs through this city rather than through Petrograd",
             refs=["wup2018f11a", "chandlerV2", "reba2016"],
             why="the First Five Year Plan's factories beyond the old wall, the metro opened in 1935 CE, and the "
                 "commuter villages of the 1930s that the collective-farm passport system locked outside the city"),
        item("Buenos Aires", 5166000, 5100000, 5400000,
             basis="the UN's 1950 entry for the Gran Buenos Aires agglomeration, whose file note names the "
                   "capital federal plus the partido belt; Chandler's 5,000,000 for the same year agrees",
             refs=["wup2018f11a", "chandlerV2", "reba2016"],
             why="the meat-packing and railway terminus that took the Italian and Spanish immigration of the "
                 "1880s-1930s CE, and the internal migration from the pampas under the 1940s industrial push"),
        item("Chicago", 4999000, 4900000, 5200000,
             basis="the UN's 1950 figure for the Chicago agglomeration, far above the city proper's own count; "
                   "Chandler's class-C reading for 1950 is 4,906,000",
             refs=["wup2018f11a", "chandlerV2", "nycensus1901", "reba2016"],
             why="the steel, packing and aircraft-engine production of the war years, the expressway programme of "
                 "1948 CE, and the first of the public housing towers on the South Side"),
        item("Kolkata", 4604000, 4500000, 4800000,
             basis="the UN's 1950 entry for Kolkata, printed as Calcutta, plus Howrah on the west bank: the "
                   "corporation area was a fraction of the agglomeration, which is why the colonial counts are "
                   "not comparable. Chandler's class-C figure for 1950 is 4,800,000",
             refs=["wup2018f11a", "chandlerV2", "rowe1984", "reba2016"],
             why="the jute mills, the port and the railways of Bengal, and the partition of 1947 CE, which "
                 "moved a refugee population into the city larger than any European capital had absorbed"),
        item("Shanghai", 4288000, 4200000, 4500000,
             basis="the UN's 1950 figure for the Shanghai agglomeration, with the file's note that the Chinese "
                   "series reports a municipality; Chandler's 1950 reading is 5,406,000, which is why the band "
                   "runs above the UN value",
             refs=["wup2018f11a", "chandlerV2", "cao2024", "reba2016"],
             why="the treaty-port finance and textile industry of the 1930s, the Japanese occupation of 1937-45 "
                 "CE, and the capital flight of 1949 CE that turned the city over to state industry")],
       "The 1950s: the cities at this anchor are the surviving industrial capitals of the Second World War.",
       "New York passes twelve million people, Tokyo rebuilds from the firebombing of 1945 CE, and Calcutta and "
       "Shanghai enter the ten-city selection on the migrations of 1947 and 1949 CE, the first non-Western entries since the "
       "eighteenth century.",
       "The definition break of this series. From this column the series measures an urban agglomeration in the UN's "
       "own sense, taken from File 11a of the 2018 revision, the only official series that reaches 1950 with "
       "agglomeration boundaries; Chandler's class-C figures are shown beside each city as a check. The file's "
       "notes name each national definition - Japan's major metropolitan area, the Kinki entry that contains "
       "Osaka, Kobe, Kyoto and Nara, Argentina's Gran Buenos Aires, India's Kolkata-Howrah. These boundaries are "
       "not the DEGURBA-built agglomerations that the 2000 and 2025 columns use.",
       "High: the figures are machine-read from an official UN table rather than reconstructed, and each row "
       "carries the file's own definition note",
       area_note="Not established: File 11a gives population only, and the built-up area of a 1950 agglomeration "
                 "is available in the later DEGURBA series only from 1975, so no 1950 density is derived",
       entrants=["Kolkata and Shanghai enter on the migrations that followed the end of empire and of the "
                 "Chinese civil war",
                 "Buenos Aires enters among the largest cities of the southern hemisphere"],
       exits=["Berlin falls outside the ten-city selection at 3,337,621 in the same table: the wall of 13 August 1961 CE and the "
              "division of 1945-49 CE left the western sectors cut off from their Silesian and Brandenburg "
              "hinterland, and the population of the city proper was lower than the 1930s reading",
              "Vienna falls outside the ten-city selection after 1938 CE: the Anschluss added the Reichsgau's industry for ten "
              "years, the 1945 CE siege and the occupation removed it again, and the 1955 CE State Treaty made "
              "the city a border town inside a divided continent",
              "Manchester falls outside the ten-city selection as the cotton trades of 1945-65 CE and the clearance programme of "
              "the 1956-66 CE Comprehensive Development Areas broke the mill towns into separate counts",
              "Saint Petersburg falls outside the ten-city selection at 2,902,789: the 872-day blockade of 8 September 1941 CE "
              "to 27 January 1944 CE killed perhaps a million people, and the 1950 figure is the city rising out "
              "of that hole",
              "Philadelphia falls outside the ten-city selection as its shipyards, steel and textile plants began the "
              "deindustrialisation of the 1950s-70s CE that moved the work to the Sun Belt"],
       declines=["Guangzhou stays outside the ten-city selection in 1950: the Japanese occupation of 1938-43 CE emptied the "
                 "delta city, and the 1949-79 CE system moved national industry and the entrepot trade to "
                 "Shanghai and Tianjin, so its built-up area was still well under the agglomeration this row "
                 "counts",
                 "London 8,361,000 -> the 2000s on this series but held here: the County of London was abolished "
                 "in 1965 CE and the new Greater London's 7.4 million is smaller than the conurbation the UN series "
                 "counts",
                 "Tokyo 11,275,000 held through the 1945 CE bombing and the 1955-64 CE high growth, which moved "
                 "the factory population into the prefecture's new belt"],
       holds=["New York 12,338,000 on the Long Island and New Jersey suburbs that the 1937-50 CE parkways and "
              "bridges opened, the widest agglomeration in the UN series at this anchor",
              "Paris 6,283,000 with the commune's own decline inside the wider band",
              "Moscow 5,356,000 as the Soviet capital whose 1960 CE boundary extension took in the new town "
              "districts"],
       unranked=["Los Angeles at 4,045,514 in the same table, just outside the ten-city selection, with Detroit, Boston and the Rhine-Ruhr "
                 "towns below it",
                 "Beijing 1,671,400 in the UN's Chinese series at this anchor, the widest Chinese entry by "
                 "municipal definition outside Shanghai",
                 "Cairo at 2,493,514 as the file prints al-Qahirah, and Rio de Janeiro at 3,026,195 before "
                 "Brasilia took the capital in 1960 CE",
                 "Mexico City at 3,365,081 in a sixty-mile municipal agglomeration, just outside the ten-city selection",
                 "Jakarta, Manila, Seoul and Lagos, all of which are counted in the 2000 and 2025 columns and "
                 "none of which is in the ten-city selection here"],
       search="UN World Urbanization Prospects 1950 agglomerations; Kinki major metropolitan area 1950; Gran "
              "Buenos Aires conurbano 1950; Berlin wall 1961 sectors; Leningrad blockade 1941 1944"),

    dp(38, 2000, 2024, "CE",
       [item("Tokyo", 30303000, 30000000, 31000000,
             basis="File 19 of the UN's 2025 revision, which restates every agglomeration on a contiguous "
                   "DEGURBA built-up footprint: Tokyo 30,303 thousand for 2000, on a land area of 4,923 km2 of "
                   "which 1,285.45 km2 is built-up. This is a different boundary again from File 11a's 1950 entry",
             refs=["wup2025f19", "wup2018f11a", "wup2025", "reba2016"],
             area=1285.45,
             area_src="1,285.45 km2 built-up and 4,923 km2 land area, both printed in WUP2025 File 19 for the "
                      "Tokyo agglomeration in 2000",
             dens_note="built-up density; the land area includes the forested Okutama and Izu ward, so the "
                       "administrative density is about a quarter of this figure",
             why="the Keihin-Yaizu conurbation of the 1960s expressways, the Shinkansen terminus of 1964 CE and "
                 "the Tama and Sayadama new towns, which absorbed the prefecture's farmland into one footprint"),
        item("Jakarta", 25592000, 25000000, 26500000,
             basis="File 19's 2000 figure of 25,592 thousand on 3,965 km2 of land and 806.72 km2 built-up: Jabodetabek's "
                   "contiguous grid, one of the two largest footprints in the 2025 revision",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the kampong and housing-estate belt of the national capital, whose 1966 CE master plan, "
                 "the 1981 CE vehicle-ownership boom and the rice-field conversion of Bekasi and Tangerang made "
                 "the greatest numeric increase of the decade anywhere"),
        item("Guangzhou", 18970000, 18500000, 19500000,
             basis="File 19's 2000 figure of 18,970 thousand printed for the Guangzhou agglomeration on 3,442 km2 "
                   "of land and 608.06 km2 built-up, which is the Pearl Delta conurbation rather than the "
                   "municipality alone",
             refs=["wup2025f19", "cao2024", "wup2025", "reba2016"],
             why="the Special Economic Zones of 1979-84 CE, the foreign-invested factories of the delta, and the "
                 "in-migration from Hunan, Sichuan and Henan that the 1958 CE household-registration system "
                 "could not stop"),
        item("Seoul", 18963000, 18500000, 19500000,
             basis="File 19's 2000 figure of 18,963 thousand on 1,792 km2 of land and 343.77 km2 built-up: the "
                   "capital and the Gyeonggi bedroom cities of Inchon, Suwon and Bundang counted as one footprint",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the reconstruction after the 1950-53 CE war, the export factories of the 1960s and the "
                 "apartment-township developments of Gangnam from 1973 CE, which doubled the city in twenty years"),
        item("Kolkata", 18355000, 18000000, 19000000,
             basis="File 19's 2000 figure of 18,355 thousand on 1,783 km2 of land and 251.57 km2 built-up, which "
                   "is the Howrah-and-suburb agglomeration rather than the corporation count of the same decade",
             refs=["wup2025f19", "wup2025", "wup2018f11a", "reba2016"],
             why="the partition refugees of 1947 and 1971 CE, the jute and engineering belt on both banks, and "
                 "the settlement growth of the Sealdah and local-train lines into the delta's villages"),
        item("Delhi", 17969000, 17500000, 18500000,
             basis="File 19's 2000 figure of 17,969 thousand on 1,558 km2 of land and 389.34 km2 built-up; the "
                   "row is labelled New Delhi in that file but it is the whole National Capital Territory "
                   "agglomeration, which is the trajectory this series carries under Delhi",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the refugee colonies built for the partition of 1947 CE, the civil-service capital of 1911-47 "
                 "CE, and the migration from Uttar Pradesh, Bihar and Punjab that made it India's fastest-growing "
                 "metropolis in the 1990s"),
        item("Manila", 17799000, 17300000, 18300000,
             basis="File 19's 2000 figure of 17,799 thousand on 2,052 km2 of land and 354.19 km2 built-up, the "
                   "Metro Manila-plus-Rizal footprint rather than the 1,600-hectare walled Intramuros city",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the 1975 CE Metro Manila authority, the Cavite and Laguna industrial estates, and the "
                 "resettlement of the flood plains of the Pasig and Marikina rivers"),
        item("Mexico City", 17598000, 17000000, 18000000,
             basis="File 19's 2000 figure of 17,598 thousand on 1,913 km2 of land and 536.64 km2 built-up: the "
                   "Federal District and the Estado de Mexico municipalities that the 1940 CE master plan let "
                   "spill across the basin",
             refs=["wup2025f19", "wup2025", "inegi1790", "chandlerV2", "reba2016"],
             why="the import-substitution industry of the 1940-80 CE decades, the settling of the former lake bed "
                 "in Iztapalapa and Ecatepec, and the rural migration that made the basin one of the largest "
                 "Spanish-speaking urban area on earth"),
        item("Dhaka", 17435000, 17000000, 18000000,
             basis="File 19's 2000 figure of 17,435 thousand on 2,547 km2 of land and 194.09 km2 built-up, the "
                   "smallest built-up footprint of any city in the ten-city selection, which makes it the densest row in this "
                   "selection",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the capital of a state created in 1971 CE, the jute and garment-export economy, and the "
                 "cyclone and river-erosion migration from the delta that filled the bari and the slum belts"),
        item("São Paulo", 16702000, 16300000, 17200000,
             basis="File 19's 2000 figure of 16,702 thousand on 1,937 km2 of land and 566.07 km2 built-up, the "
                   "Paulista agglomeration carried under the accented canonical name this reference file uses",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the auto, chemical and finance belt of the ABC municipalities, the internal migration from "
                 "Minas and the north-east of the 1950-80 CE decades, and the favela growth along the rail "
                 "cuttings")],
       "Asia dominates the selection: in 2000, eight of the ten cities at this anchor are outside Europe and North America.",
       "The built-up satellite boundary of the UN's DEGURBA series puts Jakarta, Guangzhou, Seoul, Dhaka and "
       "Mexico City into the ten-city selection and leaves New York, London, Paris and Berlin out of it - not because they "
       "shrank but because their low-density sprawl does not fill a contiguous footprint.",
       "The second definition break. These figures are File 19 of the UN's 2025 revision, which redraws every "
       "city on the ESA-CCI built-up grid: the same city is therefore a different area here than in File 11a's "
       "1950 column, and North American and European cases in particular come out far smaller than the older "
       "agglomeration series, whose rows were drawn on successive administrative units. New York is labelled "
       "New York City here but New York-Newark in 1950, and Osaka's 1950 row was the four-city Kinki area. The "
       "change at this anchor is a boundary change as much as a demographic one, and both are stated.",
       "High: every figure and area is machine-read from one official table, with the two series' definitions "
       "printed beside them",
       entrants=["Jakarta, Seoul, Delhi, Manila, Dhaka and São Paulo enter the ten-city selection for the first time",
                 "Guangzhou returns to the ten-city selection for the first time since the Canton system ended in 1842 CE"],
       exits=["New York falls outside the ten-city selection on the built-up footprint of a row labelled New York City, "
              "13,044 thousand, where the 1950 column had counted the New York-Newark agglomeration at 12,338 "
              "thousand; the city's own growth was real but the boundary moved the other way",
              "London falls outside the ten-city selection at 7,655 thousand, partly because the 1965 CE Greater London boundary "
              "and the new towns moved people out of the conurbation the 1950 row counted",
              "Paris falls outside the ten-city selection at 8,385 thousand as the 1962 CE decentralisation policy and the "
              "Grands Ensembles' saturation ended the city's growth",
              "Moscow falls outside the ten-city selection at 11,195 thousand after the 1991 CE collapse of the Soviet "
              "administrative machine that had directed its industry",
              "Buenos Aires falls outside the ten-city selection as the 1976-83 CE dictatorship's deindustrialisation and the "
              "growth of Cordoba and Rosario ended the primacy of the capital federal",
              "Chicago falls outside the ten-city selection as the stockyards closed in 1971 CE, the steel mills of the Calumet "
              "region after 1977 CE, and the population moved to the Sun Belt metros",
              "Shanghai falls outside the ten-city selection at 14,035 thousand in the same table, even though it had not yet "
              "begun the 1990-2010 CE Pudong build-out that returns it to the ten-city selection at the next anchor",
              "Osaka falls outside the ten-city selection at 14,488 thousand as the single Osaka DEGURBA footprint replaced the "
              "four-city Kinki area of 1950 and Japan's growth moved to Tokyo"],
       holds=["Jakarta 25,592 thousand at this anchor and 41,914 thousand by 2025, the fastest doubling the series "
              "records, held here on the 2000 print rather than on any later restatement",
              "Tokyo 30,303 thousand here and 33,413 thousand by 2025: Japan's national population peaked in "
              "2008 CE and the city has grown only by taking the country's young people",
              "Kolkata 4,604,000 -> 18,355,000 across the two anchors on the delta's settlement growth, with "
              "West Bengal's industrial licensing keeping the factories from the city's own land",
              "Delhi 17,969 thousand and Mumbai 15,953 thousand in the same table, the two Indian cases the UN "
              "series separates most from their municipal counts"],
       unranked=["Cairo at 15,677 thousand in the same table, outside the ten-city selection, and the city that returns to "
                 "the ten-city selection at the next anchor as Greater Cairo's built-up grid filled the desert new towns",
                 "Mumbai 15,953 thousand, Osaka 14,488 thousand and "
                 "Shanghai 14,035 thousand, all outside the ten-city selection in the same table",
                 "Beijing 9,635 thousand, which the household-registration system kept below its own "
                 "municipal boundary",
                 "Lagos, Kinshasa and Karachi, which are the fastest-growing cities on the continent but are not "
                 "yet in the ten-city selection at this anchor",
                 "Istanbul 10,634 thousand, whose trajectory this series carries under Constantinople to 1900"],
       search="WUP2025 File 19 DEGURBA 2000; Jabodetabek 2000; Guangzhou Pearl Delta factories 2000; Seoul "
              "Gangnam apartment 1973; Dhaka bari slum 2000; Mexico City Iztapalapa lake bed"),

    dp(39, 2025, 2025, "CE",
       [item("Jakarta", 41914000, 41000000, 43000000,
             basis="File 19 of the UN's 2025 revision, which places this agglomeration first in 2025 at 41,914 "
                   "thousand on 4,883 km2 of land and 1,162.15 km2 built-up: the contiguous grid of Jakarta, "
                   "Bogor, Depok, Tangerang, South Tangerang and Bekasi",
             refs=["wup2025f19", "wup2025", "wup2018f11a", "reba2016"],
             area=1162.15,
             area_src="1,162.15 km2 built-up and 4,883 km2 land area for the Jakarta agglomeration in 2025, both "
                      "printed in WUP2025 File 19",
             dens_note="built-up density across one footprint; the land area is several separate municipal "
                       "boundaries, so this is not a city-government density",
             why="the ring-road and commuter-rail growth of the 2000s, the rice-field conversion of Bekasi and "
                 "Bogor, and the factory employment that draws Central Java's districts into the capital's "
                 "region faster than any city on earth"),
        item("Dhaka", 36585000, 36000000, 37500000,
             basis="File 19's 2025 figure of 36,585 thousand on 6,812 km2 of land and 455.77 km2 built-up, the "
                   "smallest built-up area of any city in the ten-city selection and therefore its densest",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the garment-export economy of the Ashulia and Narayanganj belt, the river-erosion and cyclone "
                 "migration of the 1990s and 2000s, and the bari settlements that grow faster than the city's "
                 "registered wards"),
        item("Tokyo", 33413000, 33000000, 34000000,
             basis="File 19's 2025 figure of 33,413 thousand on 5,148 km2 of land and 1,521.19 km2 built-up, the "
                   "Keihin-Yaizu footprint that this series has carried under Tokyo since the Edo columns",
             refs=["wup2025f19", "wup2025", "wup2018f11a", "saito2015", "reba2016"],
             why="the only shrinking case among the three most populous entries here: Japan's national population peaked around 2008 CE, so "
                 "Tokyo's growth after 2000 is the country's young moving in while its total moves down"),
        item("Delhi", 30222000, 29500000, 31000000,
             basis="File 19's 2025 figure of 30,222 thousand on 2,101 km2 of land and 563.03 km2 built-up. The "
                   "file prints the name New Delhi for the agglomeration; this series carries it under Delhi, "
                   "the name of the trajectory that runs from the Sultanate circuits to the present",
             refs=["wup2025f19", "wup2025", "chandlerV2", "morgan1986", "reba2016"],
             why="the factory towns of Ghaziabad, Faridabad and Gurugram, the migration from Uttar Pradesh and "
                 "Bihar, and the 2000-2020 CE expansion of the metro network over the old cantonment grid"),
        item("Shanghai", 29559000, 29000000, 30500000,
             basis="File 19's 2025 figure of 29,559 thousand on 3,130 km2 of land and 803.24 km2 built-up, "
                   "returning the city to the ten-city selection it left at the previous anchor",
             refs=["wup2025f19", "wup2025", "cao2024", "wup2018f11a", "reba2016"],
             why="the Pudong New Area opened in 1990 CE, the container port of Yangshan, the free-trade zone of "
                 "2013 CE and the migrant workforce that the household-registration system counts late"),
        item("Guangzhou", 27563000, 27000000, 28500000,
             basis="File 19's 2025 figure of 27,563 thousand on 4,542 km2 of land and 1,120.07 km2 built-up, "
                   "printed for the Guangzhou-Foshan conurbation that shares one metro network",
             refs=["wup2025f19", "wup2025", "cao2024", "schottenhammer2015", "reba2016"],
             why="the electronics and furniture factories of the delta, the Guangzhou-Foshan metro link, and the "
                 "1.5 million-strong migrant industrial workforce of the 2010s"),
        item("Cairo", 25566000, 25000000, 26500000,
             basis="File 19's 2025 figure of 25,566 thousand on 1,645 km2 of land and 384.84 km2 built-up, the "
                   "return of the city this series carried through Fustat and al-Mansur's walls for a thousand "
                   "years",
             refs=["wup2025f19", "wup2025", "raymond1984", "creswell1932", "reba2016"],
             why="the desert new towns of 1979 CE onward, the Delta's rural migration, and a national population "
                 "that has doubled since 1980 CE inside one flood plain"),
        item("Manila", 24735000, 24000000, 25500000,
             basis="File 19's 2025 figure of 24,735 thousand on 2,438 km2 of land and 483.02 km2 built-up, "
                   "including the Cavite and Laguna towns reached by the expressway and railway belt",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the business-process outsourcing of Bonifacio Global City, the call-center employment of the "
                 "2000s, and the provincial migration that fills the flood-plain settlements of the bay shore"),
        item("Kolkata", 22550000, 22000000, 23500000,
             basis="File 19's 2025 figure of 22,550 thousand on 2,329 km2 of land and 347.22 km2 built-up, the "
                   "same Howrah-and-suburb footprint as the 2000 column",
             refs=["wup2025f19", "wup2025", "wup2018f11a", "rowe1984", "reba2016"],
             why="the IT corridor of Rajarhat opened in the 2000s, the metro extensions into the northern "
                 "barris, and the garment and brick work that draws the delta's char populations in"),
        item("Seoul", 22490000, 22000000, 23500000,
             basis="File 19's 2025 figure of 22,490 thousand on 2,255 km2 of land and 521.19 km2 built-up, the "
                   "capital plus the Incheon and Gyeonggi ring",
             refs=["wup2025f19", "wup2025", "chandlerV2", "reba2016"],
             why="the semiconductor complexes of Hwaseong and Pyeongtaek, the Incheon free-trade port of 2003 CE, "
                 "and a national fertility rate below one child since 2023 CE, which makes this the last "
                 "generation of the city's growth")],
       "Jakarta is the widest urban agglomeration on earth: nine of the ten are in Asia, and Cairo is the exception.",
       "The built-up footprint of satellite data makes Jakarta the first city in this series to pass forty "
       "million, while Tokyo - the widest Asian entry of 1950 - is now third-listed and shrinking, and Cairo returns to "
       "the ten-city selection for the first time since 1600 CE.",
       "The last anchor, on File 19 of the UN's 2025 revision: agglomerations drawn on the contiguous ESA-CCI "
       "built-up grid, with land and built-up areas printed for each city and 1975-2050 given as a time series. "
       "This is a third city definition in three modern anchors: 1950 is File 11a's administrative agglomeration, "
       "2000 and 2025 are DEGURBA footprints, and 1600-1900 are pre-census and class-C readings. The UN's own "
       "Box 2.2 documents the change, which is why no city in this selection should be read across the 1950 and 2000 "
       "columns as one continuous line.",
       "High for the figures, which are machine-read from one official table; the list's meaning is limited by "
       "the boundary change the row's basis documents",
       entrants=["Cairo returns to the ten-city selection for the first time since the Ottoman century",
                 "Shanghai returns after one column outside the built-up boundary"],
       exits=["Mexico City falls outside the ten-city selection in the 2025 UN table as the capital's own deconcentration policy of "
              "1982 CE onward, the 1985 and 1992 CE earthquake alarms and the sinking, water-starved lake bed "
              "ended building on the basin's floor",
              "São Paulo falls outside the ten-city selection at 18,950 thousand as Brazil's growth moved to the northeast and "
              "to the interior cities of Minas and Goias, and the built-up grid stopped absorbing them",
              "Osaka, Kyoto and Kobe are separate rows again in the 2025 table, and the four-city Kinki area of "
              "1950 does not re-form: Japan's second city has barely grown since 2000 CE",
              "Chicago, New York, London, Paris, Berlin, Moscow, Buenos Aires and Philadelphia remain outside the "
              "ten-city selection on the built-up boundary that put them in it at 1900"],
       declines=["Tokyo 33,413 thousand: Japan's national population has fallen every year since 2008 CE and the "
                 "prefecture's own count turned down in 2015 CE",
                 "Seoul's agglomeration grows while South Korea's fertility rate falls below one child, which is "
                 "the first time in this series that a first-listed city's future is stated as a decline"],
       holds=["Jakarta 41,914 thousand and Dhaka 36,585 thousand, the two cases where the built-up footprint "
              "grows faster than the city governments' own projections",
              "Delhi 30,222 thousand, which the same table projects past Tokyo by the 2030s"],
       unranked=["Karachi 21,423 thousand and Mumbai 20,203 thousand, both outside the ten-city selection in the same table",
                 "Beijing, Tianjin and Chongqing, whose municipal boundaries are provinces and whose built-up "
                 "footprints are smaller than their registered populations",
                 "Lagos and Kinshasa, the two fastest-growing African cities, not yet in the ten-city selection at this "
                 "anchor",
                 "Istanbul, which this series carries under Constantinople from the fourth to the nineteenth "
                 "century and which sits outside the ten-city selection on the same built-up boundary"],
       search="WUP2025 File 19 largest cities 2025; Jakarta Depok Bekasi Tangerang megapolitan; Dhaka garment "
              "export factory; Tokyo population decline 2008; New Delhi Gurugram metro; Cairo new towns 1979"),
]

# --------------------------------------------------------------------------------------
# Carried-over anchors.
#
# At these anchors the carried figure repeats an estimate carried over from the previous
# anchor instead of showing a new dated figure. Replace the flat step with a linear
# interpolation between the nearest non-carried dated anchors on either side, keeping the
# authored values in published_pop/published_low/published_high and marking the item.
# Deliberate plateaus, independent estimates and one-sided carries are left untouched.
# --------------------------------------------------------------------------------------
CARRIED_ANCHORS = {
    "Uruk": (3, 4),
    "Kish": (4, 5, 6),
    "Shuruppak": (2,),
    "Mohenjo-daro": (4, 5),
    "Mari": (4,),
    "Memphis": (4, 5, 7, 9),
    "Thebes": (9,),
    "Babylon": (8, 10),
    "Luoyang": (11,),
    "Pataliputra (Patna)": (15, 16, 18),
    "Alexandria": (15,),
    "Antioch": (16, 18, 20),
    "Linzi": (16,),
    "Seleucia": (16,),
    "Chang'an": (19, 20),
    "Kyoto": (29,),
    "Guangzhou": (25, 30),
}


def _signed_anchor(spec):
    return int(spec["start"]) if spec["era"] == "CE" else -int(spec["start"])


def _round_carried(value):
    """Round an interpolated figure to a whole thousand: a hundreds digit would claim precision the fit does not have."""
    return int(round(value, -3))


def _apply_carried_anchors():
    carried = {(city, dp) for city, dps in CARRIED_ANCHORS.items() for dp in dps}
    by_dp = {spec["dp"]: spec for spec in DP}
    for city, dps in CARRIED_ANCHORS.items():
        for dp in dps:
            spec = by_dp[dp]
            it = next(i for i in spec["items"] if i["city"] == city)
            prev_spec = next_spec = None
            d = dp - 1
            while d >= 1:
                s = by_dp[d]
                if city in {i["city"] for i in s["items"]}:
                    if (city, d) not in carried:
                        prev_spec = s
                        break
                    d -= 1
                else:
                    raise ValueError(f"carried anchor {city} DP{dp} has a gap before DP{d}")
            if prev_spec is None:
                raise ValueError(f"carried anchor {city} DP{dp} has no dated anchor before it")
            d = dp + 1
            while d <= len(DP):
                s = by_dp[d]
                if city in {i["city"] for i in s["items"]}:
                    if (city, d) not in carried:
                        next_spec = s
                        break
                    d += 1
                else:
                    raise ValueError(f"carried anchor {city} DP{dp} has a gap after DP{d}")
            if next_spec is None:
                raise ValueError(f"carried anchor {city} DP{dp} has no dated anchor after it")
            prev_it = next(i for i in prev_spec["items"] if i["city"] == city)
            next_it = next(i for i in next_spec["items"] if i["city"] == city)
            ya, yb, yc = _signed_anchor(prev_spec), _signed_anchor(next_spec), _signed_anchor(spec)
            t = (yc - ya) / (yb - ya)
            it["is_carried"] = True
            it["carried_from"] = (prev_spec["dp"], next_spec["dp"])
            it["published_pop"] = it["pop"]
            it["published_low"] = it["low"]
            it["published_high"] = it["high"]
            for key in ("pop", "low", "high"):
                it[key] = _round_carried(prev_it[key] + (next_it[key] - prev_it[key]) * t)
            if not it["low"] <= it["pop"] <= it["high"]:
                raise ValueError(f"carried anchor {city} DP{dp}: interpolated point outside range")
    for spec in DP:
        spec["items"] = sorted(spec["items"], key=lambda it: -it["pop"])


_apply_carried_anchors()


# --------------------------------------------------------------------------------------
# What happened, in history, at each change.
#
# A phase note says how a figure was derived; it does not say why the number moved. These
# sentences do, and they are keyed to the signed year of the column where the change is
# visible, so a city's departure and its drops each carry their own explanation instead of
# inheriting one from a neighbouring era. build_by_period.py attaches them to the cell.
# --------------------------------------------------------------------------------------
CAUSES = {}


def cause(city, year, text):
    if city not in META:
        raise KeyError(f"cause() for a city with no meta(): {city!r}")
    if len(text) > 300:
        raise ValueError(f"{city} {year}: cause text is {len(text)} characters (limit 300)")
    if (city, year) in CAUSES:
        raise ValueError(f"duplicate cause for {city} at {year}")
    CAUSES[(city, year)] = text.strip().rstrip(".") + "."


def cause_for(city, year_signed):
    return CAUSES.get((city, year_signed), "")

# --- the Aegean, Anatolia, Italy, North Africa and the Levant -------------------------
cause("Knossos", -1200,
      "The Last Palace at Knossos burned around 1200 BCE at the end of the Mycenaean lordship of Crete; the site "
      "shrank to a village on the tell and never became a town again (Dickinson 2006)")
cause("Hattusa", -1000,
      "Sacked and burnt c. 1190-1180 BCE as the Hittite state collapsed into civil war and Kaska pressure; the "
      "capital was abandoned and the mound stayed largely empty until Phrygian resettlement (Bryce 2005)")
cause("Mycenae", -1000,
      "The palace burned c. 1200 BCE with the fall of the palatial system; the citadel lived on only as a small "
      "village while Argos took the plain's population and its political weight (French 2002)")
cause("Carthage", -600,
      "Tyre broken by Babylon (573/572 BCE) and the Phoenician cities under Persia (539 BCE) left Carthage the "
      "motherland's trade; victory at Alalia in the 540s opened Sardinia and the west (Lancel 1995)")
cause("Carthage", -400,
      "Under the Magonids from c. 550 BCE Carthage became the Punic metropolis: the Megara quarter, new harbours, "
      "temples and fleets against Syracuse packed the 300-325 ha core (Lancel 1995)")
cause("Carthage", -200,
      "The First Punic War (264-241 BCE) cost Sicily and indemnities, the Mercenary War (240-238) followed, and "
      "Zama in 202 BCE imposed a 10,000-talent penalty and a tributary peace (Hoyos 2011)")
cause("Carthage", 1,
      "The refounded Colonia Iulia Concordia Carthago began as a veteran colony on the burned site and Africa's "
      "boom towns were still small, so the city only re-enters the ten-city selection in the 2nd century CE (Lancel 1995)")
cause("Carthage", 200,
      "Septimius Severus, African himself, enlarged Carthage and confirmed it as the hub of the African grain "
      "fleets; by c. 200 CE it was the second city of the Latin West (Liebeschuetz 2001)")
cause("Carthage", 300,
      "Third-century Africa's villas, olive presses and grain shipments kept Carthage growing as the proconsul's "
      "seat and the embarkation point of the dole that fed Rome (Wickham 2005)")
cause("Carthage", 400,
      "Fourth-century Africa was the West's richest province: Carthage, capital of the diocese and grain hub for "
      "both Romes, reached its ceiling just before the Vandal blow (Wickham 2005)")
cause("Carthage", 500,
      "Geiseric took Carthage almost intact in October 439 CE; cut off from the imperial dole administration and "
      "ruled by an Arian military elite, it ceased to be among the world's largest cities (Liebeschuetz 2001)")
cause("Rome", -400,
      "Rebuilt and expanded after the Gallic sack of c. 390 BCE behind the great new circuit wall and fresh public "
      "works, which kept Rome among Italy's largest settlements (Cornell 1995)")
cause("Rome", -300,
      "Victory in the Samnite Wars tied central and southern Italy to Rome, and the Aqua Appius and Via Appia of "
      "312 BCE brought water and traffic inside the Servian walls (Cornell 1995)")
cause("Rome", -200,
      "After Pyrrhus (275 BCE) and Tarentum (272 BCE) Rome commanded peninsular Italy, and indemnities, slaves and "
      "tribute from the Mediterranean conquests funnelled into the city (Harris 1979)")
cause("Rome", 1,
      "As imperial capital it took Augustus's marble building programme from the 30s BCE, a huge slave and "
      "craftsman influx, and from 30 BCE the state grain dole out of Egypt (Morley 1996)")
cause("Rome", 300,
      "No boom: this figure is re-anchored on the Regionary Catalogues of c. 312 CE (46,392 insulae against 1,797 "
      "domus), which tightened the range while the Severan plateau is held flat (Storey 1997)")
cause("Rome", 400,
      "Constantine's move to Constantinople in 330 CE removed the court, the bureaucracy and their spending, and "
      "Alaric's sack of 410 CE broke the myth of safety (Liebeschuetz 2001)")
cause("Rome", 500,
      "The Vandal capture of Africa (439) and the sack of 455 ended the state grain dole, and the Gothic War's "
      "cutting of the aqueducts from 537 emptied the suburbs (Wickham 2005)")
cause("Rome", 800,
      "No new disaster: the papal-Lombard town stands at 30,000-50,000 while Baghdad (founded 762 CE) and Tang "
      "Chang'an grow past it, so it falls outside the ten-city selection (Wickham 2005)")
cause("Veii", -400,
      "Rome took Veii in 396 BCE after a decade-long siege, annexed its territory and divided it among Roman "
      "citizens, and the rival shrank to a small town (Cornell 1995)")
cause("Alexandria", -300,
      "Alexander founded the city in 331 BCE and from 305/304 BCE Ptolemy I made it his capital; the royal "
      "quarters, court, Mouseion and twin harbours filled the grid within a generation (Fraser 1972)")
cause("Alexandria", 1,
      "After 30 BCE Roman Alexandria was the prefect's seat and the embarkation port of the grain fleet to Rome; "
      "the citizen rolls and dense necropoleis support a city at its half-million ceiling (Delia 1988)")
cause("Alexandria", 300,
      "Zenobia's takeover and Domitius Domitianus' revolt brought civil war and Diocletian's siege of 297-298 CE: "
      "quarters were razed, the council purged and the city's privileges revoked (Haas 1997)")
cause("Alexandria", 400,
      "With Constantinople the imperial residence from 330 CE, Alexandria lost the court and part of its grain "
      "traffic, and the Brucheion palaces stood largely empty (Haas 1997)")
cause("Alexandria", 700,
      "Amr ibn al-As took the city in 641/642 CE; with Fustat carrying the garrison, the administration and the "
      "customs from 641 onward, Egypt's old metropolis lost the machinery of its size (Haas 1997)")
cause("Alexandria", 800,
      "The draw-off to Fustat and its Abbasid garrison suburbs deepened through the eighth century, and no "
      "specialist estimate keeps early-Islamic Alexandria among the world's largest cities (Haas 1997)")
cause("Taranto", -300,
      "Rome reduced Tarentum in 272 BCE at the end of the Pyrrhic War, garrisoned the citadel and demoted it to an "
      "allied city as sea trade shifted to Roman Brundisium (Cornell 1995)")
cause("Antioch", -200,
      "Seleucus I refounded Antigoneia as royal Antioch c. 300 BCE, transplanting its people and adding Macedonian "
      "and Greek settlers; as a Seleucid capital it filled its circuit of villages (Downey 1961)")
cause("Antioch", 100,
      "Under Rome from 31 BCE Antioch was the seat of Syria's legions and the assize capital; Euphrates caravan "
      "trade and imperial benefactions pushed it past two hundred thousand (Liebeschuetz 1972)")
cause("Antioch", 600,
      "Earthquakes in May 526 and 528 CE killed tens of thousands, Khosrow I stormed and burned the city in 540 and "
      "deported much of its population, and plague finished the century (Downey 1961)")
cause("Antioch", 700,
      "The Persian sack of 611 and the Arab conquest of 637/638 ended Byzantine Antioch: walls partly dismantled, "
      "garrison and mint gone, the metropolis of the East a provincial town (Liebeschuetz 2001)")
cause("Antioch", 800,
      "No eighth-century disaster is documented: after 637 Antioch was a frontier town of the caliphate, and the "
      "Abbasid frontier reorganisation in northern Syria drew off its garrison and trade (Kennedy 2004)")
cause("Constantinople", 600,
      "The Justinianic Plague struck in 541-543 CE and returned through the 550s, taking a large share of a densely "
      "packed capital; death and flight cut the city before 600 (Harper 2017)")
cause("Constantinople", 700,
      "Plague into the 740s, the loss of Egypt and Syria (619-641) that ended the state grain dole, and Avar-Slavic "
      "warfare in Thrace emptied the city: quarters turned to gardens and fields (Bassett 2022)")
cause("Constantinople", 800,
      "After the failed Arab siege of 717-718 and the last plague wave (747-748), Constantine V repaired the walls, "
      "aqueduct and churches and repopulated the capital with transplanted Greeks and Armenians (Treadgold 1997)")

# ---- Mesopotamia (batch A) -------------------------------------------------------------
for _k, _v in [
    (("Uruk", -1800),
     "After the Elamite sack ended the Ur III dynasty c. 2004 BCE Uruk lost its capital status; under Isin and Larsa "
     "it contracted onto the Eanna and Kullaba temple quarters while the lower town emptied (Marchetti et al. 2024)"),
    (("Uruk", -1600),
     "Under the First Sealand dynasty (c. 1700-1450 BCE) the canals feeding Sumer's cities went uncared for and Uruk "
     "withered; only Kassite kings such as Karaindash, who rebuilt the Inanna temple mid-15th century, re-endowed it "
     "(Knott 2016; Marchetti et al. 2024)"),
    (("Uruk", -1000),
     "After Kassite Babylonia fell c. 1155 BCE Aramaean and Sutaean tribes pressed into the floodplain; the old "
     "Sumerian cities shrank to their temple mounds as the canals failed, and no town-scale occupation returns before "
     "the Neo-Babylonian kings (Brinkman 1968)"),
    (("Kish", -2800),
     "No dated event: the step from 20,000 to 30,000 rides the compilation series' generic Early Dynastic growth "
     "curve. The Kish expedition mapped the city's extent, but no Early Dynastic I headcount has been published "
     "(Gibson 1972)"),
    (("Kish", -1600),
     "Kish lost regional primacy once Babylon was the royal city and the Hittite raid of 1595 BCE broke the Old "
     "Babylonian order; the Kassite kings preferred their own foundations, leaving Kish a provincial town "
     "(Van De Mieroop 1997; Knott 2016)"),
    (("Kish", -1400),
     "Kurigalzu I founded the Kassite royal city Dur-Kurigalzu a short march from Kish (c. 1360s BCE); the new "
     "capital took Kish's role in the Babylon region and Kish fell to a temple town outside the ten-city selection (Knott 2016)"),
    (("Umma", -2800),
     "No dated event: Umma's mound was never systematically surveyed, so this rise tracks the series' generic "
     "Sumerian growth curve. Its documented history, the Guedena border war with Lagash, begins only c. 2550-2400 BCE "
     "(Marchetti et al. 2024; Hritz 2021)"),
    (("Umma", -2000),
     "Nothing catastrophic: as a Ur III provincial centre Umma left one of Mesopotamia's largest archives. It leaves "
     "the ten-city selection because no settlement-area estimate exists for the mound, so a bare compilation figure was not carried "
     "(Van De Mieroop 1997)"),
    (("Tell Brak", -2500),
     "Brak, ancient Nagar, was not declining: its Khabur urban peak runs c. 2600-2200 BCE. It drops at this anchor "
     "only because its figure tied the lowest figure in the ten-city selection and the selection avoids forced ties, and it stays urban for "
     "centuries (Oates 1994; Soltysiak 2015)"),
    (("Lagash-Girsu", -2800),
     "No dated event supports the rise: Telloh has no site-specific population study, so the bump follows the "
     "compilation curve. Girsu's real boom is the Early Dynastic III state-temple expansion one and two columns later "
     "(Marchetti et al. 2024)"),
    (("Lagash-Girsu", -2500),
     "In c. 2500-2450 BCE the First Dynasty of Lagash made Girsu a great temple state: Ur-Nanshe and Eannatum built "
     "Ningirsu's temples, dug canals across the basin and beat Umma, the conflict carved on the Stele of the "
     "Vultures (Marchetti et al. 2024; Hritz 2021)"),
    (("Lagash-Girsu", -2300),
     "The Ningirsu and Inanna estates kept expanding under Lugalanda and Urukagina until Lugalzagesi's conquest and "
     "Akkad's arrival (c. 2340-2200 BCE) reorganised the province as an imperial governor's seat "
     "(Marchetti et al. 2024; Van De Mieroop 1997)"),
    (("Lagash-Girsu", -2000),
     "An Elamite sack c. 2005-2004 BCE ended the Ur III dynasty and with it the royal endowments that kept "
     "Lagash-Girsu's temple economy running; the state never regained its Early Dynastic urban scale "
     "(Van De Mieroop 1997)"),
    (("Lagash-Girsu", -1800),
     "As the Elamite sack c. 2005-2004 BCE ended Ur III patronage and the Isin-Larsa canal wars contracted southern "
     "irrigation, Lagash's temple estates shrank; the mound stayed occupied but fell below town scale "
     "(Marchetti et al. 2024)"),
    (("Shuruppak", -2500),
     "Fara is the classic Early Dynastic archive town: the German excavation of 1902-03 laid bare quarter after "
     "quarter of large houses with school and administrative tablets, the administrative peak behind this range "
     "(Heinrich & Andrae 1931)"),
    (("Shuruppak", -2300),
     "The excavated Fara town is an Early Dynastic III phenomenon: after the mid-third-millennium warfare that ended "
     "the archive houses, Akkadian and Ur III Shuruppak shrank to a modest provincial mound and never regained its "
     "Fara scale (Heinrich & Andrae 1931; Van De Mieroop 1997)"),
    (("Nippur", -2500),
     "By c. 2600-2500 BCE the Ekur, sanctuary of Enlil, had become the charter of Sumerian kingship that rulers from "
     "Kish to Lagash endowed, and residential quarters grew around the sacred area in the Early Dynastic horizon "
     "(Van De Mieroop 1997; Marchetti et al. 2024)"),
    (("Nippur", -2300),
     "Nippur did not decline c. 2300 BCE, the opposite: Akkad's kings kept the Ekur's charter and Ur-Namma and Shulgi "
     "rebuilt it. It is uncarried here only because no residential survey supports a town figure at this anchor "
     "(Van De Mieroop 1997)"),
    (("Nippur", -1000),
     "After Kassite rule collapsed c. 1155 BCE Aramaean tribal settlement and the decay of the central Babylonian "
     "canals emptied Nippur's Middle Babylonian quarters; the Ekur kept priests, but nothing supports a town figure "
     "here (Brinkman 1968)"),
    (("Ebla", -2000),
     "The palace kingdom of Mardikh IIIB was taken and burned by the armies of Akkad c. 2240 BCE, the fire that "
     "carbonised the Ebla archives; the site reoccupied only thinly and never re-urbanised at scale "
     "(Van De Mieroop 1997)"),
    (("Mari", -1800),
     "Mari boomed again as the middle-Euphrates trade terminus under Yahdun-Lim and Zimri-Lim (c. 1820-1760 BCE); "
     "Zimri-Lim's expanded palace and its 25,000 surviving tablets document the caravan-and-grain wealth behind this "
     "range (Margueron 2004)"),
    (("Mari", -1600),
     "Babylon's armies destroyed Mari c. 1763 BCE, razing the walls and burning the palace over its archives; Tell "
     "Hariri was never re-founded as a city and the mound held only a small settlement afterwards (Margueron 2004)"),
    (("Akkad", -2000),
     "With the Akkadian dynasty's collapse c. 2154 BCE the Gutian conquest scattered Agade; the Sumerian scribes of "
     "the Curse of Agade sang its temples desecrated, and the capital never left an urban successor - its site is "
     "still unfound (Weiss 1975; Van De Mieroop 1997)"),
    (("Larsa", -1600),
     "Babylon took Larsa c. 1740 BCE after crushing the southern revolts; stripped of the dynasty of Gungunum and "
     "Rim-Sin I, occupation contracted onto the Ebabbar sun-god temple at Senkereh and the town fell outside the ten-city selection "
     "(Van De Mieroop 1997)"),
    (("Ur", -1800),
     "After the Elamite sack ended Ur III c. 2004 BCE, Ur lost its capital functions to Isin and Larsa while the "
     "Euphrates branch feeding its harbour channel began shifting and silting, the contraction visible in the "
     "excavated waterfront (Adams 1981; Van De Mieroop 1997)"),
    (("Ur", -1600),
     "By the Kassite centuries the Euphrates channel and the Gulf shoreline had silted away from Ur's harbour; the "
     "city was a temple and ziggurat mound on a dead waterway with only minor settlement around it (Adams 1981)"),
    (("Isin", -1800),
     "Isin lost Ur c. 1923 BCE and then, c. 1900-1800, its canals cut by rivals; when Rim-Sin I of Larsa captured the "
     "town c. 1793 BCE the first dynasty's city fell outside the ten-city selection for good, its later footprint limited to the "
     "Ninurta temple area (Hrouda 1981; Van De Mieroop 1997)"),
    (("Babylon", -1600),
     "In 1595 BCE Mursili I's Hittite raid sacked Babylon and ended the First Dynasty, and the Kassite kings at "
     "first favoured their own royal cities; this column sits below Hammurabi's peak because of that sack and "
     "takeover (Knott 2016; Radner 2020)"),
    (("Babylon", -800),
     "No datable event moves Babylon here: it stayed a royal and cult centre under Aramaean pressure, but the step "
     "only traces the compilation series' first-millennium growth curve, since early Iron Age levels lie unexcavated "
     "under the water table (Van De Mieroop 1997; Radner 2020)"),
    (("Babylon", -600),
     "Nebuchadnezzar II (605-562 BCE) rebuilt Babylon as the Neo-Babylonian capital - inner walls over ~850 ha, the "
     "Processional Way, Etemenanki and the river quays - pulling population toward 150,000-200,000, among the largest cities "
     "of its day (Van De Mieroop 1997; Radner 2020)"),
    (("Babylon", -400),
     "Xerxes I crushed the Babylonian revolts of 484-482 BCE and damaged sanctuaries in the Esagila district; with "
     "the Persian administration shifting, the huge walled area stopped filling and the estimate steps down from its "
     "600 BCE ceiling (Radner 2020)"),
    (("Babylon", -300),
     "c. 305-300 BCE Seleucus I founded Seleucia on the Tigris and moved the region's administrative population and "
     "court there (Appian, Syr. 57-58), while the lower Euphrates channel began shifting; Babylon kept its quarters "
     "but lost gravity (Adams 1965; Van De Mieroop 1997)"),
    (("Babylon", 1),
     "The drain to Seleucia and then to Sasanian Ctesiphon, plus the Euphrates channel shifting across the city, "
     "emptied Babylon: Strabo found it largely desolate and the Esagila cult survived among ruins "
     "(Adams 1965; Radner 2020)"),
    (("Nineveh", -1200),
     "Tukulti-Ninurta I (1243-1207 BCE) built himself a new royal residence, Kar-Tukulti-Ninurta, upstream, leaving "
     "Nineveh a provincial Ishtar-temple town; after his murder the Middle Assyrian realm unravelled (Reade 2000)"),
    (("Nineveh", -600),
     "This is an end, not a fading: Sennacherib had made Nineveh a ~750 ha capital from 705 BCE, and in 612 BCE a "
     "Median-Babylonian army stormed and burned it; the Assyrian core never urbanised again (Parpola 2020)"),
    (("Nimrud", -600),
     "Kalhu fell in 614 BCE, its palace treasuries looted, and burned again in 612 with the last Assyrian "
     "resistance; the excavation layers of the Burnt Palace document the sack, after which the site shrank to a "
     "village on the mound (Mallowan 1966)"),
    (("Seleucia", 300),
     "In 165 CE the Roman general Avidius Cassius stormed and burned Seleucia, and Septimius Severus hit it again "
     "c. 194 CE; the ruined Greek capital was absorbed into the Sasanian royal conurbation of Ctesiphon-al-Mada'in "
     "(Adams 1965)"),
    (("Ctesiphon", 700),
     "Arab armies took Ctesiphon in 637 CE after Qadisiyya and the Sasanian court vanished; when the Abbasids founded "
     "Baghdad 30 km up the Tigris in 762 CE and canalised its water from the royal city, al-Mada'in decayed into "
     "mounds (Lassner 1970)"),
]:
    cause(_k[0], _k[1], _v)

# ---- Egypt, Indus, Iran, South Asia (batch B) -------------------------------------------
for _k, _v in [
    (("Memphis", -2800),
     "Egypt was unified in the 1st-2nd Dynasties and the White Wall became the residence, the treasury and the "
     "granary of the state, with the Saqqara mastaba quarter growing beside it - the setting behind this estimate "
     "(Kemp 2006; Love 2003)"),
    (("Memphis", -2500),
     "The 4th-5th Dynasty building programme, from Sneferu and Khufu to Sahure at Abusir, put the royal "
     "administration, its workshops and its mortuary priesthoods at Memphis, and the town around the Ptah temple "
     "spread with them (Kemp 2006)"),
    (("Memphis", -1800),
     "The Old Kingdom broke apart c. 2160 BCE, and when Amenemhat I founded Itj-tawy near Lisht c. 1985 BCE the "
     "court, the granaries and the bureaucracy moved off to a new royal city at the Fayum edge (Kemp 2006; Hassan 1993)"),
    (("Memphis", -1400),
     "The 18th Dynasty made Memphis its northern capital and arsenal: Thutmose III and Amenhotep III built palaces "
     "and an Apis temple there, and the workshops east of Ptah's precinct fed the Theban court and the Nubian gold "
     "road (Kemp 2006)"),
    (("Memphis", -1000),
     "No dated boom: the New Kingdom's end c. 1070 BCE removed the court, but Memphis kept the Ptah and Apis cults "
     "and its granaries under the Libyan great chiefs of the Ma, and the higher range follows the series' estimate "
     "for that town (Hassan 1993)"),
    (("Memphis", -400),
     "Not a catastrophe: Memphis stayed Egypt's great temple city through the 26th-27th Dynasties, but the anchors "
     "covering 400-300 BCE carry no published estimate in the sources used, so the bar disappears and returns at 200 BCE "
     "(Love 2003; Kemp 2006)"),
    (("Memphis", 100),
     "No catastrophe: Memphis still stood near 60,000 here but fell outside the ten-city selection, so the selection leaves it out. Under Roman rule Egypt's administration, tax and grain export ran through Alexandria, and Memphis was a nome town (Bagnall & Frier 1994)"),
    (("Mohenjo-daro", -1600),
     "Weakening monsoon rains after c. 2000 BCE and shifting rivers ended it: the Ghaggar-Hakra stopped running perennial and Indus floods with a rising water table wrecked its platforms, drains and granaries, shrinking the city to village scale - no invasion (Giosan et al. 2012)"),
    (("Shahr-i Sokhta", -2000),
     "After c. 2100 BCE the Helmand's channel moved off the site and its canals failed, and the lapis, copper and cotton trade with Meluhha collapsed with Ur III c. 2004 BCE; Sokhta's mudbrick quarters were abandoned and its people turned to pastoralism (Jarrige, Didier & Quivron 2011)"),
    (("Thebes", -1400),
     "Theban kings drove the Hyksos out c. 1550 BCE and the 18th Dynasty ruled from Thebes: Karnak rebuilt in stone, "
     "Amenhotep III's palace city at Malkata, the necropolis town at Deir el-Medina, and Nubia's tribute arriving by "
     "river (Kemp 2006)"),
    (("Thebes", -1000),
     "With the New Kingdom's end the royal tomb crews vanished from western Thebes - the robbery trials of c. 1110 BCE expose the collapse - Deir el-Medina was disbanded, and by c. 1077 BCE the court had moved north to Tanis (Kitchen 1986; Hassan 1993)"),
    (("Thebes", -600),
     "Ashurbanipal's armies sacked Thebes in 663 BCE, carrying off its wealth and temples; the Saite kings then "
     "ruled from Sais in the Delta and Thebes became a provincial cult city with its priesthood intact (Hassan 1993)"),
    (("Thebes", -400),
     "No published figure survives: Thebes kept its Amun temples through the 26th-27th Dynasties, but with the court at "
     "Sais and then under Persian rule its administrative population went elsewhere, and the sources used give no "
     "town estimate here (Hassan 1993)"),
    (("Avaris", -1400),
     "Ahmose I captured Avaris c. 1550 BCE at the end of the war on the Hyksos; its fortifications and temples were "
     "torn down, the Delta capital was replaced by Memphis, and the site survived as a suburb and cemetery "
     "(Bietak 2010)"),
    (("Pi-Ramses", -1000),
     "The Ramessides built Pi-Ramses (c. 1270-1100 BCE) on a Pelusiac Nile branch; that channel silted and died, the 21st Dynasty moved to Tanis, and the city's obelisks, colossi and temple blocks were carried off (Sneh & Weissbrod 1973; Franzmeier 2018)"),
    (("Kaushambi", -600),
     "The Ganges valley's second urbanisation: from c. 800 BCE iron tools, wet rice and river trade supported kings and coinage, and Kaushambi, capital of Vatsa at the Ganges-Yamuna crossing, grew from ~12 to ~50 hectares (Allchin & Erdosy 1995; Smith 2006)"),
    (("Kaushambi", -400),
     "Vatsa's capital on the main Ganges route kept expanding: brick-built quarters, ring-wells, storage and punch-marked coinage appear, and the occupied town grows from roughly 50 to 200 hectares in this window (Allchin & Erdosy 1995)"),
    (("Kaushambi", -300),
     "The Mauryan court moved to Pataliputra c. 300 BCE and the Yamuna's floods repeatedly cut into the old town; "
     "Kosam survived as a modest cult site marked by Ashoka's pillar, outside the ten-city selection (Smith 2006; Erdosy 1985)"),
    (("Pataliputra (Patna)", -300),
     "Bindusara and Ashoka made Pataliputra the Mauryan imperial capital: Megasthenes' Kalinganagri, a "
     "timber-palisaded city with 570 towers, royal quarters and treasury, administering the subcontinent "
     "(Cambridge World History ch. 19; Singh 1975)"),
    (("Pataliputra (Patna)", 400),
     "No dated disaster: the ranges were simply narrowed at this anchor. The pilgrim Fa Xian, resident here c. 405 CE, describes a flourishing Gupta city of monasteries, wealthy merchants and royal courts, so this step is an artefact of the selection rather than a collapse (Allchin & Erdosy 1995)"),
    (("Pataliputra (Patna)", 500),
     "The Alchon Hunas broke Gupta power in the Ganges plain: Toramana took Mathura and the western Ganges c. 495-500 CE and Mihirakula persecuted the Buddhist establishments, so the city lost its court, mint and tribute as the empire fragmented (Balogh 2020)"),
    (("Pataliputra (Patna)", 600),
     "When the pilgrim Xuanzang passed through in 637 CE he found the great Mauryan walls in ruins with barely a thousand households inside them; the Ganges had eroded the riverfront and power had moved west to Kannauj (Xuanzang, trans. Beal 1884)"),
    (("Kannauj", 700),
     "Harsha made Kanyakubja one of his two capitals after acceding c. 606 CE and ruled north India from it until 647; Xuanzang, a guest there in 636 CE, counted ~10 Buddhist monasteries, 100 Hindu temples and a dense, wealthy citizenry (Xuanzang, trans. Beal 1884)"),
    (("Guangzhou", 800),
     "After the An Lushan rebellion wrecked the north from 755 CE, Tang finance shifted south and Guangzhou became the empire's maritime gate: Iranian and Arab merchants held their own quarter there, with mosques and their own headmen (Schottenhammer 2015; Chaffee 2018)"),
]:
    cause(_k[0], _k[1], _v)

# ---- China, Mesoamerica, Abbasid Iraq, Japan (batch D) -----------------------------------
for _k, _v in [
    (("Erlitou", -1400),
     "Erlitou's palaces and bronze workshops went out of use c. 1560-1500 BCE once Erligang Zhengzhou was founded as "
     "the royal city; the site stayed occupied but as a subordinate town with no elite foundries or tombs "
     "(Allan 2007; Liu & Chen 2012)"),
    (("Zhengzhou", -1200),
     "The Shang court is withdrawn from Zhengzhou about 1400 BCE and re-established north at Yin; when King Pangeng settles the court there c. 1300 BCE the bronzes, the workshops and the royal tombs follow, and the old city drops out of the ten-city selection (Keightley 1999)"),
    (("Anyang", -1000),
     "Zhou's armies took Yin c. 1046 BCE and the last Shang king burned himself in his palace; the Zhou centre lay "
     "farther west, Shang craftsmen were resettled, and Anyang's tomb-and-oracle-bone phase ends here "
     "(Liu & Chen 2012; Xu 1996)"),
    (("San Lorenzo", -800),
     "Around 1000-900 BCE San Lorenzo's ceremonial terrace was sacked, its colossal stone monuments deliberately broken and buried, and the ruling line disappears; the heartland empties and prestige moves east to La Venta (Pool 2007)"),
    (("Luoyang", -600),
     "After the Western Zhou fell in 771 BCE the kings reigned from Luoyang as Chengzhou, the eastern royal city; "
     "its bronze workshops and the plain's granary road are the basis for this higher range "
     "(Liu & Chen 2012; Bielenstein 1976)"),
    (("Luoyang", -400),
     "No event sits behind this jump: both cells come from one wall-area estimate of the Zhou twin city, so only the range widens. The dated backdrop is the royal civil war of 520-516 BCE, after which Jin housed King Jing in the rebuilt Chengzhou sector (Hsu 1999)"),
    (("Luoyang", -200),
     "Qin's conquest of 256 and 249 BCE ended Zhou royal rule at Luoyang and the First Emperor drew the empire's "
     "nobles, wealth and workshops west to Xianyang; the old eastern capital shrank to a commandery town "
     "(Liu & Chen 2012; Bielenstein 1947)"),
    (("Luoyang", 100),
     "Emperor Guangwu made Luoyang the Eastern Han capital in 25 CE; the two palaces, the imperial university with "
     "its 30,000 students, the canal granaries and the Western Regions trade are what Bielenstein reads in the Han "
     "registers (Bielenstein 1976)"),
    (("Luoyang", 400),
     "The Xiongnu Han-Zhao army stormed and sacked Luoyang in 311 CE and the Jin court fled south to Jiankang in "
     "317; the depopulated north then fought over the ruin for nearly two centuries (Bielenstein 1947)"),
    (("Luoyang", 500),
     "In 493-494 CE Xiaowen of the Northern Wei moved the capital from Pingcheng to Luoyang, replanned its avenues "
     "and made it the Buddhist metropolis of the north, with the Yongning si pagoda and the foreign quarters "
     "(Liu & Chen 2012)"),
    (("Luoyang", 800),
     "An Lushan's rebels took Luoyang in 756 CE and made it the capital of their Yan; three years of fighting around it, the tax collapse and the military governors who followed emptied the eastern residence of court and workshops (Twitchett 1979)"),
    (("Luoyang", 900),
     "The tenth-century wars finished it: Huang Chao's army took Luoyang at the end of 880 CE and ran back through it in flight in 881, and the warlords who fought over it after that burned its wards and markets (Dalby 1979; Ge 1986)"),
    (("Linzi", -600),
     "Duke Huan of Qi (r. 685-643 BCE) and his minister Guan Zhong made Qi the leading state; the salt and iron monopolies, alliance tribute and protected merchant quarters filled Linzi's warded markets, the great emporium of the east coast (Hsu 1999)"),
    (("Linzi", -400),
     "The Tian dynasty took Qi's rule in 386 BCE and Linzi became a showcase capital: the Jixia Academy gathered "
     "scholars at state expense while Qi's iron and coin monopolies supported what texts call China's densest city "
     "(von Falkenhausen 2006)"),
    (("Linzi", 1),
     "Qin took Qi in 221 BCE; the First Emperor deported Qi's royal clans and merchants to Xianyang and the Han "
     "split the kingdom into commanderies, so Linzi kept its people and crafts but lost the court and the monopolies "
     "(Bielenstein 1947)"),
    (("Linzi", 200),
     "Han relocations of Qi's great households to the capital region had taken Linzi's tax base, the Yellow "
     "Turban rising broke out in the commandery around it in 184 CE, and the town kept its crafts but lost the "
     "court and the monopolies that had filled its markets (Bielenstein 1947; Beck 1986)"),
    (("Xiadu", -600),
     "No single event: Yan's northward expansion through the 6th-5th centuries BCE and the iron and bronze working "
     "of Xiadu's lower city lie behind the higher range, though the site's great royal building phase comes later "
     "(von Falkenhausen 2006; Shelach 2015)"),
    (("Xiadu", -400),
     "By 400 BCE the interstate war that began with the partition of Jin in 453 BCE had pushed Yan to consolidate its southern seat: the bronze foundries, the knife-coin mint and the garrison lie inside Xiadu's enlarged circuit in this horizon (Lewis 1999)"),
    (("Xiadu", -300),
     "Qin's generals took Yan's land in 226-222 BCE; King Ji fled to Liaodong and was killed, and Qin replaced the "
     "royal capital with commandery garrisons - Xiadu's court, workshops and mint populations dispersed "
     "(Shelach 2015)"),
    (("Xiadu", -200),
     "The Han put the region's administration at Ji (Beijing) in Youzhou; after Zang Tu's rebellion was crushed in "
     "202 BCE Xiadu lost what remained of its capital functions and falls outside the ten-city selection (Bielenstein 1947)"),
    (("Chang'an", 1),
     "Liu Bang made Chang'an the Han capital in 202-200 BCE and Emperor Wu built it out: the Kunming pool, the palace parks and repeated forced transfers of wealthy households into the city and its mausoleum colonies, which the 2 CE register shows at ~247,000 (Loewe 1986; Bielenstein 1947)"),
    (("Chang'an", 100),
     "Wang Mang's reforms and the civil war after his fall ended with the Chimei (Red Eyebrow) armies taking "
     "Chang'an in 25 CE and burning its palaces; the Later Han court sat at Luoyang, leaving the west a garrison "
     "region (Bielenstein 1947)"),
    (("Chang'an", 200),
     "The damage dates to the warlords after Dong Zhuo's murder in 192 CE: Li Jue and Guo Si fought their way into Chang'an in 195, killed thousands in the wards and drove the rump court east, leaving a shrunken Wei regional capital (Beck 1986)"),
    (("Chang'an", 600),
     "Sui Wendi founded Daxing Cheng beside the old Han city from 582 CE and Yangdi finished it with the canal "
     "linking the capital to Yangzi grain; 108 walled wards, markets and garrisons refilled the Guanzhong plain "
     "(Xiong 2000; Ge 1986)"),
    (("Chang'an", 700),
     "High-Tang Chang'an was one of the largest cities in the world: the imperial city, the East and West Markets, Sogdian, "
     "Turk and Persian quarters, and the bureaucracy of a unified east Asia, read off Tang household registers "
     "(Xiong 2000; Ge 1986)"),
    (("Chang'an", 900),
     "Huang Chao held Chang'an in 881-883 CE and the retreating armies burned it; in 904 Zhu Wen had its walls, "
     "palaces and houses taken down for timber and its people deported east, so the 900s were a small town on the Wei "
     "(Ge 1986)"),
    (("El Mirador", 100),
     "LiDAR shows the Mirador basin's causeway-linked Preclassic city web at full extent around 100 CE and breaking up just after: the great ceremonial complexes go out of use, the causeways are abandoned and the basin drains away by c. 150 CE (Hansen et al. 2022)"),
    (("Teotihuacan", 300),
     "Not an exit: Teotihuacan was near 95,000 and still growing, but the ten-city selection could not hold it at this "
     "anchor, so the cell is blank and the city appears again at 400 CE (Millon 1970; Cowgill 1997)"),
    (("Teotihuacan", 600),
     "The elite compounds along the Avenue of the Dead were set on fire and razed c. 550 CE in an internal uprising, "
     "and Maya texts record the killing of Teotihuacan's ruler in 562; the state collapsed and its people dispersed "
     "(Cowgill 1997; Smith 2019)"),
    (("Teotihuacan", 700),
     "After the burning nobody re-founded the city: Millon's survey found only squatting households among the ruins "
     "while the basin's population moved to lake-edge settlements such as Xicco and Azcapotzalco (Millon 1970)"),
    (("Jiankang", 400),
     "The Jin court re-established itself at Jiankang in 317 CE and its regents, Huan Xuan then Liu Yu, governed "
     "from there; delta reclamation, the port's grain and silk and the garrison filled the city's wards "
     "(Chittick 2020)"),
    (("Jiankang", 500),
     "Successive southern dynasties kept their courts at Jiankang from the 420s; its palace city, its great Buddhist "
     "monastery complexes and its river markets made it the administrative and commercial capital of the Yangzi "
     "south (Chittick 2020; Ge 1986)"),
    (("Jiankang", 600),
     "Sui's armies took Jiankang in 589 CE and ended the Chen dynasty; the victors levelled the southern capital's "
     "walls and palaces so no rival centre could reform, leaving a prefectural town on the river (Chittick 2020)"),
    (("Tikal", 900),
     "Tikal raises no dated monument after Stela 11 in 869 CE; stalagmite records from Belize show the severest rainfall drops of the whole sequence between 800 and 950 CE, in the same decades as the dynastic wars that ended elite rule (Kennett et al. 2012)"),
    (("Baghdad", 900),
     "The caliph moved his court and the Turkic regiments to Samarra in 836 and did not return until 892, stripping Baghdad of bureaucracy, garrison and market; the Tigris canals silted and the Zanj Revolt of 869-883 cut the southern grain (Lassner 1980; Kennedy 2004)"),
    (("Kyoto", 900),
     "Heian-kyo became the capital in 794 CE on the Chinese grid and its population keeps climbing through the ninth century as the court, the great temples and the craft quarters crowd into the eastern Sakyo while the western half reverts to fields (McCullough 1999)"),
]:
    cause(_k[0], _k[1], _v)



# --- causes for the 1000-1500 CE anchors -----------------------------------------------
for (_k, _v) in [
    (("Chang'an", 1000),
     "Huang Chao sacked Chang'an in 880-881 CE and in 904 CE the court demolished the walls and relocated the "
     "population to Luoyang; the Tang never returned and the Five Dynasties capital was Kaifeng (Xiong 2000)"),
    (("Fustat", 1000),
     "The Fatimids walled Cairo in 969 CE and moved the court, the army and the administration across the river; "
     "Fustat kept its merchants and jurists but ceased to be a capital, and the two are counted as one "
     "conurbation from this anchor (Creswell 1932-60)"),
    (("Luoyang", 1000),
     "The Song made Kaifeng the capital in 960 CE and Luoyang only the secondary Western Capital, so its garrison, "
     "granary administration and court trades moved east (Bielenstein 1947)"),
    (("Cordoba", 1000),
     "Abd al-Rahman III took the caliphal title in 929 CE and built Madinat al-Zahra from 936 CE, drawing the "
     "court, the factory towns and the guard corps into the city (Torres Balbas 1971; the Brill companion)"),
    (("Constantinople", 1000),
     "The Macedonian emperors restored the dole, the walls and the markets after 843 CE, and the recovery from the "
     "plague-era low is the great fact of tenth-century Constantinople (Mango 1990; Treadgold 1997)"),
    (("Baghdad", 1000),
     "The Buyid brother-wars of the 970s-980s CE, the damage to the caliphal palaces and the salinisation of the "
     "Sawad grain lands cut Baghdad back from its early Abbasid scale (Kennedy 2004; Lassner 1980)"),
    (("Cordoba", 1100),
     "The fitna of 1009-1031 CE destroyed the caliphate and Alfonso VI took Toledo in 1085 CE, so Cordoba shrank "
     "to a taifa and then an Almoravid provincial town outside the ten-city selection (the Brill companion)"),
    (("Angkor", 1100),
     "Suryavarman II built Angkor Wat and the eleventh-century temple foundations expanded the civic core, "
     "raising the model's 1002-1112 count to 117,288 from 76,796 (Klassen et al. 2021)"),
    (("Angkor", 1200),
     "Jayavarman VII rebuilt the capital after the 1177 Cham sack and enclosed Angkor Thom, raising the core "
     "estimate to 159,852 in the 1181-1300 run (Klassen et al. 2021)"),
    (("Hangzhou", 1100),
     "Hangzhou grew through the eleventh century as the Song southern grain, textile and shipbuilding centre, "
     "before the court reached it in 1138 CE (Shiba 1969; Gernet 1962)"),
    (("Kannauj", 1200),
     "The Ghurids took and sacked Kannauj in 1192-1194 CE, and the new governors of the Ganga-Yamuna doab made "
     "Lahore and then Delhi their bases, so the Pratihara capital left the urban system"),
    (("Guangzhou", 1200),
     "The Yuan maritime trade office and the Muslim fanfang quarter made Guangzhou China's principal overseas port "
     "after 1277 CE, lifting it above its Song level (Chaffee 2018)"),
    (("Merv", 1300),
     "Tolui's army destroyed Merv in November 1221 CE after a revolt and dammed the Murghab canals; the oasis "
     "survey shows the irrigation never recovered, and the site is a ruin field thereafter (Barthold 1977)"),
    (("Nishapur", 1300),
     "Nishapur was sacked in 1221 CE in the same Khurasan campaign and its qanat network collapsed; the town "
     "shrank beside the ruin and no later medieval figure reaches the ten-city selection (Morgan 1986; Barthold 1977)"),
    (("Baghdad", 1300),
     "Hulagu took Baghdad on 10 February 1258 CE, the caliph died in the sack and the Tigris irrigation fell into "
     "disrepair, leaving a Ilkhanid provincial town outside the ten-city selection (Morgan 1986)"),
    (("Constantinople", 1300),
     "The Fourth Crusade looted Constantinople in 1204 CE; Michael VIII recovered it in 1261 CE, but Pachymeres "
     "describes quarters returned to cultivation and the customs gone to the Italian colonies on the Horn (Mango 1990)"),
    (("Kaifeng", 1300),
     "The Jin took Kaifeng in 1126-1127 CE and removed the court, the artisan wards and the libraries north, and "
     "the 1128-1142 resettlement left a provincial capital whose registers overstate who lived there (Hartwell 2008)"),
    (("Kaifeng", 1400),
     "The Yuan rerouted the Grand Canal past Kaifeng to Hangzhou, the Yellow River breached repeatedly in "
     "1344-1360 CE, and the Ming transfer of the capital to Nanjing in 1368 CE left a regional market town"),
    (("Angkor", 1400),
     "The water network of the civic-ceremonial centre was reorganised and the court moved south; radiocarbon dates "
     "the temple discontinuities from c. 1350 CE, so this is gradual abandonment, not conquest, and ~50,000 is an "
     "author estimate for what remained (Carter et al. 2019)"),
    (("Paris", 1400),
     "The Black Death reached Paris in 1348-1349 CE and the second waves of 1360-1362 CE, with English occupation "
     "of the left bank, held the rolls at half their thirteenth-century level (Cesaretti et al. 2016)"),
    (("Beijing", 1400),
     "The Ming capture of Dadu in 1368 CE ended the Yuan capital: court, bureaucracy and garrison went to Nanjing "
     "and parts of the walls came down, so the city stayed empty until the 1421 transfer (Naquin 2000)"),
    (("Constantinople", 1400),
     "Fourteenth-century civil wars, the 1354 CE earthquake at Gallipoli that gave the Ottomans a European "
     "bridgehead, and the 1394-1402 blockade emptied the Palaiologan city; Clavijo in 1403 found villages (Mango 1990)"),
    (("Venice", 1400),
     "Venice's hearth counts rise across the fourteenth century as the quarantine stations, the state galley fleet "
     "and the terraferma conquests after 1339 CE pulled people into the lagoons (Cesaretti et al. 2016)"),
    (("Nanjing", 1500),
     "The Yongle transfer of 1421 CE moved the court, the guard corps and the palace economy to Beijing; Nanjing "
     "kept a secondary capital and its textile workshops but no Ming figure returns it to the ten-city selection"),
    (("Beijing", 1500),
     "The Yongle transfer of the capital in 1421 CE refilled the city with forced resettlement of officials and "
     "artisans, the guard wards, and the rebuilt Grand Canal of 1411-1415 CE (Naquin 2000)"),
    (("Paris", 1500),
     "After the war ended in 1453 CE the French monarchy returned its court and its tax apparatus to Paris, and "
     "the rolls and guild listings recover through the 1490s (Cesaretti et al. 2016; Dupquier 1988)"),
    # --- the counted centuries: 1600 to 2025 ---------------------------------------------
    # Every one of these answers a cell that moves more than a quarter, or a city that drops out of the
    # ten-city selection. Entries need none, because the columns before them already say why the city was outside.
    # A cause registered here that no cell needs is itself a validation error, so this is exactly
    # the set of material changes the two grids show.
    (("Beijing", 1600),
     "The outer wall of 1553 CE enclosed the southern artisan wards, the salt and tribute grain reached the city "
     "by canal, and the court's workshops and guard battalions filled the new ground outside the old wall "
     "(Naquin 2000)"),
    (("Paris", 1600),
     "Henry IV's entry in 1594 CE ended the Wars of Religion: the Pont Neuf from 1578, the Place Royale from 1605 "
     "and the Faubourg Saint-Marcel looms brought the parish rolls back up (Blanchet & Biraben 1999)"),
    (("Kyoto", 1600),
     "Hideyoshi's Rakuchu-Rakugai survey and wall of the 1580s CE enclosed the craft suburbs, the Nishijin looms "
     "and the temple estates, and the peace after Sekigahara refilled the grid burned in the Onin War (Hall 2010)"),
    (("Constantinople", 1600),
     "The Kilirse water supply of the 1560s, Sinan's building campaigns and the growth of Galata across the Horn "
     "turned the repopulated peninsula into a working provisioning capital again (Yi 2019; Zurcher 2015)"),
    (("Guangzhou", 1600),
     "European traffic ran through Macao and the Whampoa anchorage rather than the city, and the frontier wars of "
     "the 1620s-40s CE broke the ward counts; Chandler's 180,000 for 1600 CE sits outside this anchor's ten-city selection"),
    (("Venice", 1600),
     "The Atlantic trades moved finance and cloth away from the Rialto, and the 1629-31 plague took perhaps a "
     "quarter of the city; the hearth series never returns Venice to the ten-city selection (Cesaretti et al. 2016)"),
    (("Vijayanagara", 1600),
     "The Deccan sultanates won the field of Talikota on 23 January 1565 CE; the capital was sacked for days and "
     "abandoned, and the Nayak successors ruled from smaller towns (Sinopoli & Morrison 2007)"),
    (("Mexico City", 1600),
     "The cocoliztli epidemics of 1545-48 and 1576-81 CE emptied the native quarters of New Spain, and the silver "
     "boom moved population to Zacatecas and Guanajuato; the 1600 count falls outside the ten-city selection"),
    (("London", 1700),
     "The rebuild after the 1666 CE Fire, the brick estates of Covent Garden and Bloomsbury and the East India "
     "warehouses at Wapping doubled the parish belt inside one generation (Harding 1990; Finlay 2006)"),
    (("Paris", 1700),
     "Colbert's manufactories filled Saint-Antoine and Saint-Marcel; Versailles became the court in 1682 CE but "
     "the administration, the law courts, the presses and the universities stayed (Blanchet & Biraben 1999)"),
    (("Osaka", 1700),
     "The Genroku decade made the town the realm's rice, oil and cotton market, with the kabuki and publishing "
     "trade of the merchant quarters; the 1716 Kyoho reforms then checked it (Leupp 1992; Saito 2015)"),
    (("Suzhou", 1700),
     "The Kangxi-era reconstruction of the imperial cloth workshops and the Grand Canal grain traffic pulled the "
     "lake district's eight counties into one market, which is what the regional reading counts (Cao 2022)"),
    (("Cairo", 1700),
     "Ottoman Egypt's tax-farming economy contracted through the seventeenth century and the plague returns of the "
     "1640s-50s emptied quarters, while the Red Sea coffee trade moved down to Suez (Raymond 1993)"),
    (("Beijing", 1800),
     "The eighteenth-century population boom doubled China's counties, the Canton trade's silver arrived through "
     "Guangzhou, and the banner garrison, the temples and the outer-city markets filled on it (Cao 2022)"),
    (("London", 1800),
     "The war-grain boom of the French Revolutionary and Napoleonic decades, the speculative brick estates of "
     "Marylebone and Pimlico, and the docks begun in 1800 CE made the metropolis (Farr 1853; Harding 1990)"),
    (("Constantinople", 1800),
     "A state at war with Russia and France poured troops, grain and building into the capital through the Nizam-i "
     "Cedid reforms of Selim III, before the plague of 1808-13 CE and the janissary revolt of 1807 CE checked it"),
    (("Naples", 1800),
     "The collapse of the 1799 CE Parthenopean Republic and the rural flight into the capital, then Murat's state "
     "building of 1806-15 CE, made Naples pre-eminent among Italian cities (Muto 2013; Imbruglia 2000)"),
    (("Kyoto", 1800),
     "The court stayed behind when the shogunate and the trade moved east: Chandler keeps the city near 377,000, "
     "but Naples and Osaka pass it, and the 1869 CE capital transfer completed the change (Leupp 1992)"),
    (("London", 1850),
     "The terminus of the railway network, the coal and cotton re-export trade, and the water, sewage and gas "
     "undertakings that made a conurbation administrable; Farr printed the district's 1851 total"),
    (("Beijing", 1850),
     "The Qing century tripled China's cities without a census; the banner garrison, the outer markets and the "
     "tribute grain that fed the capital fill Chandler's figure (Cao 2022)"),
    (("Paris", 1850),
     "The faubourg population beyond the octroi wall: the Second Empire's boulevards drove the old quarters out "
     "and the annexation of 1860 CE moved the boundary over all of them (Blanchet & Biraben 1999)"),
    (("Guangzhou", 1850),
     "The boat-shops, guild halls and Pearl delta hinterland grew on the opium and gold-migration trades even "
     "after the 1842-44 CE treaties moved the foreign trade to Shanghai (Rowe 1984; Schottenhammer 2015)"),
    (("Constantinople", 1850),
     "The Tanzimat tram, railway and port works, and the refugee influxes from the Crimean War and the 1877-78 CE "
     "Russian war, lifted the register-based series (Zurcher 2015; Yi 2019)"),
    (("Tokyo", 1850),
     "The abolition of the domain-residence duty in 1862 CE and of the samurai stipends after 1871 CE emptied the "
     "great households; Chandler's line falls from 780,000 before the court refilled the city"),
    (("Suzhou", 1850),
     "The Taiping armies took the city in 1860 CE; their rule and the Qing reconquest of 1863-64 CE broke the "
     "delta's loom districts, and the canal trade had already gone to Shanghai by sea (Cao 2022)"),
    (("Naples", 1850),
     "Chandler keeps Naples near 413,000, outside this anchor's ten-city selection: the kingdom that becomes Italy's in 1861 CE "
     "exported its labour to the Americas rather than to its own capital (Muto 2013)"),
    (("Osaka", 1850),
     "The shogunate's rice markets and the maritime regulations closed with the treaty ports of 1858-59 CE; "
     "Chandler's line runs down before the Meiji mills return the city to the ten-city selection (Leupp 1992)"),
    (("London", 1900),
     "The electric tube railways of the 1890s, the County of London created in 1889 CE and the tram belt moved the "
     "working population out of the enumerators' old parishes; the 1901 print gives 4,536,541"),
    (("Beijing", 1900),
     "The treaty-port trade moved to Shanghai, the Taiping and Nian wars had drained the canal cities, and the "
     "court fled west on 15 August 1900 CE before the allied assault; Chandler's own line falls by 1900 (Cao 2022)"),
    (("Paris", 1900),
     "The class-C boundary took the Seine suburban communes beyond the Thiers wall; the Metro of 1900 CE and the "
     "factory belt along the Seine added the immigration of the Belle Epoque (Blanchet & Biraben 1999)"),
    (("New York", 1900),
     "The borough consolidation of 1898 CE, the Ellis Island immigration of eight million people before 1920 CE and "
     "the steel skyline made one city of what the 1850 count found on Manhattan alone"),
    (("Berlin", 1900),
     "The electrical, machine and AEG works of Wedding and Moabit and the Ringbahn of the 1870s; the 1920 CE "
     "Greater Berlin law then merged the surrounding towns into the city the UN series counts"),
    (("Tokyo", 1900),
     "The imperial capital after 1869 CE, whose railways, textile exports and military industries drew the "
     "countryside in; the 1923 CE earthquake and the 1943 CE merger moved its boundary twice (Saito 2015)"),
    (("Saint Petersburg", 1900),
     "The Putilov and Baltic works and the railway arrivals from the black-earth provinces filled the Vyborg side; "
     "the 1918 CE transfer of the capital to Moscow removed the government's half of its growth"),
    (("Hangzhou", 1900),
     "Never recovered from the Taiping occupation of 1860-64 CE, whose reconquest left the ward registers empty; "
     "the steamship line round the delta took the canal trade away from the city (Cao 2022)"),
    (("Constantinople", 1900),
     "The Balkan wars, the 1909 CE countercoup and the 1912-13 CE loss of Rumelia stopped the refugee inflow that "
     "had lifted the register-based series; Istanbul grew in absolute terms but the industrial capitals passed "
     "its 900,000, and it fell outside the ten-city selection (Zurcher 2015; Yi 2019)"),
    (("Guangzhou", 1900),
     "Shanghai and Hong Kong took the Canton trade after the 1842-44 CE treaties and the Taiping war cut the Pearl "
     "delta's river traffic, ending the guild order that had run the city; Chandler's line falls from 875,000 "
     "to 585,000 (Rowe 1984; Schottenhammer 2015)"),
    (("New York", 1950),
     "File 11a counts the New York-Newark agglomeration rather than a city: the Long Island and New Jersey suburbs "
     "that the 1937-50 CE parkways and bridges opened are inside the 12,338,000"),
    (("Tokyo", 1950),
     "The city rebuilt after the firebombing of 10 March 1945 CE, with the occupation's administrative functions "
     "and the 1955-64 CE growth belt; File 11a counts a metropolitan area, not the burnt core"),
    (("London", 1950),
     "The County of London was abolished in 1965 CE and Greater London's 7.4 million is smaller than the "
     "conurbation File 11a counts here, so this is a boundary line as much as a demographic one"),
    (("Osaka", 1950),
     "File 11a's Kinki entry contains Osaka, Kobe, Kyoto and Nara, so 7,005,000 is a four-city region; the later "
     "DEGURBA footprint separates them, which is why the city leaves the ten-city selection in 2000"),
    (("Paris", 1950),
     "The Seine department and beyond: the commune's own count was far smaller, and the 1959 PADOG and 1965 SDRIF "
     "plans put the Grands Ensembles inside the agglomeration this row measures (Blanchet & Biraben 1999)"),
    (("Chicago", 1950),
     "Steel, packing and aircraft-engine production of the war years, the expressway programme of 1948 CE and the "
     "first South Side towers; the agglomeration is several times the city proper"),
    (("Berlin", 1950),
     "The division of 1945-49 CE and the wall of 13 August 1961 CE cut the western sectors off from their "
     "Brandenburg and Silesian hinterland, and the city proper held fewer people than in the 1930s"),
    (("Vienna", 1950),
     "The Anschluss of 1938 CE added the Reichsgau's industry for ten years, the 1945 CE siege and the occupation "
     "removed it, "
     "and the 1955 CE State Treaty made the city a border town in a divided continent"),
    (("Manchester", 1950),
     "The cotton trades of 1945-65 CE collapsed and the 1956-66 CE Comprehensive Development Area clearances "
     "pulled the mill towns down; Chandler's conurbation ceased to be an administrable object"),
    (("Saint Petersburg", 1950),
     "The 872-day blockade of 8 September 1941 CE to 27 January 1944 CE starved the city, and the 1950 figure is "
     "Leningrad rising out of that hole rather than a metropolis competing with New York"),
    (("Tokyo", 2000),
     "The Keihin-Yaizu built-up grid absorbed the Tama and Sayadama new towns and the prefecture's farmland, so "
     "File 19's 30,303 thousand is a larger footprint than File 11a's 1950 metropolitan area"),
    (("Kolkata", 2000),
     "The Howrah and suburb grid grew up the Sealdah and local-train lines into the delta's villages while West "
     "Bengal's industrial licensing kept factories off the city's own land (UN File 19; Rowe 1984)"),
    (("New York", 2000),
     "File 19 draws the row labelled New York City on a contiguous built-up grid instead of carrying the 1950 "
     "administrative agglomeration, so low-density sprawl falls outside the line"),
    (("London", 2000),
     "The 1965 CE Greater London boundary and the new towns moved people out of the belt the 1950 row counted, and "
     "the built-up grid File 19 uses is smaller than the older UN conurbation estimate"),
    (("Paris", 2000),
     "The 1962 CE decentralisation policy saturated the Grands Ensembles and the commune's population fell through "
     "the 1960s-70s CE; File 19's footprint is smaller than the Seine region of 1950"),
    (("Moscow", 2000),
     "The 1991 CE collapse of the Soviet administrative machine removed the direction of the city's industry, and "
     "Russia's population fell through the 1990s; the grid also excludes the commuter belt"),
    (("Buenos Aires", 2000),
     "The deindustrialisation of the 1976-83 CE dictatorship and the growth of Cordoba and Rosario ended the "
     "primacy of the capital federal that the 1940s internal migration had built"),
    (("Chicago", 2000),
     "The stockyards closed in 1971 CE and the Calumet steel mills after 1977 CE, and the population moved to the "
     "Sun Belt metros, so the built-up footprint stops growing while Atlanta and Dallas fill"),
    (("Shanghai", 2000),
     "File 19's 2000 footprint predates the 1990-2010 CE Pudong build-out and the suburban metro, so the city sits "
     "outside the ten-city selection here and returns to the ten-city selection at the next anchor (Cao 2024)"),
    (("Osaka", 2000),
     "The single Osaka DEGURBA footprint replaced the four-city Kinki area that File 11a carried in 1950, and "
     "Japan's growth had gone to Tokyo since the 1960s rather than to the Kansai"),
    (("Jakarta", 2025),
     "The ring-road and commuter-rail growth of the 2000s converted the rice fields of Bekasi, Tangerang, Bogor "
     "and Depok into one grid, which is the 41,914 thousand that File 19 measures"),
    (("Dhaka", 2025),
     "Garment-export factories in Ashulia and Narayanganj, and the river-erosion and cyclone migration of the "
     "1990s-2000s, filled the barris faster than the registered wards grew (UN File 19)"),
    (("Delhi", 2025),
     "The factory towns of Ghaziabad, Faridabad and Gurugram were drawn into one built-up grid by the 2000-2020 CE "
     "metro expansion and the migration from Uttar Pradesh and Bihar (UN File 19)"),
    (("Guangzhou", 2025),
     "The electronics and furniture factories of the delta and the Guangzhou-Foshan metro link fused two "
     "municipalities into one 1,120 km2 footprint with a migrant industrial workforce (Cao 2024)"),
    (("Manila", 2025),
     "Business-process outsourcing in Bonifacio Global City and the expressway and railway belt into Cavite and "
     "Laguna extended the 1975 CE Metro Manila authority across the provincial line (UN File 19)"),
    (("Mexico City", 2025),
     "The deconcentration policy from 1982 CE, the 1985 and 1992 CE earthquakes and the sinking, water-starved "
     "lake bed stopped building on the basin floor, so the grid is passed by Jakarta and Dhaka"),
    (("São Paulo", 2025),
     "Brazil's growth moved to the north-east and to the interior cities of Minas and Goias, and the built-up grid "
     "no longer absorbed them; the Paulista footprint is flat in File 19 after 2010 CE"),
]:
    cause(_k[0], _k[1], _v)

# Material steps created by the carried-anchor interpolation, labelled as interpolation
# rather than as dated events.
cause("Kish", -2000,
      "No dated event at 2000 BCE: this cell is a linear interpolation between Kish's 2500 BCE and 1600 BCE "
      "anchors, not a source estimate; the later loss of primacy belongs to the 1600 BCE anchor "
      "(Van De Mieroop 1997; Gibson 1972)")
cause("Kish", -1800,
      "No dated event at 1800 BCE: this cell is a linear interpolation between Kish's 2500 BCE and 1600 BCE "
      "anchors, not a source estimate; no excavation headcount marks the step (Gibson 1972; Van De Mieroop 1997)")
cause("Shuruppak", -2800,
      "No dated event at 2800 BCE: this cell is a linear interpolation between the 3000 BCE and 2500 BCE anchors, "
      "not a source estimate; the excavated Fara archive town belongs to the 2500 BCE horizon "
      "(Heinrich & Andrae 1931)")
cause("Antioch", 1,
      "No dated event at 1 CE: this cell is a linear interpolation between the 200 BCE and 100 CE anchors, not a "
      "source estimate; Roman rule from 31 BCE accelerated a rise already under way (Liebeschuetz 1972)")

PERIODS = [(str(d["start"]), str(d["end"]), d["era"]) for d in DP]
