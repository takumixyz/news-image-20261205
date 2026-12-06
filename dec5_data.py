# dec5 story data — Saturday 5 December 2026 (UTC).
# Built after the v6 fact audit: ONLY stories verified as 5 Dec news are on
# the page. 38 stories, 15 pictured (3 leads + 12 small).
# Sources with URL + timestamp for every story:
# ~/workspace/research_notes/news-image-dec5-20261206/stories.md
# Region convention: region = place of the event. Menon = N. America
# (Memphis race, virtual). MI6 estimate = Middle East (Doha Forum).
# Britons freed = Middle East (released in Dubai). Tianwen-2 + swimming =
# E. Asia (Beijing/CNSA).
# Counts: MIDDLE EAST 12 · EUROPE 10 · E. ASIA 3 · AFRICA 3 · OCEANIA 3 ·
# N. AMERICA 5 · S. ASIA 1 · S. AMERICA 1 = 38.
# Badge meanings: OFFICIAL = an authority's own word; CONFIRMED = two or more
# outlets; REPORTED = one outlet; CLAIM = one side, unverified.
# Every number here is used verbatim everywhere it appears.
# New picture keys (functions drafted in new_pics.py, to be added to the
# renderer): asteroid, vote, flood, pool, space_run, atom, register, match.
# Reused renderer pics: mine, tunnel, court, drones, jet, chart_mi6, race.

LEADS = [
    dict(n=1, kicker="PAKISTAN \u00b7 ATTACK",
         headline="Reko Diq mine attack kills 9 in Pakistan",
         body="Gunmen stormed the mine camp overnight: 8 hostages \u2014 "
              "1 Australian, 2 South Africans \u2014 and 1 soldier killed; "
              "7 attackers dead; 1,000+ evacuated.",
         why="Barrick halts the world-class copper-gold project; BLF "
              "claims the attack.",
         src="Sat 5 Dec \u00b7 AP \u00b7 Al Jazeera",
         badge="CONFIRMED", chip="9 KILLED", pic="mine"),
    dict(n=2, kicker="CHINA \u00b7 DISASTER",
         headline="Jikeng tunnel toll confirmed: 26 dead",
         body="A truck fire filled the Fujian tunnel with toxic smoke; "
              "all 26 dead were bus passengers. 58 vehicles were trapped.",
         why="Fire began 23:50 Fri; the toll was confirmed on Saturday.",
         src="Sat 5 Dec \u00b7 Reuters \u00b7 CCTV",
         badge="CONFIRMED", chip="26 DEAD", pic="tunnel"),
    dict(n=3, kicker="USA \u00b7 JUSTICE",
         headline="Fort Hood gunman executed by firing squad",
         body="Ex-Army Maj. Nidal Hasan, the 2009 Fort Hood gunman, was "
              "executed by a volunteer firing squad; pronounced dead "
              "1:17 p.m. CST.",
         why="First US military execution in 65 years; first firing "
              "squad since 1945.",
         src="Sat 5 Dec \u00b7 AP \u00b7 Reuters",
         badge="CONFIRMED", chip="1ST SINCE 1961", pic="court"),
]

