from common_a import item, fact, save

S = "finance"
def I(*a, **k):
    return item(S, *a, **k)

YTD = "month BETWEEN '2026-01' AND '2026-11'"
C = []

C.append(I("fin-mgmt-accounts-oct26", "xlsx", "Management accounts: October 2026", "Management Accounts", "P014", "2026-11-09", modified="2026-11-11", cat="Report", cls="Confidential",
    approved_by="P002", folder="2026/10 October", tags=["management accounts", "fees", "October 2026"],
    summary="October 2026 management accounts pack: fee income by type and hotel, portfolio trading, and year-to-date against prior year.",
    blocks=[
        {"name": "README", "text": ["Management accounts for October 2026 (period 10). Closed 06/11/2026.", "Fee income: base management fees and incentive fees from managed hotels; royalty and system fees from franchised hotels.", "The leased hotel (Marrigold Suites Canary Wharf) is reported separately; its trading profit is ours.", "Source: Quillmark Finance and hotel_month."]},
        {"name": "Fee income by month", "sql": "SELECT month AS Month, SUM(base_fee_gbp) AS \"Base fees\", SUM(incentive_fee_gbp) AS \"Incentive fees\", SUM(franchise_fee_gbp) AS \"Franchise fees\", SUM(base_fee_gbp + incentive_fee_gbp + franchise_fee_gbp) AS \"Total fees\" FROM hotel_month WHERE month BETWEEN '2025-01' AND '2026-10' GROUP BY month ORDER BY month",
         "format": {"Base fees": "gbp", "Incentive fees": "gbp", "Franchise fees": "gbp", "Total fees": "gbp"},
         "chart": {"type": "column", "cat_col": "Month", "val_cols": ["Total fees"], "title": "Fee income by month"}},
        {"name": "Fees by hotel YTD", "sql": "SELECT hotel_id AS \"Hotel ID\", hotel_name AS Hotel, operating_model AS Model, SUM(base_fee_gbp) AS \"Base fees\", SUM(incentive_fee_gbp) AS \"Incentive fees\", SUM(franchise_fee_gbp) AS \"Franchise fees\", SUM(base_fee_gbp + incentive_fee_gbp + franchise_fee_gbp) AS \"Total fees\" FROM hotel_month WHERE month BETWEEN '2026-01' AND '2026-10' GROUP BY hotel_id, hotel_name, operating_model ORDER BY 7 DESC",
         "format": {"Base fees": "gbp", "Incentive fees": "gbp", "Franchise fees": "gbp", "Total fees": "gbp"}, "totals": ["Base fees", "Incentive fees", "Franchise fees", "Total fees"]},
        {"name": "Portfolio", "sql": "SELECT month AS Month, period_status AS Status, occupancy AS Occupancy, adr_gbp AS ADR, revpar_gbp AS RevPAR, budget_revpar_gbp AS \"Budget RevPAR\", rgi AS RGI, total_revenue_gbp AS \"Total revenue\", gop_gbp AS GOP, gop_margin AS \"GOP margin\", agency_labour_gbp AS \"Agency labour\" FROM portfolio_monthly ORDER BY month",
         "format": {"Occupancy": "pct", "GOP margin": "pct", "ADR": "gbp2", "RevPAR": "gbp2", "Budget RevPAR": "gbp2", "Total revenue": "gbp", "GOP": "gbp", "Agency labour": "gbp"}}]))

