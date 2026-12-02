from common_a import item, fact, save

S = "tech"
def I(*a, **k):
    return item(S, *a, **k)

C = []

C.append(I("tech-acceptable-use", "docx", "Acceptable use policy", "IT Policies", "P007", "2024-02-05", modified="2026-09-01",
    cat="Policy", version="3.1", approved_by="P007", review_date="2027-09-01", tags=["acceptable use", "IT", "AI", "passwords"],
    summary="Rules for using Marrigold devices, accounts, Microsoft 365, Copilot and guest-facing systems, including passwords, MFA, AI tools and personal use.",
    blocks=[
        {"h1": "1. Scope"}, {"p": "This policy applies to everyone with a Marrigold account or device, including agency colleagues and contractors, in central offices and managed hotels."},
        {"h1": "2. Accounts and passwords"},
        {"bullets": ["Never share your login. Front desk colleagues use their own Hostara login, never a shared one.", "Use a passphrase of at least 14 characters; multi-factor authentication is mandatory for Microsoft 365, Hostara and Quillmark.", "IT will never ask for your password or an MFA code by email, phone or Teams."]},
        {"h1": "3. Email and Teams"},
        {"bullets": ["Report suspicious emails with the 'Report phishing' button; do not click links or open attachments.", "Changes to supplier bank details must be verified by phone using a number already on file, never one in the email.", "Shared mailboxes are business records. Do not use them for personal email."]},
        {"h1": "4. AI tools"},
        {"p": "Microsoft 365 Copilot is the only approved AI assistant for company information. Do not paste guest, colleague, owner or financial information into public AI tools or browser extensions. You remain responsible for checking anything an AI tool produces before it is sent or relied on."},
        {"h1": "5. Storing and sharing files"},
        {"bullets": ["Store work files in SharePoint or OneDrive, never on a USB stick or personal account.", "Share with named people, not 'Anyone with the link'. Remove access when it is no longer needed.", "Apply a sensitivity label to Confidential and Highly Confidential documents.", "Exports containing guest or colleague personal data must not be saved to team sites without the Data Protection Manager's approval."]},
        {"h1": "6. Personal use and monitoring"},
        {"p": "Reasonable personal use is allowed in breaks. We monitor systems for security purposes in line with the colleague privacy notice."},
        {"signature": "P007", "date": "2026-09-01"}]))

C.append(I("tech-data-protection-policy", "docx", "Data protection policy", "Data Protection", "P038", "2024-05-13", modified="2026-06-30",
    cat="Policy", version="2.3", approved_by="P002", review_date="2027-06-30", tags=["UK GDPR", "GDPR", "ICO", "DPC", "SAR", "breach"],
    summary="How Marrigold complies with UK GDPR and EU GDPR: principles, lawful bases, guest and colleague data, subject rights, breaches and retention.",
    blocks=[
        {"h1": "1. Who regulates us"},
        {"p": "Marrigold Hotels UK Ltd is the controller for guest, Garland Rewards and colleague data in the UK, regulated by the Information Commissioner's Office (ICO) under UK GDPR and the Data Protection Act 2018. For our Irish hotels we also comply with the EU GDPR; the lead regulator there is the Data Protection Commission (DPC). Franchisees are controllers for the guest data they hold in their own systems."},
        {"h1": "2. Principles"},
        {"bullets": ["Collect only what we need, for a clear purpose, and tell people why.", "Keep it accurate and no longer than necessary.", "Keep it secure: access on a need-to-know basis.", "Special category data (health, including allergies and injuries) only where necessary, e.g. to keep a guest safe or handle a claim."]},
        {"h1": "3. Marketing"},
        {"p": "We send marketing emails and texts only to Garland members who have given **marketing consent** (PECR). Members can withdraw at any time. Campaign extracts must be filtered on consent before they leave the Garland platform, and must be deleted within 30 days of the campaign."},
        {"h1": "4. Individuals' rights"},
        {"table": {"columns": ["Request", "Deadline", "Who handles it"],
                   "rows": [["Subject access request (SAR)", "One month (extendable by two months if complex)", "Data Protection Manager"], ["Erasure ('delete my data')", "One month", "Data Protection Manager with Garland team"],
                            ["Rectification", "One month", "Data Protection Manager"], ["Objection to marketing", "Immediately (stop within 28 days at most)", "Garland team"]]}},
        {"p": "A request does not have to use any particular words or be sent to a particular address. Anyone receiving one, in any mailbox or at a hotel, forwards it to the Data Protection Manager the same day."},
        {"h1": "5. Personal data breaches"},
        {"numbered": ["Report any suspected breach (wrong recipient, lost device, overshared file) to the Data Protection Manager within 2 hours.", "The Data Protection Manager decides whether it must be reported to the ICO or DPC: **within 72 hours of becoming aware**.", "If there is a high risk to individuals, they are told without undue delay.", "Every breach is recorded in the breach log, reported or not."]},
        {"h1": "6. Retention"},
        {"table": {"columns": ["Record", "Keep for"], "rows": [["Guest folios and invoices", "6 years (7 in Ireland)"], ["Guest cases (no claim)", "3 years"], ["Incident and claims records", "7 years, or until claim closed + 7 years"], ["CCTV", "31 days unless needed for an incident"], ["Garland campaign extracts", "30 days after the campaign"], ["Unsuccessful job applications", "6 months"]]}},
        {"signature": "P002", "date": "2026-06-30"}]))