SMALLS = [
    dict(n=4, kicker="UKRAINE \u00b7 WAR",
         headline="Russia strikes kill 12 across Ukraine",
         body="Overnight: 123 drones, 25 missiles; Kyiv, Kaniv dam hit.",
         src="Reuters", badge="REPORTED", pic="drones",
         chip="12 KILLED"),
    dict(n=5, kicker="GULF \u00b7 F-16",
         headline="Iran: another US F-16 shot down the jet",
         body="Pilot rescued after Fri crash; cause under investigation.",
         src="Haaretz", badge="CLAIM", pic="jet",
         chip="CAUSE UNKNOWN"),
    dict(n=6, kicker="CHINA \u00b7 SPACE",
         headline="Tianwen-2 samples asteroid Kamo'oalewa",
         body="First samples from the 18 m rock; China 3rd to sample one.",
         src="CNSA", badge="OFFICIAL", pic="asteroid",
         chip="1ST SAMPLES"),
    dict(n=7, kicker="GAMBIA \u00b7 VOTE",
         headline="Gambia votes; Barrow seeks third term",
         body="Polls close; count under way, results due Sunday.",
         src="Al Jazeera", badge="REPORTED", pic="vote",
         chip="POLLS CLOSED"),
    dict(n=8, kicker="GAZA \u00b7 FLOODS",
         headline="Floods swamp 12 Gaza displacement camps",
         body="4,000+ people hit; 103,630 tents damaged, office says.",
         src="Shafaq", badge="REPORTED", pic="flood",
         chip="4,000+ HIT"),
    dict(n=9, kicker="UK \u00b7 INTELLIGENCE",
         headline="MI6: 600,000 Russian troops killed",
         body="UK estimate: 600,000+ dead since 2022; 1.6m casualties.",
         src="AP", badge="REPORTED", pic="chart_mi6",
         chip=">1.6M CASUALTIES"),
    dict(n=10, kicker="UAE \u00b7 MOTORSPORT",
         headline="Hadjar takes first F1 pole in Abu Dhabi",
         body="Rookie beats Antonelli and Russell in qualifying.",
         src="Reuters", badge="CONFIRMED", pic="race",
         chip="1ST POLE"),
    dict(n=11, kicker="CHINA \u00b7 SPORT",
         headline="Marchand smashes 400m medley record",
         body="3:52.23 in Beijing; Douglass breaks 50m free mark twice.",
         src="Reuters", badge="CONFIRMED", pic="pool",
         chip="3:52.23 WR"),
    dict(n=12, kicker="USA \u00b7 SPACE",
         headline="Astronaut runs a marathon 400 km up",
         body="Anil Menon runs 26.2 miles on the ISS treadmill.",
         src="CNBC TV18", badge="CONFIRMED", pic="space_run",
         chip="26.2 MI IN ORBIT"),
    dict(n=13, kicker="UKRAINE \u00b7 ENERGY",
         headline="Zaporizhzhia nuclear plant back on grid",
         body="Ferrosplavna-1 line restored at 17:46, Energoatom says.",
         src="Energoatom", badge="OFFICIAL", pic="atom",
         chip="BACK ON GRID"),
    dict(n=14, kicker="S. SUDAN \u00b7 VOTE",
         headline="South Sudan closes voter registration",
         body="2.86m signed up for first vote since independence.",
         src="NEC", badge="REPORTED", pic="register",
         chip="2.86M SIGNED UP"),
    dict(n=15, kicker="ENGLAND \u00b7 SPORT",
         headline="Brentford hold Man City to 1\u20131 draw",
         body="Thiago's 88th-minute goal cancels Haaland penalty.",
         src="Reuters", badge="CONFIRMED", pic="match",
         chip="1\u20131"),
]

# One-liners 16-38. Format: text + source in brackets, kept short on purpose.
# NOTE: the renderer's ALSO loop must use 3 columns x 8 rows (divmod(i, 8)),
# not 3 x 6 — 23 items do not fit 18 slots.
ALSO = [
    (16, "Gunmen kill 50+ in Plateau State, reported Sat", "AFP"),
    (17, "Two Britons freed after 18 years in Dubai jail", "PA"),
    (18, "Houthi missile hits Farasan port pier, no injuries", "AP"),
    (19, "Hezbollah protests, fifth day; 80+ hurt since Tue", "AFP"),
    (20, "Israel asks UN to advance Syria meeting", "Jerusalem Post"),
    (21, "Iran claims five tankers ablaze in Hormuz", "Arab News"),
    (22, "US admiral warns over China's space-weapon test", "Reuters"),
    (23, "Saudi coalition downs missile bound for Riyadh", "Arab News"),
    (24, "Sixers win WBBL final by 1 wicket, 1 ball left", "Cricinfo"),
    (25, "Floods in Ecuador kill 1, leave 3 missing", "AP"),
    (26, "France to halve tourist visas for Russians", "France 24"),
    (27, "Greece tax site offline ~3 hours after cyber-attack", "AFP"),
    (28, "Iran claims it seized a US unmanned vessel", "Haaretz"),
    (29, "Araghchi: US bases are legitimate targets", "Al Jazeera"),
    (30, "Inter fight back for 4\u20134 draw with Frosinone", "Reuters"),
    (31, "Man Utd beat Coventry 3\u20131 after 95-min fan delay", "Reuters"),
    (32, "Kremlin: Europe must clarify Ukraine-talks stance", "TASS"),
    (33, "WHO: Nauru HIV-test rule for Fiji arrivals won't work", "WHO"),
    (34, "Recount confirms Labour keeps Wairarapa by 71", "Reuters"),
    (35, "March over Brooklyn Bridge honours slain chef", "USA Today"),
    (36, "AfD seeks first state premier in Tuesday vote", "Reuters"),
    (37, "Skype co-founder: AI could mean extinction in years", "BBC"),
    (38, "Trump names Waltz as press secretary", "Al Jazeera"),
]

