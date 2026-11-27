# stories.py - the dataset for the one-page world-news image.
# Every story happened or was first reported on Thursday
# 26 November 2026 and was checked against the named wires
# (see research.md for the per-story sourcing and date basis).
# 50 stories total: 16 illustrated leads + a 34-story digest.
# Region counts below are recomputed from this final list.

DATE_LINE = "THURSDAY 26 NOVEMBER 2026"
MASTHEAD = "THE WORLD"
SUBLINE = "50 STORIES \u00b7 7 REGIONS \u00b7 ONE PAGE"
FOOTER = ("Every story on this page happened or was first "
          "reported on Thursday 26 November 2026.")
SOURCES = ("Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC "
           "\u00b7 CNN \u00b7 WSJ \u00b7 Hromadske "
           "\u00b7 wire reports")

REGION_ORDER = ["ASIA", "AMERICAS", "EUROPE", "MIDDLE EAST",
                "AFRICA", "WORLD", "OCEANIA"]
REGION_COUNTS = {"ASIA": 13, "AMERICAS": 9, "EUROPE": 10,
                 "MIDDLE EAST": 6, "AFRICA": 5, "WORLD": 5,
                 "OCEANIA": 2}
REGION_COLORS = {"ASIA": "#D97706", "AMERICAS": "#2E7D4F",
                 "EUROPE": "#3556A8", "MIDDLE EAST": "#8E44AD",
                 "AFRICA": "#B3352B", "WORLD": "#6B6252",
                 "OCEANIA": "#1F8AAD"}