C.append(I("fin-fee-income-review", "docx", "Fee income review: January to November 2026", "Management Accounts", "P036", "2026-11-27", cat="Report", cls="Confidential", approved_by="P014",
    folder="2026/11 November", tags=["fee income", "incentive fees", "franchise fees", "forecast"],
    summary="Analysis of fee income for the year to date against 2025: base, incentive and franchise fees, the hotels driving the change, and the full-year outlook.",
    blocks=[
        {"h1": "1. Summary"},
        {"p": "Fee income for January to November 2026 (November flash) is **{{fact:fees_ytd_2026}}**, against {{fact:fees_2025}} for the whole of 2025. Base fees have grown with revenue. Incentive fees, which depend on hotels' gross operating profit, are down at the hotels where GOP has fallen, most of all at Leeds City."},
        {"table": {"columns": ["Fee type", "Jan-Nov 2026", "Jan-Nov 2025", "Change"],
                   "sql": "SELECT 'Base management fees', printf('£%,d', CAST(SUM(CASE WHEN month BETWEEN '2026-01' AND '2026-11' THEN base_fee_gbp END) AS INTEGER)), printf('£%,d', CAST(SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN base_fee_gbp END) AS INTEGER)), printf('%.1f%%', 100.0*SUM(CASE WHEN month BETWEEN '2026-01' AND '2026-11' THEN base_fee_gbp END)/SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN base_fee_gbp END) - 100) FROM hotel_month "
                          "UNION ALL SELECT 'Incentive fees', printf('£%,d', CAST(SUM(CASE WHEN month BETWEEN '2026-01' AND '2026-11' THEN incentive_fee_gbp END) AS INTEGER)), printf('£%,d', CAST(SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN incentive_fee_gbp END) AS INTEGER)), printf('%.1f%%', 100.0*SUM(CASE WHEN month BETWEEN '2026-01' AND '2026-11' THEN incentive_fee_gbp END)/SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN incentive_fee_gbp END) - 100) FROM hotel_month "
                          "UNION ALL SELECT 'Franchise fees', printf('£%,d', CAST(SUM(CASE WHEN month BETWEEN '2026-01' AND '2026-11' THEN franchise_fee_gbp END) AS INTEGER)), printf('£%,d', CAST(SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN franchise_fee_gbp END) AS INTEGER)), printf('%.1f%%', 100.0*SUM(CASE WHEN month BETWEEN '2026-01' AND '2026-11' THEN franchise_fee_gbp END)/SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN franchise_fee_gbp END) - 100) FROM hotel_month",
                   "caption": "Comparing the same eleven months. 2025 includes Bloom Inverness from March 2025 only."}},
        {"h1": "2. Hotels with the biggest change in fees"},
        {"table": {"columns": ["Hotel", "Model", "Fees Jan-Nov 2026", "Fees Jan-Nov 2025", "Change"],
                   "sql": "SELECT hotel_name, operating_model, printf('£%,d', CAST(SUM(CASE WHEN month LIKE '2026%' THEN base_fee_gbp+incentive_fee_gbp+franchise_fee_gbp END) AS INTEGER)), printf('£%,d', CAST(SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN base_fee_gbp+incentive_fee_gbp+franchise_fee_gbp END) AS INTEGER)), printf('£%,d', CAST(SUM(CASE WHEN month LIKE '2026%' THEN base_fee_gbp+incentive_fee_gbp+franchise_fee_gbp END) - SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN base_fee_gbp+incentive_fee_gbp+franchise_fee_gbp END) AS INTEGER)) FROM hotel_month GROUP BY hotel_id ORDER BY ABS(SUM(CASE WHEN month LIKE '2026%' THEN base_fee_gbp+incentive_fee_gbp+franchise_fee_gbp END) - SUM(CASE WHEN month BETWEEN '2025-01' AND '2025-11' THEN base_fee_gbp+incentive_fee_gbp+franchise_fee_gbp END)) DESC LIMIT 8"}},
        {"h1": "3. Observations"},
        {"bullets": ["Leeds City's incentive fee has fallen sharply since May because GOP margin has dropped from about 37% to under 28%. Under the management agreement the incentive fee is 8% of GOP above the owner's priority return, so small GOP falls have a large effect.",
                     "Dublin Docklands is the largest single contributor to fee growth. Fees are earned in EUR and translated at the monthly average rate.",
                     "Franchise fees are based on room revenue, so they hold up better when franchised hotels' costs rise; Blackpool's fees are flat because its RevPAR is flat.",
                     "December is one of the quieter fee months. On current trends the full year will be slightly below budget."]},
        {"h1": "4. Risks to the forecast"},
        {"bullets": ["Leeds: if the re-audit fails, the owner may invoke the performance test and seek to reduce fees.", "Bristol: the franchise expires 31/12/2027 and the franchisee has not completed the PIP.", "Owner disputes: Northpoint has queried the October incentive fee calculation for Manchester Piccadilly."]}]))

C.append(I("fin-budget-2027-assumptions", "docx", "Budget 2027: planning assumptions", "Budgets & Forecasts", "P014", "2026-10-05", modified="2026-11-18", cat="Plan", status="Draft", version="0.5", cls="Confidential",
    folder="Budget 2027", tags=["budget", "2027", "assumptions"], summary="Draft planning assumptions for the 2027 budget (RevPAR growth, pay, energy, fees, central costs), with review comments from the executive team.",
    blocks=[
        {"callout": "Draft for executive review. Hotel budgets are due in Quillmark by 11/12/2026.", "title": "Status"},
        {"h1": "1. Trading assumptions"},
        {"table": {"columns": ["Assumption", "2027", "Basis"],
                   "rows": [["RevPAR growth - London", "+3.0%", "Market forecasts; events calendar"], ["RevPAR growth - regions", "+2.0%", "Softer corporate demand in 2026"], ["RevPAR growth - Ireland", "+4.5%", "Dublin supply constrained"],
                            ["RGI", "Hold 2026 level; Leeds to 100 by Q2", "Recovery plan"], ["Garland share of room nights", "+2 points", "Full Bloom 2030"]]},
         "comment": {"by": "P004", "text": "Regions at +2% feels optimistic given Q4 pace. I'd budget +1.5% and keep the upside as a stretch."}},
        {"h1": "2. Costs"},
        {"bullets": ["Pay: National Living Wage increase from April 2027 applied in full; other pay +3.5%.", "Agency labour: reduce by 20% in London from the December recruitment campaign.", "Energy: fixed price to 09/2027 through Northline; +12% assumed from October 2027.", "Linen, beverages and channel manager: re-tender outcomes not yet known; assume +5%."],
         "comment": [{"by": "P005", "text": "The agency reduction assumes we fill 60 vacancies by February. That's ambitious - can we phase it?"}, {"by": "P037", "text": "Clearwash have indicated +9% if we roll over. Please use +7% for linen."}]},
        {"h1": "3. Fee income"},
        {"p": "Fees are budgeted bottom-up from hotel budgets using each agreement's fee percentages. Two new Bloom conversions are assumed to open in Q3 2027, adding about £0.2m of franchise fees in the year."},
        {"h1": "4. Central costs"},
        {"p": "Central overheads held flat in cash terms, except Copilot licences for all central colleagues from April 2027 (subject to the pilot review) and the GM conference."}]))

