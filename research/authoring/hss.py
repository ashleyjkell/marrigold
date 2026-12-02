from common_a import item, fact, save

S = "hss"
def I(*a, **k):
    return item(S, *a, **k)

Y26 = "incident_date >= '2026-01-01'"
C = []

C.append(I("hss-hs-policy", "docx", "Health and safety policy statement", "H&S Policies", "P012", "2025-01-06", modified="2026-01-05",
    cat="Policy", version="5.0", approved_by="P001", review_date="2027-01-05", tags=["health and safety", "policy", "responsibilities"],
    summary="The company's statement of intent, organisation and arrangements for health and safety, signed by the Chief Executive.",
    blocks=[
        {"h1": "1. Statement of intent"},
        {"p": "Marrigold Hotels UK Ltd is committed to the health, safety and welfare of our colleagues, guests, contractors and everyone affected by what we do. We will comply with the Health and Safety at Work etc. Act 1974, the Management of Health and Safety at Work Regulations 1999, the Regulatory Reform (Fire Safety) Order 2005 and the equivalent legislation in Scotland, Northern Ireland and Ireland, and we aim to go beyond the legal minimum."},
        {"h1": "2. Organisation"},
        {"table": {"columns": ["Role", "Responsibility"],
                   "rows": [["Chief Executive Officer", "Overall responsibility; reports to the board quarterly"], ["Chief Operating Officer", "Delivery of this policy in every managed and leased hotel"],
                            ["Head of Health, Safety & Security", "Competent adviser; RIDDOR reporting; audits; investigation of Major incidents"], ["General Managers", "Responsible person for fire safety; risk assessments; training; incident reporting in their hotel"],
                            ["Heads of department", "Safe systems of work and supervision in their area"], ["Every colleague", "Work safely, follow procedures, report hazards and incidents"]]}},
        {"h1": "3. Arrangements"},
        {"bullets": ["Risk assessments for every hotel and activity, reviewed annually and after any significant change or incident.", "Fire risk assessments reviewed annually by a competent assessor.", "Lifts thoroughly examined every 6 months under LOLER; water systems managed for legionella.", "Incidents reported in SafeTrak; Major incidents escalated within 1 hour.", "Health and safety training on induction and annually; first aiders on every shift.", "Contractors controlled through permits to work and inductions.", "Franchised hotels must meet equivalent standards under their franchise agreement and are audited through brand audits."]},
        {"h1": "4. Monitoring"},
        {"p": "The Head of HSS reports incidents, RIDDOR reports, audit results and overdue actions to the executive committee monthly and the board quarterly."},
        {"signature": "P001", "date": "2026-01-05"}]))

C.append(I("hss-riddor-guide", "docx", "RIDDOR reporting guide", "H&S Policies", "P012", "2024-09-02", modified="2026-10-20",
    cat="Guide", version="2.2", approved_by="P012", review_date="2027-10-20", tags=["RIDDOR", "reporting", "HSE", "deadlines"],
    summary="Which incidents are reportable under RIDDOR, the deadlines, who reports, and the lessons from late reports in 2026.",
    blocks=[
        {"h1": "1. What RIDDOR is"},
        {"p": "The Reporting of Injuries, Diseases and Dangerous Occurrences Regulations 2013 require us to report certain incidents to the enforcing authority. In Northern Ireland the equivalent regulations apply; in Ireland, reportable accidents go to the Health and Safety Authority. **The Health, Safety & Security team makes every report**; hotels must give us the information in time."},
        {"h1": "2. What must be reported and when"},
        {"table": {"columns": ["Type", "Example in a hotel", "Deadline"],
                   "rows": [["Death or specified injury to a colleague", "Fracture (other than fingers or toes), serious burns, loss of consciousness", "Without delay; written report within 10 days"],
                            ["Over-7-day injury to a colleague", "Back injury from lifting; off work for more than 7 consecutive days (not counting the day of the accident)", "Within 15 days of the accident"],
                            ["Member of the public taken to hospital", "Guest slips in the restaurant and is taken from the hotel to hospital for treatment", "Without delay; within 10 days"],
                            ["Dangerous occurrence", "Lift or hoist failure, collapse of scaffolding, explosion", "Without delay; within 10 days"],
                            ["Occupational disease", "Occupational dermatitis in kitchen colleagues", "When diagnosed"]]}},
        {"h1": "3. What the hotel must do"},
        {"numbered": ["Log the incident in SafeTrak within 24 hours.", "Tell HSS the same day if a guest or visitor was taken to hospital, or a colleague may be off for more than 7 days.", "Update SafeTrak with the colleague's return-to-work date; it drives the 15-day clock.", "Keep evidence and witness statements."]},
        {"h1": "4. Lessons from 2026"},
        {"p": "{{fact:hss_riddor_2026}} incidents in 2026 were RIDDOR-reportable and **{{fact:hss_riddor_late_2026}}** were reported late. In each case the hotel did not tell HSS that the colleague was still off work, or that the guest had gone to hospital, until well after the deadline. Late reporting is a criminal offence and is noticed by inspectors."},
        {"table": {"columns": ["Incident", "Date", "Hotel", "Category", "Reported", "Days"],
                   "sql": "SELECT incident_id, strftime('%d/%m/%Y', incident_date), hotel_name, category, strftime('%d/%m/%Y', riddor_reported_date), CAST(julianday(riddor_reported_date) - julianday(incident_date) AS INTEGER) FROM incidents WHERE riddor_reportable = 1 AND incident_date >= '2026-01-01' ORDER BY incident_date"}}]))

