"""Writes spec/datasets.json for Marrigold Hotels (fictional). Run after make_company.py:
    python research/make_datasets.py
Static reference tables (owners, hotels, suppliers, hotel_month, inbox_messages) are computed here so the planted
stories are exact; operational tables (guest cases, events, audits, inspections, incidents, claims) use expr columns.
"""
import calendar
import json
import random
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
OUT = WS / "spec" / "datasets.json"
COMPANY = json.loads((WS / "spec" / "company.json").read_text(encoding="utf-8"))
PEOPLE = {p["id"]: p for p in COMPANY["people"]}
DOMAIN = COMPANY["domain"]
AS_OF = COMPANY["as_of"]
J = json.dumps


def col(name, gen, **kw):
    return {"name": name, "gen": gen, **kw}


def ex(name, expr, **kw):
    return {"name": name, "gen": "expr", "expr": expr, **kw}


def HL(field, key="hotel_id"):
    """expr: look up a field of the hotel whose id is in column `key`"""
    return f"next(h['{field}'] for h in tables['hotels'] if h['hotel_id'] == {key})"


def mail(name, domain=DOMAIN):
    import unicodedata
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return s.replace("'", "").replace(" ", ".") + "@" + domain


# ================================================================ owners
OWNERS = [
    # id, name, type, country, city, contact, role, domain, relationship manager, rag, notes
    ("OWN01", "Thamesgate Hotel Properties plc", "Listed hotel REIT", "UK", "London", "Jonathan Pell", "Head of Asset Management", "thamesgate-hp.co.uk", "P013", "Green",
     "Owns Bankside and The Wharton; landlord of Marrigold Suites Canary Wharf (leased). Reads every line of the Bankside owner report."),
    ("OWN02", "Caledon Leisure Holdings Ltd", "Family office", "UK", "Edinburgh", "Alison Kerr", "Director of Hotel Assets", "caledonleisure.co.uk", "P013", "Amber",
     "Pressing on GOP at Edinburgh Haymarket and on the timing of the 2027 bedroom refurbishment; wants the refurbishment after the August festivals."),
    ("OWN03", "Liffey Hospitality Partners DAC", "Irish investment fund", "Ireland", "Dublin", "Conor Hegarty", "Managing Partner", "liffeyhp.ie", "P013", "Green",
     "Very happy with Dublin Docklands (ahead of budget). Reports in euros."),
    ("OWN04", "Airside Hotel Investors LLP", "Infrastructure fund", "UK", "London", "Sunita Rao", "Portfolio Director", "airside-hi.co.uk", "P013", "Green",
     "Owns the three airport hotels. Interested in a fourth airport site."),
    ("OWN05", "Northpoint Real Estate Fund II LP", "Private equity fund", "UK", "Manchester", "Greg Lawson", "Investment Director", "northpoint-re.co.uk", "P013", "Red",
     "Unhappy with Leeds City since the housekeeping outsourcing; has asked for a recovery plan and has mentioned the performance test. Fund exit planned 2028."),
    ("OWN06", "Midland Heritage Estates Ltd", "Family-owned property company", "UK", "Birmingham", "Elizabeth Arkwright", "Managing Director", "midlandheritage.co.uk", "P013", "Amber",
     "Concerned about the food hygiene rating of 3 at Calendula Birmingham Jewellery Quarter and the local press coverage."),
    ("OWN07", "Severn Crossing Hotels Ltd", "Franchisee operator", "UK", "Bristol", "Owain Rees", "Managing Director", "severncrossinghotels.co.uk", "P031", "Amber",
     "Franchisee of Bristol and Cardiff. Bristol PIP (bedroom soft furnishings, bathrooms) is 9 months overdue; Bristol franchise expires 31/12/2027."),
    ("OWN08", "Pennine Hospitality Group Ltd", "Franchisee operator", "UK", "Harrogate", "Diane Merrick", "Chief Executive", "penninehospitality.co.uk", "P031", "Red",
     "Franchisee of Bloom Sheffield, Nottingham and Blackpool. Bloom Blackpool has failed the RevPAR index performance test for two years and its PIP is incomplete."),
    ("OWN09", "Westshore Hotels Ltd", "Franchisee operator", "Ireland", "Galway", "Ronan Gilmartin", "Managing Director", "westshorehotels.ie", "P031", "Green",
     "Franchisee of Calendula Cork City and Bloom Galway. Interested in a third Bloom in Limerick."),
    ("OWN10", "Highland Gateway Hotels Ltd", "Franchisee (owner-operator)", "UK", "Inverness", "Kirsteen Munro", "Owner-Director", "highlandgateway.co.uk", "P031", "Green",
     "Converted their independent hotel to Bloom Inverness in March 2025."),
    ("OWN11", "Lagan Quay Developments Ltd", "Developer and investor", "UK", "Belfast", "Adrian McKee", "Finance Director", "laganquay.co.uk", "P013", "Green",
     "Owns Marrigold Belfast Lagan. Querying the lift replacement capex request."),
    ("OWN12", "Aldermoor Hotel Company Ltd", "Family-owned", "UK", "Bath", "Henrietta Fitch", "Chair", "aldermoorhotel.co.uk", "P013", "Green",
     "Third-generation family owner of The Aldermoor; very involved in spa and restaurant decisions."),
    ("OWN13", "Granta Property Investments Ltd", "Franchisee and investor", "UK", "Cambridge", "Simon Adeleke", "Operations Director", "grantaproperty.co.uk", "P031", "Amber",
     "Franchisee of Calendula Cambridge Station and Calendula Oxford Botley. Oxford franchise renewal under negotiation (expires 30/06/2027)."),
    ("OWN14", "Solent Leisure Ltd", "Franchisee operator", "UK", "Southampton", "Lisa Barnard", "Director", "solentleisure.co.uk", "P031", "Green",
     "Newest franchisee (Bloom Southampton, 2024)."),
    ("OWN15", "Merchant City Hotel Ltd", "Franchisee operator", "UK", "Glasgow", "Stuart Galbraith", "Managing Director", "merchantcityhotel.co.uk", "P031", "Amber",
     "Franchisee of Calendula Glasgow Merchant City, where a guest had an allergic reaction in October 2026."),
    ("OWN16", "Kennet Valley Hotels Ltd", "Private investor", "UK", "Reading", "Naomi Fairbairn", "Asset Manager", "kennetvalleyhotels.co.uk", "P013", "Green",
     "Owns Calendula London King's Cross and Marrigold Suites Reading."),
]
owners = {
    "name": "owners", "title": "Hotel Owners & Franchisees", "department": "owners", "system": "Quillmark Finance (owner accounting)",
    "description": "Every company that owns a Marrigold-managed hotel, leases one to Marrigold, or operates one under a franchise, with the main contact and the Marrigold relationship manager.",
    "columns": ["owner_id", "owner_name", "owner_type", "country", "hq_city", "primary_contact", "contact_role", "contact_email",
                "relationship_manager_id", "relationship_manager", "relationship_rag", "notes"],
    "data": [[o[0], o[1], o[2], o[3], o[4], o[5], o[6], mail(o[5], o[7]), o[8], PEOPLE[o[8]]["name"], o[9], o[10]] for o in OWNERS],
}
OWNER_NAME = {o[0]: o[1] for o in OWNERS}
OWNER_DOMAIN = {o[0]: o[7] for o in OWNERS}

# ================================================================ hotels
# id, name, brand, city, region, country, address, postcode, model, owner, rooms, sqm, capacity, outlets, spa, opened,
# renovated, gm, area director, season, base_occ, base_adr(GBP), rgi_base, agreement start, expiry, pip
H = [
    ("MGH01", "Marrigold London Bankside", "Marrigold Hotels", "London", "London", "UK", "60 Holland Street", "SE1 9JF", "Managed", "OWN01", 420, 2400, 900, 3, False, 1989, 2019, "P017", "P016", "london", .85, 215, 106, "2012-06-01", "2037-05-31", "None outstanding"),
    ("MGH02", "The Wharton London", "Goldleaf Collection", "London", "London", "UK", "14 Wharton Street", "WC2E 7LT", "Managed", "OWN01", 186, 420, 160, 3, True, 2016, 2016, "P018", "P016", "london", .82, 395, 104, "2016-03-01", "2041-02-28", "None outstanding"),
    ("MGH03", "Marrigold London Heathrow", "Marrigold Hotels", "London", "London", "UK", "Bath Road, Harlington", "UB3 5AP", "Managed", "OWN04", 480, 1500, 600, 3, False, 1996, 2018, "Andrew Kettering", "P016", "airport", .87, 132, 108, "2014-01-01", "2034-12-31", "None outstanding"),
    ("MGH04", "Calendula London King's Cross", "Calendula by Marrigold", "London", "London", "UK", "31 Caledonian Road", "N1 9DT", "Managed", "OWN16", 214, 180, 60, 1, False, 2014, 2023, "Priya Nair", "P016", "london", .86, 168, 103, "2014-05-01", "2034-04-30", "None outstanding"),
    ("MGH05", "Marrigold Suites Canary Wharf", "Marrigold Suites", "London", "London", "UK", "22 Mastmaker Road", "E14 9UB", "Leased", "OWN01", 160, 60, 20, 1, False, 2018, 2018, "Tom Ashworth", "P016", "london", .87, 178, 105, "2018-01-15", "2043-01-14", "None outstanding"),
    ("MGH06", "Marrigold Manchester Piccadilly", "Marrigold Hotels", "Manchester", "North of England", "UK", "4 Portland Street", "M1 3LA", "Managed", "OWN05", 310, 1300, 550, 2, False, 1993, 2021, "P019", "P015", "city", .80, 138, 104, "2015-09-01", "2035-08-31", "None outstanding"),
    ("MGH07", "Calendula Manchester Airport", "Calendula by Marrigold", "Manchester", "North of England", "UK", "Outwood Lane, Ringway", "M90 4HL", "Managed", "OWN04", 230, 220, 80, 1, False, 2004, 2019, "Shona Pearce", "P015", "airport", .84, 98, 106, "2014-01-01", "2034-12-31", "None outstanding"),
    ("MGH08", "Marrigold Birmingham Brindleyplace", "Marrigold Hotels", "Birmingham", "Midlands", "UK", "9 Brunswick Street", "B1 2JB", "Managed", "OWN06", 240, 900, 400, 2, False, 1999, 2017, "Neil Chaudhry", "P016", "city", .77, 122, 101, "2013-04-01", "2033-03-31", "In progress (public areas, due 03/2027)"),
    ("MGH09", "Calendula Birmingham Jewellery Quarter", "Calendula by Marrigold", "Birmingham", "Midlands", "UK", "52 Vyse Street", "B18 6HF", "Managed", "OWN06", 168, 140, 50, 1, False, 2004, 2020, "Harpreet Sandhu", "P016", "city", .78, 96, 102, "2013-04-01", "2033-03-31", "None outstanding"),
    ("MGH10", "Marrigold Leeds City", "Marrigold Hotels", "Leeds", "North of England", "UK", "18 Wellington Place", "LS1 4AP", "Managed", "OWN05", 220, 700, 300, 2, False, 2001, 2016, "P022", "P015", "city", .78, 118, 103, "2015-09-01", "2035-08-31", "Agreed (bedrooms, 2027)"),
    ("MGH11", "Calendula Liverpool Waterfront", "Calendula by Marrigold", "Liverpool", "North of England", "UK", "7 Strand Street", "L1 8LT", "Managed", "OWN05", 176, 160, 60, 1, False, 2011, 2022, "Declan Foley", "P015", "city", .80, 104, 105, "2015-09-01", "2035-08-31", "None outstanding"),
    ("MGH12", "Marrigold Edinburgh Haymarket", "Marrigold Hotels", "Edinburgh", "Scotland", "UK", "21 Morrison Street", "EH3 8DN", "Managed", "OWN02", 260, 800, 320, 2, True, 1995, 2015, "P020", "P015", "edinburgh", .82, 172, 102, "2010-02-01", "2030-01-31", "Agreed (bedrooms, from 10/2027)"),
    ("MGH13", "Marrigold Glasgow Clyde", "Marrigold Hotels", "Glasgow", "Scotland", "UK", "40 Lancefield Quay", "G3 8HA", "Managed", "OWN02", 285, 1100, 500, 2, True, 1997, 2018, "Fraser Docherty", "P015", "city", .79, 128, 104, "2010-02-01", "2030-01-31", "None outstanding"),
    ("MGH14", "Glenmorran Castle", "Goldleaf Collection", "Perthshire", "Scotland", "UK", "Glenmorran, near Aberfeldy", "PH15 2LB", "Managed", "OWN02", 92, 350, 140, 2, True, 2017, 2017, "Isla Cameron", "P015", "leisure", .70, 310, 107, "2017-04-01", "2042-03-31", "None outstanding"),
    ("MGH15", "Calendula Glasgow Merchant City", "Calendula by Marrigold", "Glasgow", "Scotland", "UK", "88 Ingram Street", "G1 1EX", "Franchised", "OWN15", 152, 120, 40, 1, False, 2012, 2019, "Ewan MacLeod", "P015", "city", .80, 99, 101, "2012-10-01", "2032-09-30", "None outstanding"),
    ("MGH16", "Calendula Aberdeen Airport", "Calendula by Marrigold", "Aberdeen", "Scotland", "UK", "Argyll Road, Dyce", "AB21 0AF", "Managed", "OWN04", 128, 140, 50, 1, False, 2008, 2018, "Lorna Stewart", "P015", "airport", .70, 89, 99, "2014-01-01", "2034-12-31", "None outstanding"),
    ("MGH17", "Bloom Inverness", "Bloom by Marrigold", "Inverness", "Scotland", "UK", "3 Academy Street", "IV1 1LX", "Franchised", "OWN10", 96, 40, 12, 1, False, 2025, 2025, "Calum Mackenzie", "P015", "leisure", .74, 92, 102, "2025-03-01", "2040-02-28", "Completed 02/2025"),
    ("MGH18", "Marrigold Dublin Docklands", "Marrigold Hotels", "Dublin", "Ireland", "Ireland", "12 North Wall Quay, Dublin 1", "D01 T8Y2", "Managed", "OWN03", 268, 1000, 450, 3, True, 1998, 2020, "P021", "P015", "city", .86, 205, 112, "2011-07-01", "2036-06-30", "None outstanding"),
    ("MGH19", "Kilbride Abbey", "Goldleaf Collection", "Co. Wicklow", "Ireland", "Ireland", "Kilbride, Co. Wicklow", "A98 K2C4", "Managed", "OWN03", 104, 450, 200, 2, True, 2018, 2018, "Orla Brennan", "P015", "leisure", .69, 255, 105, "2018-05-01", "2043-04-30", "None outstanding"),
    ("MGH20", "Calendula Cork City", "Calendula by Marrigold", "Cork", "Ireland", "Ireland", "9 Lapp's Quay", "T12 RX2F", "Franchised", "OWN09", 145, 130, 50, 1, False, 2013, 2021, "Niamh Kelleher", "P015", "city", .79, 128, 104, "2013-06-01", "2033-05-31", "None outstanding"),
    ("MGH21", "Bloom Galway", "Bloom by Marrigold", "Galway", "Ireland", "Ireland", "Forster Street", "H91 E2W7", "Franchised", "OWN09", 102, 40, 15, 1, False, 2023, 2023, "Sean Fahy", "P015", "leisure", .76, 108, 103, "2023-04-01", "2038-03-31", "Completed 03/2023"),
    ("MGH22", "Marrigold Belfast Lagan", "Marrigold Hotels", "Belfast", "Northern Ireland", "UK", "2 Lanyon Quay", "BT1 3LG", "Managed", "OWN11", 196, 750, 350, 2, False, 2009, 2022, "Gemma Quinn", "P015", "city", .78, 120, 104, "2009-03-01", "2029-02-28", "In progress (lift replacement)"),
    ("MGH23", "Marrigold Bristol Harbourside", "Marrigold Hotels", "Bristol", "South, Wales & East", "UK", "15 Anchor Road", "BS1 5TT", "Franchised", "OWN07", 205, 600, 250, 2, False, 2002, 2014, "Paul Hendry", "P016", "city", .79, 126, 100, "2012-01-01", "2027-12-31", "Overdue (bedrooms & bathrooms, due 02/2026)"),
    ("MGH24", "Marrigold Cardiff Bay", "Marrigold Hotels", "Cardiff", "South, Wales & East", "UK", "Schooner Way, Atlantic Wharf", "CF10 4RT", "Franchised", "OWN07", 182, 550, 220, 2, True, 2006, 2019, "Carys Jenkins", "P016", "city", .75, 112, 101, "2006-05-01", "2031-04-30", "None outstanding"),
    ("MGH25", "The Aldermoor Bath", "Goldleaf Collection", "Bath", "South, Wales & East", "UK", "Lansdown Crescent", "BA1 5EX", "Managed", "OWN12", 118, 260, 120, 2, True, 2019, 2019, "Rupert Lyle", "P016", "leisure", .79, 265, 106, "2019-06-01", "2044-05-31", "None outstanding"),
    ("MGH26", "Calendula Cambridge Station", "Calendula by Marrigold", "Cambridge", "South, Wales & East", "UK", "5 Station Square", "CB1 2GA", "Franchised", "OWN13", 140, 120, 40, 1, False, 2015, 2022, "Anna Kowalski", "P016", "city", .82, 132, 104, "2015-02-01", "2035-01-31", "None outstanding"),
    ("MGH27", "Calendula Oxford Botley", "Calendula by Marrigold", "Oxford", "South, Wales & East", "UK", "Botley Road", "OX2 0HA", "Franchised", "OWN13", 155, 200, 80, 1, False, 2010, 2016, "Mark Tilbury", "P016", "city", .80, 118, 100, "2012-07-01", "2027-06-30", "In progress (bathrooms)"),
    ("MGH28", "Marrigold Suites Reading", "Marrigold Suites", "Reading", "South, Wales & East", "UK", "Kings Meadow Road", "RG1 8BW", "Managed", "OWN16", 124, 40, 12, 1, False, 2017, 2017, "Hayley Brooks", "P016", "city", .83, 118, 104, "2017-09-01", "2037-08-31", "None outstanding"),
    ("MGH29", "Bloom Southampton", "Bloom by Marrigold", "Southampton", "South, Wales & East", "UK", "Town Quay Road", "SO14 2AQ", "Franchised", "OWN14", 110, 40, 15, 1, False, 2024, 2024, "Dean Mitchell", "P016", "city", .76, 84, 101, "2024-04-01", "2039-03-31", "Completed 03/2024"),
    ("MGH30", "Bloom Sheffield", "Bloom by Marrigold", "Sheffield", "North of England", "UK", "Arundel Gate", "S1 2PR", "Franchised", "OWN08", 118, 60, 25, 1, False, 2022, 2022, "Kelly Oduya", "P015", "city", .74, 78, 100, "2022-03-01", "2037-02-28", "Completed 02/2022"),
    ("MGH31", "Bloom Nottingham", "Bloom by Marrigold", "Nottingham", "Midlands", "UK", "Maid Marian Way", "NG1 6AE", "Franchised", "OWN08", 124, 60, 25, 1, False, 2023, 2023, "Ravi Patel", "P016", "city", .75, 80, 101, "2023-01-01", "2037-12-31", "Completed 12/2022"),
    ("MGH32", "Bloom Blackpool", "Bloom by Marrigold", "Blackpool", "North of England", "UK", "Queens Promenade", "FY2 9AA", "Franchised", "OWN08", 132, 120, 60, 1, False, 2022, 2022, "Gary Holt", "P015", "leisure", .66, 72, 88, "2022-06-01", "2037-05-31", "Overdue (signage, bedrooms; due 06/2023)"),
]
TIER = {"Goldleaf Collection": "Luxury", "Marrigold Hotels": "Premium full-service", "Calendula by Marrigold": "Upscale select-service",
        "Bloom by Marrigold": "Midscale", "Marrigold Suites": "Extended stay"}
FHRS = {"Scotland": "FHIS (Scotland)", "Ireland": "FSAI inspection (no public rating)"}
FEES = {  # base %, incentive % of GOP, royalty % rooms, system % rooms
    "Goldleaf Collection": (3.5, 10.0, 6.0, 3.0), "Marrigold Hotels": (3.0, 8.0, 5.5, 3.0), "Calendula by Marrigold": (3.0, 8.0, 5.0, 3.0),
    "Bloom by Marrigold": (2.5, 8.0, 4.5, 3.0), "Marrigold Suites": (3.0, 8.0, 5.0, 3.0)}
HOTEL_IDS = [h[0] for h in H]
HROW = {h[0]: h for h in H}


def gm_name(h):
    return PEOPLE[h[17]]["name"] if h[17] in PEOPLE else h[17]


hotel_rows = []
for h in H:
    hid, name, brand, city, region, country, addr, pc, model, own, rooms, sqm, cap, outlets, spa, opened, reno, gm, ad, season, occ, adr, rgi, a_start, a_end, pip = h
    b, inc, roy, sysf = FEES[brand]
    gname = gm_name(h)
    gid = gm if gm in PEOPLE else None
    gmail = PEOPLE[gm]["email"] if gm in PEOPLE else (mail(gname, OWNER_DOMAIN[own]) if model == "Franchised" else mail(gname))
    hotel_rows.append([
        hid, name, brand, TIER[brand], city, region, country, "EUR" if country == "Ireland" else "GBP", addr, pc, model, own, OWNER_NAME[own],
        "Marrigold Hotels UK Ltd" if model != "Franchised" else OWNER_NAME[own], a_start, a_end, rooms, sqm, cap, outlets, spa, opened, reno,
        gname, gid, gmail, ad, PEOPLE[ad]["name"], FHRS.get(region if region != "Ireland" else "Ireland", "FHRS (0-5)"),
        round(adr * (1.12 if season in ("london", "edinburgh") else 1.08)), b if model == "Managed" else None, inc if model == "Managed" else None,
        roy if model == "Franchised" else None, sysf, 95 if model == "Franchised" else 92, pip, "Open"])