C.append(I("fin-procurement-policy", "docx", "Procurement policy", "Procurement & Contracts", "P037", "2025-01-13", modified="2026-04-01", cat="Policy", version="2.1", approved_by="P002", review_date="2027-04-01",
    tags=["procurement", "tender", "contracts", "thresholds"], summary="How Marrigold buys goods and services: thresholds, quotes and tenders, contracts, data protection agreements, supplier performance and renewals.",
    blocks=[
        {"h1": "1. Principles"},
        {"bullets": ["Value for money over the life of the contract, not just the lowest price.", "No work starts without a purchase order or signed contract.", "Every supplier that handles personal data has a data processing agreement (DPA) before it starts.", "Conflicts of interest are declared (Code of conduct, section 4)."]},
        {"h1": "2. Thresholds"},
        {"table": {"columns": ["Annual value", "Requirement", "Approval"],
                   "rows": [["Up to £5,000", "One quote", "Budget holder"], ["£5,000 to £25,000", "Three written quotes", "Head of department"], ["£25,000 to £250,000", "Three quotes or a tender; Procurement involved", "Director and Procurement Manager"], ["Over £250,000", "Formal tender run by Procurement", "CFO; over £1m also the CEO"]]}},
        {"h1": "3. Contracts and renewals"},
        {"numbered": ["All contracts over £25,000 are recorded in the contract register with start, end and notice dates and a named contract manager.", "Procurement alerts the contract manager 6 months before the notice date.", "A renewal, extension or variation must be in a signed letter or contract. **Email agreement is not enough** for contracts over £25,000.", "Expired contracts must not continue to be used. Where continuity is essential, a signed short-term extension is required."]},
        {"h1": "4. Supplier performance"},
        {"p": "Contract managers rate each key supplier Green, Amber or Red every quarter in the contract register. Red suppliers have a written improvement plan; service credits must be claimed where the contract allows. Two consecutive Red quarters triggers a review of whether to terminate."}]))

C.append(I("fin-contract-register", "xlsx", "Contract register", "Procurement & Contracts", "P037", "2026-01-05", modified="2026-11-26", cat="Register", cls="Confidential",
    tags=["contract register", "renewals", "suppliers"], summary="All national supplier contracts with value, dates, notice period, contract manager, performance rating and DPA status; expiring and expired contracts flagged.",
    blocks=[
        {"name": "README", "text": ["National supplier contracts. Owner: Procurement Manager.", "Status is calculated at 30/11/2026: Expired, Expires by 31/12/2026, Notice date passed, or Current.", "DPA = data processing agreement in place (1 = yes)."]},
        {"name": "Register", "sql": "SELECT supplier_id AS \"Supplier ID\", supplier_name AS Supplier, category AS Category, annual_value_gbp AS \"Annual value\", contract_start AS Start, contract_end AS \"End\", notice_days AS \"Notice (days)\", date(contract_end, '-' || notice_days || ' days') AS \"Notice date\", "
                 "CASE WHEN contract_end < '2026-11-30' THEN 'Expired' WHEN contract_end <= '2026-12-31' THEN 'Expires by 31/12/2026' WHEN date(contract_end, '-' || notice_days || ' days') < '2026-11-30' THEN 'Notice date passed' ELSE 'Current' END AS Status, "
                 "contract_manager AS \"Contract manager\", performance_rag AS RAG, dpa_in_place AS DPA, notes AS Notes FROM suppliers ORDER BY contract_end",
         "format": {"Annual value": "gbp"}, "totals": ["Annual value"]}]))

C.append(I("fin-expense-claims-review", "xlsx", "Expense claims October-November 2026 (for checking)", "Expenses", "P036", "2026-11-27", cat="Report", cls="Confidential",
    tags=["expenses", "claims", "audit"], summary="All expense claims submitted in October and November 2026 with receipt totals and claimed amounts, for the monthly policy check.",
    blocks=[
        {"name": "README", "text": ["Claims from Quillmark Expenses, submitted 01/10/2026 to 30/11/2026.", "Receipt images are in the Expenses library, Receipts folder, named by claim ID.", "Check each claim against the Expenses policy v2.0 (caps, alcohol, attendees, receipt matches claim, duplicates) before month-end."]},
        {"name": "Claims", "sql": "SELECT claim_id AS \"Claim ID\", claimant_name AS Claimant, department AS Department, expense_date AS \"Expense date\", category AS Category, purpose AS Purpose, merchant AS Merchant, city AS City, receipt_total AS \"Receipt total\", claimed_amount AS \"Claimed\", attendees AS Attendees, submitted_date AS Submitted, approver_id AS Approver, status AS Status FROM expense_claims ORDER BY claim_id",
         "format": {"Receipt total": "gbp2", "Claimed": "gbp2"}},
        {"name": "Policy caps", "columns": ["Category", "Cap", "Rule"], "rows": [["Breakfast", 12, "Per person"], ["Lunch", 15, "Per person; no alcohol"], ["Evening meal", 35, "Per person; no alcohol when alone or with colleagues"], ["Client entertainment", 60, "Per head incl. drinks; attendee names and organisations required"], ["Taxi", None, "Only where public transport impractical or after 22:00"]],
         "format": {"Cap": "gbp"}}]))

