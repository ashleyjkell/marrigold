from common_a import item, fact, save

S = "ops"
def I(*a, **k):
    return item(S, *a, **k)

C = []

# ---------------------------------------------------------------- brand standards manual
C.append(I("ops-brand-standards-manual", "docx", "Brand standards manual: Marrigold Hotels", "Brand Standards", "P033", "2024-01-08", modified="2026-04-20",
    cat="Standard", version="4.2", approved_by="P003", owner="P033", review_date="2027-04-20",
    tags=["brand standards", "cleanliness", "arrival", "breakfast", "audit"],
    summary="The mandatory brand standards for every Marrigold Hotels property, numbered as they are audited: arrival, bedroom, cleanliness, food and beverage, public areas, safety and brand identity.",
    version_history=[{"version": "4.0", "date": "2024-01-08", "by": "P033", "change": "Restructured to match the QualityLens audit sections."},
                     {"version": "4.1", "date": "2025-03-01", "by": "P033", "change": "Accessibility and PEEPs added to arrival."},
                     {"version": "4.2", "date": "2026-04-20", "by": "P033", "change": "Outsourced housekeeping: hotel remains accountable for the room-check standard (CL-07)."}],
    blocks=[
        {"h1": "How to use this manual"},
        {"p": "Every standard has a reference (for example **CL-03**) that matches the brand audit checklist. Standards marked **[critical]** are critical standards: failing one in an audit caps the result at Conditional pass, and can turn a marginal score into a Fail. These standards apply to managed and leased hotels directly and to franchised hotels through the franchise agreement. Calendula, Bloom, Suites and Goldleaf hotels have short brand supplements that add to, but never relax, these standards."},
        {"h1": "1. Arrival (AR)"},
        {"numbered": ["**AR-01** Guests are greeted within 30 seconds of reaching the desk, with eye contact and a smile, even if the colleague is on the phone.",
                      "**AR-02** Check-in takes no more than 4 minutes for a guest with a reservation. Garland Platinum and Saffron Circle members are welcomed by name and offered their benefits without having to ask.",
                      "**AR-03** Photo ID is checked for every guest; card details are taken only through the PayVault terminal, never written down. [critical]",
                      "**AR-04** Every guest is asked whether they would need help to leave the building in an emergency; a personal emergency evacuation plan (PEEP) is recorded in Hostara where needed. [critical]",
                      "**AR-05** If no room is ready, the guest is offered luggage storage, Wi-Fi details and a drink, and a time when we will call them."]},
        {"h1": "2. Bedroom (BR)"},
        {"numbered": ["**BR-01** Bed made to the Marrigold specification: duvet with no marks or tears, four pillows, protector on every mattress and pillow.",
                      "**BR-02** All lights, sockets, TV, kettle and safe working; USB charging at the bedside.",
                      "**BR-03** Room temperature adjustable between 18°C and 24°C; no noise from plant above 35dB.",
                      "**BR-04** Bathroom amenities in branded dispensers, full and secured; two bath towels, two hand towels, a bath mat and robes in premium rooms."]},
        {"h1": "3. Cleanliness (CL)"},
        {"numbered": ["**CL-01** No hair, dust or debris on any surface in the bedroom or bathroom, including high surfaces, under the bed and behind the door. [critical]",
                      "**CL-02** Linen is changed between every guest and every three nights for stays of four nights or more (or sooner on request); stained or torn linen is never used. [critical]",
                      "**CL-03** No limescale on taps, shower screens or heads; grout clean and intact.",
                      "**CL-04** Glassware and cups are washed in the dishwasher back of house, never in the bedroom.",
                      "**CL-05** Every room cleaned for an arriving guest is checked by a supervisor using the 32-point room check before release in Hostara.",
                      "**CL-06** At least 10% of all rooms released each day are re-checked by the head of housekeeping or duty manager.",
                      "**CL-07** Where housekeeping is outsourced, the hotel remains responsible for these standards. The hotel's own supervisors carry out the CL-05 checks unless the GM and Area Director have agreed in writing that the contractor's supervisors may do so. [critical]"]},
        {"h1": "4. Food and beverage (FB)"},
        {"numbered": ["**FB-01** Breakfast is available from 06:30 (07:00 at weekends) to 10:30; hot items are held at 63°C or above and replenished within 5 minutes.",
                      "**FB-02** Allergen information for every dish and every prepacked product is available on request, and colleagues never guess an answer; they check the allergen matrix or ask the chef. [critical]",
                      "**FB-03** Food prepacked for direct sale (grab-and-go) carries a full ingredients label with the 14 allergens emphasised. [critical]",
                      "**FB-04** Room service delivered within 30 minutes; trays cleared from corridors within 30 minutes of being put out."]},
        {"h1": "5. Public areas (PA)"},
        {"numbered": ["**PA-01** Entrances, lobby and lifts clean, bright and free of clutter; no stored items in corridors.", "**PA-02** Public toilets checked and signed hourly from 07:00 to 23:00.", "**PA-03** Signage current and in brand; no handwritten notices in guest areas."]},
        {"h1": "6. Safety and security (SS)"},
        {"numbered": ["**SS-01** Fire doors close fully and are never wedged or obstructed. [critical]", "**SS-02** Fire alarm tested weekly and recorded; fire risk assessment reviewed annually.", "**SS-03** Key cards issued only after ID check; lost keys deactivated immediately.", "**SS-04** Chemicals stored locked with COSHH sheets available."]},
        {"h1": "7. Brand identity (BI)"},
        {"numbered": ["**BI-01** Current logo, colours and signage throughout; no superseded brand items.", "**BI-02** Colleagues in current brand uniform with a name badge.", "**BI-03** Garland Rewards enrolment offered to every non-member at check-in."]},
        {"h1": "8. Audits"},
        {"p": "Every hotel is audited once a year, unannounced, by QualityLens Audits Ltd against this manual. See the Brand audit methodology for scoring and consequences."}]))