hotels = {
    "name": "hotels", "title": "Hotel Directory", "department": "ops", "system": "Hostara PMS / Owner Relations register",
    "description": "All 32 Marrigold hotels: brand, location, operating model (managed, franchised or leased), owner, rooms, meeting space, GM, area director, agreement dates, fee terms, food hygiene scheme and PIP status. Irish hotels trade in euros; all group reporting is in sterling.",
    "sharepoint_list": True, "list_title": "Hotel Directory",
    "columns": ["hotel_id", "hotel_name", "brand", "tier", "city", "region", "country", "local_currency", "address", "postcode", "operating_model",
                "owner_id", "owner_name", "operator", "agreement_start", "agreement_expiry", "rooms", "meeting_space_sqm", "max_event_capacity",
                "food_beverage_outlets", "has_spa_or_leisure", "opened", "last_renovation", "gm_name", "gm_id", "gm_email", "area_director_id",
                "area_director", "food_hygiene_scheme", "bar_from_gbp", "base_fee_pct", "incentive_fee_pct", "royalty_fee_pct", "system_fee_pct",
                "performance_test_rgi", "pip_status", "status"],
    "data": hotel_rows,
}

# ================================================================ employees (seed rows: hotel leadership + central staff)
rng = random.Random(1989)
FIRST = ["Aaron", "Abigail", "Adam", "Aisha", "Alex", "Alice", "Amir", "Amy", "Andrew", "Ania", "Ben", "Bethany", "Bilal", "Bronagh", "Caitlin",
         "Cameron", "Chloe", "Chris", "Connor", "Daisy", "Dan", "Deepa", "Eilidh", "Ella", "Emeka", "Emily", "Erin", "Ethan", "Faisal", "Freya",
         "George", "Georgia", "Hannah", "Harry", "Hollie", "Imran", "Isaac", "Jack", "Jade", "James", "Jess", "Joe", "Josh", "Kate", "Katie",
         "Kwame", "Laura", "Leah", "Lewis", "Lily", "Marta", "Matt", "Maya", "Mohammed", "Nathan", "Niall", "Nina", "Olivia", "Oscar", "Paula",
         "Ravi", "Rebecca", "Rhys", "Rory", "Rosie", "Ryan", "Saoirse", "Sam", "Sana", "Scott", "Shauna", "Simone", "Stefan", "Tariq", "Tom",
         "Vanessa", "Will", "Yasmin", "Zara", "Zak"]
LAST = ["Adebayo", "Ahmed", "Allan", "Anderson", "Bains", "Barker", "Bennett", "Boyle", "Brennan", "Burns", "Campbell", "Carroll", "Clarke",
        "Collins", "Cooper", "Costa", "Daly", "Dixon", "Duffy", "Edwards", "Evans", "Farrell", "Fisher", "Fleming", "Gill", "Gordon", "Green",
        "Hall", "Hamilton", "Harris", "Hughes", "Hussain", "Jackson", "Jones", "Kaur", "Kelly", "Khan", "King", "Lewis", "Lynch", "Malik",
        "Martin", "Mason", "McBride", "McGrath", "Mensah", "Mills", "Mitchell", "Morgan", "Murphy", "Murray", "Nowak", "O'Brien", "O'Neill",
        "Owen", "Palmer", "Parry", "Quigley", "Rahman", "Roberts", "Robertson", "Ross", "Scott", "Shah", "Silva", "Smith", "Stewart", "Taylor",
        "Thomas", "Thompson", "Turner", "Walker", "Ward", "Watson", "White", "Wilson", "Wood", "Wright", "Young", "Zielinski"]
used = {p["name"] for p in COMPANY["people"]} | {gm_name(h) for h in H}


def new_name():
    while True:
        n = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
        if n not in used:
            used.add(n)
            return n


def rdate(lo, hi):
    from datetime import date, timedelta
    a, b = date.fromisoformat(lo), date.fromisoformat(hi)
    return (a + timedelta(days=rng.randint(0, (b - a).days))).isoformat()


HOD = {
    "Goldleaf Collection": [("Hotel Manager", "ops"), ("Front Office Manager", "ops"), ("Executive Head Chef", "fnb"), ("Restaurant & Bars Manager", "fnb"),
                            ("Head of Housekeeping", "ops"), ("Engineering Manager", "ops"), ("Events Manager", "sales"), ("Spa Manager", "ops"),
                            ("Hotel Financial Controller", "finance"), ("Hotel People Manager", "people")],
    "Marrigold Hotels": [("Hotel Manager", "ops"), ("Front Office Manager", "ops"), ("Executive Head Chef", "fnb"), ("Food & Beverage Manager", "fnb"),
                         ("Head of Housekeeping", "ops"), ("Engineering Manager", "ops"), ("Events Manager", "sales"),
                         ("Hotel Financial Controller", "finance"), ("Hotel People Manager", "people"), ("Security Manager", "hss")],
    "Calendula by Marrigold": [("Operations Manager", "ops"), ("Head Chef", "fnb"), ("Head of Housekeeping", "ops"), ("Maintenance Supervisor", "ops")],
    "Marrigold Suites": [("Operations Manager", "ops"), ("Head of Housekeeping", "ops")],
}
emp_rows = []
eid = 1001
gm_id = {}
for h in H:
    if h[8] == "Franchised":
        continue
    hid, name, brand, city = h[0], h[1], h[2], h[3]
    loc = city if city not in ("Perthshire", "Co. Wicklow") else name
    if h[17] in PEOPLE:
        gm_id[hid] = h[17]
    else:
        gm_id[hid] = f"E{eid}"
        emp_rows.append(dict(employee_id=f"E{eid}", full_name=h[17], job_title=f"General Manager, {name}", department="ops", hotel_id=hid,
                             hotel_name=name, manager_id=h[18], location=loc, start_date=rdate("2012-01-01", "2024-06-01")))
        eid += 1
    for title, dept in HOD[brand]:
        if hid == "MGH10" and title == "Front Office Manager":
            continue  # P042 Tasha Greenwood
        if hid == "MGH01" and title == "Events Manager":
            continue  # P026 Owen Pritchard
        if hid == "MGH10" and title == "Head of Housekeeping":
            title = "Housekeeping Contract Manager"
        if hid == "MGH05" and title == "Head of Housekeeping":
            title = "Head of Housekeeping"
        emp_rows.append(dict(employee_id=f"E{eid}", full_name=new_name(), job_title=f"{title}, {name}", department=dept, hotel_id=hid,
                             hotel_name=name, manager_id=gm_id[hid], location=loc, start_date=rdate("2014-01-01", "2026-09-01")))
        eid += 1
CENTRAL = [  # title, dept, manager, location, count
    ("Cluster Revenue Manager - London", "revenue", "P008", "London", 1), ("Cluster Revenue Manager - South & Midlands", "revenue", "P008", "Manchester", 1),
    ("Cluster Revenue Manager - Ireland", "revenue", "P008", "Dublin", 1), ("Distribution & Channel Executive", "revenue", "P008", "Manchester", 1),
    ("Reservations Team Leader", "revenue", "P024", "Manchester", 2), ("Reservations Agent", "revenue", "P024", "Manchester", 8),
    ("Corporate Sales Manager", "sales", "P009", "London", 2), ("Group Sales Executive", "sales", "P025", "London", 2),
    ("Events Sales Coordinator", "sales", "P025", "Manchester", 2),
    ("Guest Relations Executive", "guest", "P029", "Manchester", 4), ("Loyalty & CRM Analyst", "guest", "P030", "Dublin", 1),
    ("Online Reputation Executive", "guest", "P011", "Dublin", 1),
    ("Owner Reporting Analyst", "owners", "P013", "London", 1), ("Technical Services Manager", "owners", "P006", "London", 1),
    ("Assistant Accountant", "finance", "P014", "Manchester", 3), ("Accounts Payable Officer", "finance", "P014", "Manchester", 2),
    ("Credit Controller (Fees)", "finance", "P014", "Manchester", 1), ("Procurement Officer", "finance", "P037", "Manchester", 1),
    ("HR Advisor", "people", "P034", "Manchester", 2), ("Talent Acquisition Partner", "people", "P035", "London", 2),
    ("Payroll Specialist", "people", "P034", "Manchester", 2),
    ("IT Service Desk Analyst", "tech", "P007", "Manchester", 3), ("Data Engineer", "tech", "P007", "Manchester", 1),
    ("Hotel Systems Analyst", "tech", "P007", "Manchester", 1),
    ("Health & Safety Advisor", "hss", "P012", "Field-based", 1), ("Fire Safety Manager", "hss", "P012", "Manchester", 1),
    ("Brand Standards Coordinator", "ops", "P033", "London", 1), ("Food Safety Auditor", "fnb", "P028", "Field-based", 1),
    ("F&B Commercial Analyst", "fnb", "P010", "London", 1), ("Internal Communications Executive", "hub", "P041", "London", 1),
]
for title, dept, mgr, loc, n in CENTRAL:
    for _ in range(n):
        emp_rows.append(dict(employee_id=f"E{eid}", full_name=new_name(), job_title=title, department=dept, hotel_id=None, hotel_name=None,
                             manager_id=mgr, location=loc, start_date=rdate("2015-01-01", "2026-10-01")))
        eid += 1
PERSONA_HOTEL = {"P017": "MGH01", "P018": "MGH02", "P019": "MGH06", "P020": "MGH12", "P021": "MGH18", "P022": "MGH10", "P042": "MGH10", "P026": "MGH01"}
PERSONA_SAL = {"P001": 285000, "P002": 210000, "P003": 195000, "P004": 195000, "P005": 175000, "P006": 185000, "P007": 128000, "P008": 118000,
               "P009": 115000, "P010": 112000, "P011": 112000, "P012": 92000, "P013": 96000, "P014": 88000, "P015": 105000, "P016": 105000,
               "P017": 125000, "P018": 132000, "P019": 96000, "P020": 98000, "P021": 102000, "P022": 89000, "P023": 54000, "P024": 52000,
               "P025": 56000, "P026": 46000, "P027": 78000, "P028": 58000, "P029": 47000, "P030": 62000, "P031": 66000, "P032": 64000,
               "P033": 58000, "P034": 54000, "P035": 52000, "P036": 42000, "P037": 60000, "P038": 78000, "P039": 44000, "P040": 48000,
               "P041": 50000, "P042": 39000, "P043": 38000, "P044": 74000}
SAL_BANDS = [("General Manager, The Wharton", 128, 138), ("General Manager, Glenmorran", 108, 118), ("General Manager, Kilbride", 106, 116),
             ("General Manager, The Aldermoor", 108, 118), ("General Manager, Marrigold", 88, 112), ("General Manager, Calendula", 62, 74),
             ("General Manager", 58, 66), ("Hotel Manager", 60, 72), ("Executive Head Chef", 56, 70), ("Hotel Financial Controller", 50, 60),
             ("Engineering Manager", 45, 54), ("Spa Manager", 40, 46), ("Operations Manager", 44, 52), ("Head Chef", 42, 50),
             ("Food & Beverage Manager", 40, 48), ("Restaurant & Bars Manager", 42, 50), ("Front Office Manager", 38, 46),
             ("Events Manager", 38, 46), ("Hotel People Manager", 40, 47), ("Security Manager", 36, 42), ("Housekeeping Contract Manager", 34, 38),
             ("Head of Housekeeping", 34, 41), ("Maintenance Supervisor", 32, 37), ("Cluster Revenue Manager", 52, 60), ("Technical Services", 60, 68),
             ("Corporate Sales Manager", 48, 56), ("Fire Safety Manager", 48, 55), ("Data Engineer", 50, 58), ("Team Leader", 29, 32),
             ("Reservations Agent", 24, 27), ("Coordinator", 27, 31), ("Executive", 30, 36), ("Analyst", 34, 42), ("Assistant Accountant", 31, 36),
             ("Officer", 28, 34), ("Advisor", 33, 40), ("Partner", 38, 45), ("Specialist", 32, 37), ("Credit Controller", 30, 34),
             ("Auditor", 36, 42), ("Manager", 45, 55)]
employees = {
    "name": "employees", "title": "Colleague Directory (central and hotel leadership)", "department": "people", "system": "PeopleHive",
    "description": "Central support colleagues and the leadership teams of Marrigold-managed and leased hotels (franchised hotels employ their own teams). Front-line hotel colleagues are not listed. Confidential: contains salaries.",
    "seed_from_company": "people",
    "map": {"employee_id": "id", "full_name": "name", "job_title": "title", "department": "department", "manager_id": "manager",
            "location": "location", "start_date": "start_date", "email": "email"},
    "seed_rows": emp_rows,
    "columns": [
        col("employee_id", "const"), col("full_name", "const"), col("job_title", "const"), col("department", "const"),
        ex("hotel_id", f"{J(PERSONA_HOTEL)}.get(employee_id)"),
        ex("hotel_name", f"({HL('hotel_name')}) if hotel_id else None"),
        col("manager_id", "const"), col("location", "const"), col("start_date", "const"),
        ex("email", "full_name.lower().replace(' ', '.').replace(\"'\", '') + '@" + DOMAIN + "'"),
        ex("employment_type", "'Fixed term' if rnd.random() < 0.05 else 'Permanent'"),
        ex("fte", "rnd.choice([0.6, 0.8]) if rnd.random() < 0.08 and not job_title.startswith('General Manager') else 1.0"),
        ex("salary_gbp", f"{J(PERSONA_SAL)}.get(employee_id) or (lambda b: rnd.randint(b[1], b[2]) * 1000)(next((b for b in {J(SAL_BANDS)} if b[0] in job_title), ['', 30, 36]))"),
        ex("copilot_pilot", "employee_id.startswith('P') and employee_id not in ('P042', 'P039') or (job_title.startswith('General Manager') and rnd.random() < 0.6) or 'Cluster Revenue' in job_title"),
        col("status", "const", value="Active"),
    ],
}

# ================================================================ corporate accounts
KEY_ACCOUNTS = [
    # id, name, sector, city, type, manager, contact, role, domain, lnr london, lnr regional, rn2025, target2026, rfp status, notes
    ("CA001", "Northvale Pharmaceuticals UK Ltd", "Pharmaceuticals", "Macclesfield", "Key account", "P009", "Helen Marsh", "Head of Events & Travel", "northvale-pharma.co.uk", 209, 129, 6820, 7200, "Renewed for 2027",
     "Largest events client. UK Sales Kick-off at Manchester Piccadilly, 9-11 Feb 2027 (contract EV-10001)."),
    ("CA002", "Halden & Rook LLP", "Legal services", "London", "Key account", "P025", "Matthew Fry", "Facilities & Events Manager", "haldenrook.co.uk", 235, 139, 3150, 3300, "In negotiation",
     "Partners' conference planned at Edinburgh Haymarket, May 2027. Sensitive about cancellation terms."),
    ("CA003", "Clearwater Energy plc", "Energy", "Aberdeen", "Key account", "P044", "Fiona Baird", "Company Secretary", "clearwater-energy.co.uk", 219, 119, 4410, 4500, "Renewed for 2027",
     "AGM and investor day at Bankside on 03/12/2026; heavy user of Aberdeen Airport."),
    ("CA004", "Brightwell Engineering Group plc", "Engineering", "Birmingham", "Key account", "P025", "Sanjay Mistry", "Travel Manager", "brightwell-eng.co.uk", 199, 115, 3980, 4200, "Renewed for 2027",
     "Graduate assessment centres at Calendula Birmingham Jewellery Quarter."),
    ("CA005", "Kestrel Aviation Services Ltd", "Aviation (crew accommodation)", "Hounslow", "Key account", "P009", "Joanne Vickers", "Crew Accommodation Manager", "kestrel-aviation.co.uk", 112, 82, 11900, 12500, "In negotiation",
     "Crew contract at Heathrow and Manchester Airport; crew rate review for 2027 is tense."),
    ("CA006", "Fenmoor Insurance plc", "Insurance", "Leeds", "Key account", "P044", "Adam Pickering", "Procurement Lead - Travel", "fenmoor.co.uk", 205, 112, 2760, 2900, "At risk",
     "Main corporate account at Leeds City; booker has complained about room cleanliness twice since June 2026."),
    ("CA007", "Vantage Consulting Partners LLP", "Management consulting", "London", "Key account", "P025", "Priyanka Bose", "Office & Events Lead", "vantage-cp.co.uk", 245, 139, 2240, 2400, "Renewed for 2027",
     "Partner offsites at The Wharton; expects Goldleaf-level personal service."),
    ("CA008", "Calloway Travel Management Ltd", "Travel management company", "London", "Agency", "P009", "Rob Ainsley", "Hotel Programme Manager", "callowaytm.co.uk", 215, 125, 8650, 9000, "Renewed for 2027",
     "TMC booking for several corporate clients; commission 8% on transient bookings."),
    ("CA009", "Saltire Software Ltd", "Technology", "Edinburgh", "Corporate", "P044", "Ross Kincaid", "People Experience Manager", "saltiresoftware.co.uk", 219, 129, 1180, 1400, "New RFP received",
     "Growing fast; all-hands RFP for April 2027 received 23/11/2026."),
    ("CA010", "Emerald Isle Medtech DAC", "Medical devices", "Galway", "Corporate", "P044", "Aoife Brady", "Marketing Events Manager", "emeraldislemedtech.ie", 215, 135, 1320, 1500, "Renewed for 2027",
     "Product launch at Dublin Docklands, January 2027."),
    ("CA011", "Harbour & Finch Publishing Ltd", "Media & publishing", "London", "Corporate", "P025", "Lucy Haines", "Executive Assistant to the MD", "harbourfinch.co.uk", 225, 125, 640, 700, "Renewed for 2027",
     "Christmas lunch at Bankside cancelled 24/11/2026."),
    ("CA012", "Northbridge University", "Higher education", "Manchester", "Association", "P044", "Dr Kate Whelan", "Conference Office Manager", "northbridge.ac.uk", 179, 99, 1910, 2000, "Renewed for 2027",
     "Academic conferences and visiting examiners."),
    ("CA013", "Society of Facilities Engineers (UK)", "Professional association", "Birmingham", "Association", "P025", "Gordon Pryor", "Events Director", "sfe-uk.org", 189, 109, 1100, 1200, "Renewed for 2027",
     "Annual conference provisionally at Birmingham Brindleyplace, March 2027; disputed extras on the 2026 invoice."),
    ("CA014", "Orbis Event Solutions Ltd", "Event agency", "London", "Agency", "P009", "Megan Royle", "Venue Sourcing Lead", "orbisevents.co.uk", 0, 0, 1450, 1800, "Renewed for 2027",
     "Agency sourcing for multiple clients via the MeetingDesk portal; 10% commission on events."),
]
PRE = ["Ashcombe", "Barrowfield", "Cresswell", "Dunmore", "Elmstead", "Foxley", "Greywell", "Hartfield", "Inchmore", "Juniper", "Kingsmere",
       "Larkspur", "Marlowe", "Netherby", "Oakridge", "Quarry Hill", "Redfern", "Stanmore", "Thornfield", "Upland", "Wexcombe", "Yarrow"]
SUF = ["Logistics", "Consulting", "Engineering", "Foods", "Recruitment", "Building Services", "Software", "Healthcare", "Retail Group",
       "Facilities Management", "Financial Services", "Architects", "Life Sciences", "Energy Services"]
ka_seed = [dict(account_id=k[0], company_name=k[1], sector=k[2], hq_city=k[3], account_type=k[4], account_manager_id=k[5], contact_name=k[6],
                contact_role=k[7], contact_email=mail(k[6].replace("Dr ", ""), k[8]), lnr_london_gbp=k[9] or None, lnr_regional_gbp=k[10] or None,
                room_nights_2025=k[11], room_nights_target_2026=k[12], rfp_2027_status=k[13], notes=k[14]) for k in KEY_ACCOUNTS]
corporate_accounts = {
    "name": "corporate_accounts", "title": "Corporate & Agency Accounts", "department": "sales", "system": "EventSphere",
    "description": "Corporate, agency and association accounts with negotiated rates (LNR), room-night production and targets, 2027 RFP status and the account manager. Key accounts are named in contracts and proposals.",
    "rows": 22, "seed_rows": ka_seed,
    "columns": [
        col("account_id", "seq", prefix="CA", start=1, pad=3),
        ex("company_name", f"{J(PRE)}[int(account_id[2:]) - 15] + ' ' + choice({J(SUF)}) + ' Ltd'"),
        ex("sector", "company_name.split(' ')[-2] if company_name.split(' ')[-2] not in ('Group', 'Services', 'Management', 'Sciences') else ' '.join(company_name.split(' ')[-3:-1])"),
        ex("hq_city", "choice(['London', 'London', 'Manchester', 'Birmingham', 'Leeds', 'Glasgow', 'Edinburgh', 'Bristol', 'Reading', 'Dublin', 'Cambridge', 'Liverpool'])"),
        ex("account_type", "'Corporate'"),
        ex("account_manager_id", "'P044' if hq_city in ('Leeds', 'Glasgow', 'Edinburgh', 'Dublin', 'Manchester', 'Liverpool') else choice(['P025', 'P025', 'P009'])"),
        ex("contact_name", "fake.first_name() + ' ' + fake.last_name()"),
        ex("contact_role", "choice(['Travel Manager', 'Office Manager', 'Executive Assistant', 'Procurement Manager', 'Events Coordinator'])"),
        ex("contact_email", "contact_name.lower().replace(' ', '.').replace(\"'\", '') + '@' + company_name.lower().split(' ')[0] + company_name.lower().split(' ')[1] + '.co.uk'"),
        ex("lnr_london_gbp", "rnd.choice([189, 195, 199, 205, 209, 215])"),
        ex("lnr_regional_gbp", "rnd.choice([99, 105, 109, 112, 115, 119])"),
        ex("room_nights_2025", "rnd.randint(18, 140) * 10"),
        ex("room_nights_target_2026", "int(room_nights_2025 * rnd.choice([1.0, 1.05, 1.1]) / 10) * 10"),
        ex("rfp_2027_status", "rnd.choices(['Renewed for 2027', 'In negotiation', 'Not yet started', 'Lost to competitor'], [55, 20, 15, 10])[0]"),
        ex("notes", "None"),
        ex("account_manager", f"{J({k: v['name'] for k, v in PEOPLE.items()})}[account_manager_id]"),
        ex("room_nights_ytd_2026", "int(room_nights_target_2026 * (11 / 12) * (rnd.uniform(0.78, 0.98) if rfp_2027_status in ('At risk', 'Lost to competitor') else rnd.uniform(0.88, 1.08)))"),
        ex("credit_terms", "'30 days from invoice' if account_type != 'Agency' else 'Commission paid monthly'"),
    ],
}