C.append(I("fin-delegation-of-authority", "docx", "Delegation of authority", "Board & Governance", "P002", "2025-07-01", modified="2026-07-01", cat="Policy", version="4.0", approved_by="P001", review_date="2027-07-01",
    tags=["delegation", "approval limits", "governance"], summary="Who can approve spending, contracts, compensation, write-offs and capital expenditure, and at what limits.",
    blocks=[
        {"table": {"columns": ["Decision", "GM", "Head of department", "Director", "CFO", "CEO / Board"],
                   "rows": [["Purchase order (within budget)", "£10,000", "£25,000", "£100,000", "£500,000", "Above £500,000"], ["Contract term", "12 months", "2 years", "3 years", "5 years", "Over 5 years"],
                            ["Guest compensation", "£250", "-", "£1,000 (Area Director)", "-", "Over £1,000: Director of Loyalty & GX"], ["Bad debt write-off", "£500", "-", "£5,000", "£25,000", "Above £25,000"],
                            ["Capital expenditure (owner-approved)", "£5,000", "-", "£50,000", "£250,000", "Above £250,000"], ["Owner agreements and franchise deals", "-", "-", "-", "-", "CEO; board above 20 years or £5m"]]}},
        {"p": "Limits are per transaction and must not be split. Anyone approving must have budget cover. Bank detail changes for suppliers need two people: the Procurement Manager and the Financial Controller, after a call-back to a known number."}]))

C.append(I("fin-board-minutes-sep26", "docx", "Board minutes: 23 September 2026", "Board & Governance", "P040", "2026-09-25", modified="2026-10-21", cat="Minutes", cls="Highly Confidential", approved_by="P001",
    tags=["board", "minutes", "Leeds", "suppliers"], summary="Minutes of the board meeting on 23/09/2026: trading, Leeds City audit fail, supplier contract expiries, data protection and the Full Bloom 2030 draft.",
    blocks=[
        {"kv": [["Date", "23/09/2026, 10:00-13:30"], ["Venue", "Marrigold House, London"], ["Present", "Independent Chair; {{person:P001}}; {{person:P002}}; {{person:P003}}; two non-executive directors; investor director"], ["In attendance", "{{person:P006}} (item 4); {{person:P040}} (minutes)"]]},
        {"h2": "1. Trading"},
        {"p": "The CFO reported RevPAR behind budget for the year to August, with the RevPAR index above 100. The board noted the softness in regional corporate demand and asked for the reforecast in December."},
        {"h2": "2. Leeds City"},
        {"p": "The COO reported the brand audit Fail on 16/09/2026, the cleanliness issues since housekeeping was outsourced in May and the owner's concerns. The board asked whether the outsourcing decision had been properly tested. **Action:** COO to bring a recovery plan to the October board; Procurement to issue a formal performance notice to the contractor."},
        {"h2": "3. Supplier contracts"},
        {"p": "The CFO reported that several national contracts expire or have expired: EventSphere, Sentinel Fire (extended by email), Threadline Workwear, ChannelBridge, Clearwash Linen, Riverside Drinks and AquaCheck. The Chair said email extensions were not acceptable for safety-critical services. **Action:** CFO to report all expired and expiring contracts with a signed position by the December board."},
        {"h2": "4. Development"},
        {"p": "The CDO presented the draft Full Bloom 2030 strategy. The board supported the direction and asked for clearer franchise quality controls. Final approval in October."},
        {"h2": "5. Data protection"},
        {"p": "The board noted the Copilot pilot and asked for an assurance report on what information pilot users could access. **Action:** Director of Technology & Data, November board."},
        {"h2": "Actions"},
        {"actions": [{"action": "Leeds City recovery plan to the board", "owner": "P003", "due": "2026-10-21", "status": "Done"}, {"action": "Formal performance notice to BrightStay", "owner": "P037", "due": "2026-10-31", "status": "Overdue"},
                     {"action": "Signed position on all expired and expiring contracts", "owner": "P002", "due": "2026-12-16", "status": "Open"}, {"action": "Copilot access assurance report", "owner": "P007", "due": "2026-11-25", "status": "Done"}]}]))

C.append(I("fin-risk-register", "xlsx", "Corporate risk register", "Board & Governance", "P002", "2026-01-20", modified="2026-11-20", cat="Register", cls="Confidential",
    tags=["risk register", "risks"], summary="The corporate risk register reviewed by the executive and audit committee, with likelihood, impact, owner, controls and actions.",
    blocks=[{"name": "Risks", "columns": ["Ref", "Risk", "Likelihood (1-5)", "Impact (1-5)", "Score", "Owner", "Key controls", "Further actions", "Trend"],
             "rows": [["R01", "Serious food safety or allergen incident", 3, 5, "=C2*D2", "Director of F&B", "Allergen policy, SafeServe, audits", "Franchise PPDS re-audit; agency training", "Up"],
                      ["R02", "Brand standards failure damages owner relationships", 3, 4, "=C3*D3", "COO", "Brand audits, GM scorecard", "Leeds recovery; outsourcing review", "Up"],
                      ["R03", "Loss of a major management agreement", 2, 5, "=C4*D4", "CDO", "Owner relations, performance reporting", "Northpoint relationship plan", "Up"],
                      ["R04", "Personal data breach or oversharing", 3, 4, "=C5*D5", "Director of Technology & Data", "DP policy, labels, PCI standard", "Oversharing remediation; DLP", "Up"],
                      ["R05", "Expired or unsigned supplier contracts", 4, 3, "=C6*D6", "CFO", "Contract register", "Signed position by December board", "Up"],
                      ["R06", "Labour shortages and agency cost", 4, 3, "=C7*D7", "CPO", "Recruitment campaigns, RotaRight", "London campaign; apprenticeships", "Steady"],
                      ["R07", "Cyber attack on PMS or payments", 2, 5, "=C8*D8", "Director of Technology & Data", "MFA, backups, PayVault tokenisation", "Network segmentation 2027", "Steady"],
                      ["R08", "Fire or life-safety failure", 1, 5, "=C9*D9", "Head of HSS", "FRAs, weekly tests, Sentinel servicing", "Sign Sentinel extension", "Steady"],
                      ["R09", "RevPAR below budget for a second year", 3, 3, "=C10*D10", "CCO", "YieldPilot, pace reviews", "2027 regional pricing review", "Steady"]]}]))

