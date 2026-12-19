"""Hand-written historical arcs, one per city, used by build_city_notes.py.

The dossiers assemble their numbers, evidence prose and cause sentences from the spec, so those
parts regenerate themselves. What the spec cannot generate is the paragraph that reads as history:
why the city grew, what its wealth rested on, and what ended it. That is what lives here.

Rules the arcs follow, because they are quoted to the reader next to the CSV:
  * every claim repeats something the cell notes and causes in the same dossier already carry,
    so this file introduces no new evidence and no new citations
  * dated events keep their dates; where the series moves without an event the arc says so
  * no city is given a catastrophe it does not have

Run: python build_city_notes.py        (writes research/cities/)
"""
ARCS = {}


def _add(pairs):
    for city, text in pairs:
        ARCS[city] = " ".join(text.split())


# ---------------------------------------------------------------- Rome, the Mediterranean, India, the Americas
_add([
    ("Rome", """
        Rome's arc in this series is the steepest: a city of 25,000-50,000 in 600 BCE and of
        450,000-1,200,000 in the Principate, among the largest cities any premodern state had fed. Each step has
        a mechanism. Reconstruction behind the great circuit wall after the Gallic sack of c. 390 BCE; the
        Aqua Appius and Via Appia of 312 BCE and the Samnite victory that tied central and southern Italy
        to the city; Pyrrhus and Tarentum bringing indemnities, slaves and Mediterranean tribute; then
        Augustus's marble programme and, from 30 BCE, Egyptian grain, with the annona feeding perhaps
        200,000 adult male citizens. The two bands at the peak are the genuine scholarly split: Storey's
        Pompeii-and-Ostia density arithmetic gives about 450,000 inside 13.86 square kilometres, while the
        annona consensus argues 800,000-1,000,000. The end is administrative as much as military -
        Constantine took the court to Constantinople in 330, Alaric sacked the city in 410, the Vandal
        seizure of Africa in 439 and the sack of 455 ended the state dole, and the Gothic war's cutting of
        the aqueducts in 537 finished it. By 900 CE a papal-Lombard town of 20,000-40,000 held the seventh
        hill while Baghdad and Chang'an stood at the head of the ten-city selection.
    """),
    ("Veii", """
        Veii was the rival: an Etruscan city of 20,000-30,000 controlling the Tiber's salt road only ten
        kilometres from Rome, and Rome's single most important early adversary. Rome took it in 396 BCE
        after a decade-long siege, divided its territory among Roman citizens, and the rival settlement
        shrank to a small town; its one appearance in the ten-city selection, at 600 BCE, is the last generation of its
        independence.
    """),
    ("Taranto", """
        Tarentum was the greatest of the Greek cities of southern Italy, a Spartan colony with a superb
        harbour, and its 40,000-80,000 at 400 BCE reflects the height of Magna Graecia's trade. Rome
        reduced it in 272 BCE at the end of the Pyrrhic War, garrisoned the citadel, and demoted it to an
        allied city as shipping and traffic moved elsewhere; it never returned to the ten-city selection.
    """),
    ("Carthage", """
        Carthage appears twice in this series because it was destroyed and rebuilt. The Punic city,
        refounded from Tyre and run by the Magonid and then the Barcid house, grew to 100,000-250,000
        inside roughly 300 walled hectares plus Megara and the suburban cemeteries, with the circular
        cothon, the temples and the fleets that fought four Punic Wars; the loss of Sicily in 241, the
        Mercenary War, and Zama in 202 cut it down to a commercial town before Rome razed it in 146 BCE.
        Julius Caesar and Augustus refounded it as Colonia Iulia Concordia Carthago, and Africa's olive
        presses and grain fleets made it the West's second city by 400 CE at 200,000-400,000. Geiseric
        took it almost intact in October 439 CE, and the Byzantine reconquest, the Arab conquest of 698 CE
        and the rise of Kairouan and Tunis ended its run as a capital.
    """),
    ("Antioch", """
        Seleucus I refounded Antigoneia as royal Antioch on the Orontes c. 300 BCE, transplanting its
        population and adding Macedonian and Greek settlers, and under Rome from 31 BCE it was the seat of
        Syria's legions, the assize capital, and the eastern end of the Euphrates caravan road, holding
        150,000-250,000 in the 4th century CE inside a walled circuit of 17.5-21 square kilometres that
        included slopes and gardens. Its end was a chain of disasters: earthquakes in May 526 and 528 CE,
        Khosrow I storming and burning the city in 540 and deporting much of it, the Persian sack of 611,
        and the Arab conquest of 637/638, after which it was a frontier town of the caliphate with its
        walls partly dismantled.
    """),
    ("Constantinople", """
        Constantine refounded Byzantium as the New Rome in 330 CE and within a century it was among the
        largest cities of the Christian world: about 350,000 by mid-5th century on the Notitia's accounting,
        approaching 500,000 under Justinian before the plague of 541-543 CE - a densely packed capital fed
        by Egyptian and Syrian grain. Every element of that contraction is documented: plague returning
        through the 550s and again into the 740s, the loss of Egypt and Syria in 619-641 which ended the
        state dole, Avar-Slavic warfare in Thrace, and the failed Arab siege of 717-718. Constantine V
        repaired the walls, the aqueduct and the churches and the city came back to 100,000-150,000 by
        900 CE, still second only to Baghdad and Chang'an among the cities of the world.
    """),
    ("Athens", """
        Athens is deliberately kept out of this series. Its Classical peak is well known and its
        Attic population is among the best-studied in the ancient world, but the city's own inhabited
        area in the Hellenistic and Roman centuries produced figures consistently outside the ten-city selection, and the series is built on urban population rather than on citizen bodies. It stays in the
        reference material as the standard objection to treating the ten-city selection as a summary of the most important
        cities.
    """),
    ("Cerveteri", """
        Caere, modern Cerveteri, is one of the great Etruscan cities - the bandit-hill necropolis and the
        tombs with painted ceilings and tumuli make its wealth visible, and its territory sheltered Rome
        after the Gallic sack. It is listed here as surveyed rather than counted: the excavated urban area
        has never been quantified at a density that supports a headcount, so no figure enters the series.
    """),
    ("Rhodes", """
        Rhodes was the Hellenistic navy-and-bank town, its free port and its school of rhetoric drawing
        Romans as well as traders, and its territory on the Carian coast carried the grain trade. In this
        dataset it is a Roman-era town of 15,000-30,000 listed as staying outside the ten-city selection at 200 BCE, when
        the series already carries several Mediterranean cities above that.
    """),
    ("Pataliputra (Patna)", """
        Pataliputra, at the Ganges's greatest bend, went from a Magadha fort to the Mauryan imperial
        capital under Bindusara and Ashoka: Megasthenes describes Kalinganagri as a timber-palisaded city
        of 570 towers, and the excavated fortified area of about 1,200 hectares makes it the outlier mega-
        site of the early Ganges valley, giving 150,000-400,000 from 400 BCE to 300 CE. The Gupta city was
        still flourishing when the pilgrim Fa Xian stayed there c. 405 CE, so the narrowing of the band at
        400 CE is a change of estimate, not of fortune. The real break came with the Alchon Hunas: Toramana
        took Mathura and the western Ganges c. 495-500 CE, and when Xuanzang passed through in 637 CE he
        found the great walls in ruins with barely a thousand households inside them.
    """),
    ("Kaushambi", """
        Kosam, on the main Ganges route at the confluence of the Yamuna, grew through the second
        urbanisation of the Ganges valley: from c. 800 BCE iron tools, wet rice and river trade supported
        kings, coinage and northern black polished ware, and the sequence of 12, then 50, then 200, then
        226 hectares is one of the few measured area-growth curves in early Indian archaeology. As Vatsa's
        capital it reached 60,000-100,000 before the Mauryan court moved to Pataliputra c. 300 BCE and the
        Yamuna's floods repeatedly cut into the old town; it survived as a smaller pilgrimage and river
        town, and geophysics confirms the later abandonment.
    """),
    ("Kannauj", """
        Kanyakubja, Kannauj, rises with Harsha, who made it one of his two capitals after acceding c. 606
        CE and ruled north India from it until 647; Xuanzang, his guest, describes a city of fine
        brickwork, gardens and monasteries. It returns at the end of the series as the prize of the
        tripartite struggle between the Pratiharas, Palas and Rashtrakutas, among the largest in the ten-city selection at 900 CE with
        100,000-250,000 - a city whose importance is political geography, the crossing of the Ganges-Jumna
        doab trade, rather than any single building programme.
    """),
    ("Fustat", """
        Fustat began in 641 CE as the Arab camp of Amr ibn al-As beside the Babylon fortress, and the camp
        became a city of courtyards, law schools and port warehouses on the Nile, taking over the functions
        - the garrison, the administration, the customs - that had made Alexandria rich. Its
        100,000-150,000 at 700-900 CE rests on Kubiak's excavation of the quarter plans rather than on
        literary exaggeration, and it is the reason Alexandria declines in the same columns. Fustat itself
        burned in 1168, when Shawar evacuated it against the crusaders, and Cairo grew out of that ashes.
    """),
    ("Cordoba", """
        Corduba was a Roman provincial town that became, under the Umayyads, the capital of al-Andalus:
        an emiral city from 756 CE, with Hisham I's Great Mosque begun in 785, al-Hakam I's Rusafa palace
        from 796, and the families and craftsmen resettled from the east. The moderate urban historians
        place the 9th-century city at 50,000-100,000, reserving the 100,000-250,000 figure for the
        10th-century caliphate and rejecting Chandler's 450,000 as unsupported by the excavated
        settlement area. Its figure is the smallest in the ten-city selection at 900 CE, and the city is about to become Europe's largest.
    """),
    ("San Lorenzo", """
        San Lorenzo is the first major centre in Mesoamerica and the oldest in this series: an Olmec
        engineered hilltop with terraces, drainage, monuments and colossal basalt heads hauled from the
        Tuxtlas quarries, drawing 10,000-20,000 people to the plateau around 1200-1000 BCE. Its end is
        the most ritualised destruction in the dataset: around 1000-900 BCE the ceremonial terrace was
        sacked, the colossal monuments deliberately broken and buried, and the polity that raised them
        disappeared; the site never recovered, and the Olmec centre of gravity moved to La Venta.
    """),
    ("El Mirador", """
        El Mirador, in the Mirador basin of the northern Peten, is a massive Preclassic city of
        causeway-linked complexes, its La Danta pyramid among the largest structures ever built in the
        Americas by volume; Hansen and the Mirador Basin Project's LiDAR work shows the road network at
        full extent around 100 CE. Its 100,000-200,000 is contested, with the higher figures counting the
        whole basin's site web rather than the city core. Just after 100 CE the causeways stopped being
        maintained, the great complexes were abandoned, and the basin's population collapsed by an order
        of magnitude - the earliest of Mesoamerica's collapses, and one Maya texts still remembered.
    """),
    ("Teotihuacan", """
        Teotihuacan is the city this selection keeps losing for the wrong reason. The Teotihuacan Mapping
        Project's ~20 square kilometres of apartments, workshops and temples, and Cowgill's and Smith et
        al.'s compound-by-compound household arithmetic, give 60,000-140,000 across the Xolalpan-Metepec
        phase of 350-550 CE - a planned grid of apartment compounds, an industrial quarter, and a
        multiethnic population drawing obsidian and cacao trade from the whole basin. Its blank column at
        300 CE is not an exit: the city was near 95,000 and growing, and the ten-city selection simply could not hold it
        at that anchor. The real break came c. 550 CE, when the elite compounds along the Avenue of the
        Dead were set on fire and razed in an internal uprising; nobody re-founded it, and Millon's survey
        found only squatting households among the ruins.
    """),
    ("Tikal", """
        Tikal, the great Late Classic Maya kingdom of the northern Peten, controlled the central basin's
        causeway system, its twin-pyramid complexes and its 1.5 million-plus cubic metres of the acropolis.
        Its 45,000-90,000 at 600-800 CE separates the civic-ceremonial core from the wider settlement zone
        because Canuto's and Culbert's surveys show that the two produce completely different answers. Its
        end is environmental and political at once: no dated monument is raised after Stela 11 in 869 CE,
        Belize stalagmite records show the severest rainfall drops of the whole Holocene across the ninth
        century, and the dynastic wars with Calakmul and Naranjo had already broken the alliance system
        that fed the city.
    """),
])