# ---------------------------------------------------------------- audit methodology
C.append(I("ops-audit-methodology", "docx", "Brand audit methodology", "Brand Audits", "P033", "2025-01-06", modified="2026-01-12",
    cat="Procedure", version="2.0", approved_by="P003", owner="P033", review_date="2027-01-12", tags=["audit", "scoring", "re-audit", "QualityLens"],
    summary="How brand audits are scored, what Pass, Conditional pass and Fail mean, re-audit timescales and the consequences for managed and franchised hotels.",
    blocks=[
        {"h1": "1. The audit"},
        {"p": "Each hotel receives one unannounced audit a year from QualityLens Audits Ltd. The auditor stays one night as a guest, then reveals themselves to the GM the next morning and completes a back-of-house inspection. The report is uploaded to the QualityLens portal within 5 working days and shared with the GM, Area Director, Brand Standards & Quality Manager and, for franchised hotels, the franchisee."},
        {"h1": "2. Sections and weighting"},
        {"table": {"columns": ["Section", "Weight"], "rows": [["Arrival", "15%"], ["Bedroom", "15%"], ["Cleanliness", "20%"], ["Food & beverage", "15%"], ["Public areas", "10%"], ["Safety & security", "15%"], ["Brand identity", "10%"]]}},
        {"h1": "3. Results"},
        {"table": {"columns": ["Result", "Rule", "Re-audit"],
                   "rows": [["Pass", "Overall score 85 or more and no critical failure", "Next annual audit"],
                            ["Conditional pass", "Score 75 to 84.9, or any critical failure with a score of 80 or more", "Within 90 days"],
                            ["Fail", "Score below 75, or a critical failure with a score below 80", "Within 60 days"]]}},
        {"h1": "4. After the audit"},
        {"numbered": ["The GM uploads an action plan to the QualityLens portal within 10 working days, with an owner and date for every action.",
                      "The Area Director reviews progress monthly. Open actions are reported in the GM scorecard.",
                      "A re-audit is booked by the Brand Standards & Quality Manager on the due date. Re-audits are charged to the hotel."]},
        {"h1": "5. Consequences"},
        {"bullets": ["**Managed hotels:** two Fails in a row are escalated to the COO and the owner is informed.",
                     "**Franchised hotels:** a Fail is a breach of the franchise agreement. A second Fail, or a re-audit not passed within 60 days, allows Marrigold to issue a default notice.",
                     "Hotels with an open Fail are removed from Garland Rewards promotions until the re-audit is passed."]},
        {"h1": "6. 2026 results so far"},
        {"table": {"columns": ["Result", "Audits"], "sql": "SELECT result, COUNT(*) FROM brand_audits WHERE audit_year='2026' AND status='Completed' GROUP BY result ORDER BY COUNT(*) DESC"}}]))

# ---------------------------------------------------------------- Leeds recovery plan (draft with comments)
C.append(I("ops-leeds-recovery-plan", "docx", "Leeds City recovery plan", "Area Reviews", "P015", "2026-10-02", modified="2026-11-24",
    cat="Plan", version="0.4", status="Draft", cls="Confidential", owner="P022", folder="Leeds City",
    tags=["Leeds", "recovery", "housekeeping", "BrightStay", "re-audit"],
    summary="Draft recovery plan for Marrigold Leeds City after the September brand audit Fail: diagnosis, housekeeping reset, BrightStay performance, commercial recovery; with review comments.",
    blocks=[
        {"callout": "Draft v0.4 for the Area Director and COO. Not for circulation to the owner until approved.", "title": "Status"},
        {"h1": "1. Where we are"},
        {"p": "Leeds City failed its brand audit on 16/09/2026 with an overall score of **{{fact:ops_leeds_audit_score}}**. Cleanliness scored {{sql:SELECT cleanliness_score FROM brand_audits WHERE hotel_id='MGH10' AND audit_year='2026'}}, and the auditor found a critical failure: hair and debris in bathrooms and a bed made with stained linen. {{sql:SELECT actions_open FROM brand_audits WHERE hotel_id='MGH10' AND audit_year='2026'}} of {{sql:SELECT actions_raised FROM brand_audits WHERE hotel_id='MGH10' AND audit_year='2026'}} actions are still open, and the re-audit due on {{fact:ops_leeds_reaudit_due}} did not happen."},
        {"table": {"columns": ["Month", "RevPAR index", "Guest score", "GOP margin", "Agency and contract labour"],
                   "sql": "SELECT month, rgi, guest_satisfaction, printf('%.1f%%', gop_margin*100), printf('£%,d', CAST(agency_labour_gbp AS INTEGER)) FROM hotel_month WHERE hotel_id='MGH10' AND month BETWEEN '2026-01' AND '2026-11' ORDER BY month",
                   "caption": "Leeds City by month, 2026 (November is flash). Contract housekeeping is booked to agency and contract labour from May."}},
        {"p": "Every measure changed in May 2026, when housekeeping transferred to BrightStay Housekeeping Services under TUPE. Guest cases about cleanliness went from almost none to several a month, and the RevPAR index fell below the 95 performance-test threshold in the management agreement.",
         "comment": {"by": "P003", "text": "Careful with cause and effect here. Volume was also down in the summer. Can we show cleanliness cases separately from all cases?"}},
        {"table": {"columns": ["Month", "All guest cases", "Cleanliness cases"],
                   "sql": "SELECT substr(opened_date,1,7), COUNT(*), SUM(category='Cleanliness') FROM guest_cases WHERE hotel_id='MGH10' AND opened_date >= '2026-01-01' GROUP BY 1 ORDER BY 1"}},
        {"h1": "2. Root causes"},
        {"bullets": ["BrightStay's contract target of 16 rooms per attendant shift is higher than the 13 our own team worked to, and their supervisors release rooms without the 32-point check.",
                     "Brand standard CL-07 says our own supervisors should check rooms. After the TUPE transfer the hotel kept only one housekeeping supervisor, so checks stopped on most days.",
                     "Agency cover for BrightStay absences is not trained on the Marrigold standard.",
                     "Linen shortages from Clearwash on Mondays led to beds being made with linen that should have been rejected."],
         "comment": {"by": "P037", "text": "The Clearwash point needs evidence - I have no linen shortage reports from Leeds on file. Please send me the dates."}},
        {"h1": "3. Actions"},
        {"actions": [{"action": "Recruit two Marrigold housekeeping supervisors to check 100% of rooms before release (CL-05, CL-07)", "owner": "P022", "due": "2026-11-30", "status": "In progress"},
                     {"action": "Formal performance notice to BrightStay; claim service credits for June to October", "owner": "P037", "due": "2026-11-20", "status": "Overdue"},
                     {"action": "Deep clean of all 220 rooms, floor by floor, with sign-off by the Brand Standards & Quality Manager", "owner": "P033", "due": "2026-12-04", "status": "In progress"},
                     {"action": "Book re-audit with QualityLens", "owner": "P033", "due": "2026-12-08", "status": "Booked"},
                     {"action": "Call every guest with an open cleanliness case; personal contact from the GM for Garland Platinum guests", "owner": "P042", "due": "2026-11-30", "status": "In progress"},
                     {"action": "Brief Fenmoor Insurance account team on the recovery plan before their Christmas event on 11/12", "owner": "P044", "due": "2026-12-04", "status": "Open"},
                     {"action": "Monthly recovery update to Northpoint RE Fund II (owner)", "owner": "P013", "due": "2026-12-10", "status": "Open"}]},
        {"h1": "4. What success looks like"},
        {"bullets": ["Re-audit passed on 08/12/2026, with cleanliness of 85 or more.", "Cleanliness cases back to no more than one a month by February 2027.", "RevPAR index back above 100 by March 2027.", "A decision by 31/01/2027 on whether to continue with BrightStay or bring housekeeping back in-house."],
         "comment": {"by": "P005", "text": "If we bring housekeeping back in-house that is a second TUPE transfer. People & Culture need to be involved before this goes to the owner."}}]))