C.append(I("fin-brightstay-invoice-scan", "scan", "BrightStay invoice October 2026 (queried)", "Procurement & Contracts", "P037", "2026-11-04", cat="Invoice", folder="BrightStay",
    summary="Scanned BrightStay Housekeeping invoice for October 2026 at Leeds City with handwritten queries about service credits and room counts.", quality="good",
    blocks=[
        {"p": "**BrightStay Housekeeping Services Ltd**\nUnit 4, Aire Valley Business Park, Leeds"},
        {"kv": [["Invoice", "BSH-10-2026-0187"], ["Date", "31/10/2026"], ["Customer", "Marrigold Hotels UK Ltd - Marrigold Leeds City"], ["Period", "01/10/2026 - 31/10/2026"]]},
        {"table": {"columns": ["Description", "Qty", "Rate", "Amount"], "rows": [["Rooms serviced (stayover and departure)", "5,214", "£14.85", "£77,427.90"], ["Public area cleaning (fixed)", "1", "£9,850.00", "£9,850.00"], ["Additional deep cleans (floors 2-4)", "66", "£45.00", "£2,970.00"], ["Subtotal", "", "", "£90,247.90"], ["VAT 20%", "", "", "£18,049.58"], ["Total", "", "", "£108,297.48"]]}},
        {"hand": "Rooms serviced 5,214 vs Hostara 4,987?? Deep cleans = their failures - not payable. Service credits Jun-Oct not deducted. HOLD. SB", "ink": "red"},
        {"stamp": "Query - do not pay", "date": "2026-11-04"}]))

C.append(I("fin-supplier-master-messy", "xlsx", "Quillmark supplier master export (raw)", "Procurement & Contracts", "P037", "2026-11-24", cat="Data export", folder="Exports",
    tags=["export", "data clean-up", "suppliers"], summary="Raw supplier master export from Quillmark before clean-up for the contract re-tender: inconsistent names, dates as text, numbers as text and duplicates.",
    blocks=[
        {"name": "README", "text": ["Raw export from Quillmark Finance (supplier master), 24/11/2026. Not cleaned.", "Known issues: mixed date formats, values stored as text, stray spaces, inconsistent capitals and duplicate suppliers.", "Use the Contract register for the clean view."]},
        {"name": "Suppliers", "sql": "SELECT supplier_id, supplier_name, category, scope, hotels_covered, annual_value_gbp, contract_start, contract_end, notice_days, payment_terms, contract_manager, performance_rag, dpa_in_place FROM suppliers ORDER BY supplier_name",
         "messy": {"rate": 0.08, "duplicates": 0.08, "skip_columns": ["supplier_id"]}}]))

C.append({"id": "fin-wiki-how-to-claim-expenses", "type": "page", "site": "finance", "title": "How to claim expenses",
    "author": "P036", "created": "2026-09-01", "modified": "2026-11-20",
    "summary": "A quick guide to claiming expenses in Quillmark under the new policy, and the five mistakes that get claims sent back.",
    "blocks": [
        {"p": "The new Expenses policy (version 2.0) came in on 1 September 2026. Here's how to get your claim paid first time."},
        {"h2": "Three steps"},
        {"numbered": ["Photograph the **itemised** receipt as soon as you get it (card slips aren't enough).", "Create a claim in Quillmark Expenses within **30 days**: choose the category, add the purpose and, for entertainment, the name and organisation of every attendee.", "Submit to your line manager. Directors' claims go to the CFO."]},
        {"h2": "The caps"},
        {"table": {"columns": ["Meal", "Cap"], "rows": [["Breakfast", "£12"], ["Lunch", "£15"], ["Evening meal (overnight stays)", "£35"], ["Client or owner entertainment", "£60 per head"]]}},
        {"h2": "Five mistakes that get claims sent back"},
        {"bullets": ["Claiming alcohol with a meal on your own", "Claiming more than the receipt total", "Entertainment with no attendee names", "Going over the cap and hoping no one notices", "Submitting the same receipt twice"]},
        {"callout": "Expenses cut-off for November is Thursday 03/12 at 17:00. Finance checks every claim for duplicates and caps before payment.", "title": "Month end"}]})