# ---------------------------------------------------------------- China and Japan
_add([
    ("Erlitou", """
        Erlitou on the Luo river is the first palace-and-workshop centre that looks like a royal city in
        China: rammed-earth halls laid out on axis, bronze casting quarries, and greenstone workshops,
        associated by most Chinese excavators with the Xia court of later tradition. Its 20,000-30,000 at
        1600 BCE is scaled from the excavated palace zone, not from texts, since no writing system
        documents it. Its end is institutional rather than military: the palaces and bronze workshops went
        out of use c. 1560-1500 BCE once Erligang Zhengzhou was founded as the royal city 90 kilometres
        away, and the population followed the court.
    """),
    ("Zhengzhou", """
        Erligang Zhengzhou was a planned Shang royal city of massive rammed-earth walls, with bronze
        foundries and a superlarge rectangular tomb, built to project power over the central plain c.
        1600-1400 BCE; its 20,000-30,000 rests on that wall circuit and its workshops. The court was
        withdrawn about 1400 BCE and re-established north at Yin, and although King Pangeng's move to
        Yin around 1300 BCE is the tradition's own explanation, the archaeology is unambiguous: the
        royal functions transferred, and Zhengzhou continued as a regional town.
    """),
    ("Anyang", """
        Anyang, Yinxu, is the last Shang capital and the earliest Chinese city with contemporary writing:
        the oracle-bone archives, the tomb of Fu Hao, and royal cemeteries that document a state
        commanding bronze, jade and cowry from across the plain. The huge 50,000-150,000 band at 1200 BCE
        is deliberately wide because the ~3,000 hectares of settlement are scattered workshop and lineage
        clusters rather than one dense urban field, and treating all of it at urban density would inflate
        the figure. Zhou's armies took Yin c. 1046 BCE and the last Shang king burned himself in his
        palace; the Zhou centre lay farther west, so Yinxu became an ancestral site rather than a capital.
    """),
    ("Linzi", """
        Linzi, capital of Qi, was the wealthy eastern city: Duke Huan and his minister Guan Zhong made Qi
        the leading state in the 7th century BCE on salt and iron monopolies, and the Tian dynasty that
        seized Qi in 386 BCE turned it into a showcase, endowing the Jixia Academy and boasting, in the
        Shiji, of 70,000 households. Walled 900-1,500 hectares, it supports 150,000-300,000 at the 400-300
        BCE anchors on archaeological scaling rather than on the textual boast. Qin took Qi in 221 BCE,
        the First Emperor deported its royal clans and merchants to Xianyang, and the Han split the
        kingdom; by 200 CE it was an ordinary commandery town.
    """),
    ("Xiadu", """
        Xiadu was the lower capital of Yan, ~900-1,500 hectares of walled enclosure including foundry
        quarters and open ground, whose iron and bronze working and coin moulds are what the estimates
        actually rest on. Yan pushed north through the 6th and 5th centuries BCE and consolidated this
        southern seat after the partition of Jin in 453 BCE - the famous patronage of King Zhao and the
        Gold Terrace belongs a century later, to the columns where the city is already at its high. Qin's
        generals took Yan's land in 226-222 BCE, King Ji was killed in Liaodong, and when the Han placed
        the regional administration at Ji, modern Beijing, Xiadu lost its reason to be large.
    """),
    ("Luoyang", """
        Luoyang is the most persistent city in the series, carried at 15 of 25 anchors across two
        millennia, because its basin kept being the right place to govern from. After the Western Zhou fell
        in 771 BCE the kings reigned there as Chengzhou, the eastern royal city; Emperor Guangwu made it
        the Eastern Han capital in 25 CE with two palaces and an imperial university said to hold 30,000
        students, giving 200,000-500,000 at 100-200 CE; Xiaowen of the Northern Wei moved his capital
        there from Pingcheng in 493-494 CE and made it the Buddhist capital of East Asia. It was emptied
        and rebuilt four times: the Han-Zhao Xiongnu sack of 311 CE, An Lushan's capture of it as the Yan
        capital in 756, and Huang Chao's passage through it in 880-881, after which the tenth-century wars
        left it with 50,000-150,000 at 900 CE.
    """),
    ("Chang'an", """
        Chang'an was founded as a Han capital by Liu Bang in 202-200 BCE and built out by Emperor Wu, whose
        Kunming pool, palace parks and repeated transplantations of wealthy households produced the 246,200
        registered in the city proper in the AD 2 census, with 682,468 in the metropolitan commandery. It
        then went through a thousand years of violent cycling: the Chimei armies took and burned it in 25
        CE, Li Jue and Guo Si fought through it in 195, Sui Wendi founded Daxing Cheng beside the old city
        from 582 CE with a canal to the Yangtze, and High-Tang Chang'an - 84 square kilometres, the imperial
        city, the East and West Markets, Sogdian, Turk and Persian quarters - was among the largest cities in the
        world at 800,000-1,000,000 on the 742 census. Huang Chao held it in 881-883 and the retreating
        armies burned it; in 904 Zhu Wen had the walls and palaces taken apart and the population
        relocated, which is why the 900 CE figure is the last gasp of a city about to be erased.
    """),
    ("Jiankang", """
        Jiankang, modern Nanjing, became a great city because northern China fell apart. The Jin court
        re-established itself there in 317 CE, its regents Huan Xuan and Liu Yu governed from the palace
        city, and successive southern dynasties from the 420s kept the capital on the Yangtze while
        refugee migration and delta reclamation filled the surrounding commanderies; Liang-dynasty
        Jiankang held 300,000-500,000 inside a belt of Buddhist monastery complexes. Sui's armies took it
        in 589 CE and ended the Chen dynasty, and the victors deliberately levelled its walls and palaces
        so that no southern capital could rise again - one of the few cases in this series where a city
        was demolished by policy.
    """),
    ("Kyoto", """
        Heian-kyo was laid out in 794 CE on a Chinese grid, with a Suzaku avenue dividing a right and left
        capital, and it is the youngest city in the series. Its 800-900 CE figures of 50,000-150,000
        measure a court, an aristocracy and their servants rather than a market hinterland, and the
        western half, the Ukyo, was already draining away in the ninth century as the marshy ground went
        out of use and the living city gathered east. It is still climbing at the last anchor: the series
        ends at 900 CE, and Kyoto's real growth lay ahead of it.
    """),
    ("Haojing", """
        Haojing was the western Zhou royal city and the place King You was killed for. The reference
        material keeps it because the event that ends the Western Zhou in 771 BCE - the sack that sent the
        court east to Luoyang - is the reason Luoyang begins its 1,700-year run in this dataset, and
        because a defensible population estimate for the western capital has never been published.
    """),
    ("Qufu", """
        Qufu, capital of Lu, is listed as a continuing Warring States town that the ten-city selection cannot hold: its
        estimates stay below the selection threshold at the 300 and 200 BCE anchors. It matters to this
        dataset for a different reason - the surviving records of the state whose court it was give the
        household figures later historians use to scale the smaller cities of the plain.
    """),
    ("Shangqiu", """
        Shangqiu, capital of Song, sits in the notes beside the figures at 400 and 300 BCE. Song was the Shang
        remnant state, rich on the east-west caravans and famous for its merchants, but its walled area
        has not been published at a resolution that supports a city-wide headcount, so it informs the record without entering the ten-city selection.
    """),
    ("Xinzheng", """
        Xinzheng, the capital of Zheng and later of Han, appears as a neighbouring town in the notes at 400 BCE: a
        ~900-1,500 hectare enclosure including foundries and open zones, scaled by excavators to
        100,000-200,000, which sits outside the ten-city selection at the anchors where the series already carries
        several Chinese cities of that size.
    """),
])