# ---------------------------------------------------------------- Leeds whiteboard
C.append(I("ops-leeds-whiteboard", "image", "Leeds war-room whiteboard", "Area Reviews", "P022", "2026-11-18", cat="Photo", folder="Leeds City",
    summary="Photo of the whiteboard in the Leeds City GM office tracking the floor-by-floor reset before the re-audit.",
    kind="whiteboard", heading="Leeds reset - week of 16/11",
    columns=[{"heading": "Floors reset", "items": ["~Floor 2", "~Floor 3", "~Floor 4", "Floor 5 - Thu", "Floor 6 - next wk", "!Floor 7 - linen short?"]},
             {"heading": "BrightStay", "items": ["16 rooms/shift - too high", "!Supervisors not checking", "Service credits - Stuart?", "Meeting Fri 20/11"]},
             {"heading": "Re-audit 08/12", "items": ["Mock audit 01/12 (Grace)", "100% room checks", "!2 supervisors - start dates?", "Fenmoor visit 11/12"]}],
    footer="RW / TG - update daily"))

# ---------------------------------------------------------------- walk policy
C.append(I("ops-walk-policy", "docx", "Overbooking and walked guests procedure", "Operating Procedures", "P003", "2025-05-12", modified="2026-07-01",
    cat="Procedure", version="1.3", approved_by="P003", owner="P008", review_date="2027-07-01", tags=["overbooking", "walk", "compensation", "Garland"],
    summary="When a hotel may walk a guest to another hotel, who must never be walked, and the compensation and steps that apply.",
    blocks=[
        {"h1": "1. Why we overbook"},
        {"p": "Hotels overbook carefully to cover late cancellations and no-shows. YieldPilot recommends an overbooking level each night based on history. The Revenue Manager and GM agree the final level; it must never exceed 3% of rooms without the Director of Revenue's approval."},
        {"h1": "2. Who must never be walked"},
        {"bullets": ["Garland Platinum and Saffron Circle members", "Guests staying three nights or more", "Guests who have already been walked from any Marrigold hotel in the last 12 months", "Guests with accessibility needs or a PEEP", "Guests arriving after 22:00 or with children under 12", "Group, crew and contracted corporate allocations"]},
        {"h1": "3. Before walking anyone"},
        {"numbered": ["From 14:00 on an oversold day, the duty manager checks for no-shows, duplicate bookings and early departures.", "Offer upgrades to suites to free standard rooms.", "Ask in-house guests on flexible rates whether they would accept compensation to move tonight (volunteers first).", "Book the alternative hotel of the same or higher standard, as close as possible, before the guest arrives."]},
        {"h1": "4. Compensation for a walked guest"},
        {"table": {"columns": ["Item", "Standard"],
                   "rows": [["Room at the alternative hotel", "Paid by us for the first night, including breakfast"], ["Transport", "Taxi there, and back the next morning if the guest returns"],
                            ["Phone call", "One free call or message to tell family or colleagues"], ["Garland points", "1,500 points (or 5,000 if a Gold member)"], ["Next stay", "Room guaranteed and upgraded if they return the next night"]]}},
        {"h1": "5. After a walk"},
        {"p": "Log every walk in Hostara with reason code WALK and notify Guest Relations the same night. The GM writes to the guest within 2 working days. More than two walks in a month at one hotel is reviewed by the Director of Revenue & Distribution."}]))

# ---------------------------------------------------------------- area reviews (decks)
def area_deck(id, title, regions, director, created, notes):
    rl = ", ".join(f"'{r}'" for r in regions)
    return I(id, "pptx", title, "Area Reviews", director, created, cat="Review", cls="Confidential",
        tags=["area review", "Q3 2026", "RGI"], summary=f"Quarterly area review for Q3 2026 ({', '.join(regions)}): trading, RevPAR index, guest scores, audits and actions.",
        blocks=[
            {"layout": "title", "title": title, "subtitle": "Quarter 3 2026 (July to September)", "meta": "{{person:" + director + "}}, Area Director"},
            {"layout": "chart", "title": "RevPAR index by hotel, Q3 2026",
             "chart": {"type": "bar", "sql": f"SELECT hotel_name, ROUND(AVG(rgi),1) AS RGI FROM hotel_month WHERE region IN ({rl}) AND month BETWEEN '2026-07' AND '2026-09' GROUP BY hotel_name ORDER BY 2 DESC"},
             "notes": notes[0]},
            {"layout": "table", "title": "Q3 trading against budget",
             "table": {"columns": ["Hotel", "Occupancy", "RevPAR", "Budget RevPAR", "Guest score"],
                       "sql": f"SELECT hotel_name, printf('%.1f%%', AVG(occupancy)*100), printf('£%.2f', SUM(room_revenue_gbp)/SUM(rooms_available)), printf('£%.2f', SUM(budget_room_revenue_gbp)/SUM(rooms_available)), ROUND(AVG(guest_satisfaction),1) FROM hotel_month WHERE region IN ({rl}) AND month BETWEEN '2026-07' AND '2026-09' GROUP BY hotel_name ORDER BY hotel_name"}},
            {"layout": "table", "title": "Brand audits and food hygiene",
             "table": {"columns": ["Hotel", "Latest audit", "Result", "Food hygiene", "Incidents 2026"],
                       "sql": f"SELECT hotel_name, latest_audit_score, latest_audit_result, food_hygiene_result, incidents_2026 FROM hotel_scorecard_2026 WHERE region IN ({rl}) ORDER BY latest_audit_score"}},
            {"layout": "bullets", "title": "Priorities for Q4", "bullets": notes[1], "notes": notes[2]}])

C.append(area_deck("ops-area-review-north-q3", "Area review: North, Scotland & Ireland", ["North of England", "Scotland", "Ireland", "Northern Ireland"], "P015", "2026-10-14",
    ["Dublin leads the area again. Leeds is the outlier at the bottom and has been since June. Blackpool is franchised but its index matters for the performance test.",
     ["Leeds City: recovery plan, re-audit, BrightStay performance notice", "Glasgow Merchant City: allergen investigation with the franchisee; PPDS labelling across Scotland", "Dublin Docklands: overbooking limits after the walks in September", "Blackpool: PIP and performance test discussion with Pennine Hospitality", "Belfast: lift replacement programme and guest communication"],
     "Ask each GM for one thing they need from the central teams."]))
C.append(area_deck("ops-area-review-south-q3", "Area review: London, South & Midlands", ["London", "Midlands", "South, Wales & East"], "P016", "2026-10-15",
    ["London is ahead of the market but behind budget; the Midlands index is steady. Bristol is the concern among the franchised hotels.",
     ["Birmingham Jewellery Quarter: food hygiene re-rating after the 3 in August", "Bristol Harbourside: overdue PIP and renewal discussions (Owner Relations)", "London: agency labour cost - target 20% reduction in Q4", "Bankside: lift reliability after the April entrapment", "Festive trading: events capacity at Bankside and The Wharton"],
     "Agency spend is the biggest controllable cost in London. People & Culture are running a recruitment campaign in December."]))