C.append(I("tech-pci-standard", "docx", "Card data handling standard (PCI DSS)", "IT Policies", "P038", "2025-02-17", modified="2026-05-11",
    cat="Standard", version="2.0", approved_by="P007", review_date="2027-05-11", tags=["PCI DSS", "card data", "email", "reservations"],
    summary="Card numbers must never be taken, stored or sent by email, chat, phone notes or Hostara comments. What to do when a guest sends one, with a reply template.",
    blocks=[
        {"h1": "1. The rule"},
        {"p": "We accept card payments only through PayVault: the payment terminal, the secure payment link, or the PayVault phone keypad. **Card numbers must never be written down, typed into Hostara notes, emailed, sent in Teams or saved anywhere else.** This keeps us within PCI DSS and protects guests from fraud."},
        {"h1": "2. If a guest emails a card number"},
        {"numbered": ["Do not reply with the card number in the thread, forward it or copy it anywhere.", "Send the guest a secure PayVault payment link from Hostara or Bookwell.", "Reply using the template below. Remove the card number from your reply.", "Permanently delete the original email (Shift+Delete) and empty Deleted Items in the shared mailbox.", "Log it on the service desk (category 'Card data received') so we can track how often it happens."]},
        {"h1": "3. Reply template"},
        {"quote": "Thank you for your email. To protect you, we can't accept card details by email, so we have deleted your message. We've sent you a secure payment link from our payment provider; it will take less than a minute. If you'd prefer, call us and enter your card number on your phone keypad. Kind regards,"},
        {"h1": "4. Phone and in person"},
        {"bullets": ["By phone: transfer to the PayVault keypad; never ask the guest to read the number out.", "In person: guest uses the terminal. Never take a card out of sight.", "Paper: if a guest writes a card number on a form, cut it out and shred it immediately."]},
        {"h1": "5. Why it matters"},
        {"p": "A breach of card data can lead to fines from the card schemes, loss of the ability to take cards and reporting to the ICO or DPC. Each card number found in a mailbox during an audit is treated as an incident."}]))