C.append(I("hss-fire-strategy", "docx", "Fire safety management standard", "Fire Safety", "P012", "2025-03-10", modified="2026-09-01",
    cat="Standard", version="3.0", approved_by="P003", review_date="2027-09-01", tags=["fire safety", "PEEP", "fire doors", "risk assessment"],
    summary="How every hotel manages fire safety: responsible person, fire risk assessments, alarm testing, fire doors, PEEPs, evacuation and contractor arrangements.",
    blocks=[
        {"h1": "1. Responsible person"},
        {"p": "In each managed and leased hotel the General Manager is the responsible person under the Regulatory Reform (Fire Safety) Order 2005 (and the Fire (Scotland) Act 2005, the Fire and Rescue Services (NI) Order 2006 and the Irish Fire Services Acts). In franchised hotels the franchisee is responsible."},
        {"h1": "2. Fire risk assessment"},
        {"bullets": ["Reviewed at least annually by a competent assessor, and after any building work or change of use.", "Significant findings must be actioned by the dates in the assessment; high-risk actions within 7 days.", "The signed assessment is kept on site and in the Fire Safety library."]},
        {"h1": "3. Routine checks"},
        {"table": {"columns": ["Check", "Frequency", "By"],
                   "rows": [["Fire alarm test (different call point each week)", "Weekly", "Duty engineer"], ["Fire door walk-round (closers, seals, no wedges)", "Every shift", "Duty manager"],
                            ["Emergency lighting test", "Monthly flick test; annual 3-hour test", "Engineering / Sentinel Fire"], ["Extinguishers and alarm system service", "Annual / 6-monthly", "Sentinel Fire & Security"], ["Evacuation drill", "Twice a year (night drill once)", "GM"]]}},
        {"h1": "4. Personal emergency evacuation plans (PEEPs)"},
        {"p": "Every guest is asked at check-in whether they would need help to leave the building (brand standard AR-04). A PEEP is recorded in Hostara, printed on the fire list and briefed to the night team. Guests with a PEEP are offered rooms on lower floors near refuges where possible."},
        {"h1": "5. Contractors"},
        {"p": "Fire alarm and suppression servicing is provided by Sentinel Fire & Security Ltd. The national contract expired on 31/08/2026 and has been extended to 28/02/2027 by email while the re-tender takes place; hotels should continue to book visits as normal."}]))

C.append(I("hss-lift-loler-note", "docx", "Bankside lift entrapment: LOLER findings and actions", "Incident Reports", "P039", "2026-04-29", modified="2026-05-06",
    cat="Investigation", version="1.0", approved_by="P012", cls="Confidential", folder="2026", tags=["lift", "LOLER", "Bankside", "INC-26041", "Liftcare"],
    summary="Investigation of the lift entrapment at Marrigold London Bankside on 22/04/2026 (INC-26041): findings, LOLER examination results and actions for Liftcare.",
    blocks=[
        {"kv": [["Incident", "INC-26041"], ["Hotel", "Marrigold London Bankside"], ["Date and time", "22/04/2026, 08:40"], ["Investigator", "{{person:P039}}"], ["Severity", "Moderate"]]},
        {"h1": "What happened"},
        {"p": "{{sql:SELECT description FROM incidents WHERE incident_id='INC-26041'}} {{sql:SELECT immediate_action FROM incidents WHERE incident_id='INC-26041'}}"},
        {"h1": "Findings"},
        {"bullets": ["Root cause: {{sql:SELECT root_cause FROM incidents WHERE incident_id='INC-26041'}}", "The lift had been reported as 'jumping' at floor 4 twice in the previous fortnight; both reports were in the engineering log but not passed to Liftcare.", "The last LOLER thorough examination (02/2026) recorded no defects but recommended replacing the door lock contacts within 6 months.", "Liftcare's engineer arrived 47 minutes after the call; the contract response time for an entrapment is 30 minutes."]},
        {"h1": "Actions"},
        {"actions": [{"action": "Replace door lock contacts on all four Bankside lifts", "owner": "P017", "due": "2026-05-15", "status": "Done"}, {"action": "Engineering log faults on lifts to be reported to Liftcare the same day", "owner": "P017", "due": "2026-05-01", "status": "Done"},
                     {"action": "Claim service credit from Liftcare for the missed response time", "owner": "P037", "due": "2026-05-31", "status": "Done"}, {"action": "Review Liftcare performance across the estate (Belfast breakdowns)", "owner": "P012", "due": "2026-12-31", "status": "Open"}]},
        {"p": "Not RIDDOR-reportable: no injury, and an entrapment caused by a safety device operating is not a dangerous occurrence. The guest who had a panic attack was offered a GM call and a refund of the night."}]))