# ---------------------------------------------------------------- GM scorecard (xlsx)
C.append(I("ops-gm-scorecard", "xlsx", "GM scorecard 2026", "Area Reviews", "P003", "2026-11-26", cat="Report", cls="Confidential",
    tags=["scorecard", "GM", "RevPAR", "RGI", "audits"], summary="One row per hotel for January to November 2026: trading against budget, RevPAR index, guest score, cases, audit and food hygiene results, incidents.",
    blocks=[
        {"name": "README", "text": ["GM scorecard, January to November 2026 (November is a flash figure).", "Source: hotel_scorecard_2026 (Hostara, YieldPilot, GuestPulse, QualityLens, SafeTrak).", "RGI = RevPAR index against the hotel's competitive set; 100 = fair share.", "Cases per 1,000 RN = guest cases per thousand room nights sold."]},
        {"name": "Scorecard", "sql": "SELECT hotel_id AS \"Hotel ID\", hotel_name AS Hotel, brand AS Brand, region AS Region, operating_model AS Model, rooms AS Rooms, occupancy AS Occupancy, adr_gbp AS ADR, revpar_gbp AS RevPAR, budget_revpar_gbp AS \"Budget RevPAR\", revpar_vs_budget_pct AS \"RevPAR vs budget %\", rgi AS RGI, gop_margin AS \"GOP margin\", guest_satisfaction AS \"Guest score\", guest_cases AS \"Guest cases\", cases_per_1000_rn AS \"Cases per 1,000 RN\", latest_audit_score AS \"Audit score\", latest_audit_result AS \"Audit result\", food_hygiene_result AS \"Food hygiene\", incidents_2026 AS Incidents, riddor_2026 AS RIDDOR FROM hotel_scorecard_2026 ORDER BY hotel_id",
         "format": {"Occupancy": "pct", "GOP margin": "pct", "ADR": "gbp2", "RevPAR": "gbp2", "Budget RevPAR": "gbp2"}},
        {"name": "By region", "sql": "SELECT region AS Region, COUNT(*) AS Hotels, SUM(rooms) AS Rooms, ROUND(AVG(rgi),1) AS \"Average RGI\", ROUND(AVG(guest_satisfaction),1) AS \"Average guest score\", SUM(latest_audit_result <> 'Pass') AS \"Audits not passed\" FROM hotel_scorecard_2026 GROUP BY region ORDER BY region",
         "chart": {"type": "bar", "cat_col": "Region", "val_cols": ["Average RGI"], "title": "Average RevPAR index by region"}}]))

# ---------------------------------------------------------------- housekeeping SOP
C.append(I("ops-housekeeping-sop", "docx", "Housekeeping room check procedure", "Operating Procedures", "P033", "2025-02-03", modified="2026-06-15",
    cat="Procedure", version="2.1", approved_by="P003", review_date="2027-06-15", tags=["housekeeping", "room check", "SOP"],
    summary="The 32-point supervisor room check, release rules in Hostara and what to do when a room fails, including for outsourced housekeeping.",
    blocks=[
        {"h1": "1. Purpose"},
        {"p": "No room is released to a guest until a supervisor has checked it against the 32-point room check. This is brand standard CL-05 and applies whether housekeeping is run by our own team or by a contractor."},
        {"h1": "2. The 32-point check (summary)"},
        {"table": {"columns": ["Area", "Points", "Examples"],
                   "rows": [["Entrance and wardrobe", "4", "Door closer, security chain, hangers, safe open and empty"], ["Bed", "6", "Linen clean and unmarked, protectors, pillows, no hair, under the bed clear"],
                            ["Surfaces and fittings", "7", "High dust (picture rails, lamps), desk, TV and remote wiped, kettle descaled"], ["Bathroom", "10", "No hair in bath, basin or plughole, no limescale, toilet, towels, amenities full"],
                            ["Final checks", "5", "Temperature, lights, curtains, smell, Garland welcome card"]]}},
        {"h1": "3. Release in Hostara"},
        {"numbered": ["Attendant marks the room 'Cleaned'.", "Supervisor checks and marks 'Inspected' with their own login. The system records who inspected the room.", "Only 'Inspected' rooms can be allocated to arriving guests.", "The head of housekeeping or duty manager re-checks at least 10% of inspected rooms each day."]},
        {"h1": "4. When a room fails"},
        {"bullets": ["The supervisor returns the room to the attendant with the failed points noted.", "Two failed checks for the same attendant in a week leads to retraining.", "Any stained linen is bagged and labelled for the linen supplier claim."]},
        {"h1": "5. Outsourced housekeeping"},
        {"p": "The contractor's attendants clean, but a Marrigold supervisor inspects unless the GM and Area Director have agreed otherwise in writing. Failed checks are logged against the contractor's KPIs each week."}]))

# ---------------------------------------------------------------- room check scan
C.append(I("ops-room-check-scan", "scan", "Signed room inspection sheet - Leeds City, floor 5", "Operating Procedures", "P042", "2026-11-17", cat="Form", folder="Leeds City",
    summary="Scanned paper room check sheet from Leeds City with handwritten fails and supervisor signature.",
    quality="poor", letterhead=True, show_title=True,
    blocks=[
        {"form": [["Hotel", "Marrigold Leeds City"], ["Date", "17/11/2026"], ["Floor", "5"], ["Supervisor", "T. Greenwood (cover)"], ["Contractor attendants", "BrightStay x 3"]], "ink": "blue"},
        {"table": {"columns": ["Room", "Pass / Fail", "Failed points"],
                   "rows": [["501", "Pass", ""], ["502", "Fail", "Hair in bath, high dust"], ["504", "Pass", ""], ["507", "Fail", "Pillow protector missing"], ["509", "Pass", ""], ["512", "Fail", "Limescale, towel marked"], ["514", "Pass", ""], ["518", "Pass", ""]]}},
        {"hand": "3 of 8 failed - all BrightStay. Rooms 502/507/512 recleaned 14:40. Need own supervisors!", "ink": "red"},
        {"signature": "P042", "date": "2026-11-17"}]))

# ---------------------------------------------------------------- messy QualityLens export
C.append(I("ops-audit-export-messy", "xlsx", "QualityLens audit export (raw)", "Brand Audits", "P033", "2026-11-25", cat="Data export", folder="Exports",
    tags=["export", "data clean-up", "audits"], summary="Raw export of all brand audits from the QualityLens portal, before clean-up: mixed date formats, numbers as text and duplicates.",
    blocks=[
        {"name": "README", "text": ["Raw export from the QualityLens portal, 25/11/2026. Not cleaned.", "Known issues: dates in mixed formats, some scores stored as text, inconsistent hotel names, blank results and duplicate rows.", "Clean copy: see the Audits table in the GM scorecard and the Brand Audits library."]},
        {"name": "Export", "sql": "SELECT audit_id, hotel_name, brand, operating_model, audit_year, audit_date, status, lead_auditor, arrival_score, bedroom_score, cleanliness_score, fnb_score, public_areas_score, safety_security_score, brand_identity_score, overall_score, critical_failures, result, actions_raised, actions_open, reaudit_due FROM brand_audits ORDER BY audit_date",
         "messy": {"rate": 0.07, "duplicates": 0.03, "skip_columns": ["audit_id"]}}]))