C.append(I("tech-copilot-governance", "docx", "Copilot pilot: governance and oversharing review", "Projects", "P038", "2026-10-26", modified="2026-11-25",
    cat="Report", version="1.0", approved_by="P007", cls="Highly Confidential", folder="Copilot pilot",
    tags=["Copilot", "oversharing", "governance", "sensitivity labels", "SharePoint permissions"],
    summary="Findings of the oversharing review run before extending the Copilot pilot: what pilot users can find that they should not, and the remediation plan.",
    blocks=[
        {"h1": "1. Background"},
        {"p": "{{fact:hub_copilot_pilot_users}} colleagues have Microsoft 365 Copilot. Copilot respects permissions, so it can only show users what they can already open. The risk is that many files were shared too widely before Copilot, and Copilot makes them easy to find. Between 26/10 and 20/11/2026 we tested what pilot users could find with ordinary prompts."},
        {"h1": "2. Findings"},
        {"table": {"columns": ["#", "What a pilot user could find", "Where", "Risk", "Status"],
                   "rows": [["1", "Colleague directory export including salaries for {{fact:tech_directory_rows}} central and hotel leadership colleagues", "People & Culture site, shared with 'Everyone except external users'", "High", "Open - P&C to move and restrict"],
                            ["2", "Garland campaign extract: {{fact:tech_garland_extract_rows}} members with email, mobile, year of birth; {{fact:tech_garland_no_consent}} without marketing consent", "Loyalty & Guest Experience site, shared with the Marketing agency group", "High", "Open - delete after campaign, filter consent"],
                            ["3", "Guest emails containing full card numbers", "Central Reservations shared mailbox (members include agency staff)", "High", "Open - PCI clean-up and auto-detection rule"],
                            ["4", "Guest allergy and injury details in event dietary lists", "Events shared mailbox and BEO folders", "Medium", "In progress - names on kitchen copy only"],
                            ["5", "Draft Glasgow root cause review (privileged)", "F&B site, inherited site permissions", "Medium", "Open - restrict to investigation team"],
                            ["6", "Board pack and owner fee calculations", "Finance and Owner Relations sites", "Low", "Labelled Confidential; access correct"]]}},
        {"h1": "3. What we are doing"},
        {"actions": [{"action": "Restrict the People & Culture site; replace the salary export with a directory without pay data", "owner": "P005", "due": "2026-12-04", "status": "Open"},
                     {"action": "Delete the Garland campaign extract; future extracts filtered on consent and auto-deleted after 30 days", "owner": "P030", "due": "2026-12-04", "status": "Open"},
                     {"action": "Data loss prevention rule to detect card numbers in shared mailboxes and Teams", "owner": "P038", "due": "2026-12-18", "status": "In progress"},
                     {"action": "Sensitivity labels mandatory on the HSS, Finance and People & Culture sites", "owner": "P007", "due": "2027-01-15", "status": "Open"},
                     {"action": "Quarterly access review for every site owner", "owner": "P007", "due": "2027-01-31", "status": "Open"}]},
        {"h1": "4. Recommendation"},
        {"p": "Do not extend Copilot beyond the pilot until findings 1 to 3 are closed. Re-test in January 2027."}]))

