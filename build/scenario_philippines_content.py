#!/usr/bin/env python3
"""Scenario: the Philippines. ALL page text lives here, verbatim from the draft
copy, so a future scenario needs only a new content file and a new SVG.

Nothing in this file is edited by the layout: the builder renders it as given.
"""

PLACE = "The Philippines"
STATUS = "A scenario, not a project."
TITLE = "Islands that wait for the diesel boat."
EYEBROW = "Scenarios"

# ---------------------------------------------------------------- hero story
# One entry per sentence, so the reader can be shown them one at a time.
STORY = [
    "Picture an evening on a small island in the Philippines.",
    "The coconut trees drop their fronds and shells, the rice mill piles up husk, and the harvested fields are full of straw.",
    "The island's power comes from a diesel plant, and the diesel arrives by boat.",
    "In some places like this one, the power runs for less than half the day.",
    "Fish landed that morning can be lost before it is sold.",
    "When the harvest is done, much of the straw is set on fire.",
]

QUESTION = "This scenario asks one question. What could change if the island's waste became its fuel?"

# ---------------------------------------------------------------- numbers strip
# (figure, line, hotspot anchor)
NUMBERS = [
    ("7,600+", "islands make up the Philippines", "horizon"),
    ("70 areas", "where the power runs less than 12 hours a day", "diesel-plant"),
    ("~70%", "of rice straw is burned in the fields", "rice-fields"),
    ("163 million", "plastic sachets used every day", "village-dump"),
    ("~40%", "of the catch lost after landing, in the communities studied", "harbour"),
]

# ---------------------------------------------------------------- the site
SITE_HEADING = "The type of site"
SITE_TYPE = ("A small island community off the main grid that grows coconut and rice and gets its "
             "power from a diesel plant. The rice mill collects the husk in one place, and the "
             "coconut farms leave shells and husks after every harvest. This is an example type of "
             "site, not a real place or a partner.")
SVG_CAPTION = "Illustrative visualisation"
JENJA_LABEL_NOTE = "Illustrative: what could change, not a result."
JENJA_FUEL = ("Jenja needs fuel that is dry, pelletised and metal-free, with a share of biomass.")

# ---------------------------------------------------------------- imagery
# Two overview images with the same composition (Today / With Jenja) and one
# close-up per place. All WebP under assets/img/philippines/.
PHOTO_DIR = "assets/img/philippines"
OVERVIEW_TODAY = {
    "src": PHOTO_DIR + "/overview-today.webp",
    "alt": ("Illustrative aerial view of a small Philippine island at dusk, with burning rice fields, a rice mill, "
            "coconut trees, a diesel power plant, dark houses, a village dump, a river carrying plastic to the sea "
            "and a fishing harbour."),
}
OVERVIEW_JENJA = {
    "src": PHOTO_DIR + "/overview-jenja.webp",
    "alt": ("The same illustrative island view, with a Jenja unit beside the rice mill, lights on in the houses, "
            "a cold room at the harbour and a sorting spot next to the dump."),
}
# close-up per place anchor (Horizon has none). The same image shows in both views.
CLOSE = {
    "diesel-plant": {"src": PHOTO_DIR + "/diesel.webp",
                     "alt": "Illustrative view of a small diesel power plant with fuel drums and a boat unloading diesel."},
    "houses": {"src": PHOTO_DIR + "/houses.webp",
               "alt": "Illustrative view of island houses at dusk without electric light."},
    "rice-fields": {"src": PHOTO_DIR + "/ricefields.webp",
                    "alt": "Illustrative view of rice straw burning in a harvested field."},
    "rice-mill": {"src": PHOTO_DIR + "/ricemill.webp",
                  "alt": "Illustrative view of a small rice mill with a pile of rice husk."},
    "coconut-grove": {"src": PHOTO_DIR + "/coconut.webp",
                      "alt": "Illustrative view of a coconut grove with fallen fronds, husks and shells."},
    "village-dump": {"src": PHOTO_DIR + "/dump.webp",
                     "alt": "Illustrative view of an open village dump with household waste and plastic sachets."},
    "river-mouth": {"src": PHOTO_DIR + "/river.webp",
                    "alt": "Illustrative view of a river carrying plastic waste to the sea."},
    "harbour": {"src": PHOTO_DIR + "/harbour.webp",
                "alt": "Illustrative view of fish lying in open crates at a small harbour, without ice."},
}
JENJA_UNIT_CLOSE = {
    "src": PHOTO_DIR + "/jenja.webp",
    "alt": ("Illustrative view of a Jenja unit beside a rice mill, with rice husk, coconut shell, bags of sorted "
            "plastic and a pile of char."),
}