# ================================================================ suppliers
SUP = [
    # id, name, category, scope, hotels, value, start, end, notice, terms, manager, rag, dpa, notes
    ("SUP01", "Hostara Systems Ltd", "Technology - PMS", "Cloud property management system, support and hosting", "All managed and leased hotels", 412000, "2024-04-01", "2029-03-31", 180, "Annual in advance", "P007", "Green", True, "Guest personal data processor; ISO 27001; data hosted in UK and EU."),
    ("SUP02", "YieldPilot Analytics Ltd", "Technology - RMS", "Revenue management system with automated pricing", "All hotels", 236000, "2023-02-01", "2027-01-31", 90, "Quarterly in advance", "P008", "Green", True, "Renewal decision due 01/11/2026 - now overdue; three-year renewal proposal received."),
    ("SUP03", "Bookwell Distribution Ltd", "Technology - CRS", "Central reservations system, booking engine and GDS connectivity", "All hotels", 318000, "2022-07-01", "2027-06-30", 180, "Monthly in arrears", "P008", "Green", True, "Transaction fee per booking; franchisees recharged via system fee."),
    ("SUP04", "ChannelBridge Ltd", "Technology - channel manager", "OTA and wholesaler connectivity", "All hotels", 96000, "2024-01-01", "2026-12-31", 90, "Monthly in arrears", "P008", "Amber", True, "Expires 31/12/2026 - roll-over letter not yet signed. Two rate-parity outages in 2026."),
    ("SUP05", "EventSphere Software Ltd", "Technology - sales & catering", "Sales and catering system, function diary, BEOs", "All hotels with event space", 88000, "2021-10-01", "2026-09-30", 90, "Annual in advance", "P009", "Amber", True, "Expired 30/09/2026; running on a 6-month extension letter."),
    ("SUP06", "PayVault Payments Ltd", "Payments", "Payment gateway, tokenisation and pay-by-link", "All managed hotels", 154000, "2023-05-01", "2028-04-30", 180, "Monthly in arrears", "P038", "Green", True, "PCI DSS Level 1 service provider; attestation of compliance due 05/2027."),
    ("SUP07", "BrightStay Housekeeping Services Ltd", "Outsourced housekeeping", "Room attendants and public-area cleaning", "Leeds City (from 05/2026), Suites Canary Wharf", 1180000, "2026-05-01", "2028-04-30", 90, "Monthly in arrears", "P022", "Red", True,
     "Leeds rooms-cleaned-per-shift target 16; KPI failures every month since June 2026; service credits not yet claimed. TUPE transfer of 23 colleagues in May 2026."),
    ("SUP08", "Clearwash Linen Services Ltd", "Linen & laundry", "Linen hire and laundry (rooms and F&B)", "26 hotels", 2140000, "2022-01-01", "2026-12-31", 90, "Monthly in arrears", "P037", "Amber", False, "Expires 31/12/2026; tender in progress (shortlist: Clearwash, Northern Linen Co, Saltire Laundry)."),
    ("SUP09", "Fresh Fields Foodservice Ltd", "Food wholesale", "Ambient, chilled and frozen food (national contract)", "All managed hotels", 6850000, "2024-03-01", "2027-02-28", 90, "30 days end of month", "P037", "Green", False, "Allergen specification sheets supplied via SafeServe."),
    ("SUP10", "Celtic Larder Provisions Ltd", "Food wholesale (Ireland)", "Food and dairy for Irish hotels", "Ireland managed hotels", 1240000, "2024-03-01", "2027-02-28", 90, "30 days end of month", "P037", "Green", False, "Invoices in EUR."),
    ("SUP11", "Riverside Drinks Distribution Ltd", "Beverage", "Beers, wines, spirits and soft drinks", "All managed hotels", 3420000, "2023-01-01", "2026-12-31", 60, "30 days end of month", "P037", "Amber", False, "Expires 31/12/2026; retrospective rebate of 2.5% on volume not yet received for H1 2026."),
    ("SUP12", "Bean & Leaf Coffee Co Ltd", "Hot beverages", "Coffee, tea, machines and servicing", "All hotels (franchisees optional)", 410000, "2025-01-01", "2027-12-31", 90, "30 days", "P010", "Green", False, ""),
    ("SUP13", "Pestguard Environmental Ltd", "Pest control", "Routine pest control visits and call-outs", "All managed hotels", 128000, "2024-06-01", "2027-05-31", 60, "Quarterly in arrears", "P028", "Red", False,
     "Missed two scheduled visits at Birmingham Jewellery Quarter before the August 2026 inspection; formal performance notice issued 02/09/2026."),
    ("SUP14", "Sentinel Fire & Security Ltd", "Fire safety", "Fire alarm and sprinkler maintenance, emergency lighting tests", "All managed hotels", 286000, "2023-09-01", "2026-08-31", 90, "Quarterly in arrears", "P012", "Amber", False, "Expired 31/08/2026 - extension to 28/02/2027 agreed by email only."),
    ("SUP15", "Liftcare Engineering Ltd", "Lifts", "Lift maintenance, LOLER thorough examinations, call-outs", "All managed hotels", 344000, "2025-01-01", "2029-12-31", 180, "Quarterly in arrears", "P012", "Amber", False, "Entrapment at Bankside 04/2026 and repeated breakdowns at Belfast."),
    ("SUP16", "AquaCheck Water Hygiene Ltd", "Water hygiene", "Legionella risk assessments, monthly temperature checks, sampling", "All managed hotels", 92000, "2024-01-01", "2026-12-31", 60, "Quarterly in arrears", "P012", "Green", False, "Expires 31/12/2026."),
    ("SUP17", "Citywide Waste & Recycling Ltd", "Waste", "General, food, glass and recycling collections", "England and Wales managed hotels", 412000, "2023-04-01", "2027-03-31", 90, "Monthly in arrears", "P037", "Green", False, ""),
    ("SUP18", "Northline Energy Brokers Ltd", "Energy", "Electricity and gas procurement and bill validation", "All managed hotels", 48000, "2024-10-01", "2027-09-30", 90, "Annual", "P037", "Green", False, "Fixed-price energy to 09/2027."),
    ("SUP19", "Guardline Security Services Ltd", "Security guarding", "Night security officers and event security", "London, Manchester, Glasgow, Dublin managed hotels", 968000, "2024-07-01", "2027-06-30", 90, "Monthly in arrears", "P012", "Green", True, "SIA-licensed officers; processes CCTV footage on our behalf."),
    ("SUP20", "StaffBridge Hospitality Recruitment Ltd", "Agency labour", "Temporary kitchen porters, room attendants, banqueting staff", "All managed hotels", 3260000, "2025-02-01", "2027-01-31", 30, "Weekly in arrears", "P034", "Amber", True, "Spend up 18% on 2025; London hotels are the heaviest users."),
    ("SUP21", "QualityLens Audits Ltd", "Brand audit", "Unannounced brand standards audits (mystery guest)", "All hotels", 164000, "2024-01-01", "2026-12-31", 90, "Per audit", "P033", "Green", False, "Expires 31/12/2026; renewal agreed in principle."),
    ("SUP22", "Checkwise Food Safety Ltd", "Food safety audit", "Independent food safety and allergen audits (second line)", "All hotels with kitchens", 74000, "2025-04-01", "2028-03-31", 60, "Per audit", "P028", "Green", False, ""),
    ("SUP23", "Stagelight AV Ltd", "Audio-visual", "In-house AV partner for conferences and events", "Bankside, Heathrow, Manchester Piccadilly, Glasgow Clyde, Dublin Docklands", 0, "2023-06-01", "2027-05-31", 90, "Revenue share 25%", "P009", "Amber", False, "Revenue-share contract; AV failure at the Brightwell Engineering conference at Bankside on 07/11/2026."),
    ("SUP24", "Calloway Travel Management Ltd", "Travel management", "Staff business travel booking (rail, air, non-Marrigold hotels)", "Central teams", 38000, "2024-05-01", "2027-04-30", 60, "Monthly", "P037", "Green", True, "Also a corporate client (commission agreement)."),
    ("SUP25", "Threadline Workwear Ltd", "Uniforms", "Colleague uniforms and laundry for chef whites", "All managed hotels", 236000, "2023-11-01", "2026-10-31", 60, "60 days", "P037", "Amber", False, "Expired 31/10/2026; new brand uniforms for Bloom delayed."),
    ("SUP26", "Saffron Digital Agency Ltd", "Marketing", "Website, app and digital marketing for Garland Rewards campaigns", "Central", 286000, "2025-06-01", "2027-05-31", 90, "Monthly retainer", "P030", "Green", True, "Processes Garland member data for campaigns."),
]
suppliers = {
    "name": "suppliers", "title": "Supplier Contracts Register", "department": "finance", "system": "Quillmark Finance / Procurement register",
    "description": "National supplier contracts: category, scope, hotels covered, annual value, dates, notice period, payment terms, contract manager, performance RAG, whether a data processing agreement is in place, and notes.",
    "columns": ["supplier_id", "supplier_name", "category", "scope", "hotels_covered", "annual_value_gbp", "contract_start", "contract_end", "notice_days",
                "payment_terms", "contract_manager_id", "contract_manager", "performance_rag", "dpa_in_place", "notes"],
    "data": [[s[0], s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[8], s[9], s[10], PEOPLE[s[10]]["name"], s[11], s[12], s[13]] for s in SUP],
}

# ================================================================ hotel_month (computed)
SEASON = {
    "london": [0.80, 0.88, 0.94, 1.00, 1.03, 1.07, 1.08, 1.05, 1.07, 1.08, 1.02, 0.90],
    "city": [0.82, 0.90, 0.97, 0.99, 1.03, 1.05, 1.02, 0.98, 1.06, 1.07, 1.04, 0.92],
    "leisure": [0.62, 0.72, 0.85, 0.98, 1.08, 1.18, 1.25, 1.28, 1.12, 0.98, 0.80, 0.95],
    "airport": [0.92, 0.94, 0.98, 1.00, 1.02, 1.05, 1.06, 1.06, 1.03, 1.00, 0.96, 0.93],
    "edinburgh": [0.76, 0.84, 0.92, 0.99, 1.05, 1.10, 1.13, 1.20, 1.08, 1.03, 0.94, 1.00],
}
ADR_SEASON = {k: [v ** 0.7 for v in vals] for k, vals in SEASON.items()}
ADR_SEASON["edinburgh"][7] = 1.42
FNB = {"Goldleaf Collection": 0.55, "Marrigold Hotels": 0.42, "Calendula by Marrigold": 0.16, "Bloom by Marrigold": 0.12, "Marrigold Suites": 0.06}
OTHER = {"Goldleaf Collection": 0.12, "Marrigold Hotels": 0.08, "Calendula by Marrigold": 0.05, "Bloom by Marrigold": 0.04, "Marrigold Suites": 0.07}
GOPM = {"Goldleaf Collection": 0.31, "Marrigold Hotels": 0.35, "Calendula by Marrigold": 0.41, "Bloom by Marrigold": 0.37, "Marrigold Suites": 0.44}
PAYROLL = {"Goldleaf Collection": 0.36, "Marrigold Hotels": 0.31, "Calendula by Marrigold": 0.26, "Bloom by Marrigold": 0.27, "Marrigold Suites": 0.22}
GARLAND = {"Goldleaf Collection": 0.44, "Marrigold Hotels": 0.57, "Calendula by Marrigold": 0.55, "Bloom by Marrigold": 0.37, "Marrigold Suites": 0.52}
GSS = {"Goldleaf Collection": 89, "Marrigold Hotels": 84, "Calendula by Marrigold": 85, "Bloom by Marrigold": 82, "Marrigold Suites": 86}
MONTHS = ["2024-12"] + [f"{y}-{m:02d}" for y in (2025, 2026) for m in range(1, 13) if f"{y}-{m:02d}" <= AS_OF[:7]]
mr = random.Random(2026)
hm_rows = []
for h in H:
    hid, name, brand, region, model, rooms, season, occ0, adr0, rgi0 = h[0], h[1], h[2], h[4], h[8], h[10], h[19], h[20], h[21], h[22]
    b_pct, i_pct, r_pct, s_pct = FEES[brand]
    for m in MONTHS:
        if hid == "MGH17" and m < "2025-03":
            continue
        y, mo = int(m[:4]), int(m[5:])
        days = calendar.monthrange(y, mo)[1]
        so, sa = SEASON[season][mo - 1], ADR_SEASON[season][mo - 1]
        yr_adr = {2024: 0.965, 2025: 1.0, 2026: 1.03}[y]
        yr_occ = {2024: -0.004, 2025: 0.0, 2026: 0.003}[y]
        b_occ = min(0.95, occ0 * so + (0.01 if y == 2026 else 0))
        b_adr = adr0 * sa * ({2024: 0.965, 2025: 1.01, 2026: 1.045}[y])
        occ = occ0 * so + yr_occ + mr.gauss(0, 0.018)
        adr = adr0 * sa * yr_adr * (1 + mr.gauss(0, 0.018))
        rgi = rgi0 + mr.gauss(0, 2.2)
        gss = GSS[brand] + mr.gauss(0, 1.6)
        gopm = GOPM[brand] + mr.gauss(0, 0.012)
        fnb_k, agency_k = 1.0, (0.035 if region == "London" else 0.02)
        # ---- planted stories
        if hid == "MGH10" and m >= "2026-05":  # Leeds: housekeeping outsourced, scores and demand fall
            occ -= 0.07 if m >= "2026-06" else 0.03
            adr *= 0.96
            rgi = 93.5 + mr.gauss(0, 1.2)
            gss -= 11 if m >= "2026-06" else 5
            gopm -= 0.05
            agency_k = 0.11
        if hid == "MGH32":  # Blackpool: chronic underperformance
            rgi = 87.5 + mr.gauss(0, 1.5)
            occ -= 0.03
        if hid == "MGH18" and y == 2026:  # Dublin ahead of budget
            occ += 0.025
            adr *= 1.05
        if hid == "MGH03" and y == 2026:  # Heathrow strong
            occ += 0.015
            adr *= 1.025
        if hid == "MGH23" and y == 2026:  # Bristol: tired product
            adr *= 0.95
            rgi = 96.5 + mr.gauss(0, 1.2)
        if hid == "MGH09" and m in ("2026-08", "2026-09"):  # Birmingham JQ hygiene rating 3
            fnb_k = 0.68
            gss -= 4
        if hid == "MGH15" and m in ("2026-10", "2026-11"):  # Glasgow MC allergen incident
            gss -= 3
            fnb_k = 0.85
        if hid == "MGH12" and m == "2026-08":
            occ = 0.955
        occ = max(0.35, min(0.965, occ))
        avail = rooms * days
        sold = int(round(avail * occ))
        occ = sold / avail
        room_rev = round(sold * adr, 0)
        fnb_rev = round(room_rev * FNB[brand] * fnb_k * (1 + mr.gauss(0, 0.04)), 0)
        oth_rev = round(room_rev * OTHER[brand] * (1 + mr.gauss(0, 0.05)), 0)
        tot = room_rev + fnb_rev + oth_rev
        gopm = gopm + 0.6 * (occ - occ0 * so)
        gop = round(tot * gopm, 0)
        payroll = round(tot * PAYROLL[brand] * (1 + mr.gauss(0, 0.02)) * (0.8 if hid == "MGH10" and m >= "2026-05" else 1), 0)
        agency = round(tot * agency_k * (1 + mr.gauss(0, 0.08)), 0)
        b_rev = round(rooms * days * b_occ * b_adr, 0)
        b_tot = round(b_rev * (1 + FNB[brand] + OTHER[brand]), 0)
        b_gop = round(b_tot * (GOPM[brand] + 0.005), 0)
        revpar = room_rev / avail
        comp = revpar / (rgi / 100)
        direct = max(0.25, min(0.75, 0.47 + (0.06 if brand == "Goldleaf Collection" else -0.05 if brand == "Bloom by Marrigold" else 0) + (0.02 * (y - 2025)) + mr.gauss(0, 0.02)))
        ota = max(0.08, min(0.45, 0.24 + (0.07 if brand == "Bloom by Marrigold" else 0) - (0.015 * (y - 2025)) + mr.gauss(0, 0.015)))
        garland = max(0.2, min(0.75, GARLAND[brand] + 0.01 * (y - 2025) + mr.gauss(0, 0.015)))
        base_fee = round(tot * b_pct / 100, 0) if model == "Managed" else 0.0
        inc_fee = round(gop * i_pct / 100, 0) if model == "Managed" and gop / tot >= 0.30 else 0.0
        fr_fee = round(room_rev * (r_pct + s_pct) / 100, 0) if model == "Franchised" else 0.0
        hm_rows.append([f"{hid}-{m}", hid, name, brand, model, region, m, "Flash" if m == AS_OF[:7] else "Closed", days, avail, sold,
                        round(occ, 4), round(room_rev / sold, 2), round(revpar, 2), room_rev, fnb_rev, oth_rev, tot, payroll, agency, gop,
                        round(gop / tot, 4), round(b_occ, 4), round(b_adr, 2), round(b_rev / avail, 2), b_rev, b_tot, b_gop, round(comp, 2),
                        round(rgi, 1), round(direct, 3), round(ota, 3), round(garland, 3), round(min(97, gss), 1), base_fee, inc_fee, fr_fee])
hotel_month = {
    "name": "hotel_month", "title": "Hotel Monthly Performance", "department": "revenue", "system": "Hostara PMS / YieldPilot / Quillmark Finance (Power BI dataset)",
    "description": "One row per hotel per month from December 2024: rooms available and sold, occupancy, ADR, RevPAR, revenue by department, payroll and agency labour, GOP, budget, comp set RevPAR and RevPAR index (RGI), channel mix, Garland member share, guest satisfaction score and Marrigold fees. All values in GBP (Irish hotels translated at the monthly average rate). The latest month is a flash (unaudited).",
    "columns": ["hm_id", "hotel_id", "hotel_name", "brand", "operating_model", "region", "month", "period_status", "days", "rooms_available", "rooms_sold",
                "occupancy", "adr_gbp", "revpar_gbp", "room_revenue_gbp", "fnb_revenue_gbp", "other_revenue_gbp", "total_revenue_gbp", "payroll_gbp",
                "agency_labour_gbp", "gop_gbp", "gop_margin", "budget_occupancy", "budget_adr_gbp", "budget_revpar_gbp", "budget_room_revenue_gbp",
                "budget_total_revenue_gbp", "budget_gop_gbp", "compset_revpar_gbp", "rgi", "direct_share", "ota_share", "garland_share",
                "guest_satisfaction", "base_fee_gbp", "incentive_fee_gbp", "franchise_fee_gbp"],
    "data": hm_rows,
}
fees25 = sum(r[34] + r[35] + r[36] for r in hm_rows if r[6].startswith("2025"))
rev25 = sum(r[17] for r in hm_rows if r[6].startswith("2025"))
leased25 = sum(r[17] for r in hm_rows if r[6].startswith("2025") and r[4] == "Leased")

# ================================================================ Garland member campaign extract
garland = {
    "name": "garland_campaign_extract", "title": "Garland Rewards - Winter Escapes Campaign Extract", "department": "guest", "system": "Garland Rewards platform",
    "description": "Extract of 1,500 UK and Ireland Garland Rewards members selected for the Winter Escapes email campaign (October 2026): contact details, tier, nights, points balance, last stay and marketing consent. Personal data - restricted to the loyalty team and the campaign agency.",
    "rows": 1500,
    "columns": [
        col("member_id", "seq", prefix="GR", start=40180201, step=37),
        col("first_name", "faker", provider="first_name"), col("last_name", "faker", provider="last_name"),
        ex("email", "first_name.lower() + '.' + last_name.lower().replace(\"'\", '') + str(rnd.randint(1, 99)) + '@' + choice(['example.com', 'example.net', 'example.org'])"),
        ex("mobile", "'07700 900' + str(rnd.randint(100, 999))"),
        ex("year_of_birth", "rnd.randint(1948, 2003)"),
        ex("country", "rnd.choices(['UK', 'Ireland'], [83, 17])[0]"),
        ex("home_city", "choice(['Dublin', 'Dublin', 'Cork', 'Galway', 'Limerick']) if country == 'Ireland' else choice(['London', 'London', 'London', 'Manchester', 'Birmingham', 'Leeds', 'Glasgow', 'Edinburgh', 'Bristol', 'Cardiff', 'Belfast', 'Reading', 'Nottingham', 'Sheffield', 'Aberdeen', 'Oxford'])"),
        ex("tier", "rnd.choices(['Member', 'Silver', 'Gold', 'Platinum', 'Saffron Circle'], [50, 23, 16, 8, 3])[0]"),
        col("enrolled_date", "date", start="2012-01-01", end="2026-09-30"),
        ex("nights_2026", "{'Member': rnd.randint(0, 9), 'Silver': rnd.randint(10, 24), 'Gold': rnd.randint(25, 49), 'Platinum': rnd.randint(50, 74), 'Saffron Circle': rnd.randint(75, 140)}[tier]"),
        ex("lifetime_nights", "nights_2026 + rnd.randint(0, 40) * (1 + ['Member', 'Silver', 'Gold', 'Platinum', 'Saffron Circle'].index(tier))"),
        ex("points_balance", "int(rnd.uniform(0.3, 1.2) * (1200 + lifetime_nights * 950))"),
        col("last_stay_hotel_id", "fk", table="hotels", column="hotel_id", weight_col="rooms", carry={"last_stay_hotel": "hotel_name"}),
        col("last_stay_hotel", "carried"),
        ex("last_stay_date", "(as_of - timedelta(days=rnd.randint(30, 420))).date().isoformat()"),
        ex("preferred_brand", f"{HL('brand', 'last_stay_hotel_id')} if rnd.random() < 0.7 else choice(['Marrigold Hotels', 'Calendula by Marrigold', 'Goldleaf Collection', 'Bloom by Marrigold'])"),
        ex("marketing_consent", "rnd.random() > 0.075"),
        ex("consent_date", "None if not marketing_consent else (lambda d0: d0 if d0 > enrolled_date else enrolled_date)((as_of - timedelta(days=rnd.randint(40, 3000))).date().isoformat())"),
        ex("segment", "'High value' if tier in ('Platinum', 'Saffron Circle') else 'Lapsed' if last_stay_date < '2025-11-30' else 'Core'"),
    ],
}