# ---------------------------------------------------------------- Egypt, the Delta, the Aegean, the Indus
_add([
    ("Memphis", """
        Memphis was at the hinge of the Nile, where the valley opens into the Delta, and for three
        thousand years that position made it the administrative city of Egypt whether or not it was the
        ceremonial one. Unification in the 1st and 2nd Dynasties made the White Wall the residence, the
        treasury and the granary; the 4th to 5th Dynasty pyramid programme from Sneferu and Khufu to
        Sahure at Abusir put the royal administration and its workshops there permanently, and the Ptah
        and Apis cults gave the town a religious economy that outlived every dynasty. Its fall is political, not
        life: the collapse c. 2160 BCE and Amenemhat I's foundation of Itj-tawy c. 1985 BCE moved the
        court, the 18th Dynasty brought it back as the northern capital and arsenal, and under the
        Ptolemies and Romans Alexandria took the court and the customs. At 100 CE it still held perhaps
        60,000 people; the ten-city selection simply has no room for it.
    """),
    ("Thebes", """
        Thebes, Waset, grew up around two things: the temple of Amun at Karnak and the necropolis of the
        kings on the west bank. Theban princes drove the Hyksos out c. 1550 BCE and the 18th Dynasty
        ruled from there, rebuilding Karnak in stone, raising Amenhotep III's palaces at Malkata and
        employing thousands in the royal tombs, which is why it carries the highest inferred estimate at the 1400 and 1200 BCE
        anchors with 50,000-80,000. Its decline has documentary support: the tomb-robbery papyri of
        c. 1110 BCE expose the collapse of the workmen's villages and the administration that fed them,
        Ashurbanipal's armies sacked the city in 663 BCE, and with the Saite court at Sais and later the
        Ptolemaic one at Alexandria, no published estimate keeps it in the ten-city selection.
    """),
    ("Avaris", """
        Tell el-Dab'a is the Hyksos capital, and one of the few ancient cities whose population can be
        argued from houses rather than from texts: 250-260 hectares of excavated Delta town, with a
        Levantine-style residence quarter, a Semitic temple plan, and cemeteries that show a large
        immigrant community. Forstner-Muller's household arithmetic gives 28,800-34,600 at the peak of
        1640-1530 BCE, which is why this series rejects Chandler's 100,000. Ahmose I captured it c. 1550
        BCE, tore down the fortifications and temples, and the new capital of the Delta was built
        elsewhere; the site survived as a suburb of Pi-Ramses and then as a quarry.
    """),
    ("Pi-Ramses", """
        Ramesses II built Pi-Ramses c. 1270 BCE as the Delta residence of the 19th Dynasty, facing the
        Levantine road, with a colossal statue temple, an arsenal and a quarter of foreign mercenaries -
        Qantir, where excavators find bronze foundries, glass workshops and horse stables rather than a
        royal name. Its 30,000-70,000 at 1200 BCE is the population of a court and its apparatus. It
        ended with a river: the Pelusiac branch that supplied it silted and died, the 21st Dynasty moved
        to Tanis, and the monuments were dismantled and carried off.
    """),
    ("Alexandria", """
        Alexander founded the city in 331 BCE on a strip between the sea and Lake Mareotis and Ptolemy I
        made it a capital from 305/304 BCE; the royal quarters, the Mouseion and Library, the Pharos and
        the twin harbours drew Greeks, Egyptians, Jews and Persians into a grid city of some 920-1,000
        hectares. It is listed second at nearly every anchor from 300 BCE to 200 CE because it was the grain
        port of the eastern Mediterranean - 300,000-500,000 people, with Scheidel's caution that Egyptian
        agricultural surplus set the ceiling. Its fall is a sequence of transfers rather than one
        catastrophe: Diocletian's siege of 297-298 CE after Zenobia's takeover razed quarters, Constantine
        took the court in 330, and Amr ibn al-As captured the city in 641/642 CE and moved the garrison,
        the administration and the customs to Fustat.
    """),
    ("Mohenjo-daro", """
        Mohenjo-daro is the showpiece of the Indus city-planning tradition: a mudbrick lower town and a
        raised citadel with the Great Bath, a formal pillared hall, a well-drained street grid, covered
        drains and standardised brick ratios, on 240-300 hectares between 2500 and 2000 BCE. No palace
        and no royal tomb have been found, which is why its 20,000-40,000 is estimated from houses and
        craft quarters rather than from a court. There was no invasion to report: weakening monsoon rains
        after c. 2000 BCE made the Ghaggar-Hakra seasonal, Indus flooding and a rising water table wrecked
        the platforms and drains, and the city devolved into village scale.
    """),
    ("Hattusa", """
        Hattusa, modern Bogazkoy, was the capital of the Hittite state for most of the second millennium
        BCE: a circuit of several kilometres of wall, the state archives of cuneiform tablets, the
        great temple of the Storm god, and the open-air sanctuary of Yazilikaya outside the gates. Its
        figures are deliberately conservative, 10,000-20,000, because a large part of the enclosed area
        held temples, citadels and empty ground rather than houses. It was sacked and burnt c. 1190-1180
        BCE as the Hittite state dissolved into civil war and Kaska pressure, and the capital was gone
        before the end of the Bronze Age.
    """),
    ("Knossos", """
        On Crete, Knossos was the largest of the Minoan palace-centred towns, and its New Palace of the
        17th-15th centuries BCE - five storeys, 1,300-plus rooms, frescoes, and the writing tablets of
        Linear B and Linear A - is what supports 15,000-25,000 for the built-up town around it. Mycenaean
        lords held it for the 15th and 14th centuries BCE, which is why it is still carried at 1400 BCE.
        The Last Palace burned around 1200 BCE at the end of that lordship, and the site shrank to a
        village on the hillside; Crete's urban future lay elsewhere.
    """),
    ("Mycenae", """
        Mycenae ruled the Greek mainland's Late Bronze Age from a lion-gate citadel of cyclopean masonry,
        directing the potteries, the wool economy and the chariot workshops recorded in its Linear B
        tablets; the shaft graves and the tholos tombs show where the surplus went. Estimates of
        15,000-35,000 count the citadel and its lower town, and they are contested precisely because the
        settlement area is smaller than the territory it controlled. The palace burned c. 1200 BCE with
        the collapse of the palatial system, the citadel continued as a small village, and Argos took the
        regional role in the following centuries.
    """),
    ("Tiryns", """
        Tiryns is kept in the reference material as the check on Mycenae: the same period, the same
        cyclopean walls with a gallery entrance and a megaron palace, and an excavation history that
        produced only rough settlement-area figures rather than a defensible headcount. It never reaches
        the ten-city selection in this series, and no specialist estimate of its population is used here, because the
        surviving arguments are about the citadel rather than about the town beneath it.
    """),
])