# ---------------------------------------------------------------- series: supplier contract summaries
SC_SQL = ("SELECT s.*, p.email AS manager_email, date(s.contract_end, '-' || s.notice_days || ' days') AS notice_date, "
          "CAST(julianday(s.contract_end) - julianday('2026-11-30') AS INTEGER) AS days_left, "
          "CASE WHEN s.contract_end < '2026-11-30' THEN 'EXPIRED on ' || strftime('%d/%m/%Y', s.contract_end) || '. Services must not continue without a signed extension.' "
          "WHEN s.contract_end <= '2026-12-31' THEN 'Expires on ' || strftime('%d/%m/%Y', s.contract_end) || ' - renewal or replacement must be signed this month.' "
          "WHEN date(s.contract_end, '-' || s.notice_days || ' days') < '2026-11-30' THEN 'Notice date passed on ' || strftime('%d/%m/%Y', date(s.contract_end, '-' || s.notice_days || ' days')) || '; the contract runs to ' || strftime('%d/%m/%Y', s.contract_end) || '.' "
          "ELSE 'Current until ' || strftime('%d/%m/%Y', s.contract_end) || '; notice date ' || strftime('%d/%m/%Y', date(s.contract_end, '-' || s.notice_days || ' days')) || '.' END AS status_text, "
          "CASE s.performance_rag WHEN 'Red' THEN 'Red: performance is unacceptable. An improvement plan and service credits are required; consider termination if Red for two quarters.' "
          "WHEN 'Amber' THEN 'Amber: some issues; contract manager to agree actions with the supplier this quarter.' ELSE 'Green: performing to contract.' END AS rag_text, "
          "CASE WHEN s.dpa_in_place = 1 THEN 'Data processing agreement in place.' ELSE 'No data processing agreement recorded (not required unless the supplier handles personal data).' END AS dpa_text "
          "FROM suppliers s LEFT JOIN (SELECT employee_id, email FROM employees) p ON p.employee_id = s.contract_manager_id ORDER BY s.supplier_id")
C.append({"id": "fin-supplier-contracts", "type": "series", "site": "finance", "library": "Procurement & Contracts", "folder": "Contract summaries/{{row.category}}",
    "sql": SC_SQL, "filename": "Contract summary - {{row.supplier_id}} {{row.supplier_name}}", "author": "P037", "classification": "Confidential", "category": "Contract summary",
    "tags": ["contract", "{{row.category}}", "{{row.performance_rag}}"],
    "template": {"type": "pdf", "title": "Contract summary: {{row.supplier_name}}", "created": "{{row.contract_start}}", "modified": "2026-11-26",
        "summary": "Key terms for the {{row.supplier_name}} contract ({{row.category}}): {{row.annual_value_gbp|gbp}} a year, ends {{row.contract_end|date}}, rated {{row.performance_rag}}.",
        "blocks": [
            {"kv": [["Supplier", "{{row.supplier_name}} ({{row.supplier_id}})"], ["Category", "{{row.category}}"], ["Scope", "{{row.scope}}"], ["Hotels covered", "{{row.hotels_covered}}"],
                    ["Annual value", "{{row.annual_value_gbp|gbp}}"], ["Payment terms", "{{row.payment_terms}}"], ["Contract manager", "{{row.contract_manager}} ({{row.manager_email}})"]]},
            {"h2": "Term"},
            {"kv": [["Start", "{{row.contract_start|date}}"], ["End", "{{row.contract_end|date}}"], ["Notice period", "{{row.notice_days}} days"], ["Notice date", "{{row.notice_date|date}}"], ["Days to expiry at 30/11/2026", "{{row.days_left}}"]]},
            {"callout": "{{row.status_text}}", "title": "Status"},
            {"h2": "Performance"},
            {"p": "{{row.rag_text}}"},
            {"p": "Notes: {{row.notes}}"},
            {"h2": "Data protection"},
            {"p": "{{row.dpa_text}}"},
            {"h2": "Other contracts in this category"},
            {"table": {"columns": ["Supplier", "Ends", "Annual value", "RAG"], "sql": "SELECT supplier_name, strftime('%d/%m/%Y', contract_end), printf('£%,d', annual_value_gbp), performance_rag FROM suppliers WHERE category = '{{row.category}}' AND supplier_id <> '{{row.supplier_id}}'"}},
            {"p": "*Summary only. The signed contract is held by Procurement. Under the Procurement policy, renewals and extensions over £25,000 must be signed; email agreement is not enough.*"}]}})

# ---------------------------------------------------------------- series: receipts
C.append({"id": "fin-claim-receipts", "type": "series", "site": "finance", "library": "Expenses", "folder": "Receipts Oct-Nov 2026",
    "sql": "SELECT * FROM expense_claims ORDER BY claim_id", "filename": "Receipt - {{row.claim_id}} {{row.claimant_name}}", "author": "P036", "classification": "Internal", "category": "Receipt",
    "tags": ["receipt", "expenses", "{{row.category}}"],
    "template": {"type": "image", "kind": "receipt", "title": "Receipt {{row.claim_id}} - {{row.merchant}}", "created": "{{row.submitted_date}}", "modified": "{{row.submitted_date}}",
        "summary": "Receipt from {{row.merchant}}, {{row.city}}, {{row.expense_date|date}}, attached to expense claim {{row.claim_id}} ({{row.claimant_name}}).",
        "receipt": {"merchant": "{{row.merchant}}", "address": ["{{row.merchant_address}}"], "vat_no": "{{row.merchant_vat_no}}", "date": "{{row.expense_date}}", "time": "{{row.receipt_time}}",
                    "items": "{{row.lines}}", "payment": "{{row.payment}}", "footer": ["Thank you for dining with us", "Please keep this receipt"]}}})

