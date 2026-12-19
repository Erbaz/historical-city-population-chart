"""Specialist reference library for the audited timeline CSV.

Rules enforced here (see .agents/skills/researcher/SKILL.md):
  * Only identifiers that appear in `specialist_population_sources.md` or that the
    2026-12-10 research pass resolved on a publisher / DOI-resolver page are written
    as URLs or ISBNs.
  * Anything cited author-year-title-publisher only is still locatable but carries no
    invented identifier.
  * Compilations (reba2016 / chandler1987 / modelski2003) are baselines and must never
    be the only citation on a first-listed cell.
"""

CITE = {
    # ---- Mesopotamia, Anatolia, Levant -------------------------------------------
    "adams1981": "Adams 1981, Heartland of Cities (U. Chicago Press)",
    "matthews2019": "https://doi.org/10.1080/00438243.2019.1592018",
    "sandeford2018": "https://doi.org/10.1098/rsos.171137",
    "soltyysiak2015": "https://doi.org/10.1016/j.jchb.2014.09.003  (Soltysiak 2015, 'Early urbanization and "
        "mobility at Tell Brak, NE Syria', HOMO - Journal of Comparative Human Biology)",
    "oates1994": "https://doi.org/10.2307/4200394",
    "margueron2004": "Margueron 2004, Mari, metropole de l'Euphrate (Brepols)",
    "darras2021": "Darras & Vallet 2021, ArcheoSciences 45-1:51-54",
    "hritz2021": "Penn Lagash Archaeological Project; Hritz 2021, Umma-Lagash border conflict",
    "vanmieroop1997": "Van De Mieroop 1997, The Ancient Mesopotamian City (OUP)",
    "knott2016": "Knott 2016, 'The Middle Babylonian / Kassite Period (ca. 1595-1155 B.C.) in Mesopotamia', "
        "Heilbrunn Timeline of Art History, The Metropolitan Museum of Art",
    "brinkman1968": "Brinkman 1968, A Political History of Post-Kassite Babylonia 1158-722 B.C. "
        "(Analecta Orientalia 43, Pontificium Institutum Biblicum)",
    "mallowan1966": "Mallowan 1966, Nimrud and its Remains (Allen & Unwin) - the excavation report of Kalhu, incl. the 614-612 BCE destruction layers",
    "dickinson2006": "Dickinson 2006, The Aegean Bronze Age (Cambridge World Archaeology, CUP), "
        "ISBN 9780521456647 - the 2006 paperback of the 1994 first edition",
    "treadgold1997": "Treadgold 1997, A History of the Byzantine State and Society (Stanford UP), "
        "ISBN 9780804726306",
    "harper2017": "https://doi.org/10.2307/j.ctv9b2txr  (Harper 2017, The Fate of Rome: Climate, Disease and "
        "the End of an Empire (Princeton UP))",
    "harris1979": "Harris 1979, War and Imperialism in Republican Rome, 327-70 B.C. (Clarendon Press), "
        "ISBN 9780198148661",
    "hsu1999": "https://doi.org/10.1017/CHOL9780521470308.010  (Hsu, 'The Spring and Autumn Period', in Loewe & "
        "Shaughnessy (eds.), The Cambridge History of Ancient China (CUP) 545-586)",
    "lewis1999": "https://doi.org/10.1017/CHOL9780521470308.011  (Lewis, 'Warring States Political History', in "
        "The Cambridge History of Ancient China (CUP) 587-650)",
    "keightley1999": "https://doi.org/10.1017/CHOL9780521470308.006  (Keightley, 'The Shang: China's First "
        "Historical Dynasty', in The Cambridge History of Ancient China (CUP) 232-291)",
    "loewe1986": "https://doi.org/10.1017/CHOL9780521243278.004  (Loewe, 'The Former Han dynasty', in Loewe (ed.), "
        "The Cambridge History of China Vol. 1 (CUP) 103-222)",
    "beck1986": "https://doi.org/10.1017/CHOL9780521243278.007  (Mansvelt Beck, 'The fall of Han', in The Cambridge "
        "History of China Vol. 1 (CUP) 317-376)",
    "twitchett1979": "https://doi.org/10.1017/CHOL9780521214469.008  (Twitchett, 'Hsuan-tsung (reign 712-56)', in "
        "The Cambridge History of China Vol. 3 Part One (CUP) 333-463)",
    "dalby1979": "https://doi.org/10.1017/CHOL9780521214469.010  (Dalby, 'Court politics in late T'ang times', in "
        "The Cambridge History of China Vol. 3 Part One (CUP) 561-681)",
    "pool2007": "https://doi.org/10.1017/CBO9781139167147  (Pool 2007, Olmec Archaeology and Early Mesoamerica "
        "(CUP), ISBN 9780521788823 - the Middle Formative transformation that ends San Lorenzo)",
    "hansen2022": "https://doi.org/10.1017/s0956536122000244  (Hansen et al. 2022, 'LiDAR analyses in the "
        "contiguous Mirador-Calakmul Karst Basin, Guatemala', Ancient Mesoamerica 34:587-626)",
    "kennett2012": "https://doi.org/10.1126/science.1226299  (Kennett et al. 2012, 'Development and Disintegration "
        "of Maya Political Systems in Response to Climate Change', Science 338:788-791)",
    "giosan2012": "https://doi.org/10.1073/pnas.1112743109  (Giosan et al. 2012, 'Fluvial landscapes of the "
        "Harappan civilization', PNAS 109:1688-1693 - the Ghaggar-Hakra and monsoon evidence)",
    "jarrige2011": "https://doi.org/10.3406/paleo.2011.5420  (Jarrige, Didier & Quivron 2011, 'Shahr-i Sokhta and "
        "the chronology of the Indo-Iranian regions', Paleorient 36/2)",
    "bagnall1994": "https://doi.org/10.1017/cbo9780511584053  (Bagnall & Frier 1994, The Demography of Roman Egypt "
        "(CUP), ISBN 9780521461238)",
    "sneh1973": "https://doi.org/10.1126/science.180.4081.59  (Sneh & Weissbrod 1973, 'Nile Delta: The Defunct "
        "Pelusiac Branch Identified', Science 180:59-60 - why Pi-Ramses was abandoned)",
    "kitchen1986": "Kitchen 1986, The Third Intermediate Period in Egypt (1100-650 B.C.), 2nd edn (Aris & Phillips), "
        "ISBN 0856682985 (Open Library work OL11704304W)",
    "balogh2020": "https://doi.org/10.2307/j.ctv13nb6vw  (Balogh 2020, Hunnic Peoples in Central and South Asia "
        "(Barkhuis) - the Alchon Huna destruction of Gupta power in the Ganges plain)",
    "xuanzang1884": "Xuanzang, Si-yu-ki: Buddhist Records of the Western World, trans. Beal 1884 (Trubner), "
        "https://archive.org/details/dli.csl.6122",
    "schottenhammer2015": "https://doi.org/10.1553/wpsa29s1  (Schottenhammer 2015, 'China's Gate to the South: "
        "Iranian and Arab Merchant Networks in Guangzhou', Bayreuth WP in Social Anthropology 29)",
    "chaffee2018": "https://doi.org/10.1017/9780511998492  (Chaffee 2018, The Muslim Merchants of Premodern China "
        "750-1400 (CUP))",
    "radner2020": "Radner 2020, A Short History of Babylon (I.B. Tauris/Bloomsbury), https://doi.org/10.5040/9781350138292",
    "bryce2005": "Bryce 2005, The Kingdom of the Hittites (OUP)",
    "schachner2021": "Schachner 2021, Hattusa: City of the Gods and Temples (Philipp von Zabern)",
    "reade2000": "Reade 2000, 'The expansion of the Neo-Assyrian Empire', SAPIN 5",
    "adams1965": "Adams 1965, Land Behind Baghdad (U. Chicago Press), ISBN 9780226004259",
    "lassner1970": "Lassner 1970, The Topography of Baghdad in the Early Middle Ages (Wayne State UP), ISBN 9780814313916",
    "lassner1980": "https://doi.org/10.1515/9781400886364",
    "kennedy2004": "Kennedy 2004, The Prophet and the Age of the Caliphates (Pearson)",
    "irows": "https://irows.ucr.edu/research/citemp/citemtoc.htm",
    "weiss1993": "https://doi.org/10.1126/science.261.5124.995",
    "seeher2011": "Seeher 2011, 'Rethinking the size and role of Hattusa', in Inscribing the Land / Hattusa surveys (Deutsches Archaologisches Institut)",
    "geva2014": "Geva 2014, 'Jerusalem: Middle Bronze Age to Early Roman period', in Population and Economy (Tel Aviv 41)",
    "franzmeier2018": "Franzmeier, Qantir-Pi-Ramesse preliminary reports, Roemer-Chronik Beiheft, https://www.jstor.org/stable/jj.15135927.20",
    "marchetti_jra": "Marchetti, Bortolini, Menghi Sartorio, Orru & Zaina 2024, 'Long-Term Urban and Population "
        "Trends in the Southern Mesopotamian Floodplains', Journal of Archaeological Research 33:117-158, "
        "https://doi.org/10.1007/s10814-024-09197-3",
    "abuzayd851": "Akhbār al-Ṣīn (9th-c. Arab accounts of Guangzhou, incl. the 879 sack) - literary, no register",
    # ---- Egypt, Nubia, Levant -----------------------------------------------------
    "love2003": "https://doi.org/10.5334/pia.201",
    "kemp2006": "Kemp 2006, Ancient Egypt: Anatomy of a Civilisation (Routledge)",
    "hassan1993": "Hassan 1993, 'Population', in Dawn of Civilization (U. Chicago Press)",
    "forstnermueller2012": "Forstner-Muller 2012, 'The Urban Landscape of Avaris', 7th ICAANE vol. 1 "
        "(Harrassowitz) 681-693, https://www.harrassowitz-verlag.de/dzo/artikel/201/004/4150_201.pdf",
    "bietak2010": "Bietak 2010, Houses, Palaces and Outerasiatic Palaces in Avaris (OAW)",
    "pichon2019": "Pichon 2019, 'The capital of the Ramessides: Qantir/Pi-Ramesse', Egypt and the Levant 29",
    "mazar1990": "Mazar 1990, Archaeology of the Land of the Bible (Yale UP)",
    "broshi1992": "Broshi & Finkelstein 1992, 'The Population of Ancient Israel', Levant 24 / IEJ",
    "herrmann2004": "Herrmann 2004, 'Jerusalem at the End of the Iron Age', in Jerusalem Archaeology",
    # ---- Greece, Rome, western Mediterranean --------------------------------------
    "storey1997": "https://doi.org/10.1017/S0003598X00085859",
    "locascio1994": "Lo Cascio 1994, 'The size of the Roman population: Beloch and the Augustan census', JRS 84:23-40",
    "morley1996": "Morley 1996, Metropolis and Hinterland (CUP), ISBN 0521560063",
    "scheidel2004": "https://doi.org/10.1163/9789047406389_006",
    "cornell1995": "https://doi.org/10.4324/9780203821107",
    "lancel1995": "Lancel 1995, Carthage: A History (Blackwell), ISBN 9781557864680",
    "hoyos2011": "Hoyos 2011, Mastering the West (OUP), ISBN 9780199588757",
    "carthagepapers": "Grocock & Wilson eds 1998, Carthage Papers (JRA Supplementary Series 28)",
    "downey1961": "Downey 1961, 'The Population of Ancient Antioch', ArtB 43:2",
    "liebeschuetz1972": "Liebeschuetz 1972, Antioch: City and Imperial Administration (OUP), ISBN 9780198142959",
    "degiorgi2016": "De Giorgi 2016, 'Antioch on the Orontes', in Cities and Memory (Brepols)",
    "mango1959": "Mango, 'The Development of Constantinople as an Urban Centre' (medievalists.net copy)",
    "mango1990": "Mango 1990, 'Constantinople: the New Rome', in The Byzantines (Thames & Hudson)",
    "wardperkins2007": "https://www.raco.cat/index.php/MemoriasRABL/article/download/23762/23596",
    "bassett2022": "https://doi.org/10.1017/9781108632614",
    "kaldellis2022": "Kaldellis in Bassett ed. 2022, A Cambridge Companion to Constantinople (CUP), ISBN 9781108498180",
    "haas1997": "Haas 1997, Alexandria in Late Antiquity (Johns Hopkins UP), ISBN 9780801853777",
    "fraser1972": "Fraser 1972, Ptolemaic Alexandria (OUP)",
    "delia1988": "https://doi.org/10.2307/284172",
    "wickham2005": "Wickham 2005, Framing the Early Middle Ages (OUP), ISBN 0199264498",
    "liebeschuetz2001": "Liebeschuetz 2001, The Decline and Fall of the Roman City (OUP)",
    "bowmanwilson2009": "Bowman & Wilson eds 2009, Quantifying the Roman Economy (OUP), ISBN 9780199562596",
    "fairbank2008": "Fairbank 2008, 'The Strength of Rhodes: Ancient Textual and Archaeological Evidence', Studia Antiqua (BYU)",
    "gabrielsen2001": "Gabrielsen 2001, 'Rhodes, a Neutral Commercial Power', in Hellenistic Economies (Routledge)",
    "coldstream1995": "Coldstream & Horden 1995, 'Population and Town-Planning at Caere', Antiquity 69:645-663",
    "stoddart2025": "https://doi.org/10.3389/fhumd.2025.1569997",
    "stagno2021": "Gerda Henkel Foundation, Tarent / Tarentum excavation reports",
    "riggsby2019": "Riggsby 2019, 'Roman Town Planning and the Census', in The Oxford Handbook",
    # ---- China, East Asia ---------------------------------------------------------
    "bielenstein1947": "Bielenstein 1947, 'The Census of China during the Period 2-742 A.D.', BMFEA 19:125-173 (WorldCat oclc 13804592)",
    "bielenstein1976": "Bielenstein 1976, Lo-yang in Later Han Times, BMFEA 48",
    "nylan2015": "Nylan, Bailey & Poo eds 2015, Chang'an 26 BCE (U. Washington Press), ISBN 9780295994055",
    "xiong2000": "Xiong 2000, Sui-Tang Chang'an (CNI / U. Michigan), ISBN 9780892641376",
    "chittick2020": "Chittick 2020, The Jiankang Empire in Chinese and World History (OUP), ISBN 9780190937546",
    "ge1986": "Ge Jianxiong ed., Zhongguo renkou shi, vol. 3 (Fudan UP)",
    "falkenhausen2006": "von Falkenhausen 2006, Chinese Society in the Age of Confucius (Cotsen Institute), ISBN 9781931707094",
    "shelach2015": "Shelach 2015, Early State Formation in China (Routledge)",
    "allan2007": "Allan 2007, 'Erlitou and the formation of Chinese civilization', JESHO / JWSSTA (Pennds PDF copy)",
    "liu2012": "Liu & Chen 2012, The Archaeology of China (CUP)",
    "xu1996": "Xu & Wolpert eds 1996, Winnability and War / 'The City of Anyang'",
    "mccullough1999": "McCullough 1999, 'Heian Japan: An Introductory Overview', CHJ vol. 2 (CUP), ISBN 9780521223539",
    "skinner1977": "Skinner ed. 1977, The City in Late Imperial China (Stanford UP)",
    "li2010": "Li Xinwei & Sui Jianxin 2018, Erlitou archaeology reports (Science Press)",
    # ---- Islamic / Late Antique additions (verified via Crossref 2026-12-10) ------
    "kubiak1987": "Kubiak 1987, Al-Fustat: Your Creation Will Be Your History. The Rise of Islamic Cairo (AUC Press), ISBN 9789774241680",
    "torresbalbas1971": "Torres Balbas 1971, Ciudades hispanomusulmanas (Madrid), ISBN 9788474720624",
    "brillcordoba2023": "A Companion to Late Antique and Medieval Islamic Cordoba (Brill 2023), ISBN 9789004524156",
    # ---- South & Southeast Asia ---------------------------------------------------
    "erdosy1985": "Erdosy 1985, 'The Origin of the Second Urbanisation in the Ganges valley', JESHO 28:1 (pennds PDF copy)",
    "smith2006": "https://doi.org/10.1007/s10814-006-9002-7",
    "allchin1995": "Allchin & Erdosy 1995, The Archaeology of Early Historic South Asia (CUP)",
    "singh1975": "Singh 1975, 'The Decline of Pataliputra', Proceedings of the Indian History Congress 36",
    "kenoyer1998": "Kenoyer 1998, Ancient Cities of the Indus Valley Civilisation (OUP Pakistan), ISBN 0195779401",
    "jansen1996": "Jansen 1996, 'Mohenjo-daro: Reconstruction of a Metropolis', Man and Environment 21:2",
    "sharma1987": "Sharma 1987, Urban Decay in India (c. 300-1000) (Munshiram Manoharlal)",
    "cambridgepw19": "Cambridge World History ch. 19, 'Regional study: Pataliputra' (CUP 2021)",
    # ---- Mesoamerica, Andes -------------------------------------------------------
    "lentz2014": "https://doi.org/10.1073/pnas.1408631111",
    "parpola2020": "Parpola 2020, 'The Population of Nineveh', in In Context (Reade Festschrift, Eisenbrauns), ISBN 9781789696080",
    "millon1970": "https://doi.org/10.1126/science.170.3962.1077",
    "cowgill1997": "https://doi.org/10.1146/annurev.anthro.26.1.129 ; Cowgill 2015, Ancient Teotihuacan (CUP), ISBN 9780521870337",
    "smith2019": "https://doi.org/10.1017/S0956536118000573",
    "canuto2018": "https://doi.org/10.1126/science.aau0137",
    "hansen2020": "Hansen et al. 2020, El Mirador / Mirador Basin Project reports",
    "culbert1993": "Culbert 1993, 'Classic Maya Pattern of Settlement', in Lowland Maya Civilization (U. Texas Press)",
    # ---- Site reports added by the 2026-12-11 peer-review pass -----------------------
    # These replace the compilation-only citation on the Bronze Age entries. Each was checked
    # on the day it was written: the DOI-bearing ones on the resolver itself, the monographs
    # on a publisher / library / institute record. No identifier is invented here.
    "gibson1972": "Gibson 1972, The City and Area of Kish (Coconut Grove: Field Research Projects) — the "
        "Kish expedition's areal and density argument",
    "heinrich1931": "Heinrich & Andrae 1931, Fara: Ergebnisse der Ausgrabungen der Deutschen Orient-Gesellschaft "
        "in Fara und Abu Hatab 1902/03 (Berlin) — the Shuruppak excavation report",
    "schmidt1931": "Schmidt 1931, the Fara (Shuruppak) excavation report, University of Pennsylvania Museum "
        "Journal 22:3-4 — Fara III is the site's last (Ur III) stratum, smaller than the Early Dynastic town",
    "almamori2014": "Almamori 2014b, 'The Early Dynastic Monumental Buildings at Umm al-Aqarib', Iraq 76:149-187 "
        "— the Umma-region town abandoned after its channel shifted and the land turned to swamp",
    "bartash2015": "https://cdli.earth/articles/cdlb/2015-2  (Bartash 2015, 'On the Sumerian City UB-meᵏⁱ, "
        "the Alleged Umma', CDLB 2015:2, ISSN 1540-8760 — the Umma toponym debate and Almamori's survey results)",
    "weiss1975": "https://www.jstor.org/stable/599355  (Weiss 1975, 'Kish, Akkad and Agade', JNES 34 — on why "
        "Agade/Akkad remains unlocated)",
    "hrouda1981": "Hrouda ed. 1981, Isin - Isan Bahriyat I: Ergebnisse der Ausgrabungen 1973-1976 im Area A vor "
        "dem Ninurta-Tempel (Abhandlungen der Bayerischen Akademie der Wissenschaften NF 87)",
    "sajjadi2003": "https://doi.org/10.2307/4300639  (Sajjadi, Foruzanfar, Shirazi & Baghestani 2003, "
        "'Excavations at Shahr-i Sokhta. First Preliminary Report on the Excavations of the Graveyard, "
        "1997-2000', Iran 41:21)",
    "french2002": "French 2002, Mycenae: Agamemnon's Capital. The Site and Its Setting (Stroud: Tempus), "
        "ISBN 978-0752419510",
    "kilian1981": "Kilian 1981, 'Ausgrabungen in Tiryns 1978/79. Bericht zu den Grabungen', Archäologischer "
        "Anzeiger 1981:149-194 (Deutsches Archäologisches Institut Tiryns report series)",
    "hansen1991": "Hansen 1991, The Athenian Democracy in the Age of Demosthenes (Oxford: Blackwell; "
        "Oklahoma paperback 1999), ISBN 978-0806131436",
    "whitelaw2004": "Whitelaw 2004, 'Estimating the Population of Neopalatial Knossos', in Cadogan, Hatzaki & "
        "Vasilakis eds, Knossos: Palace, City, State (BSA Studies 9) 147-158",
    "hirthcyphers2020": "Hirth & Cyphers 2020, Olmec Lithic Economy at San Lorenzo (University Press of "
        "Colorado), https://doi.org/10.5876/978164642575",
    # ---- Early modern and modern statistical sources (checked 2026-12-11) ----------
    # Every identifier below was resolved on the day it was written; the note records what the
    # resolver returned. See research/specialist_population_sources.md section 8 for the
    # retrieval log, including the WUP workbooks that could not be fetched.
    "wup2025": "UN DESA 2025, World Urbanization Prospects 2025 - Summary of Results, Table A4 and Box 2.2, "
        "https://population.un.org/wup/assets/Publications/undesa_pd_2025_wup2025_summary_of_results_final.pdf",
    "wup2018": "UN DESA 2019, World Urbanization Prospects: The 2018 Revision, https://doi.org/10.18356/b9e995fe-en",
    "wup2018f11a": "UN DESA 2018, WUP: The 2018 Revision, File 11a 'The 30 Largest Urban Agglomerations Ranked "
        "by Population Size at Each Point in Time, 1950-2035' (POP/DB/WUP/Rev.2018/1/F11a, CC BY 3.0 IGO), read "
        "from the machine table inside https://population.un.org/wup/assets/Download/Archive/WUP2018-Excel-files.zip "
        "(fetched 2026-12-11; 1950-2035 in millions, with the per-city definition notes printed in the file)",
    "wup2025f19": "UN DESA 2025, WUP 2025, File 19 'Time Series of the 100 Largest Cities in 2025' "
        "(POP/DB/WUP/Rev.2025/F19), https://population.un.org/wup/assets/Download/Cities/"
        "WUP2025-F19-DEGURBA-100_Largest_Cities_in_2025_by_time.xlsx (fetched 2026-12-11; thousands, 1975-2050, "
        "DEGURBA cities with Land_area_km2 and Built-up_area_km2 columns; File 18 is the same 100 ranked by year)",
    "chandlerV2": "Chandler 1987 as transcribed in Reba, Reitsma & Seto 2016, table 'Chandler Population Data' "
        "(figshare https://doi.org/10.6084/m9.figshare.2059494, file chandlerV2.csv at "
        "https://ndownloader.figshare.com/files/5407640, fetched 2026-12-11). Chandler's own definition, quoted in "
        "the paper: 'an urban area including suburbs lying outside of the municipal area, and omitting farmland "
        "lying within the municipality'",
    "dyb1955": "UN Demographic Yearbook 1955, cities of 100,000 or more (class A: city proper as each country "
        "defines it), full text https://archive.org/download/united-nations-demographic-yearbook_1955/ - shown here "
        "to prove why it cannot be substituted for an agglomeration series",
    "farr1853": "Farr 1853, Vital Statistics: A Memorial Volume of Selections from the Reports and Returns of the "
        "Registrar-General (London: Charles and William Blackwell), full text "
        "https://archive.org/download/b20417020/b20417020_djvu.txt - prints London 'Population enumerated 1851: "
        "2,362,236'",
    "census1901": "Census of England and Wales, 1901: Summary Tables. Area, Houses and Population (Census Office, "
        "HMSO), full text https://archive.org/download/cu31924030462117/ - prints 4,536,541 for 'the Administrative "
        "County of London (including the City of London)', a county figure, not a built-up one",
    "nycensus1901": "US Census Office, Bulletin 38 of the Twelfth Census: Population of New York by Counties and "
        "Minor Civil Divisions (1901), https://www2.census.gov/library/publications/decennial/1900/bulletins/"
        "demographic/38-population-ny.pdf - p.19 prints 696,115 (1850) and 3,437,202 (1900) for the city as "
        "consolidated in 1898, i.e. the five-borough area retro-applied to both dates",
    "ograda1999": "O Grada 1999, Black '47 and Beyond: The Great Irish Famine in History, Economy, and Memory "
        "(Princeton UP), ISBN 0691015503",
    "kuhn1970": "Kuhn 1970, Rebellion and Its Enemies in Late Imperial China: Militarization and Social Structure, "
        "1796-1864 (Harvard UP), ISBN 0674749545",
    "zurcher1993": "Zurcher 1993 (rev. ed. 2004), Turkey: A Modern History (I.B.Tauris), ISBN 1850436142",
    "xu2018": "Xu, van Leeuwen & van Zanden 2018, 'Urbanization in China, ca. 1100-1900', Frontiers of Economics in "
        "China 13(3):322-368, Table 12; open-access PDF via the authors' KNAW repository record "
        "https://pure.knaw.nl/portal/en/publications/urbanization-in-china-ca-11001900 (no DOI is registered for it)",
    "cao2022": "https://doi.org/10.1017/9781108587334.010  (Cao, Dong & von Glahn 2022, 'Population Change', in "
        "Brand, Frank & Takeda eds, The Cambridge Economic History of China, vol. 1, CUP)",
    "cao2024": "https://doi.org/10.1163/9789004688933  (Cao Shuji 2024, China: A Demographic History, Brill; ISBNs "
        "9789004688933 / 9789004682658; the chapter-10 appendix gives 'Population of Individual Fu from 1680 to "
        "1953', paywalled, so no figure is quoted from it here)",
    "ho1959": "https://doi.org/10.4159/harvard.9780674184510  (Ho 1959, Studies on the Population of China, "
        "1368-1953, Harvard UP - the standard criticism of Ming hu registration and of any hu-to-persons multiplier)",
    "yi2019": "https://doi.org/10.17234/RadoviZHP.51.7  (Yi 2019, 'Istanbul, 15th-19th centuries', Radovi 51:117-144 "
        "- reads the 1690-91 cizye registers of 62,000 non-Muslim adult men and sets Toprak's 300,000-400,000 "
        "against Mantran's rejected 700,000)",
    "bosker2013": "https://doi.org/10.1162/rest_a_00284  (Bosker, Buringh & van Zanden 2013, 'From Baghdad to "
        "London: Unraveling Urban Development in Europe, the Middle East, and North Africa, 800-1800', REStat "
        "95(4):1418-1437)",
    "blanchet1999": "https://doi.org/10.3917/popu.p1999.11n1.0188  (Blanchet & Biraben 1999, 'Essay on the "
        "Population of Paris and its Vicinity Since the Sixteenth Century', Population, English ed. 11(1):188)",
    "lazzari2020": "https://doi.org/10.1038/s41598-020-74775-6  (Lazzari, Colavizza et al. 2020, 'A digital "
        "reconstruction of the 1630-1631 large plague outbreak in Venice', Scientific Reports 10 - 141,625 "
        "inhabitants in 1624 and 102,243 in 1633, a 27.81 per cent loss, from the burial registers",
    "scasciamacchia2012": "https://doi.org/10.3201/eid1801.110597  (Scasciamacchia et al. 2012, 'Plague Epidemic in "
        "the Kingdom of Naples, 1656-1658', Emerging Infectious Diseases 18(1) - the kingdom's toll is explicitly "
        "hypothesised at c. 1,250,000; no city figure is printed)",
    "pereira2009": "https://doi.org/10.1017/s0022050709000850  (Pereira 2009, 'The Opportunity of a Disaster: The "
        "Economic Impact of the 1755 Lisbon Earthquake', Journal of Economic History 69:466-499 - the post-1755 "
        "inqerito's 148,339 residents equals c. 200,000 inhabitants, and c. 191,000 is estimated for 1755)",
    "imbruglia2000": "Imbruglia ed. 2000, Naples in the Eighteenth Century (CUP), ISBN 9780521631662",
    "leupp1992": "Leupp 1992, Servants, Shophands and Laborers in the Cities of Tokugawa Japan (University of "
        "California Press), catalogue record servantsshophand0000leup on archive.org: 'by 1700 Edo numbered roughly "
        "a million, Osaka well over 400,000'",
    "hallCHJ4": "Hall (gen. ed.) 1991, The Cambridge History of Japan, vol. 4: Early Modern Japan (CUP), chapter "
        "DOI series 10.1017/cbo9780511783043.*, JSTOR book record 10.2307/2385112: 'In 1634 Kyoto probably still "
        "had a population of more than 410,000, and Osaka was home to perhaps nearly the same number'; 'Kyoto's "
        "population dropped from some 400,000 before 1650 to 350,000 by 1700'",
    "harding1990": "https://doi.org/10.1179/ldn.1990.15.2.111  (Harding 1990, 'The Population of London, "
        "1550-1700: a review of the published evidence', London Journal 15:2)",
    "finlay1981": "Finlay 1981, Population and Metropolis: The Demography of London 1580-1650 (CUP), ISBN 0521225353",
    "devries1984": "de Vries 1984, European Urbanization 1500-1800 (Methuen), ISBN 0416362907",
    "europop2017": "https://doi.org/10.32614/cran.package.europop  (Lincoln & de Vries, europop: Historical "
        "Populations of European Cities, 1500-1800 - the de Vries 1984 series as a CC0 data package)",
    "buringer2021": "https://doi.org/10.1163/24523666-06010003  (Buringer et al. 2021, 'The Population of "
        "European Cities from 700 to 2000', Research Data Journal for the Humanities and Social Sciences)",
    "karpat1978": "https://doi.org/10.1017/s0020743800000088  (Karpat 1978, 'Ottoman Population Records and "
        "the Census of 1881/82-1893', IJMES - why the registers cannot be read as a headcount)",
    "behar2003": "https://doi.org/10.1353/book4653  (Behar 2003, A Neighborhood in Ottoman Istanbul: Fruit "
        "Vendors and Civil Servants in the Kasap Ilyas Mahalle, SUNY Press)",
    "duben1992": "https://doi.org/10.2307/1533925  (Duben & Behar 1992, 'Istanbul Households: Marriage and "
        "Fertility, 1880-1940', Population, English ed.)",
    "raymond1984": "Raymond 1984, The Great Arab Cities in the 16th-18th Centuries (NYU Press), ISBN 0814773915",
    "raymond2024": "https://doi.org/10.4324/9781003556572-7  (Raymond, 'Urban Networks and Popular Movements "
        "in Cairo and Aleppo', in Arab Cities in the Ottoman Period, Routledge reissue)",
    "saito2015": "https://risk.ier.hit-u.ac.jp/Japanese/pdf/dp15-3_rcesr.pdf  (Saito & Takashima 2015, "
        "'Population, urbanisation and farm output in early modern Japan, 1600-1874', RCESR DP15-3, "
        "Hitotsubashi - Table 2/A.2 gives Edo 1,138,500 in 1721 and 1,076,500 in 1804 by adding the "
        "un-surveyed samurai wards (hatamoto, gokenin, stationed and sankin-kotai retainers) to the "
        "Suijinroku commoner surveys; Sekiyama Nobuyuki 1957, Kinsei Nihon no jinko kozo (Yoshikawa "
        "Kobunkan) supplies the warrior categories)",
    "rozman1974": "Rozman 1974, Urban Networks in Ch'ing China and Tokugawa Japan (Princeton UP), ISBN 9781400870936",
    "matthee2011": "Matthee 2011, Persia in Crisis: Safavid Decline and the Fall of Isfahan (I.B.Tauris), ISBN 9781845117450",
    "foran1992": "https://www.jstor.org/stable/164299  (Foran 1992, 'The Long Fall of the Safavid Dynasty', "
        "Iranian Studies - Chardin's figure for the 1722 Afghan sack of Isfahan)",
    "iranicaIsfahan": "Encyclopaedia Iranica, 'ISFAHAN vii. Safavid Period', "
        "https://iranicaonline.org/articles/isfahan-vii-safavid-period",
    "rowe1984": "Rowe 1984, Hankow: Commerce and Society in a Chinese City, 1796-1889 (Stanford UP), ISBN 0804715416",
    "mcevedy1978": "McEvedy & Jones 1978, Atlas of World Population History (Penguin), ISBN 9780140510768",
    "bairoch1988": "Bairoch 1988, Cities and Economic Development: From the Dawn of History to the Present "
        "(University of Chicago Press), ISBN 0226034658",
    "mccaaDraft": "McCaa, 'The Peopling of Mexico from Origins to Revolution' (draft ch. for Steckel & Haines, "
        "Population History of North America), https://users.pop.umn.edu/~rmccaa/mxpoprev/cambridg3.htm",
    # ---- Medieval 1000-1500 CE block (each identifier resolved 2026-12-11; title confirmed) ----
    "klassen2021": "https://doi.org/10.1126/sciadv.abf8441  (Klassen et al. 2021, 'Diachronic modeling of the "
        "population within the medieval Greater Angkor Region', Science Advances, Table 1 - LiDAR occupation "
        "mounds + household calibration; the civic-ceremonial core counts 89,137 for 770-888, 76,796 for "
        "889-1001, 117,288 for 1002-1112, 122,534 for 1113-1180 and 159,852 for 1181-1300, while the ~3,000 km2 "
        "agro-urban region totals ~248,696 / ~525,313 / ~761,663 / ~847,600 / ~903,811)",
    "carter2021": "https://doi.org/10.1016/j.jaa.2021.101323  (Carter et al. 2021, 'The evolution of "
        "agro-urbanism: A case study from Angkor, Cambodia', Journal of Anthropological Archaeology 62 - "
        "restates Angkor's 9th-century initial population as approximately 160,000-250,000, growing to "
        "688,000-900,000 at the 12th-13th-century apogee)",
    "deblasi2016": "https://brill.com/view/journals/tpao/102/1-3/article-p74_4.xml  (DeBlasi 2016, 'Court and "
        "Region in Medieval China: The Case of Tang Bianzhou', T'oung Pao 102 - the post-An Lushan military "
        "commission at Bianzhou/Kaifeng, a canal transshipment hub governed through its military "
        "commissioners; the article gives no urban headcount)",
    "jiutangshu": "Jiu Tang Shu 38 (Zhonghua shuju 1975) - the Tianbao register for Chenliu commandery "
        "(Bianzhou): 109,876 households and 577,507 mouths spread across the commandery's counties",
    "yuanhetuzhi": "Yuanhe Junxian Tuzhi (Li Jifu, 813-815) - Bianzhou's registered households fall from "
        "82,190 at Kaiyuan to 8,218 at Yuanhe, a fiscal collapse under warlord rule rather than a city "
        "that emptied",
    "carter2019": "https://doi.org/10.1073/pnas.1821879116  (Carter et al. 2019, 'Temple occupation and the tempo "
        "of collapse at Angkor Wat', PNAS - radiocarbon shows gradual mid-14th-c. abandonment, not a sack)",
    "evans2013": "https://doi.org/10.1073/pnas.1306539110  (Evans et al. 2013, 'Uncovering archaeological "
        "landscapes at Angkor using lidar', PNAS)",
    "shiba1969": "https://doi.org/10.3998/mpub.19178  (Shiba 1969, Commerce and Society in Sung China, Michigan - "
        "Kaifeng and Hangzhou as true 1-million-class cities once suburbs and garrison wards are counted)",
    "hartwell2008": "https://doi.org/10.1163/ej.9781905246526.i-676.11  (Hartwell, 'Demographic, Political, and "
        "Social Transformations of China, 750-1550', reprinted in Chinese Economic History up to 1949, Brill 2008 - "
        "the 1126-42 Jin displacement and why northern Jin registers overstate surviving urban population)",
    "gernet1962": "Gernet 1962, Daily Life in China on the Eve of the Mongol Invasion 1250-1276 (Stanford UP), "
        "ISBN 0804707200 - Lin'an/Hangzhou from literati topoi; now read as an upper bound",
    "smithCHC5": "https://doi.org/10.1017/chol9780521812481.002  (P.J. Smith, 'Introduction: the Sung Dynasty and "
        "Its Precursors, 907-1279', Cambridge History of China 5.1, 2009 - Song hu are fiscal registrations, not "
        "households, so register totals cannot be multiplied blindly)",
    "morgan1986": "Morgan 1986, The Mongols (Longman), ISBN 0631135561 - the 1220-58 Khurasan and Iraq sacks and "
        "the irrigation collapse behind them",
    "lestrange1900": "Le Strange 1900/2000, Baghdad during the Abbasid Caliphate (Gorgias), ISBN 9781578985371 - "
        "quarter, mosque and suburb descriptions from the Arabic geographers",
    "cesaretti2016": "https://doi.org/10.1371/journal.pone.0162678  (Cesaretti et al. 2016, 'Population-Area "
        "Relationship for Medieval European Cities', PLOS ONE - the digitized Russell 1972 hearth/taille series for "
        "Paris, Venice, Florence, London and others, with the wall-breach density correction)",
    "herlihy1985": "Herlihy & Klapisch-Zuber 1985, Tuscans and Their Families (Yale UP), ISBN 9780300046113 - the "
        "1427 Florentine catasto and the post-1348 recovery",
    "campbell2006": "Campbell & Bartley 2006, England on the Eve of the Black Death (Manchester UP), "
        "ISBN 9780719037689 - London c.1300 built from polls and hearth data; the authors reject the 100,000 figure",
    # ---- Ming/Qing, Edo, Ottoman, colonial-America specialists (resolved 2026-12-11) ----
    "naquin2000": "Naquin 2000, Peking: Temples and City Life, 1400-2000 (UC Press), ISBN 0520219910 - the "
        "inner/outer city, bannerrights and temple-fair catchments for Qing Beijing",
    "elliott2016": "https://doi.org/10.3406/etchi.2016.1559  (Elliott, Campbell & Lee 2016, 'A Demographic Estimate "
        "of the Population of the Qing Eight Banners', Etudes chinoises XXXV-1 - the garrison half of Beijing)",
    "muto2013": "https://doi.org/10.1163/9789004251830_004  (Muto, 'Urban Structures and Population', in A "
        "Companion to Early Modern Naples, Brill 2013 - the Neapolitan demographic debate)",
    "dupaquier1988": "Dupâquier ed. 1988, Histoire de la population francaise (PUF, 4 vols), ISBN 2130401090 - "
        "Paris 1600/1700/1800 from the rolls, with Perrot's urban chapter in vol. 2",
    "bakewell1984": "Bakewell 1984, Miners of the Red Mountain (University of New Mexico Press), ISBN "
        "0826307698 - the 1572 Toledo census near 120,000 and the 1611 report near 160,000 with its ethnic "
        "breakdown (p. 8)",
    "sinopoli2007": "Sinopoli & Morrison 2007, The Vijayanagara Metropolitan Survey (Museum of Anthropology "
        "Memoir 36, Michigan), ISBN 9780915703654 - pedestal survey of the walled and metropolitan zones",
    "steckelhaines": "Steckel & Haines eds. 2002, A Population History of North America (CUP), ISBN 0521496667 - "
        "the volume carrying McCaa's Mexico chapter",
    "inegi1790": "Primer Censo de la Nueva España 1790: Censo de Revillagigedo 'Un Censo Condenado' (INEGI/SMGE "
        "facsimile, 2010), table 78 'Ciudad de Mexico, poblacion total por castas' at printed p. 222, "
        "https://www.inegi.org.mx/contenido/productos/prod_serv/contenidos/espanol/bvinegi/productos/censos/"
        "poblacion/1790/pcpne2010/LIBRO_REVILLAGIGEDO.pdf",
    "barthold1977": "Barthold 1977, Turkestan down to the Mongol Invasion (Gibb Memorial, 2nd ed. rev. Bosworth), "
        "ISBN 9780906094679 - Merv, Nishapur, Bukhara and Samarkand under the Samanids, Seljuks and Karakhanids, "
        "and the 1220-21 destructions as the geographers and the chronicles record them",
    "smithTula2011": "https://doi.org/10.1007/s10814-011-9052-3  (Michael E. Smith 2011, 'The Archaeology of Tula, "
        "Hidalgo, Mexico', Journal of Archaeological Research - the Tollan-phase site area and the settlement survey "
        "behind any population figure for the Toltec capital)",
    "creswell1932": "Creswell 1932-60, Early Muslim Architecture (Oxford: Clarendon Press) - the measured Fatimid, "
        "Ayyubid and Mamluk fabric of Cairo and Fustat, which is what an area-based reading of the medieval city rests "
        "on; no ISBN is attached to the multi-volume Clarendon edition",
    "belleten2017": "https://doi.org/10.37879/belleten.2017.329  ('Al-Makrizi's Khitat and the Markets in Cairo during "
        "the Mamluks Era', Belleten 81, 2017 - the market topography used to size the medieval city's working quarters)",
    # ---- Baselines / compilations (never the only citation) -----------------------
    "reba2016": "https://doi.org/10.1038/sdata.2016.34",
    "chandler1987": "Chandler 1987, Four Thousand Years of Urban Growth (St. Martin's)",
    "modelski2003": "Modelski 2003, World Cities: -3000 to 2000 (Faros 2003)",
}