# ---------------------------------------------------------------- Mesopotamia, Khabur, Iran
_add([
    ("Uruk", """
        Uruk is the city that invented the idea of a city. Between 4000 and 3100 BCE the villages of
        southern Mesopotamia gathered around its temples and its canals until nothing comparable
        existed anywhere in the world; the mudbrick Eanna and Kullaba quarters, the first written
        accounts, and a walled footprint near 250 to 600 hectares make it the largest settlement on
        earth at the 3000 and 2800 BCE anchors. It never recovered its primacy. The Elamite sack that
        ended the Ur III dynasty c. 2004 BCE cost it capital status, the Isin-Larsa and Sealand canal
        fighting left its irrigation uncared for, and by the Kassite and post-Kassite centuries it was
        a great temple town surrounded by emptied lower town quarters. The record keeps it in the ten-city selection
        to 1200 BCE at a tenth of its Early Dynastic high, still famous, no longer the largest.
    """),
    ("Kish", """
        Kish sat where the Euphrates leaves the hills for the alluvium, the gate of northern Sumer, and
        in the Early Dynastic centuries its kings held a prestige title, "king of Kish", that other
        rulers copied as a claim over all Mesopotamia. That geography made it rich at the 3000 to 2000
        BCE anchors and then made it redundant: Babylon was founded as the royal city in the region,
        Mursili I's Hittite raid of 1595 BCE broke the Old Babylonian order, and the Kassite kings
        built Dur-Kurigalzu a short march away to take Kish's administrative role. By 1600 BCE it is
        barely above the ten-thousand floor.
    """),
    ("Umma", """
        Umma was a mid-sized Sumerian city-state whose fame comes from paperwork: its rivals Lagash and
        the provincial archives of the Ur III state preserve its history better than its own mound,
        never systematically excavated, has preserved for us. Its century of border war over the Guedena
        plain, memorialised on Eannatum's Stele of the Vultures c. 2450 BCE, is why its numbers move
        against Lagash-Girsu's in this series. It ends at 2300 BCE not with a sack but with silence:
        no published estimate carries it into the ten-city selection after the Ur III period.
    """),
    ("Tell Brak", """
        On the Khabur plain in modern Syria, Brak, ancient Nagar, was urbanised as early as the Halaf and
        Uruk periods and reached its own Khabur peak between 2600 and 2200 BCE as a Hurrian-controlled
        trade city. Its two appearances at 3000 and 2800 BCE keep it modest because its excavators
        published area figures rather than a confident headcount, and its absence from the ten-city selection after
        2800 BCE is a dating problem in the sources, not evidence that the city was failing.
    """),
    ("Lagash-Girsu", """
        Lagash is the classic case of a city whose political capital and its religious capital were two
        mounds twenty-five kilometres apart, Tell al-Hiba and Telloh, so the series treats them as one
        state. Under the First Dynasty, Ur-Nanshe and then Eannatum made Girsu a temple state of
        canals, estates and dedicated labour, and its third-millennium high of 30,000 to 60,000 rests
        on that economy rather than on a census. Lugalzagesi's conquest, Akkad's arrival, and finally
        the Elamite sack of c. 2004 BCE removed one royal patron after another; the temple estates
        contracted during the Isin-Larsa canal wars and the double city dropped out of the ten-city selection.
    """),
    ("Shuruppak", """
        Shuruppak, modern Fara, is one of the best-documented Early Dynastic towns in Iraq: the German
        excavation of 1902-03 opened quarter after quarter of large brick houses and the tablet
        archives that make its administration legible. Its rise to 20,000-35,000 at 2500 BCE reflects
        that grain-and-textile economy at its height, and its disappearance reflects the mid-third-
        millennium warfare that ended the archive houses; the mound continued, but no city of comparable scale.
    """),
    ("Nippur", """
        Nippur was never a dynastic capital and it is the more important for that. Its temple of Enlil,
        the Ekur, was the charter of Mesopotamian kingship: rulers from Kish to Lagash to Ur-Namma
        rebuilt it to be legitimate, and that endowment is what keeps a city of 15,000-25,000 in the ten-city selection for a millennium after its political rivals rose and fell. When Kassite Babylonia collapsed
        c. 1155 BCE, Aramaean and Sutaean settlement and the decay of the central canals emptied the
        Ekur's supporting countryside, and the religious capital of Sumer became a village.
    """),
    ("Ebla", """
        Mardikh, ancient Ebla, was the palace kingdom that first made northern Syria a demographic
        weight, controlling the road between the Orontes and the Mesopotamian steppe and storing enough
        surplus to trade with Mari and with the south. Its 20,000-40,000 at 2500 BCE rests on the
        archives of about 18,000 tablets, the most detailed administrative record of any third-
        millennium city. Its end is dated and violent: Akkad's armies took and burned the palace
        c. 2240 BCE, and the fire that destroyed the kingdom is the same fire that baked and preserved
        the tablets that tell us about it.
    """),
    ("Mari", """
        Mari existed to tax the middle Euphrates, the seam between the grain of the Khabur basin and the
        silver, timber and copper of the west. Destroyed once and refounded as a Babylonian garrison
        outpost, it came back under Yahdun-Lim and Zimri-Lim c. 1820-1760 BCE as the largest city of the
        middle Euphrates, with a palace of some three hundred rooms and an archive of diplomacy that
        reaches the court of Hammurabi. Hammurabi answered by destroying it c. 1763 BCE, razing the
        walls and burning the palace over the tablets; Tell Hariri never again held a city.
    """),
    ("Akkad", """
        Agade, the city Sargon built to rule the first empire the world had seen, is the strangest entry
        in this series: its mound has never been securely located, so its population is modelled from
        the scale of the state it administered rather than from excavation. It appears once, at 2300 BCE,
        at 30,000-50,000, and it leaves when the dynasty leaves. The Sumerian scribes of the Curse of
        Agade described the Gutian conquest after c. 2154 BCE as the gods cursing the city, and the
        settlement that followed was never again the capital of anything.
    """),
    ("Shahr-i Sokhta", """
        In the dry delta of the Helmand in eastern Iran, Shahr-i Sokhta grew rich on distance rather
        than on grain: lapis lazuli from Badakhshan, copper, and cotton textiles moving between
        Mesopotamia and the Indus valley made it one of the largest towns east of Elam in the third
        millennium, with quartered craft zones and cemeteries of tens of thousands of graves. After
        c. 2100 BCE the Helmand's channel moved away from the site, its canals failed, the trade
        routes reorientated, and the city emptied; the single carried appearance records the plateau
        before that collapse.
    """),
    ("Larsa", """
        Larsa was the southern rival that nearly made a dynasty of the sea kings' country. Geophysics has
        now mapped roughly 200 hectares at the site, which is what supports a 20,000-40,000 estimate for
        the century of Gungunum and Rim-Sin I, when Larsa controlled the Ur-Sumer canal system and the
        Gulf trade. Babylon absorbed it c. 1740 BCE after crushing the southern revolts, and occupation
        shrank to a small town on the old temple mound.
    """),
    ("Ur", """
        Ur was the port through which the Gulf trade reached Mesopotamia and, under Ur-Namma and Shulgi,
        the capital of the Ur III state whose bureaucracy is the best documented anywhere in the ancient
        world. Its ziggurat and its royal cemetery are the physical evidence of that wealth. The Elamite
        sack c. 2004 BCE ended the dynasty, Isin and Larsa took its capital functions, and the real killer
        was hydrology: the Euphrates channel and the Gulf shoreline silted away from the harbour through
        the Kassite centuries, leaving a temple island in a shrinking oasis.
    """),
    ("Isin", """
        Isin inherited the Ur III ideology and its two great shrines, and for a century its kings dated
        their years to law codes and to the rebuilding of the walls. A ruin field of about 150 hectares
        supports 20,000-30,000 at the 2000 BCE anchor. Then it lost its primacy: Ur c. 1923 BCE, then the
        canals that fed it, cut by Larsa c. 1900-1800, and finally the town itself to Rim-Sin I c. 1793
        BCE. Isin is a case of a city being strangled by water politics rather than conquered into ruin.
    """),
    ("Babylon", """
        Babylon is the only city in this series to have been among the world's largest cities twice for completely different
        reasons. Under Hammurabi, at the 1800 BCE anchor, it was a royal city of the Old Babylonian
        kingdom; the far better figure of 150,000-200,000 belongs to Nebuchadnezzar II, who between 605
        and 562 BCE walled 850 to 900 hectares across both banks of the Euphrates, built the Processional
        Way and the ziggurat Etemenanki, and took the tribute of the Levant. Between those two peaks the
        Hittite raid of 1595 BCE and Kassite neglect pushed it down, and after 484 BCE Xerxes damaged its
        sanctuaries, Seleucus I moved the population to Seleucia c. 300 BCE, and Strabo could describe a
        largely empty city.
    """),
    ("Nineveh", """
        Nineveh is old as a settlement and young as a metropolis. For most of the second millennium it
        was the northern temple city of Ishtar, briefly overshadowed when Tukulti-Ninurta I built
        Kar-Tukulti-Ninurta upstream in the 13th century BCE. Sennacherib made it the Assyrian capital
        from 705 BCE, enclosing about 750 hectares behind a twelve-kilometre circuit with aqueducts and
        the garden at Khorsabad, and it became one of the largest cities of its age. That is also why it ends
        abruptly: in 612 BCE a Median-Babylonian army took and burned it, and the Assyrian state
        stopped existing.
    """),
    ("Nimrud", """
        Kalhu, modern Nimrud, was the purpose-built capital of the new Assyrian army. Ashurnasirpal II
        reopened the canals of Shalmaneser I, held a ten-day inauguration feast in 879 BCE whose
        guest list is inscribed in the building record, and moved the government there from Ashur,
        producing one of the largest cities in the world at the 800 BCE anchor with a population near 50,000-80,000.
        The city was sacked in the general destruction of Assyria, falling in 614 BCE and burning again
        in 612 with the last resistance at Kar-Tukulti-Ninurta; the excavation layers record the fire.
    """),
    ("Seleucia", """
        Seleucia on the Tigris was founded about 305-300 BCE by Seleucus I precisely to redirect the
        traffic of Babylon, and it succeeded: a Hippodamian grid, a citadel, about 550 hectares and a
        mixed Macedonian, Greek and eastern population made it the western capital of the Parthian
        empire and the eastern terminus of the caravan routes. Two Roman attacks ended it. Avidius
        Cassius stormed and burned it in 165 CE and Septimius Severus hit it again c. 194 CE; the ruins
        were then absorbed into the Sasanian foundation at Ctesiphon across the river.
    """),
    ("Ctesiphon", """
        Ctesiphon began as a royal camping place opposite Seleucia and grew, under the Sasanians, into
        al-Mada'in: a string of cities on the Tigris including Veh-Ardashir, Aspadana and Weh-Andiyok-
        Khosrow, with the White Palace and the iwan later known as Ta Kisra. Together they cover more
        than 1,500 hectares, which is what supports the very wide 100,000-400,000 band that holds at
        every anchor from 200 to 600 CE - the range records real disagreement among specialists about
        whether to count the whole conurbation. Arab armies took it in 637 CE after Qadisiyya, the
        Sasanian court disappeared, and Baghdad, founded 30 kilometres upstream in 762 CE, finished it.
    """),
    ("Baghdad", """
        The Abbasid caliph al-Mansur laid out a circular city of 453 hectares on the Tigris in 762 CE,
        joined the head of the Nahrawan canal to the Euphrates to feed it, and within a generation it was
        one of the largest cities in the Islamic world and the pivot of a trade reaching China. The wide 280,000-
        900,000 band at 800 CE is the "Baghdad problem" of the source literature: Chandler's 700,000-
        900,000, Modelski's 175,000 and Lassner's bath-count estimate of 560,000 all rest on different
        readings of the same geographies and anecdotes. Its contraction before 900 CE is institutional:
        the court and the Turkic regiments moved to Samarra in 836 and stayed until 892, and the
        bureaucracy, the garrison and the spending followed them.
    """),
])