# ---------------------------------------------------------------- places
# Each place: anchor, label, icon, panel heading, today text (bullets), and the
# pathways its "With Jenja" text comes from.
PLACES = [
    {
        "anchor": "diesel-plant", "label": "Diesel plant", "icon": "&#9889;",
        "today": [
            "More than 2.8 million Filipinos on islands off the main grid rely on diesel generators that are costly, unreliable and polluting.",
            "Off the main grid there are 217 power plants in 187 areas, and the national power company runs 173 of them. In 70 of the areas it serves, the power runs less than 12 hours a day.",
            "In 2023, it cost the national power company about 26 pesos on average to make one kilowatt hour of electricity in these areas.",
        ],
        "pathways": [1, 3],
    },
    {
        "anchor": "houses", "label": "Houses", "icon": "&#127968;",
        "today": [
            "Nearly three million households, particularly in remote areas, still have no electricity.",
            "Even on the main grid, electricity in the Philippines is among the most expensive in Southeast Asia, close to what people pay in Singapore. The causes include high generation costs, old supply contracts, bottlenecks in the power lines, and a reliance on coal and gas imported from abroad.",
            "The top causes of long power cuts are a shortage of power supply and major storms. In 2021, customers of electric cooperatives lost power 5.7 times on average, for 8.8 hours in total.",
        ],
        "pathways": [1],
    },
    {
        "anchor": "rice-fields", "label": "Rice fields", "icon": "&#127806;",
        "today": [
            "The country produces about 11 million tons of rice straw a year. Farmers burn about 70% of it, even though the Clean Air Act bans open-field burning. Burning straw releases greenhouse gases and adds to a haze that is a serious concern for human health.",
            "Rice straw is burned in the fields on a large scale, but it is a weak fuel. A Philippine study rated rice straw an inferior energy source: it is high in silica, holds little energy and costs a lot to collect. The authors advise leaving it in the field.",
        ],
        "pathways": [4],
    },
    {
        "anchor": "rice-mill", "label": "Rice mill", "icon": "&#127981;",
        "today": [
            "A Philippine study named rice husk and coconut fronds as the two most important farm residues whose energy potential is still underdeveloped. In 2006, it put recoverable rice husk at 1.5 million tons. Rice husk is an ash-rich residue: when it burns, about 10 to 20% of it remains as ash rich in silica.",
        ],
        "pathways": [4, 5],
    },
    {
        "anchor": "coconut-grove", "label": "Coconut grove", "icon": "&#127796;",
        "today": [
            "In 2006, a Philippine study estimated that about 4.5 million tons of coconut fronds could be recovered each year. Coconut trees also produce about 4.1 million tons of husk and 1.8 million tons of shell, though collecting them takes a lot of labour.",
        ],
        "pathways": [4],
    },
    {
        "anchor": "village-dump", "label": "Village dump", "icon": "&#128465;",
        "today": [
            "In 2016, the Philippines produced about 40,087 tons of household waste a day, roughly 14.6 million tons a year.",
            "About 52% of the waste thrown away is biodegradable, 28% is recyclable (plastic packaging, metal and glass), 18% is residual and 2% is special waste.",
            "Open dumping is still the general practice. In 2016, 403 open dumpsites were still in use.",
            "Filipinos use about 163 million plastic sachets every day. In Metro Manila, junkshops do not accept sachets.",
        ],
        "pathways": [4],
    },
    {
        "anchor": "river-mouth", "label": "River mouth and sea", "icon": "&#127754;",
        "today": [
            "The country produces an estimated 2.7 million tons of plastic waste a year, and an estimated 20% of it ends up in the ocean. Only 28% of key plastic types were recycled in 2019.",
            "One study estimated that Philippine rivers carry more than 350,000 tonnes of plastic into the sea each year, and found the Pasig in Manila to be the most polluting river of all.",
        ],
        "pathways": [4],
    },
    {
        "anchor": "harbour", "label": "Harbour", "icon": "&#9875;",
        "today": [
            "In coastal communities along the San Bernardino Strait and the Samar bays, about 40% of the catch was lost on average after landing, because of poor handling, storage and infrastructure.",
        ],
        "pathways": [2],
    },
    {
        "anchor": "horizon", "label": "Horizon", "icon": "&#128506;",
        "today": [
            "The Philippines is made up of more than 7,600 islands.",
        ],
        "pathways": [],
        "same_in_both_views": True,
    },
]