NUMBERS = [
    ("9", "KILLED AT REKO DIQ", "1"),
    ("26", "DEAD, TUNNEL TOLL", "2"),
    ("12", "KILLED IN UKRAINE", "4"),
    ("600,000+", "MI6 EST. RUSSIAN DEAD", "9"),
    ("2.86M", "S. SUDAN REGISTERED", "14"),
    ("3:52.23", "MARCHAND 400M WR", "11"),
]

TIMELINE = [
    ("03:59", "Tianwen-2 samples asteroid"),
    ("04:13", "F-16 friendly-fire claim"),
    ("04:39", "Riyadh missile downed"),
    ("06:59", "Waltz named press secretary"),
    ("07:31", "Gaza floods statement"),
    ("09:59", "Ukraine strikes reported"),
    ("15:51", "Nigeria attacks reported"),
    ("19:17", "Fort Hood execution"),
]

DATE_CHECK = (
    "All 38 stories happened or were first reported on Sat 5 Dec 2026 "
    "(UTC). Left out: Hamas chief killed \u2014 announced 6 Dec \u00b7 "
    "Gambia winner \u2014 declared 6 Dec \u00b7 Australia under-16 ban "
    "\u2014 10 Dec 2025 \u00b7 Jikeng fire began 23:50 Fri 4 Dec (toll "
    "confirmed 5 Dec) \u00b7 F-16 crash \u2014 4 Dec (claim 5 Dec) \u00b7 "
    "Tunisia boat, Bolton, Yoon, US jobs, Platini, NYC chef death "
    "\u2014 4 Dec \u00b7 Sarov blast, Ebola briefing \u2014 3 Dec \u00b7 "
    "UN Lebanon report \u2014 1 Dec \u00b7 Nauru HIV-test order \u2014 "
    "in force 1 Dec."
)

LEGEND = [
    ("OFFICIAL", "an authority's own word"),
    ("CONFIRMED", "two or more outlets"),
    ("REPORTED", "one outlet"),
    ("CLAIM", "one side, unverified"),
]

# Map pins for the 15 pictured stories: (lon, lat, dx, dy) display offset in px.
# Offsets spread the clusters: Beijing x2 (#6/#11), Gulf x3 (#5/#9/#10),
# Ukraine x2 (#4/#13).
PINS = {
    1: (62.6, 28.9, 0, 0),       # Reko Diq, Balochistan
    2: (120.2, 27.3, 0, 0),      # Jikeng tunnel, Fuding, Fujian
    3: (-97.8, 31.1, 0, 0),      # Fort Hood, Texas
    4: (30.5, 50.4, -12, -8),    # Kyiv, Ukraine
    5: (56.5, 26.5, 16, -10),    # Strait of Hormuz (F-16)
    6: (116.4, 39.9, -14, -12),  # Beijing (Tianwen-2 / CNSA)
    7: (-16.6, 13.45, 0, 0),     # Banjul, Gambia
    8: (34.45, 31.5, -14, -10),  # Gaza City
    9: (51.5, 25.3, -16, -12),   # Doha Forum (MI6 chief)
    10: (54.4, 24.5, 0, 14),     # Abu Dhabi (Hadjar pole)
    11: (116.4, 39.9, 14, 10),   # Beijing (swimming worlds)
    12: (-90.0, 35.1, 0, 0),     # Memphis (Menon marathon)
    13: (35.1, 47.5, 12, 8),     # Zaporizhzhia nuclear plant
    14: (31.6, 4.85, 0, 0),      # Juba, South Sudan
    15: (-0.3, 51.49, 0, 0),     # Brentford, London
}