# ---------------------------------------------------------------- the counted centuries, 1000 CE to 2025
# The arc of every city that reaches the ten-city selection at or after the 1000 CE anchors. As with the older
# entries, nothing here is new evidence: each claim is one the same dossier already carries in its
# cell notes, its causes or its basis, put in the order a reader needs to follow the bar.
_add([
    ("Kaifeng", """
        Kaifeng enters this series as Bianzhou, the Tang provincial seat on the Bianhe, outside the ten-city selection and
        never counted. After the An Lushan rebellion the Xuanwu military commission held the city, and Li
        Mian's wall of 781 enclosed roughly 8.34 square kilometres - a tenth of Chang'an's - around a
        garrison town and the transshipment wharves. The 742 register's 577,507 mouths cover all of
        Chenliu commandery, not the city, and the Yuanhe gazetteer's fall from 82,190 households to 8,218
        records a tax base dissolving under warlord rule rather than an emptying town; Bianzhou is carried
        here at 55,000 for 800 CE and 70,000 for 900 CE. What the ten-city selection records is the Song capital, and its
        numbers are a debate about a register rather than about a city. The Kaifeng fu counts of
        260,000-466,000 households for
        1078-79 have been read as anything from one to two million people, because the household unit
        in the capital's registers is not the rural one; the 550,000 and 600,000 carried here for 1000
        and 1100 CE take the conservative end of that argument, and the wide band is the honest part of
        it. What made the city was the
        canal system: the Bianhe brought the south's grain through the walls, and the court, the guard
        corps, the salt and tea merchants and the printing and metal trades filled a city whose outer
        bend of the Yellow River was straightened and whose markets ran into the night. It ends in two
        steps. The Jin took the city in 1126-27, carried the emperor, the court, the libraries and the
        artisan wards north, and the Song court re-founded itself at Hangzhou; the Yuan then routed the
        Grand Canal past Kaifeng, the Yellow River breached repeatedly in 1344-60, and the Ming transfer
        of the capital to Nanjing in 1368 left a regional market town that never re-entered the ten-city selection.
    """),
    ("Hangzhou", """
        Hangzhou enters the series as Lin'an, the Southern Song capital after 1138, and leaves it as the
        Qing delta's textile and canal market. Gernet's study of the household registers is the reason
        the city is placed at all: Lin'an's counted households, multiplied by a plausible family size and
        corrected for the soldiers and the imperial clan, give something near a million inside the wall
        and the suburban belt, which made it one of the largest cities in the world at the 1200 anchor. The
        Mongol takeover in 1276 did not destroy it - Marco Polo's extravagant count belongs to that
        decade - but Hangzhou lost the court, and with it the fiscal and grain apparatus that had fed
        the city. Under the Ming and Qing it recovers as the delta's silk-finishing and canal entrepot,
        which is why the series holds it in the 300,000-550,000 range from 1400 to 1850 rather than
        following the older million claims. The real break is the Taiping occupation of 1860-64: the
        Qing reconquest found the ward registers empty, and the steamship round the delta took the canal
        trade to Shanghai, so the city is still outside the ten-city selection in 1900 and never returns.
    """),
    ("Beijing", """
        Beijing is in the ten-city selection twice for opposite reasons. The first time is the Yuan and Ming reconstruction:
        the Jin and Mongol Dadu, the Yongle transfer of 1421, the forced resettlement of officials and
        artisans, and the rebuilt Grand Canal of 1411-15 refilled a city the Ming capture of 1368 had
        emptied; the 1553 outer wall then enclosed the southern artisan wards, and the salt, tribute-grain
        and court trades made it again one of the largest cities in East Asia, near a million by the 1630s on the
        grain-consumption reconstruction. The second is the Qing boom: the banner garrison, the temples and
        the outer-city markets ride the eighteenth-century doubling of China's population to Chandler's
        1,648,000 for 1850, the peak in this series. Its fall is not a catastrophe but a transfer - the
        treaty ports took the trade after 1842, the Taiping and Nian wars drained the canal cities, the
        banner economy ended with the dynasty in 1912, and the republican capital moved to Nanjing in 1928.
        Beijing therefore leaves the ten-city selection at 1900 and does not re-enter here, because the city's later growth
        is counted inside a municipal boundary of province size that the modern series counts elsewhere.
    """),
    ("Nanjing", """
        Nanjing's single appearance, with the highest inferred estimate in the series, is political. The Hongwu emperor made it capital in
        1368, and the wall he built - the longest continuous city wall in the world, enclosing about
        thirty-five square kilometres including hills, lakes and empty ground - is the only part of the
        claim that can be measured. The registers of the 1390s are the reason the city is placed near
        half a million to three quarters of a million, and the reason the band is wide: the household
        counts cover the registered population of a forced resettlement, with the guard colonies and the
        artisan wards added by inference. The Yongle transfer of 1421 takes the court, the bureaucracy and
        the palace economy to Beijing at a stroke; Nanjing keeps a secondary capital, the exam compound and
        the textile workshops, and its population falls back outside the ten-city selection for the rest of this series.
        What the later columns record of it is the Taiping capital of 1853-64, whose recapture by Zeng
        Guofan's Xiang army left the city half empty, and the republican capital of 1928-37 that the
        modern agglomeration series counts outside this ten-city selection.
    """),
    ("Suzhou", """
        Suzhou is the clearest case in the series of a city whose size depends on what line you draw. Chandler's
        class-C figures - 134,000 in 1600, 243,000 in 1800 - count the walled prefectural city; the delta
        readings, built from Li Bozhong's and the Fudan volumes' work on the Qing market network, put half
        a million or more across the eight counties whose cloth, dyeing and grain traffic the city
        organised. The band carried here holds both and the point value sits between them, because the
        looms that supplied the tribute cloth trade and the boat traffic of the lake district genuinely
        made one economy of that ground. Suzhou reaches the ten-city selection at 1600, holds through the Kangxi and
        Qianlong decades, and disappears with the same two events: the sea route took the canal grain to
        Shanghai from the 1840s, and the Taiping armies took the city in 1860, after which the Qing
        reconquest of 1863-64 found the loom districts broken. It never re-enters.
    """),
    ("Tokyo", """
        Tokyo's arc begins as Edo, and the beginning is administrative: Ieyasu's settlement of the shogunal
        court at a fishing castle in 1603, the sankin-kotai system that required every domain lord to keep
        a residence and a household there, and the fire, canal and reclamation works that filled the bay.
        By the Genroku decade the commoner surveys of the town magistrates and the ward lists put the
        merchant ground near a million, and Saito and Takashima's reconstruction of the samurai wards that
        no survey counted gives 1,138,500 for 1721 - the reason this series places Edo above Chandler's
        688,000 figure, which measured only the merchant city. Edo is one of the largest cities in the world at
        1700 and 1800 and the only one of them with no king or emperor in it. Then it falls twice for
        documented reasons: the abolition of the domain-residence duty in 1862 and of the samurai stipends
        after 1871 emptied the great households, and the city's own record of the 1923 earthquake and the
        1945 firebombing records the second. The Meiji railways, the 1943 merger of city and prefecture and
        the post-1945 reconstruction put it back among Asia's largest cities, and the UN's built-up footprint makes
        it third-listed in the 2025 UN series - now shrinking, because Japan's national population has fallen
        every year since 2008 and Tokyo grows only by taking the country's young people.
    """),
    ("Osaka", """
        Osaka is the merchant city of this series, and its history in this series is a sequence of boundary changes.
        It begins as the castle town Toyotomi Hideyoshi built and Tokugawa Ieyasu took in 1615: the tenka no
        daidokoro, the repository where a fifth of the shogunate's rice was graded, stored and sold, with
        the kabuki and publishing trades of the merchant quarters. The commoner surveys of the town
        magistrate's districts give 300,000-400,000 for the Genroku decades and the Cambridge history's
        reading agrees, which is why the city is carried at 1600 and peaks at 1700; the Kyoho reforms of
        1716 checked it. The treaty ports of 1858-59 and the Meiji mills returned it as the Manchester of
        Japan - Dotonbori spinning, the Dojima rice exchange's futures market, the zaibatsu shipping lines -
        and Chandler's class-C figures put it back in the ten-city selection at 1900. From 1950 the series counts the UN's
        Kinki major metropolitan area, which contains Kobe, Kyoto and Nara as well as Osaka; the 2000 and
        2025 columns go back to a single built-up footprint, so the same city leaves the ten-city selection twice for a
        reason that is cartographic and not economic, and Kyoto's later history is inside Osaka's bar.
    """),
    ("Angkor", """
        Angkor is the hardest city in the series to bound, because the Khmer capital was not a walled town
        but a low-density agro-urban landscape. Klassen and colleagues' LiDAR and radiocarbon model maps
        7,216 occupation mounds across the roughly 3,000 square kilometres of the Greater Angkor Region,
        calibrates a dwelling at some 600 square metres for five people, and produces a sequence rather than
        a census. Most of that landscape was rice field, garden and hamlet: the metropolitan area averages
        about 1.7 people per hectare. The city proper is the civic-ceremonial core, the tightly clustered
        temple, palace and residential zone that the same model counts at 89,137 people in 770-888, 76,796
        in 889-1001, 117,288 in 1002-1112, 122,534 in 1113-1180 and 159,852 in 1181-1300, at 14 to 38 people
        per hectare. This series counts the core and keeps the regional totals - 248,696, 525,313, 761,663,
        847,600 and 903,811 - as context, not as the city. The core dips at 900 CE while Yasovarman I moved
        the capital from Roluos to Yasodharapura, grows through the eleventh century as Suryavarman II built
        Angkor Wat, and peaks after Jayavarman VII rebuilt the capital and enclosed Angkor Thom following
        the 1177 Cham sack.
        The end is a drift rather than a sack: Carter's and Klassen's radiocarbon dates put the abandonment of
        the civic-ceremonial centre from about 1350, as its hydraulic system was reorganised and the Khmer court
        moved south to the Bassac and then to Longvek, so the mounds were largely empty by the fifteenth century
        and the series loses its largest city.
    """),
    ("Guangzhou", """
        The city's whole pattern is a port that the state confines rather than a capital it hosts. After the An
        Lushan rebellion wrecked the north from 755 CE, Tang finance shifted south and Canton became the
        empire's chief maritime port, with a registered quarter of Arab, Persian and Malay merchants; its
        60,000-200,000 band at the 800-900 CE anchors is the count of an entrepot, and the Song maritime trade
        office of 971 CE kept the southern port inside the Chinese system. Arab merchants were there from the
        ninth century, and the Cohong monopoly of 1757 routed every European charter through one
        street of foreign factories, which is what carried Chandler's 500,000-800,000 reading of 1800 into
        the ten-city selection for the first time since the Southern Song. The boat-shops, the guild halls and the Pearl
        delta hinterland kept growing after the 1842-44 treaties moved the foreign trade to Shanghai, and
        the city is among the most populous entries in the ten-city selection in 1850 on the strength of them. Then the sequence is brutal: the Second
        Opium War's bombardment of 1856-57, the collapse of the river traffic, the 1911 revolution, the
        Japanese occupation of 1938-43, and the 1949-79 system which sent national industry and the
        entrepot trade to Shanghai and Tianjin. The city returns to the ten-city selection in 2000 as the delta
        conurbation the UN's built-up grid measures, 18,970 thousand of it, because the Special Economic
        Zones of 1979-84 and the migrant factories of Shenzhen, Foshan and Dongguan grew up around it.
    """),
    ("Shanghai", """
        Shanghai is a river-mouth county town that the treaties made a world city, and it appears in the ten-city selection
        only twice because the boundaries used to measure it keep moving. The 1842-43 opening of the port, the
        steamship line that took the delta's canal trade off the Grand Canal, and the flood of refugees
        from the Taiping war of 1853-64 built the Chinese city and the concessions side by side; Chandler
        has it past a million by the 1900s and it passes the selection threshold only in the UN's 1950 series.
        That appearance and the 1950-79 period's state industry are why it carries the fifth-highest inferred estimate in 2025: the Pudong
        New Area of 1990, the Yangshan deep-water port and the 2013 free-trade zone filled a built-up
        footprint of 803 square kilometres, yet File 19's 2000 row - drawn on the same grid before the
        Pudong build-out counted - leaves the city outside the ten-city selection for one column. Its arc is therefore the
        clearest example in this selection of a bar moving because the measuring line did.
    """),
    ("Tianjin", """
        Tianjin's career is that of a canal and sea junction that states used instead of building. The Ming
        garrison town at the Haihekou guarded the approach to Beijing, the 1860 treaties gave it the nine
        concessions whose docks, railways and customs ran northern China's trade, and the Qing
        modernisation works - the arsenal, the telegraph, the tramway - made it the north's manufacturing
        city. Chandler's class-C series carries it through the selection threshold in the twentieth century,
        and the UN agglomeration puts it among the world's largest agglomerations, but in this selection its own municipal
        boundary is where the household-registration system held people while Beijing and Shanghai filled;
        it therefore stays a city surveyed in the notes rather than carried in the ten-city selection.
    """),
    ("Jakarta", """
        Jakarta begins as Sunda Kelapa, the pepper port of the Hindu kingdom of Sunda, and becomes Batavia:
        the VOC took it in 1619, named it for the Batavia shipwrecked in 1628, and built a canal-grid
        capital in a malarial delta whose population the company's Chinese, Malay and slave quarters kept
        below 100,000 for two centuries. The city is carried here only on the modern agglomeration series -
        the UN's 2025 table puts Jabodetabek at 25,592 thousand in 2000 and 41,914 thousand in 2025, the
        greatest numeric increase anywhere in this dataset. Its mechanism is the ring road and the commuter
        rail: the 1966 master plan, the vehicle-ownership boom after 1981 and the conversion of Bekasi,
        Tangerang, Depok and Bogor's rice fields made one contiguous grid of what were separate towns, and
        factory employment from Central Java keeps filling it at one of the fastest rates on earth.
    """),
    ("Manila", """
        Manila is the Pacific entrepot that the Acapulco galleons made. Miguel Lopez de Legazpi's settlement
        of 1571, the walled Intramuros of 1590 and the Parian where the Chinese silk merchants were
        confined turned a river-mouth barangay into the hinge between Chinese silk and American silver;
        the 1603 and 1609 massacres of the Chinese population, the Dutch blockade, and the galleon trade's
        end in 1815 all show in the city's narrow band, which never reaches the ten-city selection before the modern
        series. The modern entry comes from File 19's 2000 and 2025 built-up footprints - 17,799 and 24,735
        thousand - which count Metro Manila plus the Rizal, Cavite and Laguna towns that the expressway and
        the railway belt drew in after the 1975 authority was created, with outsourcing employment in
        Bonifacio Global City and flood-plain resettlement on the Pasig doing the growing.
    """),
    ("Seoul", """
        Seoul's earlier name is the reason it is not carried earlier. Hanyang, founded as the Joseon capital in
        1394 inside a wall circuit of about eight kilometres, held the court, the bureaucracy and the
        tributary missions, but the dynasty's own counts and the modern scholarship keep it under 200,000
        until the nineteenth century, outside the ten-city selection at every pre-modern anchor. What changes
        everything is the twentieth: the Japanese colonial industrialisation of the 1930s, the war of 1950-53
        which emptied and then refilled the city, and the export factories and Gangnam apartment townships
        of 1968-87, which doubled it in twenty years. Seoul enters the ten-city selection in the UN's 2000 built-up column
        at 18,963 thousand and remains in the ten-city selection in 2025 at 22,490 thousand, the last generation of its growth:
        the semiconductor complexes at Hwaseong and Pyeongtaek still pull people in, but South Korea's
        fertility rate has been below one child since 2023.
    """),
])