# Lead stories: num, region, topic, headline, summary, source,
# icon, map pin (lon, lat), tag ("" or "CLAIM").
STORIES = [
    {"num": 1, "region": "EUROPE", "topic": "WAR",
     "headline": "Russian Ballistic Missiles Strike Kyiv, "
                 "Wounding Seven",
     "summary": "Russia fired ballistic missiles and 113 drones "
                "at Ukraine overnight; a Kyiv shopping centre "
                "was hit, seven wounded, two died in Kharkiv.",
     "source": "Ukraine Air Force \u00b7 Hromadske",
     "icon": "drone",
     "pin": (30.52, 50.45), "tag": ""},
    {"num": 2, "region": "EUROPE", "topic": "ENERGY",
     "headline": "Drone Fire Seriously Damages Russian "
                 "Oil Refinery",
     "summary": "A drone attack set fire to the Slavyansk ECO "
                "refinery, badly damaging its crude unit and "
                "destroying heavy-product storage, the operator "
                "said.",
     "source": "Reuters", "icon": "bolt",
     "pin": (38.12, 45.26), "tag": ""},
    {"num": 3, "region": "EUROPE", "topic": "WAR",
     "headline": "Kyiv Says Russia Hit Two Grain Ships",
     "summary": "PM Koretskyi said Russia attacked two foreign "
                "cargo ships carrying over 100,000 tonnes of "
                "grain near Odesa; no independent confirmation.",
     "source": "Reuters", "icon": "tanker",
     "pin": (30.72, 46.48), "tag": "CLAIM"},
    {"num": 4, "region": "MIDDLE EAST", "topic": "WAR",
     "headline": "Israeli Strike Kills Nine in Gaza",
     "summary": "Israeli strikes killed at least nine "
                "Palestinians in Deir al-Balah, including Hamas "
                "deputy education minister Khaled Abu Nada, "
                "medics said.",
     "source": "Reuters \u00b7 CNN", "icon": "cross",
     "pin": (34.35, 31.42), "tag": ""},
    {"num": 5, "region": "MIDDLE EAST", "topic": "WAR",
     "headline": "Iranian Drone Kills Two Italian "
                 "Technicians in Kuwait",
     "summary": "Two Italian technicians working for a "
                "Rheinmetall unit were killed in an Iranian "
                "drone attack in Kuwait, Italy's foreign "
                "minister said.",
     "source": "Reuters", "icon": "shield",
     "pin": (47.99, 29.38), "tag": ""},
    {"num": 6, "region": "MIDDLE EAST", "topic": "ENERGY",
     "headline": "Iran Says Two Tankers Hit Mines in Hormuz",
     "summary": "Iran's Revolutionary Guards said two tankers "
                "exploded and caught fire after hitting sea "
                "mines north of Khasab; one carried 2M+ barrels.",
     "source": "Reuters", "icon": "swirl",
     "pin": (56.25, 26.18), "tag": "CLAIM"},
    {"num": 7, "region": "WORLD", "topic": "TRADE",
     "headline": "Trading Partners Reject Trump's New "
                 "Tariff Plan",
     "summary": "China, Japan, Vietnam and Singapore objected "
                "to proposed US tariffs on 14 economies; the EU "
                "rejected them, Brazil denounced an aircraft "
                "duty.",
     "source": "Reuters \u00b7 BBC", "icon": "crate",
     "pin": (-77.04, 38.9), "tag": ""},
    {"num": 8, "region": "EUROPE", "topic": "MARKETS",
     "headline": "Spain's Hern\u00e1ndez de Cos to Lead ECB",
     "summary": "Spanish central banker Pablo Hern\u00e1ndez "
                "de Cos will become the next ECB president, a "
                "well-telegraphed move signalling policy "
                "continuity.",
     "source": "Reuters", "icon": "chart",
     "pin": (8.68, 50.11), "tag": ""},
    {"num": 9, "region": "AFRICA", "topic": "HEALTH",
     "headline": "DR Congo Ebola Cases Pass 12,000",
     "summary": "Confirmed Ebola infections reached 12,021 "
                "with 5,904 deaths in government data published "
                "Thursday; free care opened in 14 Ituri zones.",
     "source": "Reuters \u00b7 PANA", "icon": "virus",
     "pin": (15.31, -4.32), "tag": ""},
    {"num": 10, "region": "AFRICA", "topic": "POLITICS",
     "headline": "Guinea-Bissau Delays Elections to "
                 "November 2028",
     "summary": "Military leaders delayed presidential and "
                "legislative elections by about two years, "
                "saying conditions for the promised transition "
                "were unmet.",
     "source": "Reuters", "icon": "ballot",
     "pin": (-15.6, 11.86), "tag": ""},
    {"num": 11, "region": "ASIA", "topic": "DIPLOMACY",
     "headline": "China, Japan Trade Accusations Over "
                 "Disputed Islands",
     "summary": "Japan's coast guard warned two Chinese ships "
                "away from a fishing boat near the disputed "
                "islands; Beijing lodged a stern protest.",
     "source": "AFP \u00b7 Straits Times", "icon": "summit",
     "pin": (123.48, 25.74), "tag": ""},
    {"num": 12, "region": "ASIA", "topic": "TECH",
     "headline": "JERA in Talks With Anthropic, Meta on "
                 "Data Centres",
     "summary": "Japan's largest power generator has entered "
                "talks with Anthropic, Meta and other US tech "
                "giants to build data centres near Tokyo plants.",
     "source": "Reuters \u00b7 Nikkei", "icon": "chip",
     "pin": (139.69, 35.68), "tag": ""},
    {"num": 13, "region": "ASIA", "topic": "DISASTER",
     "headline": "Thirteen Dead in Flooded Indonesian "
                 "Gold Mine",
     "summary": "Authorities confirmed 13 dead at an illegal "
                "gold mine flooded since Monday, 13 more "
                "trapped 100m down as heavy rain halted the "
                "search.",
     "source": "Reuters \u00b7 AP", "icon": "candle",
     "pin": (106.8, -6.6), "tag": ""},
    {"num": 14, "region": "AMERICAS", "topic": "DISASTER",
     "headline": "Nor'easter Cuts Power to 250,000 on "
                 "Thanksgiving",
     "summary": "A powerful nor'easter battered the US East "
                "Coast on Thanksgiving, cutting power to "
                "250,000+ customers from New Jersey to North "
                "Carolina.",
     "source": "WSJ \u00b7 AP", "icon": "tower",
     "pin": (-74.01, 40.71), "tag": ""},
    {"num": 15, "region": "ASIA", "topic": "POLITICS",
     "headline": "Bangladesh Garment Workers Protest "
                 "Wage Hike",
     "summary": "The minimum wage increase missed garment "
                "worker demands and sparked fresh protests and "
                "clashes with police; unions called it "
                "insufficient.",
     "source": "Reuters \u00b7 Business Standard",
     "icon": "palette",
     "pin": (90.41, 23.81), "tag": ""},
    {"num": 16, "region": "AFRICA", "topic": "JUSTICE",
     "headline": "Kenya Cult Leader Convicted on "
                 "Terrorism Charges",
     "summary": "A Kenyan court convicted cult leader Paul "
                "Mackenzie on terrorism-related charges, "
                "Reuters reported from Mombasa on Thursday.",
     "source": "Reuters", "icon": "gavel",
     "pin": (39.66, -4.05), "tag": ""},
]

DIGEST_HEADER = ("ALSO ON THURSDAY \u2014 34 MORE STORIES "
                 "FROM AROUND THE WORLD")