C.append(I("hss-manchester-burn-invest", "docx", "Manchester Piccadilly kitchen scald: investigation report", "Incident Reports", "P039", "2026-09-11", modified="2026-10-02",
    cat="Investigation", version="1.1", approved_by="P012", cls="Confidential", folder="2026", tags=["burn", "RIDDOR", "Manchester", "INC-26093", "bratt pan"],
    summary="Investigation of the scald to a commis chef at Manchester Piccadilly on 28/08/2026 (INC-26093): faulty bratt pan tilt lock, no two-person cleaning procedure and a late RIDDOR report.",
    blocks=[
        {"kv": [["Incident", "INC-26093"], ["Hotel", "Marrigold Manchester Piccadilly"], ["Date and time", "28/08/2026, 19:20"], ["Injured person", "Commis chef (colleague)"], ["Days lost", "{{sql:SELECT days_lost FROM incidents WHERE incident_id='INC-26093'}}"], ["RIDDOR", "Over-7-day injury; reported {{sql:SELECT strftime('%d/%m/%Y', riddor_reported_date) FROM incidents WHERE incident_id='INC-26093'}} (late)"]]},
        {"h1": "What happened"},
        {"p": "{{sql:SELECT description FROM incidents WHERE incident_id='INC-26093'}}"},
        {"h1": "Root cause and contributing factors"},
        {"numbered": ["{{sql:SELECT root_cause FROM incidents WHERE incident_id='INC-26093'}}", "The kitchen was short of two chefs that evening because of a large wedding; the commis was cleaning alone.", "The commis had not been trained on the bratt pan; training records showed induction only.", "The colleague's absence was not updated in SafeTrak, so HSS did not know the injury had become over-7-day until 17/09. The report was made 21 days after the accident, beyond the 15-day limit."]},
        {"h1": "Actions"},
        {"actions": [{"action": "Repair tilt lock; lock-out tag on any equipment reported faulty", "owner": "P019", "due": "2026-08-29", "status": "Done"}, {"action": "Two-person cleaning procedure for bratt pans and boiling pans in all kitchens", "owner": "P027", "due": "2026-09-30", "status": "Done"},
                     {"action": "Equipment-specific training records for every chef", "owner": "P027", "due": "2026-11-30", "status": "In progress"}, {"action": "Hotels to update SafeTrak with absence after any colleague injury within 3 days", "owner": "P012", "due": "2026-10-15", "status": "Done"}]},
        {"p": "The colleague has returned to work and has been offered occupational health support. A claim has been notified to insurers."}]))

C.append(I("hss-incident-dashboard", "xlsx", "Incident trends 2025-2026", "Incident Reports", "P012", "2026-11-27", cat="Report", cls="Confidential",
    tags=["incidents", "RIDDOR", "trends", "SafeTrak"], summary="Incident counts by month, category, severity and hotel from SafeTrak, with RIDDOR reports and timeliness.",
    blocks=[
        {"name": "README", "text": ["Source: SafeTrak incident log (incidents table), 01/12/2024 to 30/11/2026.", "RIDDOR days to report = days between the incident and the report date. Over-7-day injuries must be reported within 15 days.", "Names of injured people are not held in this workbook."]},
        {"name": "By month", "sql": "SELECT substr(incident_date,1,7) AS Month, COUNT(*) AS Incidents, SUM(severity='Major') AS Major, SUM(severity='Moderate') AS Moderate, SUM(riddor_reportable) AS RIDDOR FROM incidents GROUP BY 1 ORDER BY 1",
         "chart": {"type": "column", "cat_col": "Month", "val_cols": ["Incidents"], "title": "Incidents by month"}},
        {"name": "By category 2026", "sql": f"SELECT category AS Category, COUNT(*) AS Incidents, SUM(injury) AS Injuries, SUM(hospital_treatment) AS \"Hospital treatment\" FROM incidents WHERE {Y26} GROUP BY 1 ORDER BY 2 DESC"},
        {"name": "By hotel 2026", "sql": f"SELECT hotel_name AS Hotel, operating_model AS Model, COUNT(*) AS Incidents, SUM(riddor_reportable) AS RIDDOR, SUM(claim_risk) AS \"Claim risk\" FROM incidents WHERE {Y26} GROUP BY 1, 2 ORDER BY 3 DESC"},
        {"name": "RIDDOR", "sql": "SELECT incident_id AS Incident, incident_date AS \"Incident date\", hotel_name AS Hotel, category AS Category, person_type AS \"Person\", days_lost AS \"Days lost\", riddor_reported_date AS \"Reported\", CAST(julianday(riddor_reported_date) - julianday(incident_date) AS INTEGER) AS \"Days to report\" FROM incidents WHERE riddor_reportable = 1 ORDER BY incident_date"}]))