# ---------------------------------------------------------------- front desk SOP
C.append(I("ops-sop-front-desk", "docx", "Front desk check-in procedure", "Operating Procedures", "P033", "2025-03-03", modified="2026-03-30",
    cat="Procedure", version="1.4", approved_by="P003", review_date="2027-03-30", tags=["front desk", "check-in", "PCI", "PEEP"],
    summary="Step-by-step check-in procedure: greeting, ID, payment through PayVault only, PEEP question, Garland benefits and room allocation.",
    blocks=[
        {"h1": "Check-in in eight steps"},
        {"numbered": ["Greet the guest within 30 seconds (AR-01). Use their name as soon as you know it.",
                      "Find the reservation in Hostara. If it is missing, check Bookwell and the OTA extranet before saying anything to the guest.",
                      "Check photo ID for the lead guest. For non-UK and non-Irish nationals record passport number and nationality as required.",
                      "Take payment or a pre-authorisation **only** through the PayVault terminal. Never write down, photograph or key a card number into Hostara notes. If a guest reads out their card number, stop them politely.",
                      "Ask: 'In an emergency, would you need any help to leave the building?' Record a PEEP in Hostara if the answer is yes and tell the duty manager.",
                      "Garland members: thank them for their loyalty, confirm benefits (late checkout, upgrade, welcome amenity). Non-members: offer enrolment.",
                      "Allocate an 'Inspected' room only. If none is ready, follow AR-05.",
                      "Explain breakfast times, Wi-Fi and lifts; offer help with luggage."]},
        {"h1": "If something goes wrong"},
        {"bullets": ["No room available: follow the Overbooking and walked guests procedure.", "Guest unhappy: use LEARN (Service recovery policy).", "Guest mentions an allergy: tell the restaurant team and note it on the profile with the guest's consent."]}]))

# ---------------------------------------------------------------- GM conference agenda
C.append(I("ops-gm-conference-agenda", "docx", "GM conference January 2027: agenda", "Operating Procedures", "P003", "2026-11-20", cat="Agenda", doc_control=False, folder="GM Conference 2027",
    tags=["GM conference", "agenda"], summary="Agenda for the two-day general managers' conference at Marrigold Manchester Piccadilly on 19-20 January 2027.",
    blocks=[
        {"kv": [["Dates", "19 and 20 January 2027"], ["Venue", "Marrigold Manchester Piccadilly, Pankhurst Suite"], ["Attendees", "All managed-hotel GMs; franchisee GMs invited to day 2"], ["Organiser", "{{person:P003}}"]]},
        {"h2": "Day 1: Every stay, better"},
        {"table": {"columns": ["Time", "Session", "Lead"],
                   "rows": [["09:30", "Welcome and 2026 in review", "{{person:P001}}"], ["10:15", "Brand audits: what 2026 taught us", "{{person:P033}}"], ["11:30", "One allergen standard for every hotel", "{{person:P028}}"],
                            ["13:30", "Housekeeping models: in-house, outsourced or hybrid?", "{{person:P015}} and {{person:P022}}"], ["15:00", "Copilot for GMs: owner reports and guest letters in half the time", "{{person:P007}}"], ["16:30", "Guest Hero stories", "{{person:P011}}"]]}},
        {"h2": "Day 2: Grow the garden (franchisees welcome)"},
        {"table": {"columns": ["Time", "Session", "Lead"],
                   "rows": [["09:00", "Full Bloom 2030 and the Bloom pipeline", "{{person:P006}}"], ["10:30", "Revenue 2027: pricing, Garland and direct booking", "{{person:P008}}"], ["12:00", "Health and safety: RIDDOR, lifts and fire doors", "{{person:P012}}"], ["14:00", "Close", "{{person:P003}}"]]}}]))

# ---------------------------------------------------------------- mystery guest Dublin (pdf)
C.append(I("ops-mystery-guest-dublin", "pdf", "Mystery guest report: Marrigold Dublin Docklands", "Brand Audits", "P033", "2026-10-09", cat="Report", folder="Mystery guest",
    tags=["mystery guest", "Dublin", "walk"], summary="Mystery guest stay on 5-6 October 2026 at Dublin Docklands: strong service scores, but a walked guest observed at the desk.",
    blocks=[
        {"kv": [["Hotel", "Marrigold Dublin Docklands"], ["Stay", "05/10/2026 to 06/10/2026, 1 night, Deluxe King"], ["Assessor", "QualityLens mystery guest programme"], ["Overall", "91%"]]},
        {"h1": "Highlights"},
        {"bullets": ["Greeted by name within 10 seconds; Garland Gold benefits offered without prompting.", "Room spotless; bed and bathroom perfect.", "Bar team recommended local restaurants and booked a table.", "Breakfast replenishment excellent even at 08:30 peak."]},
        {"h1": "Concerns"},
        {"bullets": ["At 21:40 the assessor observed a guest being told at the desk that no room was available and that a taxi would take him to another hotel. The guest said he was a Platinum member and had a confirmed reservation. The colleague was polite but did not offer an alternative within Marrigold or explain the compensation.",
                     "Lift lobby on floor 6 had room service trays for more than an hour."]},
        {"h1": "Recommendations"},
        {"numbered": ["Review overbooking levels on peak nights (Thursday and Friday) with the Revenue Manager.", "Re-brief the front office on who must never be walked (Platinum and Saffron Circle members).", "Tray collection rounds every 30 minutes from 19:00."]}]))

# ---------------------------------------------------------------- page
C.append({"id": "ops-wiki-brand-audit-explained", "type": "page", "site": "ops", "title": "Brand audits explained",
    "author": "P033", "created": "2026-02-02", "modified": "2026-10-01",
    "summary": "What happens during a brand audit, how it is scored and what to do if your hotel doesn't pass.",
    "blocks": [
        {"p": "Every Marrigold hotel has one unannounced brand audit a year, carried out by QualityLens Audits Ltd. The auditor books and stays as a normal guest, then introduces themselves to the GM the next morning."},
        {"h2": "How it's scored"},
        {"p": "Seven sections are scored: arrival, bedroom, cleanliness (worth 20%), food and beverage, public areas, safety and security, and brand identity. A hotel passes with **85 or more** and no critical failures. Critical standards include cleanliness, fire doors, allergen information and PPDS labels; any critical failure means Conditional pass at best, and below 80 it is a Fail."},
        {"h2": "If you don't pass"},
        {"bullets": ["Upload your action plan to the QualityLens portal within 10 working days.", "Conditional pass: re-audit within 90 days. Fail: re-audit within 60 days.", "Your Area Director will review progress with you every month.", "Ask Grace Mwangi for a mock audit before the re-audit - it's free."]},
        {"h2": "2026 so far"},
        {"p": "{{sql:SELECT COUNT(*) FROM brand_audits WHERE audit_year='2026' AND status='Completed'}} hotels have been audited this year and {{fact:hub_audit_pass_rate_2026}} passed first time. Six audits are scheduled for December."},
        {"callout": "The most common lowest-scoring section in 2026 has been cleanliness. Bathrooms and high dusting are where points are lost.", "title": "Top tip"}]})