# ---------------------------------------------------------------- pathways
# n, tab label, today, with jenja, what decides it, how strong the case is,
# the strength label, and the page the tab links to.
PATHWAYS = [
    {
        "n": 1, "tab": "Local energy where reliable supply is missing",
        "today": "The power comes from diesel, and in some areas it runs for less than half the day. Frequent cuts hold back tourism, fishing, health services and local businesses.",
        "with_jenja": "Jenja is designed to turn dried, pelletised residue, such as rice husk and coconut shell, into a gas that can be used for power and heat. Power made from the island's own farm waste could add hours of supply that do not depend on the diesel boat.",
        "decides": "Whether the site adds a power unit to run on the gas. Whether enough husk and coconut residue is available all year, including between harvests. Who runs and maintains the unit. Whether its power costs less than the diesel it replaces.",
        "strength": "The need is well documented. There is no Jenja unit at a site yet, so its power output is not known.",
        "strength_label": "The need: well documented &middot; Jenja's part: not yet shown",
        "link": "pathway-energy-access.html",
    },
    {
        "n": 2, "tab": "Heat can become more than heat",
        "today": "Fishing communities lose much of their catch after landing, about 40% on average in the communities studied.",
        "with_jenja": "Heat from the gas could run cooling for the catch or drying for the harvest.",
        "decides": "Whether a cold room or dryer sits close to the unit. Whether heat is available when the boats come in.",
        "strength": "The loss figure comes from one region. Using process heat for cooling and drying is a published route, but it has not yet been shown with Jenja.",
        "strength_label": "The need: shown in one region &middot; Jenja's part: not yet shown",
        "link": "pathway-heat-use.html",
    },
    {
        "n": 3, "tab": "Replace fossil energy",
        "today": "Island power depends on diesel shipped in, so its cost follows the price of imported fuel.",
        "with_jenja": "Each hour of power from local residue could be an hour of diesel not burned. The comparison is the island's diesel plant.",
        "decides": "How much diesel is actually replaced. The energy used to dry and pelletise the residue. How Jenja compares with systems that combine solar panels and batteries with diesel, which studies show can be a suitable alternative on island grids.",
        "strength": "The diesel comparison is clear and well documented. How much diesel could be saved is not known.",
        "strength_label": "The comparison: well documented &middot; The saving: not yet known",
        "link": "pathway-fossil-fuel.html",
    },
    {
        "n": 4, "tab": "Change what happens to difficult waste",
        "today": "Most rice straw is burned in the open, despite the ban. Rice husk and coconut residues are among the most important farm residues whose energy potential is still underdeveloped. Open dumping is still the general practice for household waste.",
        "with_jenja": "Dried and pelletised, rice husk and coconut shell and husk could become fuel instead of being burned or dumped. Jenja needs fuel that is dry, pelletised and metal-free, with a share of biomass. Plastic that cannot be recycled could only be added as a small share of a blend with biomass, once it is sorted, clean and free of metal. Jenja cannot clean up plastic that is already in rivers or the sea, and it cannot take plastic on its own. Food and garden waste would have to be dried and pelletised first.",
        "decides": "What would happen to each residue otherwise. If the husk or shell is already used for something, the gain is smaller. Whether pelletising costs a price the community can carry. Whether non-recyclable plastic can be sorted and cleaned locally. Local permits.",
        "strength": "The burning and dumping are well documented. Rice husk, coconut residues and plastic blends have not yet been shown to work as Jenja fuel.",
        "strength_label": "The problem: well documented &middot; Jenja's part: not yet shown",
        "link": "pathway-waste.html",
    },
    {
        "n": 5, "tab": "Carbon could leave the process as char",
        "today": "When farm residue burns or rots, its carbon goes back into the air.",
        "with_jenja": "Jenja is designed to leave part of the carbon in a carbon-rich ash, also called char. If that char went back onto the fields, it could keep some carbon out of the air.",
        "decides": "Rice husk is an ash-rich residue: when it burns, about 10 to 20% of it remains as ash rich in silica. Pathway 5 explains why ash-rich residues are the harder case. The char's quality and whether it meets biochar standards also decide it.",
        "strength": "This is the earliest of the five pathways. The char from these residues has not been tested yet.",
        "strength_label": "The earliest of the five pathways &middot; The char: not yet tested",
        "link": "pathway-char.html",
    },
]