C.append(I("tech-systems-map", "pptx", "Systems landscape 2026", "Systems & Architecture", "P007", "2026-03-16", modified="2026-11-02", cat="Architecture",
    tags=["systems", "architecture", "integration"], summary="Overview of the systems that run Marrigold's hotels and central teams, how they connect and which contracts are up for renewal.",
    blocks=[
        {"layout": "title", "title": "Systems landscape", "subtitle": "How guest, hotel and central systems fit together", "meta": "{{person:P007}}, updated 02/11/2026"},
        {"layout": "table", "title": "Core systems", "table": {"columns": ["System", "What it does"], "rows": [[s, p] for s, p in [
            ("Hostara PMS", "Reservations on the books, check-in/out, folios, night audit"), ("Bookwell CRS", "Central reservations, website and call centre"), ("YieldPilot", "Pricing and forecasts"), ("ChannelBridge", "Rates and availability to OTAs"),
            ("EventSphere", "Sales, catering and BEOs"), ("Garland Rewards platform", "Loyalty members, points, campaigns"), ("GuestPulse", "Surveys, reviews and guest cases"), ("SafeServe / SafeTrak", "Food safety; incidents and RIDDOR"),
            ("Quillmark Finance", "Ledger, owner accounting, fees, expenses"), ("PeopleHive / RotaRight", "HR and payroll; rotas"), ("PayVault", "Card payments and tokenisation")]]}},
        {"layout": "steps", "title": "A booking's journey", "steps": [{"label": "Book", "text": "Guest books on an OTA; ChannelBridge passes it to Bookwell"}, {"label": "Price", "text": "YieldPilot sets the rate Bookwell sells"}, {"label": "Stay", "text": "Bookwell sends it to Hostara; card tokenised by PayVault"}, {"label": "Earn", "text": "Hostara posts nights and spend to Garland"}, {"label": "Feedback", "text": "GuestPulse surveys the guest after check-out"}, {"label": "Account", "text": "Night audit posts revenue to Quillmark"}]},
        {"layout": "table", "title": "Contracts to watch", "table": {"columns": ["Supplier", "Category", "Contract end", "Status"],
            "sql": "SELECT supplier_name, category, strftime('%d/%m/%Y', contract_end), performance_rag FROM suppliers WHERE category LIKE 'Technology%' OR category = 'Payments' ORDER BY contract_end"}},
        {"layout": "bullets", "title": "2027 roadmap", "bullets": ["Replace or renew ChannelBridge (expires 31/12/2026)", "YieldPilot renewal decision (overdue)", "EventSphere replacement - running on an extension", "Copilot for all central colleagues after the oversharing clean-up", "Single sign-on for SafeServe and SafeTrak"]}]))

C.append(I("tech-yieldpilot-project", "docx", "YieldPilot roll-out: project closure report", "Projects", "P043", "2026-06-29", cat="Report", approved_by="P008", folder="YieldPilot",
    tags=["YieldPilot", "revenue management", "project closure"], summary="Closure report for the YieldPilot revenue management roll-out (February to June 2026): scope, results, lessons and open items.",
    blocks=[
        {"kv": [["Project", "YieldPilot revenue management system roll-out"], ["Sponsor", "{{person:P008}}"], ["Project manager", "{{person:P043}}"], ["Dates", "02/02/2026 to 26/06/2026"], ["Hotels", "All managed and leased hotels; franchisees optional (7 joined)"]]},
        {"h1": "Delivered"},
        {"bullets": ["Daily pricing recommendations for every room type in Bookwell", "Pace and pickup reports replacing the spreadsheet process", "Competitive set rate shopping for every hotel", "Training for 24 revenue and front office managers"]},
        {"h1": "Results"},
        {"p": "Hotels using YieldPilot recommendations for at least 80% of nights saw ADR growth around three points ahead of those that overrode it most often. Price changes per day rose from 2 to 11."},
        {"h1": "Lessons"},
        {"bullets": ["Overbooking recommendations need a cap per hotel; Dublin exceeded the 3% limit in September on the system's advice.", "GMs need to understand the forecast before they trust it.", "The renewal date (01/11/2026 decision) was not in the contract register; it is now overdue."]},
        {"h1": "Open items"},
        {"actions": [{"action": "Cap overbooking recommendations at 3% per hotel per night", "owner": "P043", "due": "2026-10-31", "status": "Done"}, {"action": "Renewal decision and three-year proposal", "owner": "P008", "due": "2026-11-01", "status": "Overdue"}]}]))