# ---------------------------------------------------------------- Europe and the Americas, 1000 CE to 2025
_add([
    ("Paris", """
        Paris grows on three things in this series: the rolls, the court and the walls. The 1292 and 1300
        taille fragments give the thirteenth-century city a defensible 200,000-250,000 for the first time
        in the West outside Italy, and the city is carried from the 1200 anchor onward. The fourteenth
        century takes it down rather than up - the Black Death of 1348-49, the second waves of 1360-62 and
        English occupation of the left bank hold the rolls near half their level - and the monarchy's
        return of its court and tax apparatus after 1453 begins the recovery. Henry IV's rebuilding from
        1594, Colbert's manufactories in Saint-Antoine and Saint-Marcel, and the faubourg population that
        the octroi wall could not contain carry the city to Chandler's 530,000-547,000 by 1700-1800; it is
        the first city here whose figure rests on an administrative enumeration. Haussmann is what makes
        the modern figure: the Second Empire's boulevards drove the old quarters out, the 1860 annexation
        moved the boundary over the communes, and the class-C reading of 3,330,000 for 1900 is that
        suburban city, not the commune. Paris stays in the ten-city selection through 1950 on the UN's departmental
        agglomeration and leaves at 2000 when the built-up grid measures less sprawl than the older series
        did; the communes' own population fell from 1954 while the region grew.
    """),
    ("Venice", """
        Venice is carried late and leaves early, and both halves are economic. The city's size before 1400 is
        unrecorded, because the lagoon settlements' growth is invisible to the fiscal series that date the
        rest of medieval Europe; what carries it into the ten-city selection at 1400 is the hearth and church enumerations
        read through Russell's study and digitised by Cesaretti and his colleagues, with the quarantine
        stations, the state galley fleet and the terraferma conquests after 1339 pulling people into the
        lagoons. The 1500 peak of about 110,000-165,000 is the height of the German-trade and Arsenal
        economy. Its decline is not a sack: the Atlantic trades moved finance and cloth to Lisbon, Seville,
        Amsterdam and London, the 1629-31 plague took perhaps a quarter of the city, and the mainland
        wool towns took what remained; Venice falls outside the ten-city selection by 1600 in this series and is still
        141,000 under Austrian administration in 1850.
    """),
    ("London", """
        London's arc is the one this whole dataset was built to show, because its growth is documented at
        every step. It is a city of 40,000-80,000 in 1500, inside walls it had already outgrown; the cloth,
        coal and Irish grain trades, and the liberties outside the City's jurisdiction, took the Bills of
        Mortality parishes to about 200,000 by 1600. The 1666 Fire rebuilt rather than removed it -
        Covent Garden, Bloomsbury and the Wapping warehouses doubled the belt by 1700 - and the
        Revolutionary and Napoleonic war-grain boom, the brick estates after the 1774 Building Act and the
        docks begun in 1800 made it the first European doubling in this series. From here the counts are
        government prints rather than reconstructions: Farr's Metropolitan Commission of Sewers district
        gives 2,362,236 for 1851, the 1901 census gives 4,536,541 for the Administrative County, and the
        term conurbation was coined for the ground neither boundary covered. London carries the highest inferred estimate in the ten-city selection at 1850
        and 1900, still among the largest in 1950 on the UN's agglomeration, and gone by 2000 - the 1965 Greater London
        boundary, the new towns and the built-up grid all measuring something smaller than the metropolis
        the older series counted.
    """),
    ("Naples", """
        Naples is the Mediterranean's primate city and the series' best-documented case of a claim that has to
        be refused: the older literature's half-million and million for the 1600 viceregal capital are
        tested and rejected in Muto's account of the Neapolitan demographic debate, which leaves 180,000-
        230,000 on the hearth and baptism series. What is real is the mechanism - the kingdom's grain
        monopoly through the Bay, the Piazza del Mercato quarter, the banking and silk trades that drew the
        Apulian and Calabrian towns into the capital, and the 1647 revolt against the new fruit taxes that
        the series shows as a check rather than a collapse. Under Murat and then the Bourbon restoration the
        city reaches Chandler's 430,000 for 1800, its peak here and pre-eminent among Italian cities; the 1861
        unification and the brigandage war of 1861-65 turn it into the country that emigrates, and the
        emigration of the 1880s-1910s to the Americas is why Naples is outside the ten-city selection by 1850 and never
        returns, while Milan and Turin industrialise.
    """),
    ("Moscow", """
        Moscow enters this series late and only once, because the thing that made it big is twentieth-century
        and administrative. The medieval city behind the Kremlin walls and the Kitay-gorod, the customs line
        of 1592 and the White City wall of 1593, kept the residence of the grand princes well outside the ten-city selection
        while Novgorod, Pskov and the Volga towns traded; Chandler's 1,120,000 for 1900 is the last
        imperial figure. Then the state moved the capital back from Petrograd in March 1918, the First Five
        Year Plan put factories outside the old walls, the metro opened in 1935, and the passport and
        collective-farm system locked the commuter villages just outside while directing growth into the
        city. Moscow is carried at 1950 with the UN's 5,356,000 agglomeration - Chandler's 5,100,000 agrees -
        and leaves the ten-city selection at 2000 when the 1991 collapse of the Soviet administrative machine removed the
        direction of its industry and Russia's population fell through the 1990s.
    """),
    ("Saint Petersburg", """
        This city is in the ten-city selection for fifty years and named three ways, which is why its arc is short. Peter I
        founded it on the Neva in 1703 as a window and a shipyard, moved the court there in 1712, and
        populated it by decree with the artisans, the navy and the foreign contractors of a war being fought
        to pay for it. Chandler's class-C series carries it to 502,000 by 1850 and 1,439,000 by 1900 on the
        Putilov and Baltic works and the railway arrivals from the black-earth provinces, and it reaches the
        ten-city selection at the two industrial anchors of this series. Everything after is loss: renamed Petrograd in 1914
        with the anti-German mood of the war, emptied of the government when Lenin moved the capital back to
        Moscow in 1918, renamed Leningrad in 1924, and then starved for 872 days between 8 September 1941 and
        27 January 1944, whose dead are counted in the city's own memorial figures. The 1950 UN row is the
        city rising out of that hole rather than a European metropolis, so the file carries it outside the ten-city selection
        while Moscow carries the Russian entry.
    """),
    ("Berlin", """
        Berlin's rise is the most abrupt in the European half of this dataset, and it has a date. The
        Hohenzollern residence of 1500-1700 is a town of 5,000-50,000 on the Spree, invisible in de Vries's
        comparison of European cities; the customs union of 1834, the locomotive works of the Borsig line
        and the first Prussian railway of 1838 turn it into a factory capital, and Chandler's class-C figure
        of 446,000 for 1850 puts it in the ten-city selection for the first time. The electrical, machine and chemical works
        of Wedding and Moabit, the Ringbahn of the 1870s and the capital of the new empire take it to
        2,707,000 by 1900, and the 1920 Greater Berlin law merges the surrounding towns, estates and rural
        districts into the city that the UN series still counts. It leaves the ten-city selection at the very next anchor,
        for the reason the twentieth century supplies: the division of 1945-49 and the wall of 13 August 1961
        cut the western sectors off from the Brandenburg hinterland that had fed them, and the city proper
        held fewer people than in the 1930s.
    """),
    ("Vienna", """
        Vienna is the Habsburgs' capital before it is a city, and its size shows it. The inner districts'
        enumerations, the 1700-1780 military estimates and the suburb belts that the Turkish wars of 1683 and
        1716-18 rebuilt hold the city outside the ten-city selection through the eighteenth century; the industrialisation of
        the 1850s-70s, the Czech and Hungarian migration of the 1890s and the incorporated Vorstadte of
        1890-92 put Chandler's 1,698,000 into the ten-city selection at 1900, the city at its height as Central Europe's
        largest market. Then three political events in thirty years take it out: the 1918 collapse of the
        dynasty leaves a capital of two million inside a republic of seven, the Anschluss of 1938 adds the
        Reichsgau's industry for ten years and the 1945 siege and bombardment remove it, and the 1955 State
        Treaty makes the city a border town in a divided continent whose hinterland is now another country's.
        The UN's 1950 agglomeration places it outside the ten-city selection, where it stays.
    """),
    ("Manchester", """
        Manchester's place in this series is a definition's achievement rather than a municipality's. The
        cotton parish of the 1750s, the canals to Liverpool of 1821, the railways and the mill towns of
        Salford, Stretford and Stockport are what Chandler's class-C line counts as one urban area of 1,435,000
        in 1900, which is why the cotton capital of the world reaches the ten-city selection in the anchor where Britain's
        enumerations exist and no earlier: the county-borough print was a fraction of it, and the UN still
        prints the same ground as Greater Manchester. Its fall is the same industry's: the interwar loss of
        the export markets, the cotton collapse of 1945-65, and the slum-clearance and New Town policies of
        the 1956-66 Comprehensive Development Areas, which moved the population out of the mill towns into
        separate counts. By the 1951 census the conurbation had stopped growing, and the 1950 UN row leaves it
        outside the ten-city selection.
    """),
    ("Philadelphia", """
        Philadelphia is surveyed in this series but never carried in it, and the reason is arithmetic rather than
        decline. William Penn's grid of 1682, the river port and the craft trades made it the leading city of
        British America and the capital of the states for a decade; Chandler's class-C figures carry the city
        and its contiguous districts to about 1,418,000 by 1900, which leaves it a whisker behind Manchester's cotton
        conurbation, outside the ten-city selection. It stays in the reference material for the same reason it
        drops out of the ten-city selection in reality: the shipyards, steel and textile plants began the deindustrialisation of
        the 1950s-70s that moved work to the Sun Belt, the city's own count peaked in 1950 and fell for
        thirty years, and the UN's built-up footprint for the Delaware valley falls below the selection threshold
        throughout.
    """),
    ("New York", """
        New York's trajectory is the steepest outside East Asia, and the boundary is the story. A Hudson
        estuary port at the first federal enumeration of 1790, the Erie canal's terminus from 1825 and the
        Irish immigration of the 1840s made the built-up edge of 1850 spill past Manhattan; the print of
        696,115 for the five counties retro-applied in Bulletin 38 and Chandler's 645,845 agree at that
        anchor, which is rare in this dataset. The consolidation of 1898, the Ellis Island arrivals of eight million people before 1920 and
        the steel skyline took it to the census print of 3,437,202 and a figure just behind London in the ten-city selection in 1900. New York
        is the largest agglomeration in the UN's 1950 series at 12,338,000, with the Long Island
        and New Jersey parkway suburbs inside the line. Then the measuring changed: File 19's contiguous
        built-up grid draws the row labelled New York City far tighter than the old New York-Newark
        administrative agglomeration, so the city is outside the ten-city selection in 2000 and 2025 while its own
        population grew. Nothing in the arc is a decline; the line moved.
    """),
    ("Chicago", """
        Chicago exists in this series only because of the railway, and only for half a century. A fort and a
        swamp at the canal mouth in 1833, the plank road and the first railroad of 1848, the stockyards of
        1865 and the grain elevators that made the prairie's maize and pork move east, took the incorporated
        city from nothing to Chandler's 1,717,000 by 1900 - rebuilt, after the fire of 1871, in the steel
        frame that the city invented. Its peak is the war and the expressways: the UN's 1950 agglomeration
        of 4,999,000, several times the city proper, is packing, steel and aircraft-engine production with
        the first South Side towers. The stockyards closed in 1971 and the Calumet mills after 1977, the
        population moved to the Sun Belt, and the built-up grid that File 19 uses stops growing; Chicago is
        outside the ten-city selection in 2000 and never returns.
    """),
    ("Los Angeles", """
        Los Angeles is the most populous city surveyed in this dataset that never reaches the ten-city selection, and the explanation is in
        the definition it is measured by. The 1781 pueblo, the Mexican-era adobe town of 1850 and the
        transcontinental railway of 1876, then the oil fields, the movies and the housing of 1920-45 made a
        basin of municipalities rather than a city; the UN's 1950 agglomeration places it just outside the ten-city selection in that
        column, behind Shanghai, and the built-up grid of File 19 draws it as several
        separate footprints, because Los Angeles County's urban areas are not contiguous on the ESA-CCI
        class surface. The 1965-92 freeways and the immigration from Mexico and East Asia are what the
        reference material records, and why the city's absence here says more about the boundary than about
        the metropolis.
    """),
])