# ---------------------------------------------------------------- series: fact sheets
FS_SQL = ("SELECT h.*, s.occupancy, s.adr_gbp, s.revpar_gbp, s.budget_revpar_gbp, s.revpar_vs_budget_pct, s.rgi, s.guest_satisfaction, s.latest_audit_score, s.latest_audit_result, s.food_hygiene_result, "
          "CASE h.operating_model WHEN 'Managed' THEN 'Managed by Marrigold Hotels UK Ltd on behalf of ' || h.owner_name "
          "WHEN 'Franchised' THEN 'Operated by ' || h.operator || ' under a Marrigold franchise agreement' ELSE 'Leased and operated by Marrigold Hotels UK Ltd' END AS model_text, "
          "CASE WHEN h.has_spa_or_leisure = 1 THEN 'Spa or leisure club on site' ELSE 'No spa or leisure club' END AS leisure_text, "
          "CASE WHEN s.latest_audit_result = 'Pass' THEN 'Latest brand audit passed.' ELSE 'Latest brand audit: ' || s.latest_audit_result || '. A re-audit is due; check the Brand Audits library before quoting standards to clients.' END AS audit_note, "
          "CASE h.country WHEN 'Ireland' THEN 'Rates are sold in EUR; figures in this sheet are reported in GBP.' ELSE 'Rates are sold in GBP.' END AS currency_note, "
          "COALESCE(h.gm_name, 'Vacant') AS gm "
          "FROM hotels h JOIN hotel_scorecard_2026 s USING (hotel_id) ORDER BY h.hotel_id")
C.append({"id": "ops-factsheets", "type": "series", "site": "ops", "library": "Hotel Fact Sheets", "folder": "{{row.region}}",
    "sql": FS_SQL, "filename": "Fact sheet - {{row.hotel_id}} {{row.hotel_name}}", "author": "P033", "classification": "Internal", "category": "Fact sheet",
    "tags": ["fact sheet", "{{row.brand}}", "{{row.city}}"],
    "template": {"type": "pdf", "title": "{{row.hotel_name}}: hotel fact sheet", "created": "2026-11-26", "modified": "2026-11-26",
        "summary": "Fact sheet for {{row.hotel_name}} ({{row.hotel_id}}): {{row.rooms}} rooms, {{row.operating_model}}, {{row.brand}}; 2026 trading and latest audit.",
        "blocks": [
            {"p": "**{{row.brand}}** - {{row.tier}} - {{row.city}}, {{row.region}}"},
            {"kv": [["Hotel ID", "{{row.hotel_id}}"], ["Address", "{{row.address}}, {{row.city}} {{row.postcode}}"], ["Operating model", "{{row.model_text}}"],
                    ["Agreement", "{{row.agreement_start|date}} to {{row.agreement_expiry|date}}"], ["General manager", "{{row.gm}}"], ["Area director", "{{row.area_director}}"],
                    ["Opened", "{{row.opened}}; last renovated {{row.last_renovation}}"], ["Property improvement plan", "{{row.pip_status}}"]]},
            {"h2": "Rooms and facilities"},
            {"kv": [["Bedrooms", "{{row.rooms}}"], ["Meeting space", "{{row.meeting_space_sqm}} sq m; largest event {{row.max_event_capacity}} people"], ["Food and beverage outlets", "{{row.food_beverage_outlets}}"],
                    ["Leisure", "{{row.leisure_text}}"], ["Best available rate from", "£{{row.bar_from_gbp}} a night (2026 average low season)"], ["Currency", "{{row.currency_note}}"]]},
            {"h2": "Trading, January to November 2026"},
            {"kv": [["Occupancy", "{{row.occupancy|pct}}"], ["Average daily rate", "{{row.adr_gbp|gbp2}}"], ["RevPAR", "{{row.revpar_gbp|gbp2}} (budget {{row.budget_revpar_gbp|gbp2}}, {{row.revpar_vs_budget_pct}}%)"],
                    ["RevPAR index", "{{row.rgi}} (performance test threshold {{row.performance_test_rgi}})"], ["Guest score", "{{row.guest_satisfaction}}"]]},
            {"table": {"columns": ["Month", "Status", "Occupancy", "ADR", "RevPAR", "RGI"],
                       "sql": "SELECT month, period_status, printf('%.1f%%', occupancy*100), printf('£%.2f', adr_gbp), printf('£%.2f', revpar_gbp), rgi FROM hotel_month WHERE hotel_id='{{row.hotel_id}}' AND month >= '2026-06' ORDER BY month",
                       "caption": "Last six months"}},
            {"h2": "Standards"},
            {"kv": [["Latest brand audit", "{{row.latest_audit_score}} ({{row.latest_audit_result}})"], ["Food hygiene ({{row.food_hygiene_scheme}})", "{{row.food_hygiene_result}}"]]},
            {"p": "{{row.audit_note}}"},
            {"p": "*Internal use only. Commercial figures must not be shared with clients or other owners.*"}]}})

# ---------------------------------------------------------------- series: brand audit reports
BA_SQL = ("SELECT a.*, h.gm_name, h.area_director, h.city, p.overall_score AS score_2025, "
          "ROUND(a.overall_score - p.overall_score, 1) AS change_vs_2025, "
          "CASE a.result WHEN 'Pass' THEN 'The hotel passed. No re-audit is required before the next annual audit.' "
          "WHEN 'Conditional pass' THEN 'The hotel achieved a Conditional pass. A re-audit is due by ' || strftime('%d/%m/%Y', a.reaudit_due) || '.' "
          "ELSE 'The hotel failed this audit. A re-audit is due by ' || strftime('%d/%m/%Y', a.reaudit_due) || ', and the result is escalated to the Chief Operating Officer.' END AS result_text, "
          "CASE a.lowest_section WHEN 'Cleanliness' THEN 'Reset bathroom cleaning (CL-01, CL-03) and restore 100% supervisor checks (CL-05).' "
          "WHEN 'Arrival' THEN 'Re-brief AR-01 to AR-05 at every front office shift briefing for four weeks.' "
          "WHEN 'Bedroom' THEN 'Complete a bedroom maintenance sweep (BR-02, BR-03) and log faults in Hostara.' "
          "WHEN 'Food & beverage' THEN 'Audit allergen information and PPDS labels (FB-02, FB-03) with the Food Safety & Allergen Manager.' "
          "WHEN 'Public areas' THEN 'Introduce hourly public area checks (PA-02) and remove non-brand signage (PA-03).' "
          "WHEN 'Safety & security' THEN 'Fire door walk-round each shift (SS-01) and refresh COSHH storage (SS-04).' "
          "ELSE 'Replace superseded brand items and uniforms (BI-01, BI-02); refresh Garland enrolment at check-in (BI-03).' END AS lowest_action, "
          "COALESCE(a.critical_failure_detail, 'None') AS critical_text "
          "FROM brand_audits a JOIN hotels h USING (hotel_id) LEFT JOIN brand_audits p ON p.hotel_id = a.hotel_id AND p.audit_year = '2025' "
          "WHERE a.audit_year = '2026' AND a.status = 'Completed' ORDER BY a.audit_date")