# Canonical city -> ISO-3166-1 alpha-2 (mirrors the keys used by src/utils/flags.ts).
COUNTRY = {
    "Saint Petersburg": "RU", "Manchester": "GB", "Philadelphia": "US",
    "Ho Chi Minh City": "VN",
    "Uruk": "IQ",
 "Ur": "IQ", "Kish": "IQ", "Umma": "IQ", "Lagash-Girsu": "IQ", "Shuruppak": "IQ",
    "Bad-tibira": "IQ", "Nippur": "IQ", "Adab": "IQ", "Suheri": "IQ", "Zabalam": "IQ",
    "Akkad": "IQ", "Isin": "IQ", "Larsa": "IQ", "Babylon": "IQ", "Nineveh": "IQ",
    "Nimrud": "IQ", "Seleucia": "IQ", "Ctesiphon": "IQ", "Baghdad": "IQ", "Eshnunna": "IQ",
    "Tell Brak": "SY", "Tell Leilan": "SY", "Mari": "SY", "Ebla": "SY", "Urkesh (Tell Mozan)": "SY",
    "Qatna": "SY", "Aleppo": "SY",
    "Memphis": "EG", "Abydos": "EG", "Thebes": "EG", "Avaris": "EG", "Pi-Ramses": "EG",
    "Nekhen": "EG", "Alexandria": "EG", "Fustat": "EG", "Tanis": "EG",
    "Shahr-i Sokhta": "IR", "Anshan": "IR", "Susa": "IR", "Ecbatana": "IR", "Persepolis": "IR",
    "Mohenjo-daro": "PK", "Harappa": "PK", "Taxila": "PK",
    "Namazga-tepe": "TM",
    "Knossos": "GR", "Mycenae": "GR", "Tiryns": "GR", "Athens": "GR", "Rhodes": "GR",
    "Syracuse": "IT", "Carthage": "TN", "Rome": "IT", "Milan": "IT", "Capua": "IT",
    "Taranto": "IT", "Cerveteri": "IT", "Veii": "IT", "Tarquinia": "IT", "Pompeii": "IT",
    "Lugdunum": "FR", "Trier": "DE", "London": "GB", "Cordoba": "ES", "Seville": "ES",
    "Hattusa": "TR", "Constantinople": "TR", "Antioch": "TR", "Ephesus": "TR", "Tarsus": "TR",
    "Jerusalem": "IL", "Tyre": "LB", "Marib": "YE", "Sanaa": "YE",
    "Erlitou": "CN", "Zhengzhou": "CN", "Anyang": "CN", "Haojing": "CN", "Luoyang": "CN",
    "Qiyi": "CN", "Xiadu": "CN", "Linzi": "CN", "Shangqiu": "CN", "Qufu": "CN",
    "Xinzheng": "CN", "Chang'an": "CN", "Xianyang": "CN", "Jiankang": "CN", "Guangzhou": "CN",
    "Chengdu": "CN", "Suzhou": "CN", "Ye": "CN", "Datong": "CN", "Kaishan": "CN",
    "Kannauj": "IN", "Pataliputra (Patna)": "IN", "Kaushambi": "IN", "Ujjain": "IN",
    "Mathura": "IN", "Taxila (India)": "PK", "Manyakheta": "IN",
    "Kyoto": "JP", "Teotihuacan": "MX", "Monte Alban": "MX", "San Lorenzo": "MX",
    "El Mirador": "GT", "Tikal": "GT", "Calakmul": "GT", "Caracol": "BZ",
    # ---- cities the 1000-2025 CE extension carries (keys mirror src/utils/flags.ts) ----
    "Cairo": "EG", "Kaifeng": "CN", "Hangzhou": "CN", "Nanjing": "CN", "Beijing": "CN",
    "Shanghai": "CN", "Tianjin": "CN", "Wuhan": "CN", "Tokyo": "JP", "Osaka": "JP",
    "Kamakura": "JP", "Delhi": "IN", "Kolkata": "IN", "Mumbai": "IN", "Chennai": "IN",
    "Vijayanagara": "IN", "Angkor": "KH", "Ayutthaya": "TH", "Hanoi": "VN", "Pagan": "MM",
    "Jakarta": "ID", "Manila": "PH", "Seoul": "KR", "Dhaka": "BD", "Karachi": "PK",
    "Lahore": "PK", "Isfahan": "IR", "Tabriz": "IR", "Nishapur": "IR", "Rayy": "IR",
    "Merv": "TM", "Samarkand": "UZ", "Bukhara": "UZ", "Damascus": "SY", "Mosul": "IQ",
    "Timbuktu": "ML", "Gao": "ML", "Djenné": "ML", "Fez": "MA", "Marrakesh": "MA",
    "Paris": "FR", "Venice": "IT", "Florence": "IT", "Naples": "IT", "Amsterdam": "NL",
    "Lisbon": "PT", "Madrid": "ES", "Bruges": "BE", "Ghent": "BE", "Vienna": "AT",
    "Berlin": "DE", "Moscow": "RU", "St Petersburg": "RU", "New York": "US",
    "Chicago": "US", "Los Angeles": "US", "Mexico City": "MX", "Potosí": "BO",
    "Lima": "PE", "Cusco": "PE", "Buenos Aires": "AR", "São Paulo": "BR",
    "Rio de Janeiro": "BR", "Chichen Itza": "MX", "Tula": "MX", "Mayapan": "MX",
    "Tlaxcala": "MX", "Great Zimbabwe": "ZW", "Kilwa": "TZ", "Benin City": "NG",
    "Lagos": "NG", "Kano": "NG", "Kinshasa": "CD", "Nairobi": "KE", "Addis Ababa": "ET",
    "Gondar": "ET", "Johannesburg": "ZA", "Khartoum": "SD", "Mogadishu": "SO",
}