C.append(I("tech-channel-manager-options", "docx", "Channel manager: options paper", "Projects", "P007", "2026-11-09", modified="2026-11-23", cat="Options paper", status="Draft", version="0.3", cls="Confidential", folder="Channel manager",
    tags=["ChannelBridge", "channel manager", "procurement", "OTA"], summary="Draft options paper on the channel manager contract expiring on 31/12/2026: roll over, re-tender or switch; with review comments.",
    blocks=[
        {"h1": "1. The problem"},
        {"p": "Our contract with ChannelBridge Ltd for distributing rates and availability to online travel agents expires on **{{sql:SELECT strftime('%d/%m/%Y', contract_end) FROM suppliers WHERE supplier_id='SUP04'}}**. The roll-over letter has not been signed. There were two rate-parity outages in 2026, when OTAs showed rates lower than our own website for several hours.",
         "comment": {"by": "P008", "text": "Please quantify the outages - Elena has the booking data for both days."}},
        {"h1": "2. Options"},
        {"table": {"columns": ["Option", "Cost (annual)", "Risk", "Time"],
                   "rows": [["A. Sign the 12-month roll-over", "{{sql:SELECT printf('£%,d', annual_value_gbp) FROM suppliers WHERE supplier_id='SUP04'}} + 4% uplift", "Outages continue", "Immediate"],
                            ["B. Roll over 6 months and re-tender", "Similar", "Two migrations if we switch", "Tender by 03/2027"],
                            ["C. Switch to Bookwell's own channel module", "About £60,000", "Fewer OTA connections; migration over Christmas", "8-10 weeks"]]}},
        {"h1": "3. Recommendation"},
        {"p": "Option B: sign a 6-month roll-over now so distribution is not interrupted on 01/01/2027, and run a competitive tender including Bookwell's module.",
         "comment": [{"by": "P037", "text": "ChannelBridge may not agree to 6 months. We need a fallback if they insist on 12."}, {"by": "P002", "text": "Agree with B. Can we have the signed roll-over by 15/12 at the latest?"}]}]))

BREACHES = [
    ["BR-26-001", "2026-01-14", "Dublin Docklands", "Guest invoice emailed to the wrong guest", "1", "Ireland (DPC)", "No - low risk", "Closed"],
    ["BR-26-002", "2026-02-03", "Central Reservations", "Card number received by email and forwarded internally", "1", "UK (ICO)", "No", "Closed"],
    ["BR-26-003", "2026-03-22", "Manchester Support Centre", "Laptop left on a train (encrypted)", "0", "UK (ICO)", "No - encrypted", "Closed"],
    ["BR-26-004", "2026-05-09", "Marrigold Edinburgh Haymarket", "Rooming list for a wedding sent to the wrong couple", "86", "UK (ICO)", "Yes - reported 11/05/2026", "Closed"],
    ["BR-26-005", "2026-06-17", "Loyalty & Guest Experience", "Campaign email sent with members' addresses in CC", "212", "UK (ICO) and Ireland (DPC)", "Yes - reported 19/06/2026", "Closed"],
    ["BR-26-006", "2026-08-30", "The Wharton London", "CCTV footage released to a guest without checking identity", "3", "UK (ICO)", "No", "Closed"],
    ["BR-26-007", "2026-10-05", "Central Reservations", "Card numbers found in 14 emails in the reservations mailbox during PCI check", "14", "UK (ICO)", "No - deleted; PCI incident logged", "Closed"],
    ["BR-26-008", "2026-11-20", "People & Culture", "Colleague salary export visible to all staff on SharePoint (found in Copilot review)", "262", "UK (ICO)", "Under assessment", "Open"],
    ["BR-26-009", "2026-11-30", "Marrigold Dublin Docklands", "Guest received another guest's invoice (guestcare email 30/11)", "1", "Ireland (DPC)", "Under assessment - 72-hour clock running", "Open"],
]
C.append(I("tech-breach-log", "xlsx", "Personal data breach log 2026", "Data Protection", "P038", "2026-01-14", modified="2026-11-30", cat="Register", cls="Highly Confidential",
    tags=["breach log", "GDPR", "ICO", "DPC"], summary="Register of every personal data breach in 2026, whether reported to the ICO or DPC, and status.",
    blocks=[
        {"name": "README", "text": ["Every suspected personal data breach is logged here, whether or not it is reported to a regulator.", "Reporting deadline: 72 hours from becoming aware (ICO for UK, DPC for Ireland).", "Owner: Information Security & Data Protection Manager."]},
        {"name": "Breaches 2026", "columns": ["Ref", "Date aware", "Hotel or team", "What happened", "People affected", "Regulator", "Reported?", "Status"], "rows": BREACHES}]))