SEC = " UNION ALL ".join(
    f"SELECT '{lab}', a.{col}, p.{col}, ROUND(a.{col} - p.{col}, 1) FROM brand_audits a LEFT JOIN brand_audits p ON p.hotel_id = a.hotel_id AND p.audit_year = '2025' WHERE a.audit_id = '{{{{row.audit_id}}}}'"
    for lab, col in [("Arrival", "arrival_score"), ("Bedroom", "bedroom_score"), ("Cleanliness", "cleanliness_score"), ("Food & beverage", "fnb_score"),
                     ("Public areas", "public_areas_score"), ("Safety & security", "safety_security_score"), ("Brand identity", "brand_identity_score"), ("Overall", "overall_score")])
C.append({"id": "ops-brand-audits", "type": "series", "site": "ops", "library": "Brand Audits", "folder": "2026",
    "sql": BA_SQL, "filename": "Brand audit 2026 - {{row.hotel_id}} {{row.hotel_name}}", "author": "P033", "classification": "Confidential", "category": "Audit report",
    "tags": ["brand audit", "2026", "{{row.result}}"],
    "template": {"type": "docx", "title": "Brand audit report 2026: {{row.hotel_name}}", "created": "{{row.audit_date}}", "modified": "{{row.audit_date}}", "status": "Approved",
        "summary": "QualityLens brand audit of {{row.hotel_name}} on {{row.audit_date|date}}: {{row.overall_score}} ({{row.result}}); lowest section {{row.lowest_section}}.",
        "blocks": [
            {"kv": [["Audit reference", "{{row.audit_id}}"], ["Hotel", "{{row.hotel_name}} ({{row.hotel_id}}), {{row.city}}"], ["Brand and model", "{{row.brand}}, {{row.operating_model}}"],
                    ["Audit date", "{{row.audit_date|date}}"], ["Auditor", "{{row.auditor}} - lead auditor {{row.lead_auditor}}"], ["General manager", "{{row.gm_name}}"], ["Area director", "{{row.area_director}}"]]},
            {"h1": "Result"},
            {"p": "Overall score **{{row.overall_score}}** ({{row.result}}), compared with {{row.score_2025}} in 2025 ({{row.change_vs_2025}} points). {{row.result_text}}"},
            {"kv": [["Critical failures", "{{row.critical_failures}}"], ["Critical failure detail", "{{row.critical_text}}"], ["Lowest section", "{{row.lowest_section}}"], ["Actions raised", "{{row.actions_raised}}"], ["Actions still open at 30/11/2026", "{{row.actions_open}}"]]},
            {"h1": "Section scores"},
            {"table": {"columns": ["Section", "2026", "2025", "Change"], "sql": SEC}},
            {"h1": "Key finding"},
            {"p": "{{row.key_finding}}"},
            {"h1": "Priority action"},
            {"p": "{{row.lowest_action}}"},
            {"p": "The GM must upload the full action plan to the QualityLens portal within 10 working days of this report. See the Brand audit methodology for scoring rules and consequences."},
            {"signature": "P033", "date": "{{row.audit_date}}"}]}})

# ---------------------------------------------------------------- facts
F = [
    fact("ops_leeds_audit_score", "Operations", "What did Marrigold Leeds City score in its 2026 brand audit?", "SELECT overall_score FROM brand_audits WHERE hotel_id='MGH10' AND audit_year='2026'", "num", sources=["brand_audits", "ops-brand-audits", "ops-leeds-recovery-plan"]),
    fact("ops_leeds_reaudit_due", "Operations", "When was the Leeds City re-audit due?", "SELECT reaudit_due FROM brand_audits WHERE hotel_id='MGH10' AND audit_year='2026'", "date", sources=["brand_audits", "ops-leeds-recovery-plan"], notes="Missed; rebooked for 08/12/2026"),
    fact("ops_leeds_actions_open", "Operations", "How many Leeds City audit actions are still open?", "SELECT actions_open FROM brand_audits WHERE hotel_id='MGH10' AND audit_year='2026'", "int", sources=["brand_audits"]),
    fact("ops_audits_not_passed_2026", "Operations", "How many 2026 brand audits so far did not achieve a Pass?", "SELECT COUNT(*) FROM brand_audits WHERE audit_year='2026' AND status='Completed' AND result <> 'Pass'", "int", sources=["brand_audits", "ops-brand-audits"], notes="Leeds City (Fail), Calendula Glasgow Merchant City and Bloom Blackpool (Conditional pass)"),
    fact("ops_overdue_reaudits", "Operations", "How many hotels have a re-audit date that has passed?", "SELECT COUNT(*) FROM brand_audits WHERE reaudit_due < '2026-11-30' AND audit_year='2026'", "int", sources=["brand_audits"], notes="Leeds City (15/11), Glasgow Merchant City (20/11), Blackpool (26/08)"),
    fact("ops_audits_scheduled_dec", "Operations", "How many brand audits are scheduled for December 2026?", "SELECT COUNT(*) FROM brand_audits WHERE status='Scheduled'", "int", sources=["brand_audits"]),
    fact("ops_leeds_rgi_2026", "Operations", "What is Leeds City's RevPAR index for January to November 2026?", "SELECT rgi FROM hotel_scorecard_2026 WHERE hotel_id='MGH10'", "num", sources=["hotel_scorecard_2026", "ops-gm-scorecard"]),
    fact("ops_leeds_revpar_vs_budget", "Operations", "How far is Leeds City's RevPAR behind budget for 2026?", "SELECT revpar_vs_budget_pct || '%' FROM hotel_scorecard_2026 WHERE hotel_id='MGH10'", sources=["hotel_scorecard_2026"]),
    fact("ops_leeds_cleanliness_cases_since_may", "Guest experience", "How many cleanliness guest cases has Leeds City had since 20 May 2026?", "SELECT COUNT(*) FROM guest_cases WHERE hotel_id='MGH10' AND category='Cleanliness' AND opened_date >= '2026-05-20'", "int", sources=["guest_cases", "ops-leeds-recovery-plan"]),
    fact("ops_lowest_rgi_hotel", "Operations", "Which hotel has the lowest RevPAR index in 2026?", "SELECT hotel_name || ' (' || rgi || ')' FROM hotel_scorecard_2026 ORDER BY rgi LIMIT 1", sources=["hotel_scorecard_2026"]),
    fact("ops_highest_rgi_hotel", "Operations", "Which hotel has the highest RevPAR index in 2026?", "SELECT hotel_name || ' (' || rgi || ')' FROM hotel_scorecard_2026 ORDER BY rgi DESC LIMIT 1", sources=["hotel_scorecard_2026"]),
    fact("ops_audit_pass_rule", "Operations", "What score is needed to pass a brand audit?", answer="85 or more with no critical failure; Conditional pass 75-84.9 (or a critical failure at 80+), re-audit in 90 days; Fail below 75 (or a critical failure below 80), re-audit in 60 days", sources=["ops-audit-methodology", "ops-wiki-brand-audit-explained"]),
    fact("ops_walk_compensation", "Operations", "What does a walked guest receive?", answer="First night at the alternative hotel with breakfast paid, taxi there (and back next morning), a free call, 1,500 Garland points (5,000 for Gold) and a guaranteed upgraded room if they return", sources=["ops-walk-policy"]),
    fact("ops_never_walk", "Operations", "Which guests must never be walked?", answer="Garland Platinum and Saffron Circle members, stays of 3+ nights, anyone walked in the last 12 months, guests with accessibility needs or a PEEP, arrivals after 22:00 or with children under 12, and group, crew and contracted corporate allocations", sources=["ops-walk-policy"]),
]