CL = "FROM expense_claims"
F = [
    fact("fin_fees_oct26", "Finance", "What was total fee income in October 2026?", "SELECT SUM(base_fee_gbp + incentive_fee_gbp + franchise_fee_gbp) FROM hotel_month WHERE month = '2026-10'", "gbp", sources=["hotel_month", "fin-mgmt-accounts-oct26"]),
    fact("fin_incentive_fees_ytd", "Finance", "How much incentive fee income was earned in January to November 2026?", f"SELECT SUM(incentive_fee_gbp) FROM hotel_month WHERE {YTD}", "gbp", sources=["hotel_month", "fin-fee-income-review"]),
    fact("fin_franchise_fees_ytd", "Finance", "How much franchise fee income was earned in January to November 2026?", f"SELECT SUM(franchise_fee_gbp) FROM hotel_month WHERE {YTD}", "gbp", sources=["hotel_month", "fin-fee-income-review"]),
    fact("fin_contracts_expiring_dec", "Procurement", "How many national supplier contracts expire between 30/11/2026 and 31/12/2026?", "SELECT COUNT(*) FROM suppliers WHERE contract_end BETWEEN '2026-11-30' AND '2026-12-31'", "int", sources=["suppliers", "fin-contract-register", "fin-supplier-contracts"], notes="ChannelBridge, Clearwash Linen, Riverside Drinks, AquaCheck, QualityLens"),
    fact("fin_contracts_expired", "Procurement", "How many national supplier contracts had already expired at 30/11/2026?", "SELECT COUNT(*) FROM suppliers WHERE contract_end < '2026-11-30'", "int", sources=["suppliers", "fin-contract-register"], notes="EventSphere, Sentinel Fire (email extension), Threadline Workwear"),
    fact("fin_expiring_value", "Procurement", "What is the annual value of contracts expired or expiring by 31/12/2026?", "SELECT SUM(annual_value_gbp) FROM suppliers WHERE contract_end <= '2026-12-31'", "gbp", sources=["fin-contract-register"]),
    fact("fin_red_suppliers", "Procurement", "Which suppliers are rated Red?", "SELECT GROUP_CONCAT(supplier_name, '; ') FROM suppliers WHERE performance_rag = 'Red'", sources=["suppliers", "fin-supplier-contracts"]),
    fact("fin_claims_total", "Expenses", "How many expense claims were submitted in October and November 2026?", f"SELECT COUNT(*) {CL}", "int", sources=["expense_claims", "fin-claim-receipts"]),
    fact("fin_claims_awaiting", "Expenses", "How many expense claims are awaiting approval?", f"SELECT COUNT(*) {CL} WHERE status = 'Awaiting approval'", "int", sources=["expense_claims"]),
    fact("fin_claims_mismatch", "Expenses", "Which claims are for more than the receipt total?", f"SELECT GROUP_CONCAT(claim_id, ', ') {CL} WHERE claimed_amount > receipt_total", sources=["expense_claims", "fin-claim-receipts"]),
    fact("fin_claims_mismatch_value", "Expenses", "How much has been over-claimed against receipts?", f"SELECT SUM(claimed_amount - receipt_total) {CL} WHERE claimed_amount > receipt_total", "gbp2", sources=["expense_claims"]),
    fact("fin_claims_evening_over_cap", "Expenses", "Which evening meal claims are over the £35 cap?", f"SELECT GROUP_CONCAT(claim_id, ', ') {CL} WHERE category = 'Evening meal' AND receipt_total > 35", sources=["expense_claims", "fin-claim-receipts", "hub-expenses-policy-v2"]),
    fact("fin_claims_no_attendees", "Expenses", "Which client entertainment claims have no attendees listed?", f"SELECT GROUP_CONCAT(claim_id, ', ') {CL} WHERE category = 'Client entertainment' AND attendees IS NULL", sources=["expense_claims"]),
    fact("fin_claims_over_per_head", "Expenses", "Which entertainment claims exceed £60 a head (two diners at £271)?", f"SELECT GROUP_CONCAT(claim_id, ', ') {CL} WHERE category = 'Client entertainment' AND receipt_total = 271", sources=["expense_claims", "fin-claim-receipts"], notes="Tasting menu for 2 at £271 = £135.50 a head"),
    fact("fin_claims_alcohol_solo", "Expenses", "Which solo meal claims include alcohol?", f"SELECT GROUP_CONCAT(claim_id, ', ') {CL} WHERE category IN ('Lunch', 'Evening meal', 'Breakfast') AND (lines LIKE '%lager%' OR lines LIKE '%wine%' OR lines LIKE '%Sauvignon%')", sources=["expense_claims", "fin-claim-receipts"]),
    fact("fin_duplicate_claim", "Expenses", "Which expense claim is a duplicate?", answer="EXP-26-635 repeats EXP-26-604 (Oscar Cooper, The Daily Loaf, Cambridge, 07/10/2026, £5.75); the original was already paid", sources=["expense_claims", "fin-claim-receipts"]),
    fact("fin_tender_threshold", "Procurement", "When is a formal tender required?", answer="For contracts over £250,000 a year, run by Procurement and approved by the CFO (and the CEO over £1m); three quotes from £5,000", sources=["fin-procurement-policy"]),
    fact("fin_email_extension_rule", "Procurement", "Can a contract over £25,000 be extended by email?", answer="No. Renewals, extensions and variations over £25,000 need a signed letter or contract", sources=["fin-procurement-policy"]),
]