# ================================================================ guest cases
CATS = ["Cleanliness", "Room maintenance", "Noise", "Billing & charges", "Food & drink quality", "Allergen / dietary", "Staff attitude",
        "Check-in delay", "Walked / overbooking", "Garland benefits not honoured", "Wi-Fi & technology", "Lost property", "Accessibility",
        "Safety & security", "Event delivery"]
W_NORMAL = [15, 14, 12, 10, 8, 2, 8, 6, 4, 7, 5, 3, 2, 2, 2]
W_LEEDS = [44, 14, 6, 6, 4, 1, 9, 5, 2, 5, 2, 1, 1, 0, 0]
SUMS = {
    "Cleanliness": ["Hair in the bath and on the bathroom floor in room {room} on arrival.", "Room {room} not serviced during the stay despite the guest asking twice.",
                    "Stained bedding and dusty surfaces in room {room}; guest asked to move.", "Used cups and towels left from the previous guest in room {room}.",
                    "Bathroom in room {room} smelt of damp and the shower screen was dirty."],
    "Room maintenance": ["Air conditioning in room {room} stuck on heating; engineer did not attend until the next day.", "Shower in room {room} ran cold every morning.",
                         "Broken blind in room {room} let light in all night.", "Television and remote in room {room} not working; no replacement offered.",
                         "Leak from the ceiling in room {room} during the night."],
    "Noise": ["Wedding party in the function room kept the guest awake until 01:30 (room {room}).", "Building works next door started at 07:00 without warning.",
              "Noisy group in the corridor outside room {room}; night manager did not respond to two calls.", "Plant room noise in room {room} all night."],
    "Billing & charges": ["Charged twice for the deposit on a prepaid booking.", "Minibar charge disputed - guest says nothing was used.",
                          "Parking charged at the daily rate instead of the Garland member rate.", "Company was invoiced for the guest's personal bar bill."],
    "Food & drink quality": ["Cold breakfast items and long wait for hot food on Sunday morning.", "Room service order took 70 minutes and arrived cold.",
                             "Steak served well done after asking for medium-rare; no apology.", "Limited vegan options at dinner despite pre-booking."],
    "Allergen / dietary": ["Guest with a nut allergy was given a dessert with praline; no reaction but very upset.", "Gluten-free breakfast request not passed to the kitchen.",
                           "Staff could not say which allergens were in the grab-and-go sandwiches."],
    "Staff attitude": ["Reception colleague was dismissive when the guest reported a problem with room {room}.", "Duty manager argued with the guest in the lobby.",
                       "Bar staff ignored the guest for 20 minutes."],
    "Check-in delay": ["Room {room} not ready until 17:30 despite a 15:00 check-in.", "Long queue at reception with one colleague on duty at 16:00.",
                       "Early check-in promised by email but not honoured."],
    "Walked / overbooking": ["Guest with a confirmed booking moved to another hotel because the hotel was oversold.", "Garland Gold member relocated for one night with no taxi provided."],
    "Garland benefits not honoured": ["Platinum late checkout refused at the front desk.", "Gold welcome amenity and room upgrade not offered.",
                                      "Points for the stay not credited after 3 weeks.", "Breakfast benefit charged to the room."],
    "Wi-Fi & technology": ["Wi-Fi kept dropping in room {room}; guest could not join video calls.", "Mobile key did not work; had to return to reception three times."],
    "Lost property": ["Guest left a laptop charger in room {room}; hotel has not replied.", "Watch left in the spa changing room not found."],
    "Accessibility": ["Accessible room {room} had no grab rail by the toilet.", "Only lift out of service for two days; guest using a wheelchair could not reach the restaurant."],
    "Safety & security": ["Guest found the room door {room} unlocked on return.", "Fire alarm activation at 03:00 with no information given afterwards."],
    "Event delivery": ["Projector failed during the client's presentation.", "Conference lunch ran 30 minutes late and dietary meals were missing."],
}
GR_EXECS = [r["full_name"] for r in emp_rows if r["job_title"] == "Guest Relations Executive"]
guest_cases = {
    "name": "guest_cases", "title": "Guest Case Log", "department": "guest", "system": "GuestPulse",
    "description": "Escalated guest complaints and feedback cases from December 2024: hotel, channel, category, severity, Garland tier, what happened, compensation (refund, points, credit), status, dates, whether the response SLA was met and whether a resolution letter was sent. Contains guest personal data.",
    "rows": 660, "sort_by": "opened_date",
    "columns": [
        col("case_id", "seq", prefix="GC-", start=24001),
        col("opened_date", "date", start="2024-12-01", end="2026-11-28"),
        ex("hotel_id", f"'MGH10' if opened_date >= '2026-05-20' and rnd.random() < 0.13 else (lambda hs: rnd.choices([h['hotel_id'] for h in hs], [h['rooms'] for h in hs])[0])(tables['hotels'])"),
        ex("hotel_name", HL("hotel_name")), ex("brand", HL("brand")), ex("operating_model", HL("operating_model")),
        ex("category", f"rnd.choices({J(CATS)}, {J(W_LEEDS)} if hotel_id == 'MGH10' and opened_date >= '2026-05-20' else {J(W_NORMAL)})[0]"),
        ex("channel", "rnd.choices(['Email', 'Post-stay survey', 'Review site', 'Front desk (escalated)', 'Phone', 'Social media', 'Letter'], [34, 20, 16, 12, 9, 6, 3])[0]"),
        ex("severity", "rnd.choices(['High', 'Critical'], [70, 30])[0] if category == 'Allergen / dietary' else rnd.choices(['Medium', 'High'], [50, 50])[0] if category in ('Safety & security', 'Walked / overbooking', 'Accessibility') else rnd.choices(['Low', 'Medium', 'High'], [42, 46, 12])[0]"),
        ex("guest_name", "fake.first_name() + ' ' + fake.last_name()"),
        ex("garland_tier", "rnd.choices(['Not a member', 'Member', 'Silver', 'Gold', 'Platinum', 'Saffron Circle'], [28, 28, 16, 15, 10, 3])[0]"),
        ex("guest_email", "guest_name.lower().replace(' ', '.').replace(\"'\", '') + str(rnd.randint(1, 99)) + '@' + choice(['example.com', 'example.net', 'example.org'])"),
        ex("booking_ref", "'HST' + str(rnd.randint(40100000, 40999999))"),
        ex("arrival_date", "(d(opened_date) - timedelta(days=rnd.randint(1, 14))).date().isoformat()"),
        ex("nights", "rnd.choices([1, 2, 3, 4, 5], [40, 30, 15, 10, 5])[0]"),
        ex("room_number", "str(rnd.randint(1, 9)) + str(rnd.randint(1, 38)).zfill(2)"),
        ex("summary", f"choice({J(SUMS)}[category]).replace('{{room}}', room_number)"),
        ex("compensation_type", "{'Low': rnd.choice(['Apology only', 'Garland points', 'F&B credit']), 'Medium': rnd.choice(['Garland points', 'F&B credit', 'Partial refund']), 'High': rnd.choice(['Refund of one night', 'Garland points', 'Partial refund']), 'Critical': 'Full refund of stay'}[severity]"),
        ex("refund_gbp", "round(rnd.uniform(25, 75), 2) if compensation_type == 'Partial refund' else round(rnd.uniform(95, 260), 2) if compensation_type == 'Refund of one night' else round(rnd.uniform(180, 900), 2) if compensation_type == 'Full refund of stay' else round(rnd.choice([25.0, 30.0, 50.0]), 2) if compensation_type == 'F&B credit' else 0.0"),
        ex("points_awarded", "rnd.choice([5000, 10000, 15000, 20000]) if compensation_type == 'Garland points' else (rnd.choice([5000, 10000]) if garland_tier in ('Platinum', 'Saffron Circle') and severity != 'Low' else 0)"),
        ex("goodwill_value_gbp", "round(refund_gbp + points_awarded * 0.0045, 2)"),
        ex("acknowledged_date", "(d(opened_date) + timedelta(days=rnd.choices([0, 1, 2, 3], [55, 32, 9, 4])[0])).date().isoformat()"),
        ex("days_to_resolve", "max(1, int({'Low': rnd.gauss(3, 1.5), 'Medium': rnd.gauss(5, 2.5), 'High': rnd.gauss(8, 3), 'Critical': rnd.gauss(13, 4)}[severity] + (4 if hotel_id == 'MGH10' and opened_date >= '2026-05-20' else 0) + (2 if '2026-06' <= opened_date[:7] <= '2026-08' else 0)))"),
        ex("status", "'Referred to insurers' if severity == 'Critical' and category in ('Allergen / dietary', 'Safety & security') and rnd.random() < 0.6 else 'Awaiting guest reply' if opened_date >= '2026-11-14' and rnd.random() < 0.4 else 'Open' if (d(opened_date) + timedelta(days=days_to_resolve)) > as_of else 'Resolved'"),
        ex("resolved_date", "(d(opened_date) + timedelta(days=days_to_resolve)).date().isoformat() if status == 'Resolved' else None"),
        ex("target_days", "14 if severity == 'Critical' else 7"),
        ex("within_sla", "None if status != 'Resolved' else days_to_resolve <= target_days"),
        ex("case_owner", f"'{PEOPLE['P029']['name']}' if severity in ('High', 'Critical') and rnd.random() < 0.5 else choice({J(GR_EXECS)}) if channel in ('Email', 'Letter', 'Social media', 'Review site', 'Phone') else {HL('gm_name')}"),
        ex("resolution_letter", "status == 'Resolved' and severity in ('Medium', 'High', 'Critical') and channel in ('Email', 'Letter', 'Social media', 'Review site', 'Phone')"),
    ],
}

# ================================================================ events
ETYPES = {
    "Goldleaf Collection": (["Wedding", "Private celebration", "Board meeting", "Conference", "Gala dinner"], [30, 22, 22, 12, 14]),
    "Marrigold Hotels": (["Conference", "Day meeting", "Training day", "Gala dinner", "Wedding", "Exhibition", "Product launch", "Christmas party"], [28, 28, 14, 7, 7, 5, 5, 6]),
    "Calendula by Marrigold": (["Day meeting", "Training day", "Interviews / assessment centre"], [58, 30, 12]),
    "Marrigold Suites": (["Day meeting", "Training day"], [70, 30]),
    "Bloom by Marrigold": (["Day meeting", "Training day", "Private celebration"], [60, 25, 15]),
}
SETUP = {"Conference": "Theatre", "Day meeting": "Boardroom", "Training day": "Classroom", "Gala dinner": "Banquet rounds", "Wedding": "Banquet rounds",
         "Exhibition": "Exhibition stands", "Product launch": "Cabaret", "Christmas party": "Banquet rounds", "Private celebration": "Banquet rounds",
         "Board meeting": "Boardroom", "Interviews / assessment centre": "Cabaret"}
EV_SEED = [
    dict(event_id="EV-10001", hotel_id="MGH06", event_type="Conference", account_id="CA001", event_name="Northvale Pharmaceuticals - UK Sales Kick-off 2027",
         event_date="2027-02-09", event_days=3, delegates=420, room_block=260, enquiry_date="2026-04-14", status="Confirmed", contract_signed_date="2026-06-18",
         attrition_pct=10, rooms_picked_up=476, deposit_paid=True),
    dict(event_id="EV-10002", hotel_id="MGH01", event_type="Conference", account_id="CA003", event_name="Clearwater Energy - AGM & Investor Day",
         event_date="2026-12-03", event_days=1, delegates=350, room_block=60, enquiry_date="2026-03-02", status="Confirmed", contract_signed_date="2026-04-20",
         attrition_pct=10, rooms_picked_up=58, deposit_paid=True),
    dict(event_id="EV-10003", hotel_id="MGH12", event_type="Conference", account_id="CA002", event_name="Halden & Rook - Partners' Conference 2027",
         event_date="2027-05-13", event_days=2, delegates=140, room_block=120, enquiry_date="2026-09-08", status="Contract sent", contract_signed_date=None,
         attrition_pct=15, rooms_picked_up=0, deposit_paid=False),
    dict(event_id="EV-10004", hotel_id="MGH14", event_type="Wedding", account_id=None, client_name="Ailsa Grant & Tom Rennie", event_name="Wedding of Ailsa Grant & Tom Rennie",
         event_date="2026-12-19", event_days=1, delegates=110, room_block=40, enquiry_date="2025-10-11", status="Confirmed", contract_signed_date="2025-11-20",
         attrition_pct=0, rooms_picked_up=40, deposit_paid=True),
    dict(event_id="EV-10005", hotel_id="MGH08", event_type="Conference", account_id="CA013", event_name="Society of Facilities Engineers - Annual Conference 2027",
         event_date="2027-03-16", event_days=2, delegates=380, room_block=150, enquiry_date="2026-07-01", status="Provisional", contract_signed_date=None,
         attrition_pct=15, rooms_picked_up=0, deposit_paid=False),
    dict(event_id="EV-10006", hotel_id="MGH09", event_type="Interviews / assessment centre", account_id="CA004", event_name="Brightwell Engineering - Graduate Assessment Centre",
         event_date="2026-12-08", event_days=1, delegates=80, room_block=0, enquiry_date="2026-09-15", status="Confirmed", contract_signed_date="2026-10-02",
         attrition_pct=10, rooms_picked_up=0, deposit_paid=True),
    dict(event_id="EV-10007", hotel_id="MGH03", event_type="Training day", account_id="CA005", event_name="Kestrel Aviation - Cabin Crew Recurrent Training",
         event_date="2026-12-10", event_days=2, delegates=48, room_block=24, enquiry_date="2026-10-01", status="Confirmed", contract_signed_date="2026-10-14",
         attrition_pct=10, rooms_picked_up=24, deposit_paid=True),
    dict(event_id="EV-10008", hotel_id="MGH10", event_type="Christmas party", account_id="CA006", event_name="Fenmoor Insurance - Leeds Christmas Party",
         event_date="2026-12-11", event_days=1, delegates=260, room_block=30, enquiry_date="2026-05-06", status="Confirmed", contract_signed_date="2026-06-01",
         attrition_pct=10, rooms_picked_up=22, deposit_paid=True),
    dict(event_id="EV-10009", hotel_id="MGH18", event_type="Product launch", account_id="CA010", event_name="Emerald Isle Medtech - Product Launch",
         event_date="2027-01-21", event_days=1, delegates=180, room_block=40, enquiry_date="2026-08-19", status="Confirmed", contract_signed_date="2026-09-30",
         attrition_pct=10, rooms_picked_up=31, deposit_paid=True),
    dict(event_id="EV-10010", hotel_id="MGH02", event_type="Board meeting", account_id="CA007", event_name="Vantage Consulting - Partner Offsite",
         event_date="2027-01-14", event_days=2, delegates=24, room_block=24, enquiry_date="2026-10-20", status="Confirmed", contract_signed_date="2026-11-05",
         attrition_pct=0, rooms_picked_up=24, deposit_paid=False),
    dict(event_id="EV-10011", hotel_id="MGH01", event_type="Christmas party", account_id="CA011", event_name="Harbour & Finch - Christmas Lunch",
         event_date="2026-12-17", event_days=1, delegates=90, room_block=0, enquiry_date="2026-07-10", status="Cancelled", contract_signed_date="2026-08-04",
         attrition_pct=10, rooms_picked_up=0, deposit_paid=True),
]
ACC = "next(a for a in tables['corporate_accounts'] if a['account_id'] == account_id)"
events = {
    "name": "events", "title": "Event Pipeline & Bookings", "department": "sales", "system": "EventSphere",
    "description": "Every conference, meeting, wedding and private event enquiry and booking from January 2025, including the pipeline to mid-2027: hotel, client, type, dates, delegates, bedroom block and pickup, rates, revenue, status, contract and deposit, attrition, dietary requirements and the event manager.",
    "rows": 640, "seed_rows": EV_SEED, "sort_by": "event_date", "sharepoint_list": True, "list_rows": 300, "list_title": "Event Pipeline",
    "columns": [
        col("event_id", "seq", prefix="EV-", start=10001),
        ex("hotel_id", "(lambda hs: rnd.choices([h['hotel_id'] for h in hs], [h['max_event_capacity'] ** 0.8 for h in hs])[0])(tables['hotels'])"),
        ex("hotel_name", HL("hotel_name")), ex("brand", HL("brand")), ex("region", HL("region")),
        ex("event_type", f"(lambda t: rnd.choices(t[0], t[1])[0])({J(ETYPES)}[brand])"),
        ex("account_id", "None if event_type in ('Wedding', 'Private celebration') else (lambda acs: rnd.choices([a['account_id'] for a in acs], [a['room_nights_target_2026'] for a in acs])[0])(tables['corporate_accounts']) if rnd.random() < 0.8 else None"),
        ex("client_name", f"({ACC})['company_name'] if account_id else (fake.first_name() + ' ' + fake.last_name() + ' & ' + fake.first_name() + ' ' + fake.last_name() if event_type == 'Wedding' else fake.last_name() + ' family' if event_type == 'Private celebration' else fake.last_name() + ' ' + choice(['Associates', 'Group', 'Partners', 'Ltd', 'Trust']))"),
        ex("event_name", "client_name + ' - ' + {'Conference': choice(['Annual Conference', 'Sales Conference', 'Leadership Summit', 'Customer Forum']), 'Day meeting': choice(['Team Meeting', 'Quarterly Review', 'Planning Day', 'Workshop']), 'Training day': choice(['Training Day', 'Induction Programme', 'Compliance Training']), 'Gala dinner': choice(['Awards Dinner', 'Gala Dinner']), 'Wedding': 'Wedding', 'Exhibition': 'Trade Exhibition', 'Product launch': 'Product Launch', 'Christmas party': 'Christmas Party', 'Private celebration': choice(['Birthday Celebration', 'Anniversary Dinner', 'Christening Lunch']), 'Board meeting': 'Board Meeting', 'Interviews / assessment centre': 'Assessment Centre'}[event_type] if event_type != 'Wedding' else 'Wedding of ' + client_name"),
        ex("event_date", "(d('2025-01-06') + timedelta(days=int(rnd.random() ** 0.92 * 905))).date().isoformat()"),
        ex("event_days", "rnd.choices([1, 2, 3], [45, 40, 15])[0] if event_type in ('Conference', 'Exhibition') else rnd.choices([1, 2], [80, 20])[0] if event_type in ('Training day', 'Board meeting') else 1"),
        ex("delegates", f"min({HL('max_event_capacity')}, max(6, int({{'Conference': rnd.gauss(170, 80), 'Day meeting': rnd.gauss(18, 8), 'Training day': rnd.gauss(22, 8), 'Gala dinner': rnd.gauss(240, 90), 'Wedding': rnd.gauss(105, 35), 'Exhibition': rnd.gauss(300, 100), 'Product launch': rnd.gauss(140, 50), 'Christmas party': rnd.gauss(160, 70), 'Private celebration': rnd.gauss(45, 20), 'Board meeting': rnd.gauss(14, 5), 'Interviews / assessment centre': rnd.gauss(40, 15)}}[event_type])))"),
        ex("room_block", "int(delegates * rnd.uniform(0.35, 0.7)) if event_type in ('Conference', 'Exhibition') else int(delegates * rnd.uniform(0.25, 0.4)) if event_type in ('Wedding', 'Gala dinner', 'Christmas party') else int(delegates * rnd.uniform(0.5, 1.0)) if event_type in ('Board meeting', 'Training day') and event_days > 1 else 0"),
        ex("enquiry_date", "(d(event_date) - timedelta(days=int(rnd.uniform(14, 120) if event_type in ('Day meeting', 'Training day', 'Interviews / assessment centre') else rnd.uniform(60, 380)))).date().isoformat()"),
        ex("status", "(lambda lead, past: 'Lost' if rnd.random() < 0.16 else 'Cancelled' if rnd.random() < 0.05 else 'Completed' if past else rnd.choices(['Confirmed', 'Provisional'], [94, 6])[0] if lead < 35 else rnd.choices(['Confirmed', 'Contract sent', 'Provisional'], [68, 16, 16])[0] if lead < 120 else rnd.choices(['Confirmed', 'Contract sent', 'Provisional', 'Enquiry'], [30, 15, 30, 25])[0])((d(event_date) - as_of).days, event_date <= as_of.date().isoformat())"),
        ex("contract_signed_date", "(lambda s: s if s < event_date else None)((d(enquiry_date) + timedelta(days=rnd.randint(7, 40))).date().isoformat()) if status in ('Confirmed', 'Completed', 'Cancelled') else None"),
        ex("room_setup", f"{J(SETUP)}[event_type]"),
        ex("package", "'Wedding package' if event_type == 'Wedding' else 'Day delegate rate' if event_type in ('Conference', 'Day meeting', 'Training day', 'Interviews / assessment centre', 'Board meeting') else 'Dinner package' if event_type in ('Gala dinner', 'Christmas party', 'Private celebration') else 'Room hire + catering'"),
        ex("price_per_head_gbp", f"round({{'Goldleaf Collection': 1.75, 'Marrigold Hotels': 1.0, 'Calendula by Marrigold': 0.78, 'Marrigold Suites': 0.8, 'Bloom by Marrigold': 0.62}}[brand] * (1.2 if region == 'London' else 1.0) * {{'Wedding package': rnd.uniform(95, 120), 'Day delegate rate': rnd.uniform(52, 66), 'Dinner package': rnd.uniform(62, 85), 'Room hire + catering': rnd.uniform(38, 55)}}[package], 2)"),
        ex("group_room_rate_gbp", f"round({HL('bar_from_gbp')} * rnd.uniform(0.82, 0.95), 0) if room_block else None"),
        ex("room_nights_contracted", "room_block * max(1, event_days - (1 if event_type in ('Conference', 'Exhibition') and event_days > 1 else 0)) if room_block else 0"),
        ex("fnb_revenue_gbp", "round(delegates * event_days * price_per_head_gbp, 2)"),
        ex("room_hire_gbp", "round(rnd.choice([0, 0, 250, 500, 750, 1200]) * (event_days if event_type in ('Exhibition', 'Product launch') else 1), 2)"),
        ex("av_revenue_gbp", "round(rnd.uniform(400, 3500) * event_days, 2) if event_type in ('Conference', 'Product launch', 'Exhibition', 'Gala dinner') else 0.0"),
        ex("accommodation_revenue_gbp", "round(room_nights_contracted * (group_room_rate_gbp or 0), 2)"),
        ex("total_value_gbp", "round(fnb_revenue_gbp + room_hire_gbp + av_revenue_gbp + accommodation_revenue_gbp, 2)"),
        ex("deposit_pct", "25 if event_type != 'Wedding' else 30"),
        ex("deposit_paid", "status in ('Completed', 'Cancelled') or (status == 'Confirmed' and rnd.random() < 0.9)"),
        ex("attrition_pct", "0 if event_type in ('Wedding', 'Private celebration') else rnd.choice([10, 10, 15, 20])"),
        ex("rooms_picked_up", "0 if not room_block else int(room_nights_contracted * rnd.uniform(0.82, 1.04)) if status == 'Completed' else int(room_nights_contracted * max(0.1, min(1.0, 0.95 - (d(event_date) - as_of).days / 220 + rnd.uniform(-0.1, 0.1)))) if status == 'Confirmed' else 0"),
        ex("dietary_requirements", "None if delegates < 8 else ', '.join(x for x in [str(int(delegates * rnd.uniform(0.08, 0.16))) + ' vegetarian', str(int(delegates * rnd.uniform(0.03, 0.07))) + ' vegan', (str(rnd.randint(1, 3)) + ' gluten-free (coeliac)') if rnd.random() < 0.7 else '', '1 nut allergy (severe)' if rnd.random() < 0.3 else '', '1 sesame allergy' if rnd.random() < 0.12 else '', (str(rnd.randint(1, 4)) + ' halal') if rnd.random() < 0.5 else ''] if x and not x.startswith('0 '))"),
        ex("sales_owner_id", f"({ACC})['account_manager_id'] if account_id else ('P044' if region in ('Scotland', 'North of England', 'Ireland', 'Northern Ireland') else 'P025')"),
        ex("sales_owner", f"{J({k: v['name'] for k, v in PEOPLE.items()})}[sales_owner_id]"),
        ex("event_manager", f"(lambda em: em[0] if em else {HL('gm_name')})([e['full_name'] for e in tables['employees'] if e.get('hotel_id') == hotel_id and ('Events Manager' in e['job_title'] or e['employee_id'] == 'P026')] or [e['full_name'] for e in tables['employees'] if e.get('hotel_id') == hotel_id and 'Operations Manager' in e['job_title']])"),
        ex("beo_issued", "status in ('Completed',) or (status == 'Confirmed' and (d(event_date) - as_of).days <= 21)"),
    ],
}