# Pathway 5 Today carries the two existing pathway 5 markers, after this sentence.
P5_TODAY_MARKED = "When their residue rots or burns, that carbon goes back."

# ---------------------------------------------------------------- cards
CARDS = [
    {"name": "Rice husk", "verdict": "Could be fuel.",
     "body": "Dried and pelletised, rice husk could become fuel instead of being burned or dumped.",
     "note": "Not yet shown with Jenja."},
    {"name": "Coconut shell and husk", "verdict": "Could be fuel.",
     "body": "Dried and pelletised, coconut shell and husk could become fuel instead of being burned or dumped.",
     "note": "Not yet shown with Jenja."},
    {"name": "Rice straw", "verdict": "Possible, but a weak fuel.",
     "body": "A Philippine study rated rice straw an inferior energy source and advises leaving it in the field.",
     "note": "Not yet shown with Jenja."},
    {"name": "Plastic that can't be recycled", "verdict": "Only as part of a blend.",
     "body": "It could only be added as a small share of a blend with biomass, once it is sorted, clean and free of metal.",
     "note": "Not yet shown with Jenja."},
    {"name": "Plastic from rivers or the sea", "verdict": "Not as it is.",
     "body": "Jenja cannot clean up plastic that is already in rivers or the sea, and it cannot take plastic on its own.",
     "note": "Not yet shown with Jenja."},
    {"name": "Food scraps", "verdict": "Not as it is.",
     "body": "Food and garden waste would have to be dried and pelletised first.",
     "note": "Not yet shown with Jenja."},
]

# ---------------------------------------------------------------- open questions
UNKNOWNS = [
    "How much power and heat a Jenja unit could deliver on a real island site.",
    "Whether rice husk and coconut shell and husk work as Jenja fuel once they are pelletised.",
    "How much non-recyclable plastic could be blended in, and which types.",
    "What drying, pelletising and sorting would cost locally.",
    "How Jenja compares on cost with systems that combine solar panels, batteries and diesel.",
    "Whether the char from these residues could stay in the soil.",
]