# ---------------------------------------------------------------- the Islamic world, South Asia, Africa, the Americas
_add([
    ("Cairo", """
        Cairo's arc in this series is a capital that moves across a river and then re-merges. Fustat, the
        garrison town of 641, carries Egypt's lead from the eighth century; the Fatimid walled city of 969 takes
        the court, the army and the administration across the open ground between them, and from the 1000 anchor
        the two are counted as one conurbation - al-Mansur's walls, al-Azhar's colleges and Creswell's measured
        fabric putting it eighth in the ten-city selection, behind Cordoba and the Song cities. The Ayyubid programme
        after 1176 and the Mamluk waqf, dole and refugee-trade economy then hold it between 190,000 and 225,000
        with a band to 300,000 through the fourteenth and fifteenth centuries, on al-Maqrizi's market topography
        rather than on any register. The Ottoman conquest of 1517 breaks the apparatus rather than the city: no
        count survives, the tax-farming economy contracts through the seventeenth century, and the plague returns
        of the 1640s-50s empty quarters, which is why the city falls outside the ten-city selection at 1700 for the first time
        since it was walled, even though it is still Egypt's primate city. Chandler's 186,000 for 1800 and
        260,000 for 1850 keep it outside the ten-city selection while Muhammad Ali's army and mills, the cotton and Suez
        works of the 1860s, the British occupation after 1882 and the cotton boom of 1914-18 concentrate the
        country's growth there; the 1950 file's al-Qahirah row of 2,493,514 still falls outside the ten-city selection, as does the
        2000 built-up grid at 15,677 thousand. The city returns only at 2025, appearing as
        Greater Cairo's 384-odd square kilometres of built-up grid filled with Delta migration and the desert new
        towns ordered from 1979.
    """),
    ("Merv", """
        Merv is the series' great example of a city whose scale is agreed and whose end is dated exactly. The
        Samanid and Seljuk geographers describe a ten-part city - the old shahristan, the suburb extensions, the
        walled market towns, the qanats and the gardens fed by the Murghab - behind outer walls enclosing several
        hundred hectares of mounds, which is what supports the 150,000-250,000 band at the 1100 and 1200 anchors;
        Merv was a Seljuk residence and the head of the Khurasan oasis system, and Yaqut described it at full
        scale shortly before 1221. The end is one event and it is dated to the month: a Mongol army under Tolui
        took the city in November 1221 after a revolt, sacked and divided it, and dammed the Murghab canals -
        the qanat network being the only thing that made agriculture possible on that plain. Barthold's survey of
        the province and the oasis map show a town beside a ruin field thereafter, which is why the city never
        re-enters the ten-city selection.
    """),
    ("Nishapur", """
        Nishapur was Merv's twin in Khurasan: the twin towns of Nishapur and Kanarudih, the turquoise mines and
        the pottery kilns of the Samanid and Ghaznavid centuries, the burial place of Omar Khayyam, and a
        scholarly tradition the geographers describe at length without ever numbering. Its single entry here -
        160,000 with a band of 100,000-200,000 at the 1200 anchor, under the Khwarezmshahs - rests on the same
        method as Merv's: wall circuits, qanat-fed gardens and the size of the Friday mosque rather than a count.
        The Samanid collapse, the Oghuz revolt of 1153 that broke Seljuq administration in the province, and the
        Khwarezmshah's wars had already stripped the court and the mint from it, and the same 1221 campaign that
        took Merv sacked it, ending its qanat system. Nishapur reappears in the later Timurid and Safavid
        records as a small town beside the mound of the old city - no surviving figure brings it back near the
        figures, and the series has no reason to look for one.
    """),
    ("Isfahan", """
        Isfahan is the city this series refuses to place, and the refusal is the finding. It was a garrison and
        a twin-city settlement on the Zayandeh from the Arab conquest, a Seljuq capital in the eleventh
        century whose Friday mosques are the masterpieces of that age, and from 1598 Shah Abbas I's capital
        again, with the Naqsh-e Jahan square, the Armenian quarter of New Julfa and the Chahar Bagh bridge
        built to make the river a promenade. Every large number for it - the half-million and million of the
        European travelers, Chardin's house-counts and the Allahverdi Khan figure that differs from them by a
        factor of four - is a claim made by a visitor or a compiler rather than by a register, and Matthee's
        study of the Safavid fiscal crisis keeps the range open rather than closing it; no quasi-official count
        exists before the 1870s. The city is therefore kept in the reference material, with its trade in silk,
        textiles and horses and the 1722 Ghilzai Afghan siege and fall that ended the Safavid state recorded,
        and without a published figure.
    """),
    ("Vijayanagara", """
        Vijayanagara is carried once, and on an archaeological map rather than on a text. The Vijayanagara
        Metropolitan Survey's pedestal mapping traces a core zone of roughly twenty-five square kilometres
        inside a fifteen- to sixteen-kilometre wall circuit - the royal centre, the temples, the bazaar
        streets of the Hampi highway, the horse enclosure and the waterworks on the Tungabhadra - and
        Sinopoli and Morrison's analysis of that footprint, read with the Portuguese and Muslim residents'
        accounts of the early 1500s, is what supports the 200,000-500,000 band at 1500. The city's wealth was
        the crossing trade: diamonds from the Kurnool country, horse imports through Goa, the textile markets
        that Krishnadevaraya's wars paid for. The end is dated to the day: the Deccan sultanates met the
        raya's army at Talikota on 23 January 1565, took the camp, and the undefended capital was sacked for
        days and abandoned; the Nayak successors of Madurai and Thanjavur ruled from smaller towns, and the
        site became a ruin field with a pilgrimage shrine in it.
    """),
    ("Delhi", """
        Delhi's pre-modern figures are the weakest in the Asian half of this dataset, and the reason is that the
        city is a sequence of foundations rather than one. The Tomara and Chauhan citadel of the tenth to
        twelfth centuries, Qutb's and Iltutmish's sultanate capital, Alauddin Khalji's Siri, Tughluq's
        Tughluqabad and Firoz Shah's Firozabad, and then the Lodis and the Mughals, each built a walled town a
        few kilometres from the last on the same ridge; the Sultanate's household and market counts, the
        Chinese pilgrim records and the Mughal ain-i-akbari's urban listings give a range, not a number, and
        no pre-modern count survives. The city is therefore carried only on the modern series - File 19's
        17,969 thousand for 2000, printed there as New Delhi but measuring the whole National Capital
        Territory agglomeration, and 30,222 thousand for 2025 - whose growth has dated causes: the 1911
        transfer of the imperial capital, the refugee colonies built for the partition of 1947, and the
        migration from Uttar Pradesh, Bihar and Punjab that made it India's fastest-growing metropolis.
    """),
    ("Mexico City", """
        This is one trajectory under two names, which is the point. The lake capital of the Triple Alliance from
        1325, rebuilt by the Spaniards after 1521 on the same grid and the same causeways, is among the largest
        cities the Americas had before the nineteenth century - and the hardest to number, because the
        conquest-era accounts run from Cortes' and Bernal Diaz's tens of thousands to Borah's millions with the
        lake-bed survey between them. The band in this series is deliberately wide - 150,000 with a range of
        60,000 to 300,000 at 1500 - and the 1790 Revillagigedo census, whose casta table is the one genuine
        colonial print held here, is the check on the later years. What the series records of the intervening
        centuries is contraction: the cocoliztli epidemics of 1545-48 and 1576-81 empty the native
        quarters, the 1629 flood and the silver boom move weight to Puebla and Guanajuato, and the city sits
        outside the ten-city selection until the modern agglomeration series. Then the growth is entirely documented:
        import-substitution industry of 1940-80, the settling of the drained lake bed in Iztapalapa and
        Ecatepec, and the rural migration that made the basin one of the largest Spanish-speaking urban areas on earth -
        followed by the 1985 and 1992 earthquakes, the water table, and the deconcentration policy from 1982
        that ends the city's run in the selection.
    """),
    ("Potosí", """
        Potosí is the clearest case in this dataset of a city that is dated, described and deliberately left
        outside the ten-city selection. Silver was found on the Cerro Rico in 1545; within a generation the mining town above the
        freezing altiplano had, on the colonial state's own arithmetic, one of the largest populations on
        earth. The 1572 census ordered by Viceroy Toledo counts near 120,000 and the 1611 report near 160,000,
        and both come down to us through Bakewell's study of the mita, with the draft labour from the Andean
        villages, the azogue refineries on the riverbeds, the mint and the assayers' accounts of the ore. The
        figures are kept outside the ten-city selection because they count a rotating mita population in tents and barracks
        as residents, and because the same archive records the collapse: ore and mercury grades failing from the
        early seventeenth century, the revolts of the miners' factions in 1649 and 1661, and the loss of the
        mines in the independence wars after 1810, which leaves the reference material holding some fifteen
        thousand at 1800 and about 23,000 by 1850 - a mountain with a town beside it rather than a city.
    """),
    ("Dhaka", """
        Dhaka's history before the twentieth century is that of a delta town that became a provincial capital
        and then an industrial one: Mughal governors took it from the Bara-Bhuiyans in the early seventeenth
        century, the city's muslin weaving and its river trade to Calcutta and Europe made it the richest
        market of Bengal, and the loss of the nawab's court after Plassey in 1757 and the Company's textile
        policies shrank it to a colonial district town. None of that is countable at the selection threshold, so
        the city carries no published figure before the modern UN series - and then it grows faster than any
        other city in the ten-city selection except Jakarta: 17,435 thousand in 2000 on a built-up footprint of 194 square
        kilometres, the smallest and densest in the row, and 36,585 thousand in 2025. The dated causes are
        the 1947 partition that put it inside a new Pakistan, the 1971 war that made it a capital, the jute
        and then garment-export economy of Ashulia and Narayanganj, and the cyclone and river-erosion
        migration that fills the barris faster than the registered wards grow.
    """),
    ("Kolkata", """
        Kolkata is carried only on the agglomeration series, and the reason is that the colonial city's own
        boundary is not the place. Job Charnock's factory of 1690, the capture of Fort William in 1756 and the
        Battle of Plassey the next year made the Company's capital, the Warren Hastings and Wellesley building
        programmes laid out the white town, and the jute mills, the port and the railways of Bengal made the
        European quarter and the black town the leading city of British India by the middle of the century -
        with the segregated native quarters, the bubonic plague of the 1890s and the 1943 famine inside the same
        band, and none of the colonial prints of the city's total held here. What the corporation
        counted, and what the agglomeration counts, differ by a factor of three or more because Howrah, Haora
        and the suburb belts on the west bank were separate authorities. The UN's 1950 agglomeration places it
        fifth in the ten-city selection at 4,604,000, the 2000 and 2025 built-up footprints place it fifth and ninth, and the growth has
        dated causes: the
        partition refugees of 1947 and the Bangladesh refugees of 1971, then the delta's settlement growth up
        the Sealdah lines while industrial licensing kept the factories off the city's own land.
    """),
    ("Karachi", """
        Karachi's arc is the shortest and steepest of any city surveyed here. A fishing and trading village with
        a good harbour, taken by the British East India Company in 1839 and made the port of the Sindh
        hinterland by the Indus steamers and the 1880 railway, it stayed a modest presidency town until
        partition in 1947 - when the migration of the Urdu-speaking muhajir communities from India's north-west
        made it, almost overnight, the leading city of the new Pakistan and its capital until 1959. The UN's
        agglomeration series carries that step at its end: 21,423 thousand in 2025, below the selection threshold in that column and
        outside the ten-city selection here, with the built-up footprint of the Malir and Lyari corridors and the migration
        from Punjab and the Pashtun belt doing the growing. No census print of the colonial town is held in
        the reference material here, so its earlier curve is described rather than numbered.
    """),
    ("Lagos", """
        Lagos is the African city this series surveys most closely and is not counted at all before the modern
        columns. A Bight of Benin lagoon settlement of the Awori and Itsekiri traders, taken by the Royal Navy
        in the 1851-52 bombardment and annexed in 1861, it became the palm-oil and then the railway terminus
        of southern Nigeria; the colonial census series from 1911, the Lagos Island and mainland quarters, and the
        1960 independence capital's civil-service and port growth are what the reference material holds. The city
        passes the selection threshold only in the UN's post-1975 built-up series, where it is the fastest-growing
        case on the continent, and it stays outside the ten-city selection at 2000 and 2025 because Nigeria's own
        census commissions have disputed its agglomeration total at every count since 1991.
    """),
    ("Kinshasa", """
        Kinshasa's absence from the ten-city selection is a fact about records rather than about people. Leopold II's 1881
        station on the downstream bank of the Congo, the 1908 transfer of the Congo basin to the Belgian state and
        the port and Matadi railway terminus of the 1920s made it a city of tens of thousands under an
        administration that counted its citizens and its enumerated population on different rules; the colonial
        enumerations and the first national census of 1970 are what the reference material carries, with Mobutu's
        1965-97 Zaire, the 1971 renaming, and the two Congo wars of 1996-2003 behind its later growth. In the UN's
        built-up series it is among the fastest-growing cities in the world, and in this series it remains a
        surveyed neighbour of the ten-city selection: outside it at both the 2000 and the 2025 anchor, with the
        1975 and 2000 columns of the UN series carrying its growth instead.
    """),
    ("Mumbai", """
        Mumbai is the subcontinent's other case of a city whose measured size depends on whether the islands are counted
        as one place. Seven islands handed to the East India Company in 1668 as Catherine of Braganza's
        dowry, the cotton and opium trade with China, the 1853 railway and the 1869 Suez opening made it
        Bombay, the western port of British India, and the mills of Parel and the reclamation of the Back Bay
        made it the subcontinent's second metropolis by the twentieth century. The 1947 and 1960 dates matter:
        the partition migration and the Samyukta Maharashtra movement's making of the city a Marathi state
        capital. India's own municipal and
        corporation counts are always smaller than the agglomeration, because Thane and the satellite towns
        across the island bridge are separate authorities; that is why the UN series measures Mumbai at 15,953 thousand in
        2000 and 20,203 thousand in 2025, outside the ten-city selection in both columns, and why it is surveyed here in
        the notes rather than carried in the ten-city selection.
    """),
    ("Lahore", """
        Lahore is the oldest continuously great city of the Punjab and one this series can date but not number.
        The Ghaznavid and then Mughal provincial capital, Shah Jahan's birthplace, the walled city with the
        fort, the Badshahi mosque of 1673 and the Shahi markets, appears in every gazetteer of the Sultanate
        and Mughal periods and in the Ain-i-Akbari's urban listings; the Sikh state of Ranjit Singh and the
        British annexation of 1849 brought the railway, the Cantt and the University town. No pre-modern count
        survives for it, and the colonial census of the walled city is not the agglomeration the UN series
        measures, so Lahore stays a surveyed neighbour of the ten-city selection here - growing on the 1947 partition
        migration and on the Punjab's rural-to-urban shift, and counted in the 100-largest tables rather than
        in this selection.
    """),
    ("Buenos Aires", """
        Buenos Aires is carried at one anchor only, and both its entry and its exit are explained. The 1580
        refoundation, the hide and silver trade that made it the seat of the new viceroyalty of the Rio de la
        Plata in 1776, and then the customs revenue of the open trade after the 1810s left the colonial city
        small; what makes it enormous is the Atlantic economy after 1870 - the refrigerated meat exports, the
        railway web radiating from the port, and the Italian and Spanish immigration of the 1880s to the 1930s
        that put it ahead of every city in the mother country. The UN's 1950 row for the capital federal plus
        the conurbano counts 5,166,000, which is the anchor's entry and makes it the largest southern-hemisphere entry in this ten-city selection; the internal migration of the 1940s and the villa miseria of the
        sugar-refining and meat-packing suburbs are what that footprint had absorbed. It falls outside the ten-city selection
        at 2000 with dated causes: the deindustrialisation of the 1976-83 dictatorship, the 1989 hyperinflation
        and the 2001-02 collapse, and the growth of Cordoba and Rosario, which ended the capital's primacy over
        a country whose population growth had moved to the pampas cities and to Brazil.
    """),
    ("São Paulo", """
        São Paulo is the most populous city in the Americas that this series carries only in its modern columns, because
        its growth is entirely a twentieth-century product of industry and of a state. A plateau town behind the
        Serra do Mar, it rode the coffee frontier of the Paranaiba valley, the railway down to Santos and the
        immigrant labour the provincial government subsidised; the 1888 abolition and the collapse of the coffee
        economy after 1930 broke the planter order and the factories of the Bras and Mooca districts took its
        place. The war-era import substitution of the 1930s-40s, the ABC automobile and chemical belt of the
        1950s-70s, the northeast-to-Southeast migration and the favela growth along the rail cuttings produced a
        built-up agglomeration of 16,702 thousand in 2000 - the only South American city in the ten-city selection
        once Buenos Aires fell out - and 18,950 thousand in 2025, when Brazil's growth moved back to
        the north-east and to the interior cities of Minas Gerais and Goias and the built-up grid stopped
        absorbing them.
    """),
])