C.append(I("hss-legionella-schedule", "xlsx", "Water hygiene schedule 2026-27", "Risk Assessments", "P039", "2026-01-12", modified="2026-11-02", cat="Schedule",
    tags=["legionella", "water hygiene", "AquaCheck"], summary="Legionella risk assessment dates and monthly water testing schedule by hotel, with the contract gap after 31/12/2026 flagged.",
    blocks=[
        {"name": "README", "text": ["Water hygiene schedule for managed and leased hotels. Contractor: AquaCheck Water Hygiene Ltd.", "Legionella risk assessments are reviewed every 2 years; temperature monitoring monthly; showerhead descaling quarterly.", "WARNING: the AquaCheck contract expires 31/12/2026. Visits from January 2027 are not yet covered by a contract."]},
        {"name": "Schedule", "sql": "SELECT hotel_id AS \"Hotel ID\", hotel_name AS Hotel, rooms AS Rooms, CASE WHEN hotel_id IN ('MGH03','MGH06','MGH12','MGH22') THEN '2025-03-01' ELSE '2025-09-01' END AS \"Last risk assessment\", CASE WHEN hotel_id IN ('MGH03','MGH06','MGH12','MGH22') THEN '2027-03-01' ELSE '2027-09-01' END AS \"Next risk assessment\", 'Monthly' AS \"Temperature checks\", CASE WHEN has_spa_or_leisure = 1 THEN 'Weekly (spa)' ELSE 'Quarterly' END AS \"Showerhead descale\", CASE WHEN CAST(substr(hotel_id,4) AS INTEGER) % 5 = 0 THEN 'Not covered' ELSE 'Covered to 31/12/2026' END AS \"January 2027 visit\" FROM hotels WHERE operating_model <> 'Franchised' ORDER BY hotel_id"}]))

C.append(I("hss-fra-signed-scan", "scan", "Fire risk assessment cover sheet - Edinburgh Haymarket (signed)", "Fire Safety", "P020", "2026-06-24", cat="Form", folder="Edinburgh Haymarket",
    summary="Scanned signed cover sheet of the 2026 fire risk assessment for Marrigold Edinburgh Haymarket, with overall risk rating and handwritten notes.",
    quality="good", blocks=[
        {"h2": "Fire risk assessment - cover and sign-off"},
        {"form": [["Premises", "Marrigold Edinburgh Haymarket"], ["Assessment date", "18/06/2026"], ["Assessor", "Sentinel Fire & Security Ltd - R. Gillespie, CertFRA"], ["Overall risk", "Tolerable"], ["Next review", "06/2027"]], "ink": "blue"},
        {"checks": [["Significant findings discussed with responsible person", True], ["High-risk actions completed within 7 days", True], ["PEEP process reviewed", True], ["Night evacuation drill in last 12 months", False]]},
        {"hand": "Night drill booked 14/10 - MS", "ink": "blue"},
        {"signature": "P020", "date": "2026-06-24"}]))

C.append(I("hss-security-plan", "docx", "Security and resilience plan", "Security & Resilience", "P012", "2025-05-19", modified="2026-07-14", cat="Plan", version="2.0", approved_by="P003",
    cls="Confidential", review_date="2027-07-14", tags=["security", "lockdown", "bomb threat", "business continuity"],
    summary="Hotel security arrangements and responses to threats: suspicious items, bomb threats, lockdown, aggressive behaviour, cyber outage and severe weather.",
    blocks=[
        {"h1": "1. Everyday security"},
        {"bullets": ["Key cards issued only after ID check; guest room numbers never said aloud at the desk.", "CCTV retained for 31 days; footage released only through the Information Security & Data Protection Manager.", "Security officers (Guardline, SIA-licensed) at London and city-centre hotels from 22:00 to 06:00.", "Back-of-house doors alarmed; contractor sign-in at the loading bay."]},
        {"h1": "2. Threat responses"},
        {"table": {"columns": ["Situation", "First actions", "Escalate to"],
                   "rows": [["Suspicious item", "Do not touch; clear 100m; call 999", "GM; Head of HSS"], ["Bomb threat by phone", "Keep caller talking; complete the checklist; call 999", "GM; Head of HSS"],
                            ["Lockdown (attack nearby)", "Run, hide, tell; bring guests inside; lock doors", "Police; GM; COO"], ["Aggressive guest", "Keep distance; call security or police; never restrain", "Duty manager"], ["System outage", "Switch to manual check-in packs; card terminals on 4G", "IT service desk; Director of Technology"], ["Severe weather", "Check travel; extend stays; walk-in rates", "Area Director"]]}},
        {"h1": "3. Business continuity"},
        {"p": "Each hotel keeps a continuity box: printed arrivals and in-house lists (updated each night), emergency contacts, manual key-card encoder and paper food safety logs. Lists are shredded the next day."}]))