SC = [
    {"id": "S15", "title": "Check expense claims against the policy", "level": "Intermediate", "module": "Copilot in Excel and reasoning over images", "persona": "P036",
     "context": "Megan Price has 35 expense claims from October and November to check before month-end, with receipt photos in the Expenses library.",
     "goal": "Find every claim that breaks the expenses policy and draft the queries back to claimants.",
     "task_steps": ["Open the claims workbook and ask Copilot in Excel to flag claims where the claimed amount differs from the receipt total.", "Add checks for the evening meal cap, entertainment per head and missing attendees.", "Look for duplicates (same claimant, date, merchant and amount).", "Open some receipt images to check alcohol on solo meals; note that Copilot may not read images in the library.", "Draft a short query email for each claimant."],
     "sample_prompts": ["Add a column that flags any claim where Claimed is greater than Receipt total.", "Which client entertainment claims have no attendees, or cost more than £60 per head?", "Find any duplicate claims - same claimant, expense date, merchant and amount.", "Draft a polite email to Chris Young asking about claim EXP-26-619."],
     "success_criteria": ["Over-claims found: {{fact:fin_claims_mismatch}}.", "Evening meals over cap: {{fact:fin_claims_evening_over_cap}}.", "Entertainment without attendees: {{fact:fin_claims_no_attendees}}; over £60 a head: {{fact:fin_claims_over_per_head}}.", "Duplicate EXP-26-635 identified.", "Alcohol on solo meals found from the receipts: {{fact:fin_claims_alcohol_solo}}."],
     "data_sources": ["fin-expense-claims-review", "fin-claim-receipts", "hub-expenses-policy-v2", "expense_claims"],
     "fact_ids": ["fin_claims_mismatch", "fin_claims_evening_over_cap", "fin_claims_no_attendees", "fin_claims_over_per_head", "fin_claims_alcohol_solo", "fin_duplicate_claim"],
     "trainer_notes": "The alcohol check needs the receipt line items, which are only on the images. Good discussion of what Copilot can and can't see."},
    {"id": "S16", "title": "Which contracts expire by the end of the year?", "level": "Intermediate", "module": "Copilot in Excel", "persona": "P037",
     "context": "The board wants a signed position on every expired and expiring national contract by its December meeting. Stuart Bell has the contract register and 26 contract summaries.",
     "goal": "Produce an accurate list of expired and expiring contracts, their value, risk and recommended action.",
     "task_steps": ["Filter the contract register for contracts that have expired or end by 31/12/2026.", "Ask Copilot to total the annual value and highlight Red and Amber suppliers.", "Cross-check one or two with the contract summaries and the board minutes.", "Draft a table for the board: supplier, end date, value, issue, recommendation."],
     "sample_prompts": ["Which contracts have expired or expire by 31 December 2026? Show supplier, end date, annual value and RAG.", "What's the total annual value of those contracts?", "Which of these are safety-critical or handle personal data?", "Draft a board table recommending an action for each one."],
     "success_criteria": ["{{fact:fin_contracts_expired}} expired and {{fact:fin_contracts_expiring_dec}} expiring contracts listed.", "Total value {{fact:fin_expiring_value}}.", "Sentinel Fire's email-only extension flagged against the procurement policy.", "Recommendations are specific (sign roll-over, tender, switch)."],
     "data_sources": ["fin-contract-register", "fin-supplier-contracts", "fin-board-minutes-sep26", "fin-procurement-policy", "suppliers"],
     "fact_ids": ["fin_contracts_expired", "fin_contracts_expiring_dec", "fin_expiring_value", "fin_email_extension_rule", "fin_red_suppliers"]},
    {"id": "S24", "title": "Automate the expense pre-check with an agent flow", "level": "Advanced", "module": "Agent flows and automation", "persona": "P014",
     "context": "David Achebe wants every new expense claim checked against the policy before it reaches an approver, so that approvers stop paying over-claims.",
     "goal": "Design (and if licensed, build) a flow that checks each claim and routes exceptions to Finance.",
     "task_steps": ["Write the rules from the expenses policy as plain checks (caps, alcohol, attendees, receipt match, duplicates, 30-day deadline).", "Build a flow triggered when a row is added to the claims list.", "Use conditions for the numeric checks and a Copilot prompt for reading the purpose and attendees.", "Send exceptions to the Finance channel with the reason; let clean claims through to the approver.", "Test with the October-November claims."],
     "sample_prompts": ["Turn the expenses policy into a checklist of rules a flow could test automatically.", "For this claim, does it comply with the expenses policy? Give a yes/no and the reason.", "Write the Teams message the flow should send when a claim fails a check."],
     "success_criteria": ["All six checks represented.", "Duplicate detection compares claimant, date, merchant and amount.", "Exceptions include the claim ID and the policy rule broken.", "Test run flags the planted anomalies, including EXP-26-635."],
     "data_sources": ["hub-expenses-policy-v2", "expense_claims", "fin-expense-claims-review"], "fact_ids": ["fin_claims_mismatch", "fin_duplicate_claim", "hub_evening_meal_cap", "hub_entertainment_cap"],
     "agent_instructions": "You check expense claims for Marrigold Hotels against the Expenses policy v2.0. For each claim return: Compliant (Yes/No), the rule(s) broken, and a one-line note for the approver. Rules: breakfast £12, lunch £15, evening meal £35 per person; no alcohol on meals eaten alone or with colleagues; client entertainment £60 per head including drinks, with the name and organisation of every attendee; claimed amount must not exceed the receipt total; claims must be submitted within 30 days of the expense; flag possible duplicates (same claimant, date, merchant and amount). Do not approve or reject claims yourself; you only advise. Never include card numbers in your output.",
     "trainer_notes": "Learners without Power Automate licences can do steps 1 and 3 in Copilot Chat."},
]

save(S, C, F, SC)