# Digest stories 17-50: num, region, headline, tag.
DIGEST = [
    {"num": 17, "region": "EUROPE",
     "headline": "UK net migration falls to 77,000, lowest "
                 "since 1997 outside pandemic", "tag": ""},
    {"num": 18, "region": "EUROPE",
     "headline": "Germany arrests two Iraqis over alleged "
                 "Cologne synagogue bomb plot", "tag": ""},
    {"num": 19, "region": "EUROPE",
     "headline": "Romania charges hard-right leader George "
                 "Simion with inciting violence", "tag": ""},
    {"num": 20, "region": "EUROPE",
     "headline": "Serbia sets presidential election for "
                 "December 27", "tag": ""},
    {"num": 21, "region": "EUROPE",
     "headline": "Diesel tanker capsizes off Ibiza, killing "
                 "one crew member", "tag": ""},
    {"num": 22, "region": "MIDDLE EAST",
     "headline": "Iraq closes al-Waleed and Bashta border "
                 "crossings with Syria, Iran", "tag": ""},
    {"num": 23, "region": "MIDDLE EAST",
     "headline": "Saudi-led coalition says Houthis attacked "
                 "Aramco's Jazan refinery", "tag": "CLAIM"},
    {"num": 24, "region": "MIDDLE EAST",
     "headline": "Iran's Araghchi accuses Israel of trying "
                 "to trick US into another war", "tag": ""},
    {"num": 25, "region": "ASIA",
     "headline": "China urges Japan to stop 'stirring up' "
                 "South China Sea disputes", "tag": ""},
    {"num": 26, "region": "ASIA",
     "headline": "Bank of Korea raises base rate 25bp to "
                 "3.25%", "tag": ""},
    {"num": 27, "region": "ASIA",
     "headline": "Hang Seng climbs 1.19% to 22,227 in "
                 "regional market rebound", "tag": ""},
    {"num": 28, "region": "ASIA",
     "headline": "Bangchak shuts Bangkok refinery units "
                 "after fire at Phra Khanong plant", "tag": ""},
    {"num": 29, "region": "ASIA",
     "headline": "FT: Nvidia halts server shipments to four "
                 "Southeast Asian countries", "tag": ""},
    {"num": 30, "region": "ASIA",
     "headline": "Singapore joins Asian economies objecting "
                 "to proposed US tariffs", "tag": ""},
    {"num": 31, "region": "ASIA",
     "headline": "Bangladesh Speaker: Dhaka could approach "
                 "ICJ over Hasina extradition", "tag": ""},
    {"num": 32, "region": "ASIA",
     "headline": "India: Hasina's voluntary return separate "
                 "from extradition request", "tag": ""},
    {"num": 33, "region": "ASIA",
     "headline": "India to give $1.62 billion package to "
                 "flood-hit Nepal", "tag": ""},
    {"num": 34, "region": "AFRICA",
     "headline": "AU welcomes Ethiopia's Sudan talks plan "
                 "after Khartoum's rejection", "tag": ""},
    {"num": 35, "region": "EUROPE",
     "headline": "Ukraine claims record Russian losses: "
                 "55,629 in November's first 25 days",
     "tag": "CLAIM"},
    {"num": 36, "region": "AFRICA",
     "headline": "About 200 West African migrants return "
                 "from Libya on IOM flight", "tag": ""},
    {"num": 37, "region": "AMERICAS",
     "headline": "New York court upholds Mayor Mamdani's "
                 "rent freeze", "tag": ""},
    {"num": 38, "region": "AMERICAS",
     "headline": "Musk promises two SpaceX shares for every "
                 "American child", "tag": ""},
    {"num": 39, "region": "AMERICAS",
     "headline": "US Army detonates lead-based explosives "
                 "stockpile in Iowa", "tag": ""},
    {"num": 40, "region": "AMERICAS",
     "headline": "Altria confirms it is weighing an all-cash "
                 "offer for Imperial Brands", "tag": ""},
    {"num": 41, "region": "AMERICAS",
     "headline": "US, Qatar work on bridge loans to clear "
                 "Venezuela's bank arrears", "tag": ""},
    {"num": 42, "region": "AMERICAS",
     "headline": "Chile Senate approves finance section of "
                 "2027 budget, 14-6", "tag": ""},
    {"num": 43, "region": "AMERICAS",
     "headline": "Brazil withdraws ambassador to Argentina; "
                 "Milei snubbed at inauguration", "tag": ""},
    {"num": 44, "region": "AMERICAS",
     "headline": "Argentina's CGT unions march, plan short "
                 "December stoppages", "tag": ""},
    {"num": 45, "region": "OCEANIA",
     "headline": "NZ group urges politicians to reject "
                 "Australia's online safety model", "tag": ""},
    {"num": 46, "region": "OCEANIA",
     "headline": "ATSB probes Qantas go-around as Air NZ jet "
                 "crossed Sydney runway", "tag": ""},
    {"num": 47, "region": "WORLD",
     "headline": "Bitcoin reclaims $61,000 after sliding "
                 "toward $57,000 a day earlier", "tag": ""},
    {"num": 48, "region": "WORLD",
     "headline": "Gold holds near $3,581 an ounce after "
                 "record low and rebound", "tag": ""},
    {"num": 49, "region": "WORLD",
     "headline": "STOXX 600 rises 1.8% to 636.98 as Wall "
                 "Street shuts for Thanksgiving", "tag": ""},
    {"num": 50, "region": "WORLD",
     "headline": "OPEC+ ministers meet November 29 to decide "
                 "2027 output policy", "tag": ""},
]

DATE_CHECK_TITLE = ("DATE CHECK \u2014 CHECKED & LEFT OUT "
                    "(NOT 26 NOV)")
DATE_CHECK = [
    "Trump unveils tariffs on 14 partners \u2014 25 Nov",
    "Cairo fuel-tanker fire kills 31 \u2014 25 Nov",
    "Macy's postpones Thanksgiving parade \u2014 25 Nov",
    "Champions League Matchday 5 \u2014 played 25 Nov",
    "Bogor mine flooded \u2014 23 Nov (toll update today)",
]