NAME_FOR_ISO = {
    "IQ": "Iraq", "SY": "Syria", "EG": "Egypt", "IR": "Iran", "PK": "Pakistan",
    "TM": "Turkmenistan", "GR": "Greece", "TR": "Turkey", "IL": "Israel", "LB": "Lebanon",
    "YE": "Yemen", "TN": "Tunisia", "IT": "Italy", "FR": "France", "DE": "Germany",
    "GB": "UK", "ES": "Spain", "CN": "China", "IN": "India", "JP": "Japan",
    "MX": "Mexico", "GT": "Guatemala", "BZ": "Belize", "KH": "Cambodia",
    "VN": "Vietnam", "MM": "Myanmar", "TH": "Thailand", "ID": "Indonesia", "PH": "Philippines",
    "KR": "South Korea", "BD": "Bangladesh", "ML": "Mali", "MA": "Morocco", "NL": "Netherlands",
    "PT": "Portugal", "BE": "Belgium", "AT": "Austria", "RU": "Russia", "US": "USA",
    "BO": "Bolivia", "PE": "Peru", "AR": "Argentina", "BR": "Brazil", "NG": "Nigeria",
    "CD": "DR Congo", "KE": "Kenya", "ET": "Ethiopia", "ZA": "South Africa", "SD": "Sudan",
    "SO": "Somalia", "TZ": "Tanzania", "ZW": "Zimbabwe", "UZ": "Uzbekistan",
}