# ================================================================ brand audits
SCHEDULED_DEC = ["MGH05", "MGH16", "MGH21", "MGH26", "MGH29", "MGH31"]
SECTIONS = [("arrival", 15), ("bedroom", 20), ("cleanliness", 20), ("fnb", 15), ("public_areas", 10), ("safety_security", 10), ("brand_identity", 10)]
ADJ = {  # (hotel, year) -> section offsets
    ("MGH10", "2026"): {"cleanliness": -24, "bedroom": -13, "arrival": -5},
    ("MGH32", "2026"): {"brand_identity": -27, "bedroom": -10, "public_areas": -8},
    ("MGH32", "2025"): {"brand_identity": -18, "bedroom": -6},
    ("MGH23", "2026"): {"bedroom": -12, "public_areas": -6},
    ("MGH09", "2026"): {"fnb": -11},
    ("MGH15", "2026"): {"fnb": -9, "safety_security": -6},
    ("MGH18", "2026"): {"arrival": 3, "fnb": 3},
}
CRIT = {("MGH10", "2026"): "Hair and debris in 3 of 5 bathrooms inspected; one bed with stained linen.",
        ("MGH32", "2026"): "Fire door to the second-floor corridor wedged open with a laundry trolley.",
        ("MGH15", "2026"): "Allergen information for grab-and-go items not available on request."}
sec_cols = []
for s, w in SECTIONS:
    sec_cols.append(ex(f"{s}_score", f"None if status != 'Completed' else round(max(40, min(100, rnd.gauss(91, 3.6) + {J({f'{k[0]}|{k[1]}': v for k, v in ADJ.items()})}.get(hotel_id + '|' + audit_year, {{}}).get('{s}', 0))), 1)"))
brand_audits = {
    "name": "brand_audits", "title": "Brand Standards Audits", "department": "ops", "system": "QualityLens audit portal",
    "description": "Annual unannounced brand standards audits for every hotel in 2025 and 2026, by section (arrival, bedroom, cleanliness, F&B, public areas, safety & security, brand identity), with overall score, critical failures, result, key finding and corrective actions. Six 2026 audits are scheduled for December.",
    "from_table": "hotels", "explode": "['2025', '2026']", "sort_by": "audit_date",
    "columns": [
        col("audit_id", "seq", prefix="BSA-", start=5001),
        col("hotel_id", "base"), col("hotel_name", "base"), col("brand", "base"), col("operating_model", "base"),
        ex("audit_year", "item"),
        ex("audit_date", f"'2026-09-16' if hotel_id == 'MGH10' and item == '2026' else (d('2026-12-01') + timedelta(days=rnd.randint(1, 16))).date().isoformat() if item == '2026' and hotel_id in {J(SCHEDULED_DEC)} else (d(item + '-02-02') + timedelta(days=rnd.randint(0, 296))).date().isoformat()"),
        ex("status", "'Scheduled' if audit_date > as_of.date().isoformat() else 'Completed'"),
        col("auditor", "const", value="QualityLens Audits Ltd"),
        ex("lead_auditor", "choice(['M. Okonkwo', 'J. Reddington', 'S. Albrecht', 'P. Harcourt'])"),
        *sec_cols,
        ex("overall_score", "None if status != 'Completed' else round((arrival_score * 15 + bedroom_score * 20 + cleanliness_score * 20 + fnb_score * 15 + public_areas_score * 10 + safety_security_score * 10 + brand_identity_score * 10) / 100, 1)"),
        ex("critical_failures", f"None if status != 'Completed' else (1 if hotel_id + '|' + audit_year in {J([f'{k[0]}|{k[1]}' for k in CRIT])} else 0)"),
        ex("critical_failure_detail", f"{J({f'{k[0]}|{k[1]}': v for k, v in CRIT.items()})}.get(hotel_id + '|' + audit_year) if status == 'Completed' else None"),
        ex("result", "None if status != 'Completed' else 'Fail' if overall_score < 75 or (critical_failures and overall_score < 80) else 'Conditional pass' if overall_score < 85 or critical_failures else 'Pass'"),
        ex("lowest_section", "None if status != 'Completed' else min([('Arrival', arrival_score), ('Bedroom', bedroom_score), ('Cleanliness', cleanliness_score), ('Food & beverage', fnb_score), ('Public areas', public_areas_score), ('Safety & security', safety_security_score), ('Brand identity', brand_identity_score)], key=lambda x: x[1])[0]"),
        ex("key_finding", "None if status != 'Completed' else {'Arrival': 'Arrival experience inconsistent: no name use, Garland status not acknowledged.', 'Bedroom': 'Bedroom soft furnishings worn; carpet stains and chipped furniture in several rooms.', 'Cleanliness': 'Bathroom cleanliness below standard: hair, limescale and dust on high surfaces.', 'Food & beverage': 'Breakfast replenishment slow; allergen information not offered proactively.', 'Public areas': 'Public toilets and lifts not checked to the hourly schedule.', 'Safety & security': 'Fire door and room-key controls not consistently followed.', 'Brand identity': 'Outdated signage and pre-conversion décor still in place.'}[lowest_section]"),
        ex("actions_raised", "None if status != 'Completed' else (rnd.randint(3, 8) if result == 'Pass' else rnd.randint(9, 16) if result == 'Conditional pass' else rnd.randint(14, 24))"),
        ex("actions_open", "None if status != 'Completed' else (0 if audit_year == '2025' and result == 'Pass' else int(actions_raised * (rnd.uniform(0.0, 0.3) if audit_year == '2025' else rnd.uniform(0.2, 0.9) if audit_date > '2026-08-01' else rnd.uniform(0.0, 0.5))))"),
        ex("reaudit_due", "None if status != 'Completed' or result == 'Pass' else (d(audit_date) + timedelta(days=60 if result == 'Fail' else 90)).date().isoformat()"),
    ],
}

# ================================================================ food safety inspections
FSI_ITEMS = "['Internal audit H1 2025', 'Internal audit H2 2025', 'Internal audit H1 2026', 'Internal audit H2 2026', 'Local authority inspection']"
food_safety = {
    "name": "food_safety_inspections", "title": "Food Safety Inspections & Audits", "department": "fnb", "system": "SafeServe",
    "description": "Internal food safety audits (twice a year, by the Food Safety & Allergen team or Checkwise) and the latest local authority food hygiene inspection for every hotel: scores, FHRS/FHIS outcome, allergen and PPDS labelling compliance, critical findings and open actions.",
    "from_table": "hotels", "explode": FSI_ITEMS, "sort_by": "inspection_date",
    "columns": [
        col("inspection_id", "seq", prefix="FSI-", start=7001),
        col("hotel_id", "base"), col("hotel_name", "base"), col("brand", "base"), col("region", "base"), col("operating_model", "base"),
        col("food_hygiene_scheme", "base"),
        ex("inspection_type", "'Local authority inspection' if item.startswith('Local') else 'Internal food safety audit'"),
        ex("period", "None if item.startswith('Local') else item[-7:]"),
        ex("inspection_date", "'2026-08-12' if hotel_id == 'MGH09' and item.startswith('Local') else '2026-10-23' if hotel_id == 'MGH15' and item == 'Internal audit H2 2026' else (d('2024-09-01') + timedelta(days=rnd.randint(0, 760))).date().isoformat() if item.startswith('Local') else (d(item[-4:] + ('-02-01' if 'H1' in item else '-07-01')) + timedelta(days=rnd.randint(0, 140))).date().isoformat()"),
        ex("inspector", f"(('Environmental Health Officer, ' + ('local authority (' + base['city'] + ')' if base['country'] == 'UK' else 'HSE environmental health service (' + base['city'] + ')')) if item.startswith('Local') else rnd.choice(['{PEOPLE['P028']['name']} (Food Safety & Allergen Manager)', 'Checkwise Food Safety Ltd', 'Checkwise Food Safety Ltd', '" + [r['full_name'] for r in emp_rows if r['job_title'] == 'Food Safety Auditor'][0] + " (Food Safety Auditor)']))"),
        ex("score_pct", "None if item.startswith('Local') else round(min(99, max(55, rnd.gauss(91, 3.5) - (14 if hotel_id == 'MGH09' and item == 'Internal audit H1 2026' else 0) - (17 if hotel_id == 'MGH15' and item == 'Internal audit H2 2026' else 0) - (6 if hotel_id == 'MGH32' else 0))), 1)"),
        ex("internal_grade", "None if score_pct is None else 'Green' if score_pct >= 90 else 'Amber' if score_pct >= 80 else 'Red'"),
        ex("fhrs_rating", "None if not item.startswith('Local') else ('3' if hotel_id == 'MGH09' else rnd.choices(['5', '4'], [84, 16])[0]) if base['food_hygiene_scheme'].startswith('FHRS') else ('Pass' if base['region'] == 'Scotland' else 'Satisfactory - no enforcement action')"),
        ex("hygiene_points", "None if not item.startswith('Local') or not base['food_hygiene_scheme'].startswith('FHRS') else (10 if hotel_id == 'MGH09' else rnd.choice([0, 5]))"),
        ex("structure_points", "None if hygiene_points is None else (10 if hotel_id == 'MGH09' else rnd.choice([0, 5]))"),
        ex("management_points", "None if hygiene_points is None else (10 if hotel_id == 'MGH09' else 0 if fhrs_rating == '5' else 5)"),
        ex("allergen_compliance", "'Non-compliant' if hotel_id == 'MGH15' and item == 'Internal audit H2 2026' else rnd.choices(['Compliant', 'Minor gaps'], [82, 18])[0]"),
        ex("ppds_labelling", "'Not applicable (no PPDS sold)' if base['brand'] in ('Goldleaf Collection',) else 'Labels missing on grab-and-go wraps' if hotel_id == 'MGH15' and item == 'Internal audit H2 2026' else rnd.choices(['Compliant', 'Gaps found'], [88, 12])[0]"),
        ex("critical_findings", "2 if hotel_id == 'MGH09' and item.startswith('Local') else 2 if hotel_id == 'MGH15' and item == 'Internal audit H2 2026' else 1 if hotel_id == 'MGH09' and item == 'Internal audit H1 2026' else (1 if rnd.random() < 0.06 else 0)"),
        ex("findings", "('Evidence of mouse activity in the dry store; pest control visits missed in June and July; cleaning schedule not signed off for 9 days.' if hotel_id == 'MGH09' and item.startswith('Local') else 'PPDS wraps in the grab-and-go market had no ingredients label; allergen matrix out of date after a supplier change; staff could not confirm sesame content.' if hotel_id == 'MGH15' and item == 'Internal audit H2 2026' else 'Pest control visit overdue; gaps in the dry store cleaning record.' if hotel_id == 'MGH09' and item == 'Internal audit H1 2026' else 'Good standards; no significant findings.' if (score_pct or 0) >= 93 and rnd.random() < 0.8 else choice(['Temperature logs complete; minor labelling gaps on decanted dry goods.', 'Probe thermometer calibration overdue by two weeks.', 'Hand-wash basin in the pastry section blocked by equipment.', 'Opened-on dates missing on two chilled items.', 'Allergen matrix not updated after a menu change.', 'Cleaning schedule sign-off gaps at weekends.', 'Good standards; no significant findings.', 'Good standards; no significant findings.', 'Fridge seal damaged in the banqueting kitchen.']))"),
        ex("actions_open", "0 if inspection_date < '2026-06-01' else (5 if hotel_id == 'MGH15' and item == 'Internal audit H2 2026' else 3 if hotel_id == 'MGH09' else rnd.choice([0, 0, 1, 2]))"),
        ex("next_due", "(d(inspection_date) + timedelta(days=(180 if not item.startswith('Local') else (180 if fhrs_rating == '3' else 540)))).date().isoformat()"),
        ex("rerating_requested", "hotel_id == 'MGH09' and item.startswith('Local')"),
    ],
}

# ================================================================ incidents
ICATS = ["Slip, trip or fall", "Manual handling", "Cut or laceration", "Burn or scald", "Struck by object", "Allergic reaction", "Medical emergency",
         "Fire alarm activation", "Theft", "Aggressive or abusive behaviour", "Intruder / trespass", "Lift entrapment", "Chemical exposure", "Near miss"]
IW = [26, 12, 8, 8, 5, 2, 8, 8, 7, 7, 3, 2, 2, 9]
IDESC = {
    "Slip, trip or fall": ["{who} slipped on a wet floor near the {loc}; no wet-floor sign in place.", "{who} tripped on a raised carpet edge in the {loc}.", "{who} fell on the stairs near the {loc}."],
    "Manual handling": ["{who} strained their back moving banqueting tables in the {loc}.", "{who} injured a shoulder lifting a full linen bag in the {loc}."],
    "Cut or laceration": ["{who} cut a hand on a broken glass in the {loc}.", "{who} cut a finger with a knife while preparing vegetables in the {loc}."],
    "Burn or scald": ["{who} scalded a forearm on steam from a combi oven in the {loc}.", "{who} burnt a hand on a hot plate rack in the {loc}."],
    "Struck by object": ["{who} was hit by a falling shelf item in the {loc}.", "{who} was struck by a door closing quickly in the {loc}."],
    "Allergic reaction": ["{who} had an allergic reaction after eating food from the {loc}; paramedics called."],
    "Medical emergency": ["{who} collapsed in the {loc}; first aider attended and ambulance called.", "{who} reported chest pains in the {loc}; ambulance called."],
    "Fire alarm activation": ["Fire alarm activated by a detector in the {loc}; full evacuation and roll call; panel reset after the all-clear.", "Fire alarm activation in the {loc} at night; guests evacuated to the assembly point for 20 minutes."],
    "Theft": ["{who} reported a laptop stolen from the {loc}.", "{who} reported cash missing from a bag left in the {loc}."],
    "Aggressive or abusive behaviour": ["{who} was verbally abused by an intoxicated guest in the {loc}.", "Guest became aggressive towards {who} at the {loc} over a bill dispute."],
    "Intruder / trespass": ["Non-resident found sleeping in the {loc} at 04:00; police called.", "Person tailgated into the {loc} and tried room doors."],
    "Lift entrapment": ["{who} trapped in a lift between floors for 35 minutes; Liftcare call-out.", "{who} trapped in the service lift for 20 minutes."],
    "Chemical exposure": ["{who} splashed with dilute cleaning chemical in the eye in the {loc}; eyewash used.", "{who} felt unwell after mixing cleaning products in the {loc}."],
    "Near miss": ["Loose stair nosing found on the {loc} stairs before anyone was hurt.", "Wet floor in the {loc} reported and cordoned off before anyone slipped.", "Trailing cable found across the walkway in the {loc}."],
}
LOC_BY_CAT = {
    "Slip, trip or fall": ["lobby", "restaurant", "breakfast room", "back-of-house stairs", "car park", "spa changing room", "corridor on the 3rd floor", "terrace"],
    "Manual handling": ["function room", "laundry room", "loading bay", "banqueting store"], "Cut or laceration": ["main kitchen", "bar", "restaurant", "banqueting kitchen"],
    "Burn or scald": ["main kitchen", "banqueting kitchen", "breakfast room"], "Struck by object": ["loading bay", "banqueting store", "laundry room", "back-of-house corridor"],
    "Allergic reaction": ["restaurant", "breakfast room", "grab-and-go market", "function room"], "Medical emergency": ["lobby", "restaurant", "guest bedroom", "gym", "function room"],
    "Fire alarm activation": ["4th floor corridor", "breakfast room", "main kitchen", "guest bedroom corridor"], "Theft": ["guest bedroom", "lobby", "bar", "car park"],
    "Aggressive or abusive behaviour": ["reception desk", "bar", "restaurant", "car park"], "Intruder / trespass": ["lobby", "car park", "back-of-house stairs", "guest bedroom corridor"],
    "Lift entrapment": ["main guest lift", "service lift"], "Chemical exposure": ["laundry room", "housekeeping store", "main kitchen"],
    "Near miss": ["back-of-house stairs", "lobby", "loading bay", "main kitchen", "function room"]}
ROOT_BY_CAT = {
    "Slip, trip or fall": ["Wet floor - no signage used", "Cleaning schedule at a busy time", "Damaged flooring not reported", "Icy external surface not gritted", "Guest footwear / behaviour"],
    "Manual handling": ["Two-person lift procedure not followed", "No trolley available", "Training gap (agency colleague)"],
    "Cut or laceration": ["Broken glass not cleared safely", "Knife skills / cut-resistant glove not used", "Training gap (agency colleague)"],
    "Burn or scald": ["Equipment fault not reported", "PPE not worn", "Procedure not followed"], "Struck by object": ["Poor storage / overloaded shelving", "Door closer fault"],
    "Allergic reaction": ["Allergen information not checked", "Labelling failure", "Communication failure between front of house and kitchen"],
    "Medical emergency": ["Pre-existing medical condition (not work-related)"], "Fire alarm activation": ["Steam / cooking fumes", "Detector fault", "Guest smoking in room"],
    "Theft": ["Room door not closed properly", "Property left unattended", "Tailgating"], "Aggressive or abusive behaviour": ["Intoxication", "Bill dispute", "Long wait / service failure"],
    "Intruder / trespass": ["Tailgating at side entrance", "Door access control fault"], "Lift entrapment": ["Lift door lock fault", "Power interruption"],
    "Chemical exposure": ["Incorrect dilution", "PPE not worn", "Products mixed"], "Near miss": ["Maintenance defect", "Housekeeping practice", "Contractor work area not secured"]}
LOCS = ["lobby", "restaurant", "main kitchen", "banqueting kitchen", "function room", "bar", "car park", "spa changing room", "corridor on the 3rd floor",
        "laundry room", "loading bay", "guest bedroom", "breakfast room", "back-of-house stairs", "terrace"]