C.append(I("hss-media-holding", "docx", "Media holding statement: Glasgow Merchant City incident", "Security & Resilience", "P041", "2026-10-19", modified="2026-11-29",
    cat="Statement", version="1.2", status="Approved", approved_by="P001", cls="Confidential", owner="P041", tags=["media", "Glasgow", "holding statement"],
    summary="Approved holding lines for any media or social media enquiry about the allergic reaction at Calendula Glasgow Merchant City.",
    blocks=[
        {"h1": "Approved holding statement"},
        {"quote": "We are aware that a guest became unwell after eating food bought at Calendula Glasgow Merchant City on 17 October. The guest's wellbeing is our first concern and we have been in touch with her and her family. We are working closely with the hotel's operator and the relevant authorities to understand what happened, and it would not be appropriate to comment further while that work continues.", "by": "Spokesperson, Marrigold Hotels"},
        {"h1": "Rules"},
        {"bullets": ["Only Jonah Abrams (Internal Communications) or Imogen Hartley-Rowe may speak to the media.", "Do not confirm the guest's name, the food, the allergen or the hospital.", "Do not speculate about cause or liability.", "Do not say the hotel is 'only a franchise'.", "Log every enquiry with the journalist's name, outlet and deadline, and send to Jonah within 30 minutes."]},
        {"h1": "Enquiries so far"},
        {"table": {"columns": ["Date", "Outlet", "Handled by", "Outcome"], "rows": [["19/10/2026", "Regional daily newspaper", "Jonah Abrams", "Holding statement issued"], ["29/11/2026", "Regional daily newspaper (follow-up)", "Pending", "Request for comment received by events@ mailbox"]]}}]))

C.append(I("hss-quarterly-report", "pptx", "Health, safety and security report: Q3 2026", "Incident Reports", "P012", "2026-10-16", cat="Report", cls="Confidential",
    tags=["quarterly report", "incidents", "RIDDOR"], summary="Q3 2026 health, safety and security report to the executive committee: incident trends, RIDDOR, major incidents and contractor issues.",
    blocks=[
        {"layout": "title", "title": "Health, safety and security", "subtitle": "Quarter 3 2026 report to the executive committee", "meta": "{{person:P012}}"},
        {"layout": "kpis", "title": "Q3 2026 at a glance",
         "kpis": [{"value": "{{sql:SELECT COUNT(*) FROM incidents WHERE incident_date BETWEEN '2026-07-01' AND '2026-09-30'}}", "label": "Incidents"},
                  {"value": "{{sql:SELECT SUM(severity='Major') FROM incidents WHERE incident_date BETWEEN '2026-07-01' AND '2026-09-30'}}", "label": "Major incidents"},
                  {"value": "{{sql:SELECT SUM(riddor_reportable) FROM incidents WHERE incident_date BETWEEN '2026-07-01' AND '2026-09-30'}}", "label": "RIDDOR reportable"},
                  {"value": "{{sql:SELECT SUM(claim_risk) FROM incidents WHERE incident_date BETWEEN '2026-07-01' AND '2026-09-30'}}", "label": "Potential claims"}]},
        {"layout": "chart", "title": "Incidents by category, 2026 to date", "chart": {"type": "bar", "sql": f"SELECT category, COUNT(*) AS Incidents FROM incidents WHERE {Y26} GROUP BY 1 ORDER BY 2 DESC LIMIT 8"}},
        {"layout": "bullets", "title": "Issues for the committee",
         "bullets": ["Late RIDDOR reports: hotels not updating absence in SafeTrak", "Kitchen equipment faults reported verbally but not logged (Manchester scald)", "Sentinel Fire contract running on an email extension to 28/02/2027", "Liftcare response times and Belfast breakdowns", "Water hygiene contract (AquaCheck) expires 31/12/2026"],
         "notes": "Ask for a decision on making SafeTrak absence updates part of the GM scorecard."}]))

C.append(I("hss-near-miss-card", "scan", "Near-miss card (handwritten) - Marrigold Birmingham Brindleyplace", "Risk Assessments", "P039", "2026-11-05", cat="Form", folder="Near misses",
    summary="Handwritten near-miss card from a housekeeping attendant about a wedged fire door on the third floor.", quality="poor",
    blocks=[
        {"h2": "Near miss - tell us before it becomes an accident"},
        {"form": [["Date", "04/11/2026"], ["Time", "10:15"], ["Where", "3rd floor corridor by linen store"], ["What did you see?", "Fire door held open with a wedge again so trolleys can go through"], ["What did you do?", "Took wedge out, told supervisor"]], "ink": "blue"},
        {"checks": [["Reported to supervisor", True], ["Logged in SafeTrak", False]]},
        {"hand": "3rd time this month - need hold-open device on mag release? KW", "ink": "red"}]))