SC = [
    {"id": "S10", "title": "Turn the Leeds brand audit into an action plan", "level": "Intermediate", "module": "Copilot in Word", "persona": "P022",
     "context": "Rachel Whitcombe, GM of Leeds City, has the 2026 brand audit report (a Fail) and a draft recovery plan with review comments. The re-audit is on 8 December.",
     "goal": "Produce a clear action plan for the re-audit that addresses every lowest-scoring area and responds to the reviewers' comments.",
     "task_steps": ["Open the Leeds 2026 brand audit report and ask Copilot to list the failed standards and section scores against 2025.", "Open the draft recovery plan and ask Copilot to summarise the review comments.", "Draft an action table: action, standard reference, owner, date.", "Check every score against the audit report."],
     "sample_prompts": ["Summarise this brand audit: overall result, the three lowest sections, and how each compares with 2025.", "List every review comment in this draft and suggest how to resolve each one.", "Using the brand standards manual, which standard references apply to the Leeds findings? Put them in a table with a suggested action, owner and due date before 8 December."],
     "success_criteria": ["Score {{fact:ops_leeds_audit_score}} and cleanliness as the lowest section stated correctly.", "Comments from the COO, Procurement and People & Culture identified and addressed.", "Actions reference CL-01, CL-02, CL-05 and CL-07.", "Every action has an owner and a date before the re-audit."],
     "data_sources": ["ops-brand-audits", "ops-leeds-recovery-plan", "ops-brand-standards-manual"], "fact_ids": ["ops_leeds_audit_score", "ops_leeds_actions_open", "ops_leeds_reaudit_due"],
     "trainer_notes": "The audit report is a series document (Brand audit 2026 - MGH10 Marrigold Leeds City). Point out CL-07: the outsourcing did not move accountability for room checks."},
    {"id": "S20", "title": "Build a brand standards agent for front-line teams", "level": "Advanced", "module": "Copilot Studio: agents grounded on SharePoint", "persona": "P033",
     "context": "Grace Mwangi wants front office and housekeeping supervisors to get instant, accurate answers on brand standards without reading a 20-page manual.",
     "goal": "Build and test a Copilot Studio agent grounded on the Hotel Operations site's Brand Standards and Operating Procedures libraries.",
     "task_steps": ["Create an agent named 'Standards Buddy' in Copilot Studio.", "Add the Brand Standards and Operating Procedures libraries as knowledge.", "Paste the reference instructions and adjust the tone.", "Test with the sample prompts, including one it should refuse or redirect.", "Check every answer cites the manual with a standard reference."],
     "sample_prompts": ["Can I release a room the BrightStay supervisor has checked?", "A guest is asking whether the wrap in the fridge has sesame in it. What do I do?", "Who must I never walk to another hotel?", "What is the Leeds City audit score?"],
     "success_criteria": ["Answers quote the standard reference (e.g. CL-07, FB-02).", "The allergen answer says never guess, check the matrix or ask the chef.", "The walk answer lists all the protected groups.", "The agent declines to share commercial or audit scores and points to the right person."],
     "data_sources": ["ops-brand-standards-manual", "ops-housekeeping-sop", "ops-sop-front-desk", "ops-walk-policy"], "fact_ids": ["ops_never_walk", "ops_audit_pass_rule"],
     "agent_instructions": "You are Standards Buddy, the brand standards assistant for Marrigold hotel teams. Answer only from the Brand standards manual and the operating procedures in the Hotel Operations site. Always quote the standard reference (for example CL-05) and keep answers short enough to read on a phone at the front desk: a direct answer first, then up to three steps. For anything about allergens or food safety, never say whether a food is safe: tell the colleague to check the allergen matrix or ask the chef, and never guess. For injuries, incidents or legal claims, tell the colleague to follow the Incident reporting procedure and contact the duty manager. Do not share hotel performance figures, audit scores, salaries or guest personal data; say that these are for managers and suggest who to ask. Use UK English and a warm, plain tone.",
     "trainer_notes": "The last sample prompt checks that the agent refuses confidential data. If it answers, discuss grounding scope and instructions."},
    {"id": "S25", "title": "Why is Leeds City failing?", "level": "Advanced", "module": "Reasoning across sources", "persona": "P015",
     "context": "Callum Reid, Area Director, has to explain to the COO and the owner why Leeds City has gone from a strong hotel to the weakest in the managed estate in six months.",
     "goal": "Use Copilot across data and documents to build an evidence-based explanation and a one-page briefing.",
     "task_steps": ["In Excel, use the GM scorecard and hotel_month data to show Leeds' RGI, guest score, GOP margin and labour by month in 2026.", "Ask Copilot to find what changed in May 2026 (supplier contracts, TUPE, recovery plan).", "Bring in guest cases, the brand audit, the supplier contract summary for BrightStay and the room check scan (note it cannot be read without OCR).", "Draft a one-page briefing with causes, evidence and actions."],
     "sample_prompts": ["Chart Leeds City's RevPAR index, guest score and GOP margin by month for 2026 and tell me when the trend changed.", "What happened at Leeds City in May 2026? Search contracts, plans and emails.", "Draft a one-page briefing for the COO explaining why Leeds is underperforming, with evidence from data, the brand audit, guest cases and the BrightStay contract. Separate facts from assumptions."],
     "success_criteria": ["Identifies the May 2026 change to BrightStay and the fall in RGI from about 105 to below 95.", "Uses the audit score {{fact:ops_leeds_audit_score}} and the cleanliness case trend.", "Notes BrightStay's Red rating and the 16 rooms-per-shift target.", "Distinguishes evidence from assumptions (e.g. the unproven linen shortage claim)."],
     "data_sources": ["hotel_month", "guest_cases", "ops-gm-scorecard", "ops-leeds-recovery-plan", "ops-brand-audits", "fin-supplier-contracts", "ops-room-check-scan"],
     "fact_ids": ["ops_leeds_rgi_2026", "ops_leeds_revpar_vs_budget", "ops_leeds_cleanliness_cases_since_may", "ops_leeds_audit_score"],
     "trainer_notes": "The Procurement comment in the recovery plan challenges the linen shortage claim. Good learners will notice and say it is unproven."},
]

save(S, C, F, SC)