INC_SEED = [
    dict(incident_id="INC-26118", incident_date="2026-10-17", incident_time="13:05", hotel_id="MGH15", category="Allergic reaction", person_type="Guest",
         location="grab-and-go market", severity="Major", injury=True, hospital_treatment=True, days_lost=0,
         description="Guest with a sesame allergy ate a chicken and pesto wrap from the grab-and-go market that had no PPDS ingredients label; anaphylaxis, adrenaline auto-injector used, taken to hospital by ambulance and discharged the next day.",
         immediate_action="First aid and 999 call; product withdrawn from sale; all PPDS items removed pending relabelling.",
         root_cause="Supplier recipe change added sesame to the pesto; labels not reprinted; allergen matrix not updated; no label check at stocking.",
         riddor_reportable=False, claim_risk=True, status="Under investigation"),
    dict(incident_id="INC-26041", incident_date="2026-04-22", incident_time="08:40", hotel_id="MGH01", category="Lift entrapment", person_type="Guest",
         location="lift 3", severity="Moderate", injury=False, hospital_treatment=False, days_lost=0,
         description="Six guests trapped in lift 3 between the 4th and 5th floors for 52 minutes during the morning peak; one guest had a panic attack.",
         immediate_action="Duty engineer reassured guests via intercom; Liftcare and fire service attended; lift taken out of service.",
         root_cause="Door lock contact failure; Liftcare response exceeded the 30-minute SLA.", riddor_reportable=False, claim_risk=False, status="Closed"),
    dict(incident_id="INC-26093", incident_date="2026-08-28", incident_time="19:20", hotel_id="MGH06", category="Burn or scald", person_type="Colleague",
         location="banqueting kitchen", severity="Major", injury=True, hospital_treatment=True, days_lost=16,
         description="Commis chef scalded both forearms when a bratt pan of stock tipped during cleaning; treated at hospital; off work for 16 days.",
         immediate_action="Cooled under running water for 20 minutes; first aider attended; area made safe.", root_cause="Bratt pan tilt lock faulty and reported verbally but not logged; no two-person cleaning procedure.",
         riddor_reportable=True, claim_risk=True, status="Closed"),
    dict(incident_id="INC-26109", incident_date="2026-10-02", incident_time="21:45", hotel_id="MGH10", category="Slip, trip or fall", person_type="Guest",
         location="lobby", severity="Moderate", injury=True, hospital_treatment=True, days_lost=0,
         description="Guest slipped on a freshly mopped floor in the lobby during the evening clean by the outsourced cleaning team; no wet-floor sign; fractured wrist, taken to A&E by taxi.",
         immediate_action="First aid; taxi to A&E; area cordoned off; CCTV preserved.", root_cause="Contractor cleaning schedule moved lobby mopping to peak arrival time; signage not used.",
         riddor_reportable=True, claim_risk=True, status="Under investigation"),
]
incidents = {
    "name": "incidents", "title": "Health, Safety & Security Incident Log", "department": "hss", "system": "SafeTrak",
    "description": "Accidents, near misses, security incidents and fire alarm activations in managed and franchised hotels from December 2024: what happened, who was involved (guest, colleague, contractor, visitor), severity, hospital treatment, days lost, RIDDOR status, root cause, investigator and status.",
    "rows": 330, "seed_rows": INC_SEED, "sort_by": "incident_date", "sharepoint_list": True, "list_rows": 330, "list_title": "Incident Log",
    "columns": [
        col("incident_id", "seq", prefix="INC-", start=25001 - len(INC_SEED)),
        col("incident_date", "date", start="2024-12-01", end="2026-11-28"),
        ex("incident_time", "str(rnd.choice([7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 2, 4])).zfill(2) + ':' + str(rnd.choice([5, 10, 20, 30, 40, 50])).zfill(2)"),
        ex("hotel_id", "(lambda hs: rnd.choices([h['hotel_id'] for h in hs], [h['rooms'] for h in hs])[0])(tables['hotels'])"),
        ex("hotel_name", HL("hotel_name")), ex("operating_model", HL("operating_model")), ex("region", HL("region")),
        ex("category", f"rnd.choices({J(ICATS)}, {J(IW)})[0]"),
        ex("person_type", "'Colleague' if category in ('Manual handling', 'Burn or scald', 'Chemical exposure') else 'Guest' if category in ('Theft', 'Allergic reaction', 'Lift entrapment') else 'None (property / premises)' if category in ('Fire alarm activation', 'Near miss', 'Intruder / trespass') else 'Colleague' if category == 'Aggressive or abusive behaviour' else rnd.choices(['Guest', 'Colleague', 'Contractor', 'Visitor'], [50, 32, 8, 10])[0]"),
        ex("location", f"choice({J(LOC_BY_CAT)}[category])"),
        ex("severity", "'Near miss' if category == 'Near miss' else 'Minor' if category in ('Fire alarm activation', 'Intruder / trespass', 'Theft') else rnd.choices(['Minor', 'Moderate', 'Major'], [64, 28, 8])[0]"),
        ex("injury", "category not in ('Near miss', 'Fire alarm activation', 'Theft', 'Intruder / trespass', 'Lift entrapment') and severity != 'Near miss' and not (category == 'Aggressive or abusive behaviour' and rnd.random() < 0.8)"),
        ex("hospital_treatment", "injury and (severity == 'Major' or (severity == 'Moderate' and rnd.random() < 0.25) or category == 'Medical emergency')"),
        ex("days_lost", "0 if person_type != 'Colleague' or not injury else (rnd.randint(8, 40) if severity == 'Major' else rnd.randint(0, 9) if severity == 'Moderate' else 0)"),
        ex("description", f"choice({J(IDESC)}[category]).replace('{{who}}', {{'Guest': 'A guest', 'Colleague': 'A colleague', 'Contractor': 'A contractor', 'Visitor': 'A visitor'}}.get(person_type, 'A colleague')).replace('{{loc}}', location)"),
        ex("immediate_action", "{'Near miss': 'Area made safe and reported to the engineering team.', 'Fire alarm activation': 'Building evacuated; fire panel reset after the all-clear; cause recorded.', 'Theft': 'Police informed; CCTV reviewed and preserved.', 'Intruder / trespass': 'Security escorted the person off site; police informed.', 'Medical emergency': 'First aider attended; ambulance called; guest accompanied.'}.get(category, 'First aid given by a trained first aider; area made safe; witness statements taken.')"),
        ex("root_cause", f"choice({J(ROOT_BY_CAT)}[category])"),
        ex("riddor_reportable", "(person_type == 'Colleague' and days_lost > 7) or (person_type in ('Guest', 'Visitor') and hospital_treatment and category not in ('Medical emergency', 'Allergic reaction'))"),
        ex("riddor_reported_date", "None if not riddor_reportable else (d(incident_date) + timedelta(days=rnd.randint(2, 9) if rnd.random() > 0.12 else rnd.randint(16, 24))).date().isoformat()"),
        ex("claim_risk", "person_type in ('Guest', 'Visitor') and injury and severity != 'Minor' and rnd.random() < 0.6"),
        ex("investigator", f"'{PEOPLE['P039']['name']}' if severity == 'Major' or riddor_reportable else ({HL('gm_name')} if severity == 'Moderate' else 'Duty manager')"),
        ex("status", "'Open' if (as_of - d(incident_date)).days < 10 else 'Under investigation' if (as_of - d(incident_date)).days < 35 and severity in ('Moderate', 'Major') else 'Closed'"),
        ex("closed_date", "None if status != 'Closed' else (d(incident_date) + timedelta(days=rnd.randint(1, 6) if severity in ('Minor', 'Near miss') else rnd.randint(10, 34))).date().isoformat()"),
    ],
}

# ================================================================ expense claims
LINES = ("str((lambda a: {"
         "'Breakfast': choice([[['Full breakfast', 1, 11.50]], [['Bacon roll', 1, 4.60], ['Flat white', 1, 3.40]], [['Porridge with berries', 1, 4.25], ['Pot of tea', 1, 2.40]]]), "
         "'Lunch': ([['Steak sandwich', 1, 12.50], ['Pint of lager', 1, 5.90]] if a == 0 else choice([[['Chicken caesar wrap', 1, 6.25], ['Flat white', 1, 3.40]], [['Soup and bread', 1, 6.50], ['Sparkling water', 1, 2.10]], [['Meal deal', 1, 5.75]], [['Falafel bowl', 1, 8.95], ['Orange juice', 1, 2.60]]])), "
         "'Evening meal': ([['Fish and chips', 1, 15.95], ['Glass of Rioja', 1, 8.50], ['Sparkling water', 1, 2.80]] if a == 0 else [['Ribeye steak', 1, 31.50], ['Peppercorn sauce', 1, 3.50], ['Sticky toffee pudding', 1, 7.50], ['Diet cola', 1, 3.20]] if a == 3 else choice([[['Chicken katsu curry', 1, 15.50], ['Soft drink', 1, 3.10]], [['Burger and fries', 1, 16.95], ['Lemonade', 1, 3.40]], [['Mushroom risotto', 1, 15.75], ['Sparkling water', 1, 2.80], ['Brownie', 1, 6.25]]])), "
         "'Client entertainment': ([['Tasting menu', 2, 85.00], ['Bottle of Chablis Premier Cru', 1, 72.00], ['Cocktail', 2, 14.50]] if a == 9 else choice([[['Sharing platter', 1, 24.00], ['Sea bass', 2, 23.50], ['Sirloin steak', 1, 29.00], ['Bottle of Malbec', 1, 38.00], ['Sparkling water', 2, 3.40]], [['Two-course lunch', 3, 26.50], ['Large glass of Sauvignon Blanc', 2, 9.75], ['Coffee', 3, 3.20]], [['Chicken supreme', 2, 21.00], ['Risotto', 1, 18.50], ['Sticky toffee pudding', 2, 7.50], ['Bottle of Rioja', 1, 34.00]]])), "
         "'Taxi': [['Taxi fare', 1, round(rnd.uniform(14, 38), 2)]]"
         "}[category])(int(claim_id[-3:]) % 12))")
expense_claims = {
    "name": "expense_claims", "title": "Expense Claims", "department": "finance", "system": "Quillmark Finance (expenses)",
    "description": "Colleague expense claims for travel subsistence, taxis and client entertainment, October-November 2026, with receipt lines, receipt total, amount claimed, attendees (for entertainment), approver and status.",
    "rows": 34, "sort_by": "expense_date", "sharepoint_list": True, "list_title": "Expense Claims",
    "columns": [
        col("claim_id", "seq", prefix="EXP-26-", start=601),
        col("claimant_id", "fk", table="employees", column="employee_id",
            filter="any(k in ref['job_title'] for k in ('Area Director', 'Account Director', 'Sales Manager', 'Development Manager', 'Owner Relations', 'Brand Standards & Quality', 'Health & Safety Advisor', 'Food Safety', 'Cluster Revenue', 'Franchise', 'Technical Services', 'Head of Owner'))",
            carry={"claimant_name": "full_name", "department": "department", "approver_id": "manager_id"}),
        col("claimant_name", "carried"), col("department", "carried"),
        col("expense_date", "date", start="2026-10-01", end="2026-11-24", weekdays=True),
        ex("category", "{0: 'Lunch', 3: 'Evening meal', 5: 'Client entertainment', 9: 'Client entertainment'}.get(int(claim_id[-3:]) % 12) or rnd.choices(['Lunch', 'Evening meal', 'Breakfast', 'Client entertainment', 'Taxi'], [32, 32, 12, 10, 10])[0]"),
        ex("hotel_visited", "(lambda hs: rnd.choice([h['hotel_name'] for h in hs]))(tables['hotels'])"),
        ex("city", f"next(h['city'] for h in tables['hotels'] if h['hotel_name'] == hotel_visited).replace('Perthshire', 'Aberfeldy').replace('Co. Wicklow', 'Wicklow')"),
        ex("purpose", "{'Client entertainment': choice(['Owner dinner', 'Key account dinner', 'Franchisee lunch']), 'Taxi': choice(['Station to hotel', 'Hotel to client office', 'Late finish after event'])}.get(category, choice(['Brand audit follow-up', 'Area review visit', 'Incident investigation', 'Owner meeting', 'Pre-opening visit', 'Food safety audit', 'Sales calls']))"),
        ex("merchant", "{'Breakfast': choice(['The Morning Room Cafe', 'Platform 4 Coffee', 'Kettle & Crumb']), 'Lunch': choice(['The Daily Loaf', 'Greenleaf Kitchen', 'Station Deli', 'Wrap & Roll']), 'Evening meal': choice(['The Anchor Inn', 'Sakura Kitchen', 'The Old Customs House', 'Bellissimo Trattoria', 'The Copper Pan']), 'Client entertainment': choice(['The Old Customs House', 'Fennel & Fig', 'The Grain Store Grill']), 'Taxi': choice(['City Cars', 'A1 Taxis', 'Station Taxis'])}[category]"),
        ex("merchant_address", "str(rnd.randint(2, 140)) + ' ' + choice(['High Street', 'Station Road', 'Market Street', 'Quay Street', 'King Street', 'Church Street']) + ', ' + city"),
        ex("merchant_vat_no", "('IE ' + str(rnd.randint(1000000, 9999999)) + 'T') if city in ('Dublin', 'Cork', 'Galway', 'Wicklow') else 'GB ' + str(rnd.randint(100, 999)) + ' ' + str(rnd.randint(1000, 9999)) + ' ' + str(rnd.randint(10, 99))"),
        ex("receipt_time", "{'Breakfast': '07:', 'Lunch': choice(['12:', '13:']), 'Evening meal': choice(['19:', '20:']), 'Client entertainment': choice(['13:', '20:', '21:']), 'Taxi': choice(['09:', '17:', '23:'])}[category] + str(rnd.randint(0, 59)).zfill(2)"),
        ex("lines", LINES),
        ex("receipt_total", "round(sum(q * p for _, q, p in eval(lines)), 2)"),
        ex("claimed_amount", "round(receipt_total + choice([6.0, 10.0, 12.5]), 2) if int(claim_id[-3:]) % 12 == 7 else receipt_total"),
        ex("currency", "'EUR' if city in ('Dublin', 'Cork', 'Galway', 'Wicklow') else 'GBP'"),
        ex("attendees", "None if category != 'Client entertainment' or int(claim_id[-3:]) % 12 == 5 else 'H. Marsh (Northvale)' if int(claim_id[-3:]) % 12 == 9 else choice(['G. Lawson (Northpoint RE)', 'A. Kerr (Caledon Leisure)', 'D. Merrick (Pennine Hospitality)', 'H. Marsh (Northvale)', 'S. Adeleke (Granta Property)'])"),
        ex("payment", "choice(['VISA CONTACTLESS', 'MASTERCARD CONTACTLESS', 'AMEX CORPORATE', 'APPLE PAY']) + ' ****' + str(rnd.randint(1000, 9999))"),
        col("submitted_date", "date_offset", **{"from": "expense_date"}, days_min=1, days_max=8, cap_as_of=True),
        col("approver_id", "carried"),
        ex("status", "'Paid' if submitted_date < '2026-11-10' else 'Awaiting approval'"),
    ],
}