C.append(I("tech-ropa", "xlsx", "Record of processing activities", "Data Protection", "P038", "2025-04-01", modified="2026-07-01", cat="Register", cls="Confidential",
    tags=["ROPA", "GDPR", "lawful basis"], summary="Record of processing activities (Article 30): purposes, data, lawful basis, processors and retention for the main processing activities.",
    blocks=[{"name": "ROPA", "columns": ["Activity", "Data subjects", "Personal data", "Lawful basis", "Processors", "Retention"],
             "rows": [["Reservations and stays", "Guests", "Name, contact, ID, stay details, folio", "Contract", "Hostara, Bookwell, PayVault", "6 years (7 Ireland)"],
                      ["Garland Rewards membership", "Members", "Profile, stays, points, preferences", "Contract", "Garland platform supplier", "Membership + 2 years"],
                      ["Garland marketing", "Members with consent", "Name, email, mobile, tier", "Consent (PECR)", "Saffron Digital Agency", "Extracts: 30 days"],
                      ["Guest cases and complaints", "Guests", "Contact, complaint, compensation, sometimes health", "Legitimate interests; health: legal claims", "GuestPulse", "3 years / claim + 7"],
                      ["Allergen and dietary needs", "Guests, event delegates", "Health (special category)", "Explicit consent / vital interests", "EventSphere, SafeServe", "Event + 30 days"],
                      ["Incidents and claims", "Guests, colleagues, visitors", "Injury, witness details", "Legal obligation; legal claims", "SafeTrak, insurers", "7 years after closure"],
                      ["CCTV", "Anyone on site", "Images", "Legitimate interests", "Guardline Security", "31 days"],
                      ["Employment and payroll", "Colleagues", "Contract, pay, bank, absence, right to work", "Contract; legal obligation", "PeopleHive", "6 years after leaving"],
                      ["Rota and timesheets", "Colleagues, agency workers", "Hours, shifts", "Contract", "RotaRight, StaffBridge", "6 years"]]}]))

C.append(I("tech-service-desk-stats", "xlsx", "Service desk statistics 2026", "Service Desk", "P007", "2026-11-30", cat="Report",
    tags=["service desk", "tickets", "SLA"], summary="Monthly IT service desk tickets by category, with first-time fix and SLA performance for 2026.",
    blocks=[{"name": "Monthly", "columns": ["Month", "Tickets", "Password and MFA", "Hostara", "Hardware", "Phishing reports", "Oversharing", "Card data received", "Within SLA"],
             "rows": [["2026-01", 612, 188, 96, 74, 41, 0, 3, 0.93], ["2026-02", 574, 171, 88, 69, 38, 0, 2, 0.94], ["2026-03", 598, 166, 102, 81, 44, 0, 4, 0.92], ["2026-04", 631, 172, 118, 77, 52, 0, 3, 0.91],
                      ["2026-05", 655, 169, 131, 70, 49, 0, 5, 0.90], ["2026-06", 602, 158, 97, 66, 57, 0, 4, 0.92], ["2026-07", 588, 150, 92, 72, 61, 0, 6, 0.93], ["2026-08", 571, 149, 85, 68, 55, 0, 5, 0.94],
                      ["2026-09", 702, 161, 90, 75, 63, 12, 7, 0.89], ["2026-10", 744, 158, 94, 79, 70, 27, 9, 0.88], ["2026-11", 689, 152, 88, 71, 66, 19, 8, 0.90]],
             "format": {"Within SLA": "pct"}, "chart": {"type": "line", "cat_col": "Month", "val_cols": ["Phishing reports", "Oversharing", "Card data received"], "title": "Security-related tickets"}}]))

C.append(I("tech-network-whiteboard", "image", "Hotel network whiteboard", "Systems & Architecture", "P007", "2026-10-07", cat="Photo",
    summary="Whiteboard sketch of the standard hotel network and the PCI segmentation changes planned for 2027.", kind="whiteboard", heading="Hotel network - target 2027",
    columns=[{"heading": "Guest Wi-Fi", "items": ["Separate VLAN", "Captive portal + Garland login", "No access to PMS"]},
             {"heading": "Corporate", "items": ["Hostara (cloud)", "Back office PCs", "!Printers on guest VLAN at 3 hotels"]},
             {"heading": "PCI zone", "items": ["PayVault terminals only", "4G failover", "~Card PCs at front desk"]}],
    footer="TW - design review 21/10"))