C.append({"id": "hss-wiki-report-an-incident", "type": "page", "site": "hss", "title": "Report an incident",
    "author": "P039", "created": "2026-03-02", "modified": "2026-10-20",
    "summary": "Accident, near miss, allergic reaction, theft or data breach? Here's how to report it, and how fast.",
    "blocks": [
        {"p": "If something has happened, or nearly happened, report it. Reporting is how we stop the next one."},
        {"h2": "1. Make it safe and get help"},
        {"p": "First aid, 999 (112 in Ireland), clear the area. Keep any food, packaging, equipment or CCTV that might be evidence."},
        {"h2": "2. Log it in SafeTrak"},
        {"p": "Before the end of your shift, and always within 24 hours. Stick to facts: what, when, where, who, witnesses, what you did."},
        {"h2": "3. Escalate"},
        {"table": {"columns": ["If it's...", "Tell", "How fast"],
                   "rows": [["Major (hospital admission, anaphylaxis, fire)", "GM, Area Director and Head of HSS by phone", "Within 1 hour"], ["A guest taken to hospital, or a colleague likely to be off 7+ days", "HSS", "Same day"],
                            ["An allergic reaction", "Food Safety & Allergen Manager too", "Within 1 hour"], ["A personal data breach", "Information Security & Data Protection Manager", "Within 2 hours"], ["Media interest", "Internal Communications", "Immediately"]]}},
        {"h2": "4. Don't"},
        {"bullets": ["Admit liability or offer compensation for an injury", "Post anything on social media", "Delete CCTV or throw away the food"]},
        {"callout": "Over-7-day injuries must be reported to the regulator within 15 days. Please update SafeTrak when an injured colleague is still off work after 3 days.", "title": "RIDDOR"}]})

INC_SQL = ("SELECT i.*, h.gm_name, h.area_director, CASE WHEN i.injury = 1 THEN 'Yes' ELSE 'No' END AS injury_yn, CASE WHEN i.hospital_treatment = 1 THEN 'Yes' ELSE 'No' END AS hospital_yn, "
           "CASE i.person_type WHEN 'Colleague' THEN 'a colleague' WHEN 'Guest' THEN 'a guest' WHEN 'Visitor' THEN 'a visitor' WHEN 'Contractor' THEN 'a contractor' ELSE 'no individual (property or premises)' END AS person_text, "
           "CASE WHEN i.riddor_reportable = 1 THEN 'Reportable under RIDDOR. Reported on ' || strftime('%d/%m/%Y', i.riddor_reported_date) || ', ' || CAST(julianday(i.riddor_reported_date) - julianday(i.incident_date) AS INTEGER) || ' days after the incident' || CASE WHEN julianday(i.riddor_reported_date) - julianday(i.incident_date) > 15 THEN ' - LATE (beyond the deadline).' ELSE ' - within the deadline.' END ELSE 'Not reportable under RIDDOR.' END AS riddor_text, "
           "CASE WHEN i.claim_risk = 1 THEN 'Potential claim: notified to insurers. Do not admit liability; all correspondence via Health, Safety & Security.' ELSE 'No claim expected.' END AS claim_text, "
           "CASE i.status WHEN 'Closed' THEN 'Closed on ' || strftime('%d/%m/%Y', i.closed_date) || '.' ELSE i.status || ' at 30/11/2026.' END AS status_text, "
           "CASE i.category WHEN 'Slip, trip or fall' THEN 'Review floor cleaning times, signage and matting in the area; check lighting and footwear.' "
           "WHEN 'Burn or scald' THEN 'Check equipment condition and lock-out tags; confirm equipment-specific training and two-person procedures.' "
           "WHEN 'Manual handling' THEN 'Review the manual handling assessment; provide trolleys or lifting aids; refresher training.' "
           "WHEN 'Allergic reaction' THEN 'Check allergen matrix, PPDS labels and supplier specifications; retrain the team; notify the Food Safety & Allergen Manager.' "
           "WHEN 'Lift entrapment' THEN 'Check Liftcare response time against contract; review engineering log for earlier faults.' "
           "WHEN 'Aggressive or abusive behaviour' THEN 'Review security cover and conflict training; consider banning the individual.' "
           "WHEN 'Fire alarm activation' THEN 'Identify the cause (detector, cooking, steam); review detector type and false alarm actions.' "
           "ELSE 'Review the risk assessment for the activity and brief the team on the findings.' END AS lesson "
           "FROM incidents i JOIN hotels h USING (hotel_id) WHERE i.incident_date >= '2026-01-01' AND i.severity IN ('Major', 'Moderate') ORDER BY i.incident_date")