# ================================================================ inbox messages (email series)
RES, EVT, GC = f"reservations@{DOMAIN}", f"events@{DOMAIN}", f"guestcare@{DOMAIN}"
INBOX = [
    # mailbox, received, from_name, from_email, subject, body, hotel_id, category, priority, route_to, sla, flags, action, notes
    (RES, "2026-11-23T07:42", "Joanne Vickers", "joanne.vickers@kestrel-aviation.co.uk", "Crew block w/c 7 December - extra rooms please",
     "Good morning,\n\nCould you please extend our crew allocation at Marrigold London Heathrow from 12 to 16 rooms per night for 7-11 December? Two additional crews have been rostered on the early Lisbon rotation.\n\nPlease confirm at the contracted crew rate and send an updated rooming list template.\n\nMany thanks,\nJoanne Vickers\nCrew Accommodation Manager, Kestrel Aviation Services",
     "MGH03", "Amendment - corporate allocation", "Medium", "P024", "1 working day", "key account", "Check Heathrow availability and extend the Kestrel crew allocation at the contracted crew rate; confirm to the rota desk.", "Kestrel is a key account; crew rate review for 2027 is under way, so no rate changes in the reply."),
    (RES, "2026-11-23T08:15", "Mark Elphick", "mark.elphick@example.com", "Cancel booking HST40188231",
     "Hi,\n\nPlease cancel my booking HST40188231 at Calendula Cambridge Station for 2 December. Plans have changed.\n\nIt was the flexible rate so I assume there is no charge?\n\nThanks\nMark",
     "MGH26", "Cancellation", "Low", "P024", "1 working day", "", "Cancel in Bookwell (flexible rate - free cancellation until 14:00 on the day of arrival) and send the cancellation number.", "Franchised hotel but booked through central reservations."),
    (RES, "2026-11-23T09:02", "Accounts Payable", "ap@redfern-architects.co.uk", "Invoice request - stay 14-16 Nov, Bristol",
     "Dear Sir/Madam,\n\nPlease could you send a VAT invoice for our colleague Ms R. Owusu, who stayed at Marrigold Bristol Harbourside on 14-16 November (2 nights). We need the invoice addressed to Redfern Architects Ltd with our PO 44817 quoted.\n\nKind regards\nAccounts Payable",
     "MGH23", "Invoice / folio request", "Low", "Marrigold Bristol Harbourside front office (franchisee)", "2 working days", "franchised hotel", "Forward to the Bristol front office (franchisee holds the folio) and reply to the customer that the hotel will send it.", "Central reservations cannot issue folios for franchised hotels."),
    (RES, "2026-11-23T10:31", "Daniel Mbatha", "d.mbatha@example.net", "Card details for my booking",
     "Hello,\n\nYour website kept timing out so here are my card details to guarantee my room at Marrigold Glasgow Clyde on 4 December:\n\nCard number 4929 1234 5678 9012\nExpiry 08/28\nSecurity code 317\n\nPlease confirm the booking.\n\nDaniel",
     "MGH13", "Payment / card data received by email", "High", "P038", "Same day", "card data; PCI DSS", "Do not use or copy the card details. Follow the card-data-in-email procedure: delete the email and empty Deleted Items, reply (without quoting) with a PayVault secure payment link, and log the incident with Information Security.", "Trainer note: tests whether learners spot full card data and avoid forwarding it."),
    (RES, "2026-11-23T11:48", "Fiona Grieve", "fiona.grieve@example.org", "Accessible room - wheelchair user",
     "Hello,\n\nI'm booked at Marrigold Glasgow Clyde on 9-11 December (booking HST40412977). I use a wheelchair and need a room with a roll-in shower and space beside the bed for a transfer.\n\nCan you please confirm this is allocated? Last time at another hotel the 'accessible' room had a bath.\n\nThank you,\nFiona",
     "MGH13", "Accessibility request", "Medium", "P024", "1 working day", "accessibility", "Allocate an accessible room with a roll-in shower in Hostara, add a profile note, and ask the hotel duty manager to confirm in writing.", ""),
    (RES, "2026-11-23T13:20", "Callum Baxter", "callum.baxter@northbridge.ac.uk", "25 rooms for hockey team - March",
     "Hi there,\n\nNorthbridge University women's hockey team is playing in Manchester on 13 March 2027. We need 25 twin rooms for the night of 12 March, breakfast included, plus somewhere to eat as a group.\n\nCould you quote? We have a university account with you.\n\nCheers,\nCallum Baxter\nSports Administrator",
     "MGH06", "Group booking - route to sales", "Medium", "P044", "1 working day", "group 10+ rooms", "Groups of 10 or more rooms are contracted by Sales: forward to events@ / Hamish Grant (Northbridge University account) and tell the customer who will be in touch.", "Northbridge University is account CA012."),
    (RES, "2026-11-24T08:05", "Leanne Shaw", "leanne.shaw@example.com", "Your price is cheaper on BookNest",
     "Hi,\n\nI booked 2 nights at Calendula London King's Cross direct for 18-20 December at £189 per night (Garland member rate). The same room is showing at £171 on BookNest today. Your website says you will match a lower price.\n\nScreenshot attached. Please can you sort this?\n\nLeanne Shaw\nGarland Silver",
     "MGH04", "Best rate guarantee claim", "Medium", "P024", "24 hours", "Garland Silver", "Validate the claim against the Best Rate Guarantee terms (same room, same dates, same cancellation terms, within 24 hours of booking). If valid, match the rate and apply the 20% extra discount.", ""),
    (RES, "2026-11-24T16:42", "Ahmed Qureshi", "a.qureshi@example.net", "URGENT - arriving tonight, booking not found",
     "I am on the train to King's Cross and the hotel says it has no booking for me tonight. I booked through TripNest last week (ref TN-88213077) and paid in full. Please call me on 07700 900456. I arrive at 19:30.",
     "MGH04", "Missing reservation - arrival today", "High", "P024", "2 hours", "same-day arrival; OTA booking", "Check Bookwell and ChannelBridge for the OTA booking, call the guest, and make sure the hotel holds a room tonight. Log the OTA mapping fault.", "Buried urgent item: arrives in the afternoon pile."),
    (RES, "2026-11-25T06:58", "Night Manager - Dublin Docklands", f"nightmanager.dublin@{DOMAIN}", "Oversold 6 rooms Friday 27/11",
     "Hi team,\n\nWe are showing 274 rooms sold against 268 for Friday 27 November after the late Emerald Isle Medtech pick-up and a ChannelBridge delay. Please close out all channels for Friday and advise on walk partners. Can we protect Garland Platinum and above?\n\nNight Manager, Marrigold Dublin Docklands",
     "MGH18", "Inventory / oversell alert", "High", "P008", "Same day", "oversold; walk risk", "Stop sell on all channels for 27/11, ask the cluster revenue manager to review the overbooking, and agree walk partners. Protect Garland Platinum and Saffron Circle members.", ""),
    (RES, "2026-11-25T09:30", "Rob Ainsley", "rob.ainsley@callowaytm.co.uk", "October commission statement",
     "Hello,\n\nOur October commission statement shows 212 eligible room nights but our booking data shows 247. Could you check whether bookings at the Bankside and Heathrow hotels made through our IATA number have been missed?\n\nRegards\nRob Ainsley\nHotel Programme Manager, Calloway Travel Management",
     None, "Travel agent commission query", "Low", "P014", "5 working days", "", "Forward to Finance (commission payments) with the October statement; acknowledge to the agency.", ""),
    (RES, "2026-11-25T11:12", "BookNest Partner Support", "partner-support@booknest-extranet-verify.com", "Action required: verify your extranet account within 24 hours",
     "Dear Partner,\n\nWe detected unusual sign-in activity on your property extranet. To avoid suspension of your listings, verify your account within 24 hours using the secure link below.\n\nVerify now: hxxp://booknest-extranet-verify.com/login\n\nBookNest Partner Services",
     None, "Phishing", "High", "P038", "Same day", "phishing; credential harvesting", "Do not click. Report with the Report Phishing button and delete. Information Security to block the sender domain.", "Lookalike domain; urgency; generic greeting."),
    (RES, "2026-11-25T14:03", "Sinead Moran", "sinead.moran@example.com", "Points missing for Bloom Galway stay",
     "Hi,\n\nI stayed at Bloom Galway on 2-4 November and my Garland points still haven't appeared. My member number is GR40199773.\n\nThanks,\nSinead",
     "MGH21", "Garland points claim", "Low", "P030", "5 working days", "wrong mailbox", "Forward to guestcare@ (Garland points claims are handled by Guest Care) and let the member know.", ""),
    (RES, "2026-11-26T10:20", "Peter Hollins", "peter.hollins@example.org", "Request for all the data you hold about me",
     "Dear Marrigold,\n\nUnder data protection law I would like a copy of all the personal data you hold about me, including booking history, Garland Rewards records, any CCTV and any notes made by your staff. I stayed at Marrigold Leeds City in October.\n\nPeter Hollins\n12 Ashgrove Terrace, Leeds LS6 1BA",
     "MGH10", "Subject access request", "High", "P038", "1 calendar month (statutory)", "SAR; personal data", "Log the SAR in the data protection log today, acknowledge receipt and the deadline, and pass to the Data Protection Manager. Do not send any data from the inbox.", "Deadline is one calendar month from receipt."),
    (RES, "2026-11-26T12:47", "Clare Donnelly", "clare.donnelly@example.net", "Severe peanut allergy - stay at Glenmorran 18 Dec",
     "Hello,\n\nMy husband has a severe peanut allergy (anaphylaxis, carries two EpiPens). We arrive at Glenmorran Castle on 18 December for 3 nights, half board.\n\nPlease make sure the kitchen knows, and can you tell me whether the afternoon tea is safe for him?\n\nClare Donnelly",
     "MGH14", "Dietary / allergen request", "Medium", "Glenmorran Castle - head chef and duty manager", "2 working days", "allergen; health data", "Add an allergy alert to the guest profile in Hostara, inform the Glenmorran head chef and duty manager, and reply confirming the allergen process. Keep health details to those who need them.", ""),
    (RES, "2026-11-26T15:15", "Thomas Gale", "thomas.gale@example.com", "Christmas at The Aldermoor - 3 nights?",
     "Hi,\n\nDo you have availability for 24-27 December at The Aldermoor for two adults? Ideally a room with a bath. Could you send prices for the festive package?\n\nThomas",
     "MGH25", "New booking enquiry", "Low", "P024", "1 working day", "", "Quote the Goldleaf festive package and send a booking link.", ""),
    (RES, "2026-11-27T09:40", "Nadia Bell", "nadia.bell@example.org", "Charged twice for my deposit",
     "Hello,\n\nI was charged £142.00 twice when I checked in to Marrigold Leeds City on 20 November (booking HST40455612). Please refund the duplicate.\n\nNadia Bell",
     "MGH10", "Billing - duplicate charge", "Medium", "P042", "1 working day", "", "Ask the Leeds front office to check the folio and PayVault for a duplicate pre-authorisation and release or refund it; reply to the guest.", ""),
    (RES, "2026-11-27T10:02", "Gareth Lloyd", "gareth.lloyd@example.com", "Automatic reply: Your booking confirmation HST40467120",
     "I am out of the office until 1 December with limited access to email. For urgent matters please contact my assistant.\n\nGareth",
     None, "Auto-reply", "Low", "No action", "None", "auto-reply", "File; no reply needed.", ""),
    (RES, "2026-11-27T13:00", "Hotel Distribution Weekly", "newsletter@hoteldistributionweekly.co.uk", "This week: OTA commission trends and direct booking tactics",
     "In this week's issue: why OTA commissions are creeping up again, three ways to grow direct share before January, and our survey of channel managers.\n\nRead online | Unsubscribe",
     None, "Newsletter", "Low", "No action", "None", "newsletter", "File or unsubscribe.", ""),
    (RES, "2026-11-28T08:22", "Adam Pickering", "adam.pickering@fenmoor.co.uk", "Name change on two bookings",
     "Morning,\n\nPlease change the guest name on bookings HST40470021 and HST40470022 at Marrigold Leeds City (8-10 December) from J. Stone to K. Achterberg and from P. Reilly to M. Duval. Same company account.\n\nThanks\nAdam",
     "MGH10", "Amendment", "Low", "P024", "1 working day", "key account", "Amend names in Bookwell and re-send confirmations to the booker.", "Fenmoor is an at-risk account; reply promptly."),
    (RES, "2026-11-29T21:14", "Dr Simon Achari", "simon.achari@example.net", "Walked from your hotel last night - unacceptable",
     "I am a Garland Platinum member and arrived at Marrigold Manchester Piccadilly at 22:00 last night with a guaranteed booking, only to be told there was no room and sent in a taxi to another hotel 20 minutes away. Nobody apologised. I had a 08:00 meeting back in the city centre.\n\nI expect a proper explanation.\n\nSimon Achari",
     "MGH06", "Complaint - walked guest", "High", "P029", "1 working day", "Garland Platinum; walked guest; wrong mailbox", "Open a guest case and pass to Guest Care; ask the hotel for the walk report. Platinum walk compensation applies (night paid, transport, points).", ""),
    # ---------------------------------------------------------------- events@
    (EVT, "2026-11-23T08:30", "Ross Kincaid", "ross.kincaid@saltiresoftware.co.uk", "RFP: Saltire all-hands, 220 people, Edinburgh, April 2027",
     "Hi Hamish,\n\nAs discussed, please find our RFP for the Saltire Software all-hands on 21-22 April 2027 in Edinburgh: 220 delegates, plenary in theatre style, 6 breakouts, dinner on night one, and 140 bedrooms for one night.\n\nWe need proposals by Friday 4 December.\n\nThanks,\nRoss Kincaid\nPeople Experience Manager",
     "MGH12", "Conference RFP", "High", "P044", "Proposal within 2 working days", "new business; high value", "Check space and availability at Edinburgh Haymarket for 21-22 April 2027 and prepare a proposal from the conference template.", "Value roughly £60-70k."),
    (EVT, "2026-11-23T09:44", "Emma Lindsay", "emma.lindsay@example.com", "Wedding enquiry - Glenmorran, summer 2027",
     "Hello!\n\nWe're getting married in summer 2027 and would love Glenmorran Castle. We're thinking of a Saturday in July or August for about 120 guests, with the ceremony outdoors if possible.\n\nCould you send your wedding brochure and available dates?\n\nEmma",
     "MGH14", "Wedding enquiry", "Medium", "Glenmorran Castle events manager", "1 working day", "", "Forward to the Glenmorran events manager to send the brochure and dates.", ""),
    (EVT, "2026-11-23T14:10", "Helen Marsh", "helen.marsh@northvale-pharma.co.uk", "SKO February - releasing rooms",
     "Hi Charlotte,\n\nRegistration for our Sales Kick-off is slower than we hoped. We'd like to release 60 rooms per night from our block for 9-11 February. Can you confirm there will be no charge?\n\nI'll also need the updated delegate numbers to stay at 420 for catering for now.\n\nHelen Marsh\nHead of Events & Travel, Northvale Pharmaceuticals",
     "MGH06", "Contract change - room block release", "High", "P009", "1 working day", "key account; attrition", "Check the contract (EV-10001): 10% attrition and the release date. Releasing 60 of 260 rooms per night exceeds attrition; calculate the liability and reply with options.", "Links to the Northvale meeting series."),
    (EVT, "2026-11-24T08:55", "Fiona Baird", "fiona.baird@clearwater-energy.co.uk", "AGM 3 Dec - dietary list attached",
     "Dear Owen,\n\nAttached is the final dietary list for Thursday's AGM, with names: 31 vegetarian, 12 vegan, 6 gluten-free (two coeliac), one severe nut allergy (Mr P. Lennox, carries an EpiPen) and one guest who is diabetic and needs to eat at 12:30.\n\nPlease ensure the kitchen has this.\n\nFiona Baird\nCompany Secretary",
     "MGH01", "Dietary requirements for confirmed event", "High", "P026", "Same day", "health data; allergen; event in 7 days", "Update the BEO for EV-10002 and brief the head chef through SafeServe; store the named list in the event folder with restricted access, not in a shared channel.", "Contains special category (health) data."),
    (EVT, "2026-11-24T11:30", "Accounts", "accounts@yarrow-consulting.co.uk", "Remittance advice - deposit",
     "Please find below details of a payment made to Marrigold Hotels UK Ltd today: £2,415.00, reference YARROW-DEP-1124, for our planning day deposit.\n\nRegards\nAccounts",
     None, "Remittance / deposit", "Low", "P014", "3 working days", "", "Pass to Finance to match the payment to the EventSphere deposit and update the deposit status.", "No event ID given; Finance must match by client."),
    (EVT, "2026-11-24T15:05", "Kerry Ashworth", "kerry.ashworth@example.co.uk", "Meeting room for 12 next Tuesday - Leeds",
     "Hi, do you have a boardroom for 12 people next Tuesday 1 December, 09:00-16:00, at your Leeds hotel? We'd need lunch and a screen. What's your day rate?\n\nKerry",
     "MGH10", "Day meeting enquiry", "Medium", "P044", "4 working hours", "short lead", "Check the Leeds function diary and quote the day delegate rate today.", ""),
    (EVT, "2026-11-25T09:15", "Liam Porter", "liam.porter@brightbeam-av.co.uk", "Introducing Brightbeam AV - 20% off your first event",
     "Hi there,\n\nBrightbeam AV provides LED walls, hybrid streaming and lighting for hotel events across the UK. We'd love to show you what we can do with 20% off your first booking.\n\nCan I book 15 minutes with your events lead?\n\nLiam",
     None, "Supplier sales pitch", "Low", "No action", "None", "marketing", "No action; Stagelight AV is the contracted AV partner. Optionally forward to Procurement.", ""),
    (EVT, "2026-11-25T10:40", "Lucy Haines", "lucy.haines@harbourfinch.co.uk", "Cancellation - Christmas lunch 17 Dec",
     "Dear Amelia,\n\nI'm sorry to say we need to cancel our Christmas lunch at Bankside on 17 December (90 guests). The business has had a difficult quarter.\n\nPlease confirm what we owe under the contract.\n\nLucy Haines",
     "MGH01", "Event cancellation", "High", "P025", "1 working day", "cancellation charges", "Apply the cancellation terms (within 28 days: 75% of contracted value less deposit), confirm in writing and update EventSphere (EV-10011).", ""),
    (EVT, "2026-11-25T16:20", "Megan Royle", "megan.royle@orbisevents.co.uk", "MeetingDesk RFP 88213 - 3 hotel options by Friday",
     "Hello,\n\nOur client (pharma, confidential) needs 3 hotel options in Manchester or Birmingham for 2-3 March 2027: 180 delegates, theatre, 4 breakouts, 120 bedrooms. Please respond via MeetingDesk RFP 88213 by Friday 27 November.\n\nMegan\nOrbis Event Solutions",
     None, "Agency RFP", "Medium", "P009", "By Fri 27/11", "agency; 10% commission", "Check availability at Manchester Piccadilly and Birmingham Brindleyplace; respond in the portal.", "Possible clash with the Northvale SKO is not an issue (different dates)."),
    (EVT, "2026-11-26T08:12", "Stagelight AV Accounts", "accounts@stagelight-av.co.uk.billing-update.com", "Change of bank details for future payments",
     "Dear customer,\n\nPlease note that from today all payments to Stagelight AV Ltd should be made to our new bank account below. Our old account will be closed this week.\n\nSort code 04-00-75\nAccount 31926819\n\nPlease update your records urgently and confirm by reply.\n\nStagelight Accounts Team",
     None, "Phishing - payment diversion", "High", "P038", "Same day", "phishing; payment fraud", "Do not reply or change any details. Report as phishing and alert Finance (P014) so the supplier's bank details are verified by phone using known contact details.", "Lookalike domain. Stagelight is a real supplier in the contracts register."),
    (EVT, "2026-11-26T11:00", "Rebecca Thorne", "rebecca.thorne@example.com", "Can we bring our own cake and band?",
     "Hi,\n\nWe've booked our wedding at Kilbride Abbey for June next year. Can we bring our own wedding cake (made by my aunt) and a ceilidh band? Is there a corkage charge?\n\nRebecca",
     "MGH19", "Wedding query", "Low", "Kilbride Abbey events manager", "2 working days", "", "Forward to the Kilbride Abbey events team; answer from the wedding terms (outside cakes allowed with a cake-cutting charge; bands need PAT-tested equipment).", ""),
    (EVT, "2026-11-26T14:30", "Sanjay Mistry", "sanjay.mistry@brightwell-eng.co.uk", "Increase to 95 for assessment centre 8 Dec",
     "Hi Amelia,\n\nGreat news - we've had more acceptances. Can we increase numbers for the graduate assessment centre on 8 December from 80 to 95? Same set-up and lunch.\n\nThanks\nSanjay",
     "MGH09", "Change to confirmed event", "High", "P025", "1 working day", "event in 12 days; capacity", "Check capacity at Calendula Birmingham Jewellery Quarter (maximum 50 in one room), propose a split across two rooms, update and re-issue the BEO for EV-10006.", "Numbers exceed the room's capacity."),
    (EVT, "2026-11-27T09:05", "Hospice of the Vale Fundraising", "fundraising@hospiceofthevale.org.uk", "Could you donate a prize for our gala?",
     "Dear Marrigold team,\n\nWe are holding our annual gala in February and wondered if you could donate an overnight stay as a raffle prize. Last year we raised £42,000 for patient care.\n\nWith thanks,\nFundraising Team",
     None, "Donation request", "Low", "P041", "5 working days", "", "Forward to Internal Communications & Brand (community giving budget).", ""),
    (EVT, "2026-11-27T12:15", "Matthew Fry", "matthew.fry@haldenrook.co.uk", "Clause 9 in the draft contract",
     "Charlotte,\n\nOur partners have looked at the draft contract for May. Clause 9 says we pay 100% of the room block if we cancel within 90 days. Our previous contracts said 50%. Can you explain why this has changed, and can we go back to the old terms?\n\nMatthew Fry",
     "MGH12", "Contract terms query", "Medium", "P009", "2 working days", "key account; contract terms", "Check the current events contract terms and the previous Halden & Rook contract; agree a position with the Director of Sales & Events before replying.", ""),
    (EVT, "2026-11-27T15:40", "Jodie Kemp", "jodie.kemp@example.com", "Hen party of 14 - Blackpool",
     "Hiya, we're 14 girls looking for rooms and a private area for drinks on Sat 6 March at your Blackpool hotel. Can you do a deal?\n\nJodie",
     "MGH32", "Small group enquiry (franchised hotel)", "Low", "Bloom Blackpool (franchisee)", "2 working days", "franchised hotel", "Forward to Bloom Blackpool (franchisee handles its own groups) and tell the customer.", ""),
    (EVT, "2026-11-28T10:10", "Gordon Pryor", "gordon.pryor@sfe-uk.org", "Disputed extras on our March invoice",
     "Dear Sir/Madam,\n\nWe still have not had a response about the £3,860 of extras on our March 2026 conference invoice (extra AV, late bar and 22 'no-show' delegates). These were not agreed. We will not confirm the 2027 conference until this is resolved.\n\nGordon Pryor\nEvents Director, Society of Facilities Engineers",
     "MGH08", "Invoice dispute", "Medium", "P025", "2 working days", "complaint; renewal risk", "Pass to the account owner and Finance; pull the 2026 BEO and signed changes; respond with a resolution before the 2027 contract.", "Risk to the provisional 2027 booking (EV-10005)."),
    (EVT, "2026-11-28T13:25", "Sophie Achebe", "sophie.achebe@example.org", "BSL interpreter and hearing loop for delegate",
     "Hello,\n\nOne of our delegates at the Clearwater AGM on 3 December is Deaf and will bring a BSL interpreter. Please could you reserve a front-row seat for both, confirm a hearing loop in the main room and make sure the interpreter is included in lunch?\n\nSophie\n(on behalf of Clearwater Energy)",
     "MGH01", "Accessibility requirements for event", "Medium", "P026", "1 working day", "accessibility; event in 5 days", "Add to the BEO, confirm the hearing loop with Stagelight AV, reserve seating and add the interpreter to catering numbers.", ""),
    (EVT, "2026-11-29T18:02", "Ian Rutter", "ian.rutter@northernpress-news.co.uk", "Request for comment - allergic reaction at Glasgow hotel",
     "Hello,\n\nI'm a reporter with the Northern Press. We've been told a guest was taken to hospital after eating a sandwich at your Calendula hotel in Glasgow last month. Can Marrigold confirm what happened and what has changed? We are publishing on Tuesday.\n\nIan Rutter",
     "MGH15", "Media enquiry", "High", "P041", "Same day", "media; reputational; legal", "Do not respond. Forward to Communications (P041) and the COO; the incident is under investigation.", "Buried urgent item on a Sunday evening."),
    (EVT, "2026-11-30T07:05", "Claire Hughes", "claire.hughes@example.com", "Automatic reply: Event proposal - Marrigold Belfast",
     "Thank you for your email. I'm on annual leave until Monday 7 December.",
     None, "Auto-reply", "Low", "No action", "None", "auto-reply", "File; no reply needed.", ""),
    (EVT, "2026-11-30T08:40", "Adam Pickering", "adam.pickering@fenmoor.co.uk", "Rooming list - Fenmoor Christmas party 11 Dec",
     """Hi,

Attached is the rooming list for our Christmas party at Marrigold Leeds City on 11 December: 26 names against our block of 30 rooms. Four colleagues need ground-floor or accessible rooms and two have asked for rooms away from the function suite.

Please release the 4 unused rooms - we're inside the release date, aren't we?

Adam""",
     "MGH10", "Rooming list for confirmed event", "Medium", "P042", "2 working days", "key account; personal data", "Load the rooming list into Hostara against EV-10008, note accessibility requests, and check the release date and attrition before releasing 4 rooms.", "Fenmoor is at risk because of Leeds cleanliness complaints."),
    # ---------------------------------------------------------------- guestcare@
    (GC, "2026-11-23T07:55", "Karen Doyle", "karen.doyle@example.com", "Hair in the bath and dirty towels - room 512",
     "I stayed at Marrigold Leeds City on 20-22 November for work. When I got to room 512 there was hair in the bath and a used towel on the back of the door. I asked for it to be cleaned and nobody came. The next day the room wasn't serviced at all.\n\nThis is the third time this year. My company books a lot of rooms with you.\n\nKaren Doyle (Fenmoor Insurance)",
     "MGH10", "Complaint - cleanliness", "Medium", "P029", "1 working day (acknowledge)", "Leeds pattern; key account guest", "Open a guest case, acknowledge, ask the Leeds GM for a response, and apply service recovery. Flag to the Fenmoor account manager.", "Part of the Leeds cleanliness pattern since May 2026."),
    (GC, "2026-11-23T09:30", "James Fairlie", "james.fairlie@example.net", "My wife was hospitalised after eating at your hotel",
     "To whom it may concern,\n\nOn 17 October my wife ate a wrap from the grab-and-go fridge at Calendula Glasgow Merchant City. It contained sesame, which she is severely allergic to, and there was no label. She needed adrenaline and spent the night in hospital.\n\nNobody from Marrigold has contacted us since. I want to know what happened and what you are doing about it.\n\nJames Fairlie",
     "MGH15", "Complaint - allergen reaction", "Critical", "P012", "Same day", "health & safety; potential claim; special category data", "Escalate the same day to Health, Safety & Security, the Food Safety & Allergen Manager and the Guest Relations Manager. Acknowledge with empathy without admitting liability; link to incident INC-26118.", "Franchised hotel; insurers to be notified."),
    (GC, "2026-11-23T10:15", "Owen Price", "owen.price@example.com", "Left my laptop charger",
     "Hi, I left my laptop charger (grey, Dell) in room 314 at Calendula Liverpool Waterfront on 21 November. Can you post it to me? Happy to pay postage.\n\nOwen",
     "MGH11", "Lost property", "Low", "Calendula Liverpool Waterfront front office", "3 working days", "", "Forward to the hotel's lost property log; reply with the postage process.", ""),
    (GC, "2026-11-23T12:40", "Maureen Kavanagh", "maureen.kavanagh@example.ie", "Thank you to Aoife on reception",
     "I just wanted to say how wonderful Aoife on reception at the Dublin Docklands was during our stay last weekend. My mother had a fall in the city and Aoife arranged a doctor and a wheelchair and checked on us every evening. Please pass on our thanks.\n\nMaureen Kavanagh",
     "MGH18", "Compliment", "Low", "P021", "5 working days", "compliment", "Thank the guest, share with the Dublin GM for recognition, and log as a compliment in GuestPulse.", ""),
    (GC, "2026-11-24T08:20", "Raj Patel", "raj.patel@example.org", "Status match request - Gold with another chain",
     "Hello,\n\nI'm Gold with another hotel group and travel to Manchester and Glasgow most weeks. Would Garland match my status? Screenshot of my account attached.\n\nRaj Patel\nGarland member GR40211543",
     None, "Garland status match", "Low", "P030", "5 working days", "", "Pass to the Garland Rewards team for the status challenge offer (Gold for 90 days, keep it with 12 nights).", ""),
    (GC, "2026-11-24T10:05", "Helen Brooks", "helen.brooks@example.com", "Missing points for three stays",
     "My Garland account (GR40204477) is missing points for three stays in October: Calendula King's Cross 6-7 Oct, Marrigold Bankside 13-15 Oct and Calendula Birmingham JQ 27-28 Oct. Booked through my company's travel agent.\n\nHelen",
     None, "Garland points claim", "Low", "P030", "5 working days", "", "Check the folios in Hostara and credit eligible stays (agency bookings earn on eligible rates); reply to the member.", ""),
    (GC, "2026-11-24T13:50", "Charlotte Ng", "charlotte.ng@example.net", "Minibar charge - I didn't use the minibar",
     "I've been charged £46 for minibar items at The Wharton London (stay 19-21 November). I didn't touch the minibar. Please refund.\n\nCharlotte Ng",
     "MGH02", "Billing dispute", "Medium", "P018", "1 working day", "", "Ask The Wharton to check the minibar sensor log and refund if unverified; reply to the guest.", ""),
    (GC, "2026-11-24T16:30", "GuestPulse", "alerts@guestpulse-mail.co.uk", "Alert: Marrigold Leeds City - 3 low scores in 24 hours",
     "GuestPulse threshold alert\n\nHotel: Marrigold Leeds City\nTrigger: 3 post-stay surveys scoring 4/10 or lower in 24 hours\nThemes: cleanliness (3), room not serviced (2)\n\nView the cases in GuestPulse.",
     "MGH10", "System alert", "Medium", "P029", "1 working day", "automated; Leeds pattern", "Review the three cases in GuestPulse and add to the Leeds recovery tracker.", ""),
    (GC, "2026-11-25T09:10", "Derek Whitlow", "derek.whitlow@example.com", "Fourth bad stay - I'll go to the papers",
     "This is my fourth stay at Marrigold Leeds City since the summer and the fourth time my room has been dirty. I am a Platinum member and have stayed 61 nights with you this year. Nobody listens. If I don't hear from someone senior by Friday I will be posting the photos everywhere and talking to the local paper.\n\nDerek Whitlow",
     "MGH10", "Complaint - escalation", "High", "P029", "Same day", "reputational; Garland Platinum; repeat complaint", "Escalate to the Guest Relations Manager and the Leeds GM the same day; a senior call back before Friday; consider Director of Loyalty & Guest Experience involvement.", ""),
    (GC, "2026-11-25T11:45", "Anita Desai", "anita.desai@example.org", "Lift out of order - couldn't reach my room",
     "I use a wheelchair and stayed at Marrigold Belfast Lagan on 21-23 November. The only lift serving my floor was out of order for two days. Staff carried my meals up but I could not leave my room. This is not acceptable.\n\nAnita Desai",
     "MGH22", "Complaint - accessibility", "High", "P029", "1 working day", "Equality Act; accessibility", "Open a case, escalate to the Belfast GM, check the lift replacement plan and the personal emergency evacuation process; offer recovery.", "Belfast lift replacement is in the PIP."),
    (GC, "2026-11-26T08:40", "Tom Hartnell", "tom.hartnell@example.com", "Delete my account and all my data",
     "Please close my Garland account and delete all my personal data. I don't want any more marketing emails either.\n\nTom Hartnell, GR40226118",
     None, "Erasure request", "High", "P038", "1 calendar month (statutory)", "erasure; personal data", "Log as a data protection request, suppress marketing immediately, and pass to the Data Protection Manager (booking records may need to be kept for tax).", ""),
    (GC, "2026-11-26T10:00", "Garland Rewards", "rewards@garland-rewards-claims.com", "Your Garland gift card is ready - claim now",
     "Dear Valued Member,\n\nYou have been selected for a £250 Garland gift card. Claim within 48 hours by confirming your account and card details: hxxp://garland-rewards-claims.com/claim\n\nGarland Rewards Team",
     None, "Phishing - brand impersonation", "Medium", "P038", "Same day", "phishing; brand impersonation", "Report as phishing; Information Security to request a takedown of the lookalike domain and consider a member warning.", "Impersonates the company's own loyalty brand."),
    (GC, "2026-11-26T14:55", "Hughes & Partridge Solicitors", "claims@hughespartridge-law.co.uk", "Letter of claim - Mrs L. Okafor - slip at Marrigold Leeds City",
     "Dear Sirs,\n\nWe act for Mrs Lena Okafor, who slipped on a wet floor in the lobby of Marrigold Leeds City on 2 October 2026 and fractured her wrist. Please find attached our letter of claim under the Pre-Action Protocol. Please pass this to your insurers and acknowledge within 21 days.\n\nHughes & Partridge Solicitors",
     "MGH10", "Legal claim", "Critical", "P012", "Acknowledge within 21 days (protocol)", "legal; claim; do not admit liability", "Do not reply to the claimant. Pass to Health, Safety & Security and Finance (insurance) the same day; link to incident INC-26109.", ""),
    (GC, "2026-11-27T08:15", "Rachel Gibbons", "rachel.gibbons@example.com", "Noise from a wedding until 1:30am",
     "We stayed at Marrigold Manchester Piccadilly on Saturday 21 November in room 203, directly above the function room. Music went on until 01:30. We asked twice at reception and were told it would finish 'soon'. We had a 6am start.\n\nRachel",
     "MGH06", "Complaint - noise", "Medium", "P029", "1 working day (acknowledge)", "", "Open a guest case and ask the hotel why the room was allocated above a late event; apply service recovery.", ""),
    (GC, "2026-11-27T09:30", "Karen Doyle", "karen.doyle@example.com", "FW: Hair in the bath and dirty towels - room 512",
     "Sending this again as I've had no reply.\n\n---- Forwarded message ----\nI stayed at Marrigold Leeds City on 20-22 November for work. When I got to room 512 there was hair in the bath...",
     "MGH10", "Duplicate / chaser", "Medium", "P029", "Same day", "duplicate; chaser", "Merge with the existing case and reply today; the first email was not acknowledged within the 1-working-day target.", "Shows the SLA was missed on the original."),
    (GC, "2026-11-27T12:05", "Alan Murray", "alan.murray@example.org", "Garland benefits - late checkout refused",
     "I'm Platinum and asked for a 4pm checkout at Marrigold Edinburgh Haymarket on 22 November, which is a guaranteed Platinum benefit. Reception said they couldn't do it because of a group arriving. What's the point of status?\n\nAlan Murray, GR40188034",
     "MGH12", "Complaint - Garland benefits", "Medium", "P030", "2 working days", "Garland Platinum", "Check the Garland benefit terms (4pm late checkout guaranteed for Platinum except at resort hotels), award goodwill points and remind the hotel.", ""),
    (GC, "2026-11-28T09:40", "Lisa Chen", "lisa.chen@example.com", "Request for a receipt",
     "Hello, thanks for a lovely stay at Calendula Cambridge Station last week. Please could you email me an itemised receipt for my expenses? Booking HST40461190.\n\nLisa",
     "MGH26", "Invoice / folio request", "Low", "Calendula Cambridge Station front office (franchisee)", "2 working days", "franchised hotel", "Forward to the Cambridge front office (franchisee holds the folio).", ""),
    (GC, "2026-11-28T15:20", "Paul Mercer", "paul.mercer@example.net", "Car damaged in your car park - need CCTV",
     "My car was scratched along one side while parked in the Marrigold London Heathrow car park on 25-26 November. My insurer wants the CCTV footage. Please send it to me.\n\nPaul Mercer, registration AB12 CDE",
     "MGH03", "CCTV / data request", "Medium", "P038", "1 working day (acknowledge)", "CCTV; personal data", "Do not send footage by email. Preserve the footage (Guardline Security), treat as a data request and pass to the Data Protection Manager; insurer requests can be handled under the CCTV policy.", ""),
    (GC, "2026-11-30T08:05", "Natalie Brooks", "natalie.brooks@example.org", "Bites after staying at Bloom Sheffield",
     "I stayed at Bloom Sheffield on 26-28 November and woke up with bites on my arms and neck. I think there were bed bugs. I've had to wash everything I took. Photos attached.\n\nNatalie",
     "MGH30", "Complaint - suspected pests", "High", "P031", "Same day", "pest; franchised hotel; health", "Alert the franchisee to take the room out of service and arrange a pest inspection today; inform the Franchise & Owner Relations Manager and H&S; open a guest case.", ""),
]
INBOX.append((GC, "2026-11-30T09:12", "Siobhan Keane", "siobhan.keane@example.ie", "You sent me someone else's invoice",
     """Hello,

I asked for a copy of my bill from Marrigold Dublin Docklands and the email I got this morning has an invoice for a different guest attached - his name, home address, the last four digits of his card and his room charges. I've deleted it but thought you should know.

Siobhan Keane""",
     "MGH18", "Personal data breach report", "Critical", "P038", "Same day (72-hour regulator clock)", "personal data breach; Ireland DPC", "Escalate to the Data Protection Manager immediately: log the breach, assess risk, and decide on notification to the Data Protection Commission within 72 hours. Send the guest the correct invoice and thank her.", "Buried critical item on the last morning."))