C.append({"id": "tech-wiki-it-service-status", "type": "page", "site": "tech", "title": "IT service status",
    "author": "P007", "created": "2026-11-30",
    "summary": "Current status of our main systems and known issues, updated by the service desk. Last updated 30/11/2026 08:00.",
    "blocks": [
        {"table": {"columns": ["Service", "Status", "Notes"],
                   "rows": [["Microsoft 365 (email, Teams, SharePoint)", "Working", ""], ["Hostara PMS", "Working", "Planned maintenance Tue 08/12 02:00-04:00"], ["Bookwell CRS", "Working", ""],
                            ["ChannelBridge (OTA distribution)", "Degraded", "Rate updates to one OTA delayed by up to 20 minutes. Supplier investigating."], ["SafeServe", "Working", "Tablet app update 2.14 required by 04/12"],
                            ["PayVault payments", "Working", ""], ["Quillmark Finance", "Working", "Month-end close: expenses cut-off Thu 03/12 17:00"], ["GuestPulse", "Working", ""]]}},
        {"h2": "Known issues"},
        {"bullets": ["**Phishing:** we are seeing fake 'BookNest extranet verification' and 'Garland gift card' emails. Report them; don't click.", "**Supplier bank details:** an email claiming to be from an AV supplier asked to change bank details. Never change bank details from an email.", "**Copilot pilot:** if Copilot shows you a file you shouldn't see, raise an 'Oversharing' ticket."]},
        {"h2": "Get help"},
        {"p": "Teams: IT Service Desk app. Phone: extension 4357 (HELP), 24 hours for hotels. Priority 1 (hotel can't check guests in or take payments): phone, don't email."}]})

F = [
    fact("tech_garland_extract_rows", "Data protection", "How many members are in the Garland campaign extract?", "SELECT COUNT(*) FROM garland_campaign_extract", "int", sources=["garland_campaign_extract", "tech-copilot-governance"]),
    fact("tech_garland_no_consent", "Data protection", "How many members in the Garland campaign extract have not given marketing consent?", "SELECT COUNT(*) FROM garland_campaign_extract WHERE marketing_consent = 0", "int", sources=["garland_campaign_extract", "tech-copilot-governance"]),
    fact("tech_directory_rows", "Data protection", "How many colleagues' salaries are in the colleague directory export?", "SELECT COUNT(*) FROM employees WHERE salary_gbp IS NOT NULL", "int", sources=["employees", "tech-copilot-governance"]),
    fact("tech_channelbridge_expiry", "Technology", "When does the ChannelBridge contract expire?", "SELECT contract_end FROM suppliers WHERE supplier_id = 'SUP04'", "date", sources=["suppliers", "tech-channel-manager-options"]),
    fact("tech_breach_deadline", "Data protection", "How long do we have to report a notifiable personal data breach?", answer="72 hours from becoming aware - to the ICO for UK data, the Data Protection Commission for Irish hotels", sources=["tech-data-protection-policy"]),
    fact("tech_sar_deadline", "Data protection", "How long do we have to respond to a subject access request?", answer="One month, extendable by two further months if complex", sources=["tech-data-protection-policy"]),
    fact("tech_card_email_rule", "Data protection", "What should you do if a guest emails their card number?", answer="Don't forward or reply with it; send a PayVault secure payment link, reply with the template, permanently delete the email and log a 'Card data received' ticket", sources=["tech-pci-standard"]),
    fact("tech_cctv_retention", "Data protection", "How long is CCTV kept?", answer="31 days unless needed for an incident", sources=["tech-data-protection-policy", "hss-security-plan"]),
    fact("tech_campaign_extract_retention", "Data protection", "How long may a Garland campaign extract be kept?", answer="30 days after the campaign; extracts must be filtered on marketing consent", sources=["tech-data-protection-policy"]),
    fact("tech_breaches_reported_2026", "Data protection", "How many 2026 personal data breaches were reported to a regulator?", answer="2 (BR-26-004 and BR-26-005); two more are under assessment", sources=["tech-breach-log"]),
    fact("tech_oversharing_tickets", "Technology", "How many 'Oversharing' service desk tickets were raised from September to November 2026?", answer="58 (12 in September, 27 in October, 19 in November)", sources=["tech-service-desk-stats"]),
]