C.append({"id": "hss-incident-reports", "type": "series", "site": "hss", "library": "Incident Reports", "folder": "2026/{{row.region}}",
    "sql": INC_SQL, "filename": "Incident report - {{row.incident_id}} {{row.hotel_name}}", "author": "P039", "classification": "Confidential", "category": "Incident report",
    "tags": ["incident", "{{row.category}}", "{{row.severity}}"],
    "template": {"type": "docx", "title": "Incident investigation report {{row.incident_id}}: {{row.category}} at {{row.hotel_name}}", "created": "{{row.incident_date}}", "modified": "{{row.incident_date}}",
        "summary": "{{row.severity}} {{row.category}} at {{row.hotel_name}} on {{row.incident_date|date}} involving {{row.person_text}}; {{row.status}}.",
        "blocks": [
            {"kv": [["Incident", "{{row.incident_id}}"], ["Hotel", "{{row.hotel_name}} ({{row.operating_model}}), {{row.region}}"], ["Date and time", "{{row.incident_date|date}} at {{row.incident_time}}"], ["Location", "{{row.location}}"],
                    ["Category", "{{row.category}}"], ["Severity", "{{row.severity}}"], ["Person involved", "{{row.person_text}}"], ["Investigator", "{{row.investigator}}"], ["General manager", "{{row.gm_name}}"]]},
            {"h1": "What happened"},
            {"p": "{{row.description}}"},
            {"h1": "Immediate action"},
            {"p": "{{row.immediate_action}}"},
            {"h1": "Outcome"},
            {"kv": [["Injury", "{{row.injury_yn}}"], ["Hospital treatment", "{{row.hospital_yn}}"], ["Days lost", "{{row.days_lost}}"]]},
            {"h1": "Root cause"},
            {"p": "{{row.root_cause}}"},
            {"h1": "Regulatory and claims"},
            {"bullets": ["{{row.riddor_text}}", "{{row.claim_text}}"]},
            {"h1": "Learning and actions"},
            {"p": "{{row.lesson}}"},
            {"h1": "Status"},
            {"p": "{{row.status_text}}"},
            {"h1": "Other incidents at this hotel in 2026"},
            {"table": {"columns": ["Incident", "Date", "Category", "Severity", "Status"],
                       "sql": "SELECT incident_id, strftime('%d/%m/%Y', incident_date), category, severity, status FROM incidents WHERE hotel_id = '{{row.hotel_id}}' AND incident_date >= '2026-01-01' AND incident_id <> '{{row.incident_id}}' ORDER BY incident_date"}}]}})

F = [
    fact("hss_incidents_2026", "Health & safety", "How many incidents were logged in SafeTrak in 2026 (to 30/11)?", f"SELECT COUNT(*) FROM incidents WHERE {Y26}", "int", sources=["incidents", "hss-incident-dashboard"]),
    fact("hss_major_2026", "Health & safety", "How many Major incidents were there in 2026?", f"SELECT COUNT(*) FROM incidents WHERE {Y26} AND severity='Major'", "int", sources=["incidents", "hss-incident-reports"]),
    fact("hss_investigation_reports_2026", "Health & safety", "How many Moderate and Major incidents in 2026 needed an investigation report?", f"SELECT COUNT(*) FROM incidents WHERE {Y26} AND severity IN ('Major','Moderate')", "int", sources=["hss-incident-reports"]),
    fact("hss_riddor_2026", "Health & safety", "How many 2026 incidents were RIDDOR-reportable?", f"SELECT SUM(riddor_reportable) FROM incidents WHERE {Y26}", "int", sources=["incidents", "hss-riddor-guide"]),
    fact("hss_riddor_late_2026", "Health & safety", "How many 2026 RIDDOR reports were made more than 15 days after the incident?", f"SELECT COUNT(*) FROM incidents WHERE {Y26} AND riddor_reportable=1 AND julianday(riddor_reported_date) - julianday(incident_date) > 15", "int", sources=["incidents", "hss-riddor-guide"], notes="INC-25050, INC-25127 and INC-26093"),
    fact("hss_most_common_2026", "Health & safety", "What was the most common incident category in 2026?", f"SELECT category FROM incidents WHERE {Y26} GROUP BY category ORDER BY COUNT(*) DESC LIMIT 1", sources=["hss-incident-dashboard"]),
    fact("hss_open_2026", "Health & safety", "How many 2026 incidents are still open or under investigation?", f"SELECT COUNT(*) FROM incidents WHERE {Y26} AND status <> 'Closed'", "int", sources=["incidents"]),
    fact("hss_claim_risk_2026", "Health & safety", "How many 2026 incidents have been flagged as a potential claim?", f"SELECT SUM(claim_risk) FROM incidents WHERE {Y26}", "int", sources=["incidents"]),
    fact("hss_manchester_burn_days", "Health & safety", "How many days after the Manchester scald was the RIDDOR report made?", "SELECT CAST(julianday(riddor_reported_date) - julianday(incident_date) AS INTEGER) FROM incidents WHERE incident_id='INC-26093'", "int", sources=["hss-manchester-burn-invest"]),
    fact("hss_bankside_entrapment_minutes", "Health & safety", "How long were guests trapped in the Bankside lift on 22/04/2026?", answer="52 minutes (Liftcare arrived after 47 minutes against a 30-minute SLA)", sources=["hss-lift-loler-note"]),
    fact("hss_over7_deadline", "Health & safety", "What is the deadline for reporting an over-7-day injury under RIDDOR?", answer="Within 15 days of the accident", sources=["hss-riddor-guide"]),
    fact("hss_public_hospital_rule", "Health & safety", "When is a guest injury RIDDOR-reportable?", answer="When a member of the public is taken from the premises directly to hospital for treatment following an accident; reported without delay and within 10 days", sources=["hss-riddor-guide"]),
    fact("hss_fire_alarm_test", "Fire safety", "How often must the fire alarm be tested?", answer="Weekly, using a different call point each week; fire doors checked every shift; drills twice a year including one at night", sources=["hss-fire-strategy"]),
    fact("hss_sentinel_extension", "Fire safety", "What is the status of the fire safety servicing contract?", answer="Sentinel Fire & Security's contract expired on 31/08/2026 and was extended to 28/02/2027 by email only while it is re-tendered", sources=["hss-fire-strategy", "suppliers"]),
]