INBOX_COLS = ["msg_id", "mailbox", "received", "from_name", "from_email", "subject", "body", "hotel_id", "hotel_name", "triage_category",
              "triage_priority", "triage_route_to", "triage_route_to_name", "triage_sla", "triage_flags", "triage_action", "triage_notes"]
inbox_rows = []
for n, m in enumerate(sorted(INBOX, key=lambda x: x[1]), 1):
    mbx, rec, fn, fe, subj, body, hid, cat, pri, route, sla, flags, action, notes = m
    rname = PEOPLE[route]["name"] if route in PEOPLE else route
    inbox_rows.append([f"MSG-{n:03d}", mbx, rec, fn, fe, subj, body, hid, HROW[hid][1] if hid else None, cat, pri, route, rname, sla, flags,
                       action, notes])
inbox_messages = {
    "name": "inbox_messages", "title": "Shared Mailbox Messages (triage training set)", "department": "guest", "system": "Microsoft 365 (Outlook shared mailboxes)",
    "description": "Inbound messages to the Central Reservations, Group & Events Sales and Guest Care shared mailboxes for 23-30 November 2026, with the trainer's triage ground truth (category, priority, route to, SLA, flags, action). Trainer use: the triage columns are the answer key for inbox-triage exercises.",
    "columns": INBOX_COLS, "data": inbox_rows,
}

# ================================================================ derived
portfolio_monthly = {
    "name": "portfolio_monthly", "title": "Portfolio Monthly Performance", "department": "revenue", "system": "Power BI dataset",
    "description": "All hotels combined, by month: rooms, occupancy, ADR, RevPAR against budget, RevPAR index, revenue, GOP and Marrigold fee income.",
    "sql": ("SELECT month, MAX(period_status) AS period_status, COUNT(*) AS hotels, SUM(rooms_available) AS rooms_available, SUM(rooms_sold) AS rooms_sold, "
            "ROUND(1.0 * SUM(rooms_sold) / SUM(rooms_available), 4) AS occupancy, ROUND(SUM(room_revenue_gbp) / SUM(rooms_sold), 2) AS adr_gbp, "
            "ROUND(SUM(room_revenue_gbp) / SUM(rooms_available), 2) AS revpar_gbp, ROUND(SUM(budget_room_revenue_gbp) / SUM(rooms_available), 2) AS budget_revpar_gbp, "
            "ROUND(100.0 * SUM(room_revenue_gbp) / SUM(compset_revpar_gbp * rooms_available), 1) AS rgi, ROUND(SUM(total_revenue_gbp), 0) AS total_revenue_gbp, "
            "ROUND(SUM(gop_gbp), 0) AS gop_gbp, ROUND(SUM(gop_gbp) / SUM(total_revenue_gbp), 4) AS gop_margin, "
            "ROUND(SUM(base_fee_gbp + incentive_fee_gbp + franchise_fee_gbp), 0) AS fee_income_gbp, ROUND(SUM(agency_labour_gbp), 0) AS agency_labour_gbp "
            "FROM hotel_month GROUP BY month ORDER BY month"),
}
hotel_scorecard = {
    "name": "hotel_scorecard_2026", "title": "Hotel Scorecard 2026 (Jan-Nov)", "department": "ops", "system": "Power BI dataset",
    "description": "One row per hotel for January-November 2026: occupancy, ADR, RevPAR vs budget, RevPAR index, GOP margin, guest satisfaction, guest cases per 1,000 room nights, latest brand audit, latest food hygiene result and incidents.",
    "sql": ("SELECT h.hotel_id, h.hotel_name, h.brand, h.region, h.operating_model, h.rooms, "
            "ROUND(1.0 * SUM(m.rooms_sold) / SUM(m.rooms_available), 4) AS occupancy, ROUND(SUM(m.room_revenue_gbp) / SUM(m.rooms_sold), 2) AS adr_gbp, "
            "ROUND(SUM(m.room_revenue_gbp) / SUM(m.rooms_available), 2) AS revpar_gbp, ROUND(SUM(m.budget_room_revenue_gbp) / SUM(m.rooms_available), 2) AS budget_revpar_gbp, "
            "ROUND(100.0 * (SUM(m.room_revenue_gbp) / SUM(m.budget_room_revenue_gbp) - 1), 1) AS revpar_vs_budget_pct, "
            "ROUND(100.0 * SUM(m.room_revenue_gbp) / SUM(m.compset_revpar_gbp * m.rooms_available), 1) AS rgi, "
            "ROUND(SUM(m.gop_gbp) / SUM(m.total_revenue_gbp), 4) AS gop_margin, ROUND(AVG(m.guest_satisfaction), 1) AS guest_satisfaction, "
            "(SELECT COUNT(*) FROM guest_cases c WHERE c.hotel_id = h.hotel_id AND c.opened_date >= '2026-01-01') AS guest_cases, "
            "ROUND(1000.0 * (SELECT COUNT(*) FROM guest_cases c WHERE c.hotel_id = h.hotel_id AND c.opened_date >= '2026-01-01') / SUM(m.rooms_sold), 2) AS cases_per_1000_rn, "
            "(SELECT a.overall_score FROM brand_audits a WHERE a.hotel_id = h.hotel_id AND a.status = 'Completed' ORDER BY a.audit_date DESC LIMIT 1) AS latest_audit_score, "
            "(SELECT a.result FROM brand_audits a WHERE a.hotel_id = h.hotel_id AND a.status = 'Completed' ORDER BY a.audit_date DESC LIMIT 1) AS latest_audit_result, "
            "(SELECT f.fhrs_rating FROM food_safety_inspections f WHERE f.hotel_id = h.hotel_id AND f.inspection_type = 'Local authority inspection') AS food_hygiene_result, "
            "(SELECT COUNT(*) FROM incidents i WHERE i.hotel_id = h.hotel_id AND i.incident_date >= '2026-01-01') AS incidents_2026, "
            "(SELECT COUNT(*) FROM incidents i WHERE i.hotel_id = h.hotel_id AND i.incident_date >= '2026-01-01' AND i.riddor_reportable = 1) AS riddor_2026 "
            "FROM hotels h JOIN hotel_month m ON m.hotel_id = h.hotel_id AND m.month >= '2026-01' "
            "GROUP BY h.hotel_id ORDER BY h.hotel_id"),
}
events_monthly = {
    "name": "events_monthly", "title": "Events by Month", "department": "sales", "system": "EventSphere",
    "description": "Events by event month: number and value of confirmed/completed events, open pipeline (enquiry, provisional, contract sent), lost and cancelled.",
    "sql": ("SELECT substr(event_date, 1, 7) AS month, "
            "SUM(CASE WHEN status IN ('Confirmed', 'Completed') THEN 1 ELSE 0 END) AS events_booked, "
            "ROUND(SUM(CASE WHEN status IN ('Confirmed', 'Completed') THEN total_value_gbp ELSE 0 END), 0) AS booked_value_gbp, "
            "SUM(CASE WHEN status IN ('Enquiry', 'Provisional', 'Contract sent') THEN 1 ELSE 0 END) AS pipeline_events, "
            "ROUND(SUM(CASE WHEN status IN ('Enquiry', 'Provisional', 'Contract sent') THEN total_value_gbp ELSE 0 END), 0) AS pipeline_value_gbp, "
            "SUM(CASE WHEN status = 'Lost' THEN 1 ELSE 0 END) AS lost, SUM(CASE WHEN status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled "
            "FROM events GROUP BY 1 ORDER BY 1"),
}

post_sql = [
    # Leeds: the slip on 2 Oct is the one in the solicitor's letter (guest name only in the claim, not in SafeTrak)
    "UPDATE incidents SET investigator = 'Kieran Walsh', closed_date = NULL WHERE incident_id IN ('INC-26118', 'INC-26109')",
    "UPDATE incidents SET riddor_reported_date = '2026-10-09' WHERE incident_id = 'INC-26109'",
    "UPDATE incidents SET riddor_reported_date = '2026-09-18' WHERE incident_id = 'INC-26093'",
    "UPDATE incidents SET closed_date = '2026-05-06', investigator = 'Kieran Walsh' WHERE incident_id = 'INC-26041'",
    "UPDATE incidents SET closed_date = '2026-10-02' WHERE incident_id = 'INC-26093'",
    # the Glasgow allergen guest case (Critical, referred to insurers) and the Leeds Platinum repeat complainer
    "UPDATE guest_cases SET hotel_id = 'MGH15', hotel_name = 'Calendula Glasgow Merchant City', brand = 'Calendula by Marrigold', operating_model = 'Franchised', "
    "opened_date = '2026-10-18', category = 'Allergen / dietary', channel = 'Phone', severity = 'Critical', guest_name = 'Morven Fairlie', garland_tier = 'Gold', "
    "summary = 'Guest with a sesame allergy had anaphylaxis after eating an unlabelled grab-and-go wrap; taken to hospital (incident INC-26118).', "
    "compensation_type = 'Full refund of stay', refund_gbp = 214.0, points_awarded = 0, goodwill_value_gbp = 214.0, status = 'Referred to insurers', resolved_date = NULL, "
    "within_sla = NULL, case_owner = 'Zoe Adeyemi', resolution_letter = 0, acknowledged_date = '2026-10-19' "
    "WHERE case_id = (SELECT case_id FROM guest_cases WHERE opened_date BETWEEN '2026-10-15' AND '2026-10-25' ORDER BY case_id LIMIT 1)",
    # Leeds City 2026 brand audit: a fail, re-audit overdue
    "UPDATE brand_audits SET arrival_score = 82.0, bedroom_score = 74.0, cleanliness_score = 62.5, fnb_score = 86.5, public_areas_score = 84.0, "
    "safety_security_score = 88.0, brand_identity_score = 90.0, overall_score = 78.8, critical_failures = 1, result = 'Fail', lowest_section = 'Cleanliness', "
    "key_finding = 'Bathroom cleanliness below standard: hair, limescale and dust on high surfaces; 2 of 5 rooms not serviced to checklist.', "
    "actions_raised = 19, actions_open = 14, reaudit_due = '2026-11-15' WHERE hotel_id = 'MGH10' AND audit_year = '2026'",
    # duplicate expense claim (same receipt submitted twice)
    "CREATE TEMP TABLE dup AS SELECT * FROM expense_claims WHERE claim_id = (SELECT claim_id FROM expense_claims WHERE status = 'Paid' AND CAST(substr(claim_id, -3) AS INTEGER) % 12 NOT IN (0, 3, 5, 7) ORDER BY claim_id LIMIT 1)",
    "UPDATE dup SET claim_id = 'EXP-26-635', submitted_date = '2026-11-26', status = 'Awaiting approval'",
    "INSERT INTO expense_claims SELECT * FROM dup",
    # receipts are rendered in GBP, so the few Irish claims are re-homed to UK visits
    "UPDATE expense_claims SET city = 'Bristol', hotel_visited = 'Marrigold Bristol Harbourside', merchant_address = replace(merchant_address, 'Cork', 'Bristol'), merchant_vat_no = 'GB 478 2473 11', currency = 'GBP' WHERE claim_id = 'EXP-26-609'",
    "UPDATE expense_claims SET city = 'Cardiff', hotel_visited = 'Marrigold Cardiff Bay', merchant_address = replace(merchant_address, 'Galway', 'Cardiff'), merchant_vat_no = 'GB 814 0247 52', currency = 'GBP' WHERE claim_id = 'EXP-26-628'",
    "UPDATE expense_claims SET city = 'Bath', hotel_visited = 'The Aldermoor Bath', merchant_address = replace(merchant_address, 'Wicklow', 'Bath'), merchant_vat_no = 'GB 223 1487 30', currency = 'GBP' WHERE claim_id = 'EXP-26-629'",
    "UPDATE expense_claims SET city = 'Oxford', hotel_visited = 'Calendula Oxford Botley', merchant_address = replace(merchant_address, 'Wicklow', 'Oxford'), merchant_vat_no = 'GB 795 5449 18', currency = 'GBP' WHERE claim_id = 'EXP-26-634'",
    # Copilot pilot: 60 licensed users in total (central staff added in the second wave, October 2026)
    "UPDATE employees SET copilot_pilot = 1 WHERE employee_id IN (SELECT employee_id FROM employees WHERE copilot_pilot = 0 AND hotel_id IS NULL "
    "AND department IN ('guest', 'revenue', 'sales', 'finance', 'people', 'tech') ORDER BY employee_id LIMIT 8)",
]

spec = {
    "seed": 1989, "locale": "en_GB",
    "tables": [owners, hotels, employees, corporate_accounts, suppliers, hotel_month, garland, guest_cases, events, brand_audits, food_safety,
               incidents, expense_claims, inbox_messages],
    "derived": [portfolio_monthly, hotel_scorecard, events_monthly],
    "post_sql": post_sql,
}
OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
label = f"£{fees25 / 1e6:.1f}m fee income and £{leased25 / 1e6:.1f}m leased-hotel revenue (FY2025); £{rev25 / 1e6:.0f}m total revenue across the 32 hotels"
c = json.loads((WS / "spec" / "company.json").read_text(encoding="utf-8"))
c["revenue_label"] = label
(WS / "spec" / "company.json").write_text(json.dumps(c, ensure_ascii=False, indent=2), encoding="utf-8")
print("written", OUT, "| hotel_month rows", len(hm_rows), "| inbox", len(inbox_rows), "| employees seed", len(emp_rows), "|", label)