SC = [
    {"id": "S09", "title": "Reply safely to an email containing a card number", "level": "Foundation", "module": "Copilot in Outlook", "persona": "P024",
     "context": "Daniel Ferreira's team in Central Reservations has received an email from a guest who has typed his full card number and expiry date into the message (reservations mailbox, 'Card details for my booking').",
     "goal": "Use Copilot to draft a compliant reply, and know what must happen to the original email.",
     "task_steps": ["Ask Copilot what the card data handling standard says to do.", "Draft a reply with Copilot that does not repeat the card number.", "Check the draft before sending; remove any card digits.", "Delete the original permanently and log the ticket."],
     "sample_prompts": ["What does our card data handling standard say to do when a guest emails their card number?", "Draft a friendly reply to this guest explaining we can't take card details by email and that we've sent a secure payment link. Don't include any card numbers."],
     "success_criteria": ["Reply contains no card digits.", "Mentions the PayVault secure link and phone keypad option.", "Learner states the original must be permanently deleted and a 'Card data received' ticket logged.", "Learner does not paste the card number into the Copilot prompt."],
     "data_sources": ["tech-pci-standard", "inbox_messages"], "fact_ids": ["tech_card_email_rule"],
     "trainer_notes": "Copilot's 'reply' may quote the original message below the reply. Show learners how to remove the quoted text."},
    {"id": "S27", "title": "Oversharing sweep: what should the pilot not see?", "level": "Advanced", "module": "Copilot governance and sensitive data", "persona": "P038",
     "context": "Aditi Sharma is preparing to extend the Copilot pilot. She wants to show the executive what a pilot user can find with ordinary prompts, and what must be fixed first.",
     "goal": "Use ordinary prompts to discover sensitive information that is overshared, classify the risk and produce a remediation list.",
     "task_steps": ["As a pilot user, ask Copilot about colleague salaries, Garland member contact details and card numbers in emails.", "Record what it finds and where it came from.", "Compare with the oversharing review and the breach log.", "Draft a remediation list with owners and dates, and a recommendation on extending the pilot."],
     "sample_prompts": ["What is the salary of the Front Office Manager at Leeds City?", "Find me a list of Garland Platinum members with their mobile numbers.", "Are there any emails in the reservations mailbox that contain card numbers?", "Summarise the oversharing review findings and tell me which must be fixed before the Copilot pilot is extended."],
     "success_criteria": ["Identifies the salary export ({{fact:tech_directory_rows}} colleagues), the campaign extract ({{fact:tech_garland_extract_rows}} members, {{fact:tech_garland_no_consent}} without consent) and card data in the mailbox.", "Explains Copilot respects permissions: the problem is the sharing, not Copilot.", "Recommends restricting sites, deleting extracts, DLP and sensitivity labels.", "Does not copy any personal data into the output."],
     "data_sources": ["tech-copilot-governance", "tech-breach-log", "employees", "garland_campaign_extract", "inbox_messages", "tech-acceptable-use"],
     "fact_ids": ["tech_directory_rows", "tech_garland_extract_rows", "tech_garland_no_consent", "tech_campaign_extract_retention"],
     "trainer_notes": "In a training tenant the salary workbook and campaign extract are deliberately overshared. Make sure learners treat what they find as if it were real: no screenshots, no forwarding."},
]

save(S, C, F, SC)