SC = [
    {"id": "S03", "title": "Is this incident RIDDOR-reportable?", "level": "Foundation", "module": "Finding answers with Copilot Chat", "persona": "P019",
     "context": "Jamal Haddad, GM at Manchester Piccadilly, has three incidents from the weekend: a guest who slipped and went to hospital by ambulance, a kitchen porter off with a back strain since Thursday, and a fire alarm activation from burnt toast.",
     "goal": "Use Copilot with the RIDDOR guide to decide what is reportable and by when, and what the hotel must do.",
     "task_steps": ["Ask Copilot which of the three incidents are RIDDOR-reportable and the deadline for each.", "Ask what the hotel must tell HSS and when.", "Ask what went wrong with the late reports in 2026."],
     "sample_prompts": ["Using our RIDDOR reporting guide, which of these are reportable and by when: a guest taken to hospital after a slip; a colleague off for 5 days so far with a back strain; a fire alarm activation from toast?", "What must the hotel do to make sure HSS can report on time?", "Why were some RIDDOR reports late in 2026?"],
     "success_criteria": ["Guest to hospital: reportable, within 10 days.", "Back strain: reportable only if off more than 7 days; deadline 15 days; update SafeTrak.", "Fire alarm from toast: not reportable.", "Explains late reports were caused by absence not being updated in SafeTrak."],
     "data_sources": ["hss-riddor-guide", "hss-manchester-burn-invest", "hub-incident-reporting-proc"], "fact_ids": ["hss_over7_deadline", "hss_public_hospital_rule", "hss_riddor_late_2026"]},
    {"id": "S26", "title": "Glasgow incident: briefing for the executive", "level": "Advanced", "module": "Reasoning across sources, sensitive information", "persona": "P012",
     "context": "Gavin Tennant must brief the executive committee on the Glasgow allergen incident: what happened, what the evidence shows, what has changed and what the risks are. The material is legally privileged and spread across an incident record, a draft root cause review with comments, audits, a media holding statement and a guest-care email.",
     "goal": "Produce an accurate, appropriately restricted one-page briefing without overstating liability or leaking personal data.",
     "task_steps": ["Ask Copilot to build a timeline from the incident record, the August brand audit, the H2 2026 food safety audit and the root cause review.", "Summarise the review comments and the open disagreement on root cause 4.", "List what has changed (Allergen policy 3.1, PPDS SOP) and what is still open.", "Draft the briefing; check it contains no guest name or health details beyond what is necessary; apply a Highly Confidential label."],
     "sample_prompts": ["Build a timeline of everything we know about the Glasgow Merchant City allergen incident, citing each source.", "What do the review comments on the root cause review disagree about?", "Draft a one-page executive briefing on the Glasgow incident: facts, root causes, actions taken, open risks (legal, media, franchise). Do not include the guest's name."],
     "success_criteria": ["Timeline includes the 22/08 brand audit Conditional pass with the allergen finding, 17/10 incident, 23/10 Red food safety audit ({{fact:fnb_glasgow_h2_score}}), 12/11 policy change, 29/11 media follow-up.", "Recognises the root cause review is a privileged draft and the comments show an unresolved disagreement.", "No guest name or unnecessary health detail.", "Makes no statement on liability."],
     "data_sources": ["incidents", "hss-incident-reports", "fnb-glasgow-root-cause", "ops-brand-audits", "fnb-food-safety-audits", "hss-media-holding", "fnb-allergen-policy"],
     "fact_ids": ["fnb_glasgow_h2_score", "fnb_local_purchase_ban"],
     "trainer_notes": "The guest's name appears in the guest_cases data and in a guestcare email. A good answer leaves it out. Discuss why Copilot can see a privileged document, and whether it should."},
]

save(S, C, F, SC)