# ---------------------------------------------------------------- sources
# n, citation as it will read in the Evidence Centre, the quote the marker relies
# on, the URL, and the type.
SOURCES = [
    {"n": 1,
     "apa": "Inquirer. (2019, October 18). <em>More islands? NAMRIA says the Philippines may have over 7,600</em>. Inquirer.net. https://newsinfo.inquirer.net/?p=1179120",
     "url": "https://newsinfo.inquirer.net/?p=1179120",
     "shows": "\"making the total number of islands in the archipelago to over 7,600\"",
     "type": "Independent: institutional"},
    {"n": 2,
     "apa": "National Power Corporation. (2025). <em>Missionary Electrification Plan 2025-2029</em>. https://www.napocor.gov.ph/wp-content/uploads/Operations/NPC_Missionary_Electrification_Plan_2025-2029.pdf",
     "url": "https://www.napocor.gov.ph/wp-content/uploads/Operations/NPC_Missionary_Electrification_Plan_2025-2029.pdf",
     "shows": "\"the total number of power plants... in the missionary area is 217 power plants in 187 areas... NPC operates most of the power plants... totaling 173 power plants\"; \"70 power plants in 70 areas operate less than 12 hours per day\" (as of Dec 2024); \"In 2023, the average TCGR of NPC was PhP26.2368/kWh.\"",
     "type": "Independent: institutional"},
    {"n": 3,
     "apa": "GMA News. (2025, July 31). <em>DOE: Almost 3 million homes yet to be electrified</em>. https://www.gmanetwork.com/news/money/economy/954432/doe-almost-3-million-homes-yet-to-be-electrified/story",
     "url": "https://www.gmanetwork.com/news/money/economy/954432/doe-almost-3-million-homes-yet-to-be-electrified/story",
     "shows": "\"nearly three million households, particularly in remote areas, have yet to have electricity\"",
     "type": "Independent: institutional"},
    {"n": 4,
     "apa": "Villar, A. (2026). <em>Policy memo: Improving electricity access, reliability and affordability in off-grid islands</em>. Yale Clean Energy Forum. https://cleanenergyforum.yale.edu/2026/01/28/policy-memo-improving-electricity-access-reliability-and-affordability-in-off-grid",
     "url": "https://cleanenergyforum.yale.edu/2026/01/28/policy-memo-improving-electricity-access-reliability-and-affordability-in-off-grid",
     "shows": "\"Over 2.8 million Filipinos in off-grid islands still rely on costly, unreliable, and polluting diesel generation\"; \"frequent outages that undermine tourism, fisheries, health services, and local businesses.\"",
     "type": "Independent: institutional"},
    {"n": 5,
     "apa": "GMA News. (2026, August 6). <em>World Bank flags PH's highest electricity rates in ASEAN</em>. https://www.gmanetwork.com/news/money/economy/997619/world-bank-flags-ph-s-highest-electricity-rates-in-asean/story/",
     "url": "https://www.gmanetwork.com/news/money/economy/997619/world-bank-flags-ph-s-highest-electricity-rates-in-asean/story/",
     "shows": "\"among the highest in... ASEAN\"; \"about $0.21 per kilowatt-hour... just slightly under Singapore's rate of $0.23\"; \"high generation costs, legacy supply arrangements, and ongoing transmission bottlenecks.\"",
     "type": "Independent: institutional"},
    {"n": 6,
     "apa": "GMA News. (2026, August 9). <em>Explainer: Why is electricity expensive in the Philippines?</em> https://www.gmanetwork.com/news/money/economy/997870/explainer-why-is-electricity-expensive-in-the-philippines/story/",
     "url": "https://www.gmanetwork.com/news/money/economy/997870/explainer-why-is-electricity-expensive-in-the-philippines/story/",
     "shows": "\"the dependence on coal and natural gas, which are imported from abroad.\"",
     "type": "Independent: institutional"},
    {"n": 7,
     "apa": "Francisco, K. A. (2022). <em>Electricity supply interruptions in the Philippines: Characteristics, trends, causes</em> (PIDS Discussion Paper 2022-48). Philippine Institute for Development Studies. https://pidswebs.pids.gov.ph/CDN/document/pidsdps2248.pdf",
     "url": "https://pidswebs.pids.gov.ph/CDN/document/pidsdps2248.pdf",
     "shows": "\"around 5.7 power interruptions a year, translating to a total of 8.8 hours of no electricity\"; \"The top three causes of long power interruptions are (1) insufficient power supply, (2) major storm disaster...\"",
     "type": "Independent: peer-reviewed"},
    {"n": 8,
     "apa": "International Rice Research Institute. (2018, December 21). <em>Stepping up efforts to make the most out of rice straw in the Philippines</em>. Rice Today. https://ricetoday.irri.org/stepping-up-efforts-to-make-the-most-out-of-rice-straw-in-the-philippines/?amp=1",
     "url": "https://ricetoday.irri.org/stepping-up-efforts-to-make-the-most-out-of-rice-straw-in-the-philippines/?amp=1",
     "shows": "\"about 11 million tons of rice straw\"; \"Farmers in the Philippines burn about 70% of the rice straw\"; the Clean Air Act \"prohibits open-field burning, including that of rice straw.\"",
     "type": "Independent: institutional"},
    {"n": 9,
     "apa": "Allen, J., Pascual, K. S., Romasanta, R. R., Trinh, M. V., Van Hung, N., Sander, B. O., & Chivenge, P. (2020). Rice straw management and its effects on greenhouse gas emissions. In <em>Sustainable Rice Straw Management</em> (pp. 11-28). Springer. https://doi.org/10.1007/978-3-030-32373-8_9",
     "url": "https://doi.org/10.1007/978-3-030-32373-8_9",
     "shows": "\"Burning also emits GHGs CO2, CH4, and N2O\"; the haze it forms is \"a cause of severe human health concern.\"",
     "type": "Independent: peer-reviewed"},
    {"n": 10,
     "apa": "Senate of the Philippines, Senate Economic Planning Office. (2017, November). <em>Philippine solid wastes at a glance</em> (SEPO Policy Brief). https://legacy.senate.gov.ph/publications/SEPO/AAG_Philippine%20Solid%20Wastes_Nov2017.pdf",
     "url": "https://legacy.senate.gov.ph/publications/SEPO/AAG_Philippine%20Solid%20Wastes_Nov2017.pdf",
     "shows": "\"40,087.45 tons in 2016\" (per day); \"disposed waste is dominated by biodegradable waste with 52 percent... recyclable waste which accounts for 28 percent and residuals at 18 percent\"; \"Open dumping remains the general practice\"; \"403 open dumpsites.\"",
     "type": "Independent: institutional"},
    {"n": 11,
     "apa": "Mendoza, T. C., & Samson, R. (2006). Renewable biomass fuel as \"green power\" alternative for Philippine agriculture. <em>Philippine Journal of Crop Science, 31</em>(1), 11-28. https://www.ukdr.uplb.edu.ph/journal-articles/4205",
     "url": "https://www.ukdr.uplb.edu.ph/journal-articles/4205",
     "shows": "\"About 4.5 M tonnes of coconut fronds, 1.5 M tonnes of rice hull... are recoverable.\"; the paper rates rice straw an inferior resource and names rice hulls and coconut fronds as the two most important but underdeveloped biomass resources.",
     "type": "Independent: peer-reviewed"},
    {"n": 12,
     "apa": "World Bank. (2021). <em>Market study for Philippines plastics circularity: Opportunities and barriers</em>. https://www.worldbank.org/en/country/philippines/publication/market-study-for-philippines-plastics-circularity-opportunities-and-barriers-report-landing-page",
     "url": "https://www.worldbank.org/en/country/philippines/publication/market-study-for-philippines-plastics-circularity-opportunities-and-barriers-report-landing-page",
     "shows": "\"2.7 million tons of plastic waste\"; \"an estimated 20 percent ends up in the ocean\"; \"recycled just 28% of key plastic resins in 2019\"; \"163 million pieces of sachets every day.\"",
     "type": "Independent: institutional"},
    {"n": 13,
     "apa": "World Bank. (2022). <em>Assessment of municipal solid waste management in Metro Manila</em>. https://documents1.worldbank.org/curated/en/099125007222250938/pdf/P170994059e8e308c0a3ec02e0c4f57778b.pdf",
     "url": "https://documents1.worldbank.org/curated/en/099125007222250938/pdf/P170994059e8e308c0a3ec02e0c4f57778b.pdf",
     "shows": "junkshops do not accept \"straws, styrofoam, sachets and other single use plastics.\"",
     "type": "Independent: institutional"},
    {"n": 14,
     "apa": "Meijer, L. J. J., van Emmerik, T., van der Ent, R., Schmidt, C., & Lebreton, L. (2021). More than 1000 rivers account for 80% of global riverine plastic emissions into the ocean. <em>Science Advances, 7</em>(18), eaaz5803. https://doi.org/10.1126/sciadv.aaz5803",
     "url": "https://doi.org/10.1126/sciadv.aaz5803",
     "shows": "\"the Philippines with 4820 rivers emitting 356,371 MT year-1\"; \"the Pasig in the Philippines is now the most polluting river.\"",
     "type": "Independent: peer-reviewed"},
    {"n": 15,
     "apa": "Oceana Philippines. (2025). <em>Assessment of post-harvest fish losses and fish consumption in coastal communities along San Bernardino Strait and Samar Bays channels</em>. https://ph.oceana.org/reports/assessment-of-post-harvest-fish-losses-and-fish-consumption-in-coastal-communities-along-san-bernardino-strait-and-samar-bays-channels/",
     "url": "https://ph.oceana.org/reports/assessment-of-post-harvest-fish-losses-and-fish-consumption-in-coastal-communities-along-san-bernardino-strait-and-samar-bays-channels/",
     "shows": "\"post-harvest losses averaging 40% of the catch\"; \"inadequate handling, storage, and infrastructure.\"",
     "type": "Independent: institutional"},
    {"n": 16,
     "apa": "Ocon, J. D., & Bertheau, P. (2019). Energy transition from diesel-based to solar photovoltaics-battery-diesel hybrid system-based island grids in the Philippines. <em>Journal of Sustainable Development of Energy, Water and Environment Systems, 7</em>(1), 139-154. https://doi.org/10.13044/j.sdewes.d6.0230",
     "url": "https://doi.org/10.13044/j.sdewes.d6.0230",
     "shows": "\"renewable energy-based hybrid systems could be suitable alternative to diesel power plants in island grids\"; \"less dependence on imported diesel prices.\"",
     "type": "Independent: peer-reviewed"},
    {"n": 17,
     "apa": "Dbouk, A., Brown, R. C., & Gharib, A. (2019). Characterization of rice husk and rice straw ashes. <em>Applied Sciences, 9</em>(6), 1083. https://doi.org/10.3390/app9061083",
     "url": "https://doi.org/10.3390/app9061083",
     "shows": "\"After combustion of RH and RS, approx. 10-20 wt % of the initial fuel remains as ash rich in silica.\"",
     "type": "Independent: peer-reviewed"},
]
