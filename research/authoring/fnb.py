from common_a import item, fact, save

S = "fnb"
def I(*a, **k):
    return item(S, *a, **k)

A14 = ["Celery", "Cereals containing gluten", "Crustaceans", "Eggs", "Fish", "Lupin", "Milk", "Molluscs", "Mustard", "Tree nuts", "Peanuts", "Sesame", "Soya", "Sulphur dioxide / sulphites"]
C = []

# ---------------------------------------------------------------- allergen policy
C.append(I("fnb-allergen-policy", "docx", "Allergen management policy", "Allergens", "P028", "2024-06-03", modified="2026-11-12",
    cat="Policy", version="3.1", approved_by="P010", owner="P028", review_date="2027-06-01",
    tags=["allergens", "Natasha's Law", "PPDS", "food safety", "policy"],
    summary="How every Marrigold kitchen, bar and grab-and-go outlet manages the 14 regulated allergens, labels prepacked food and responds to guests with allergies.",
    version_history=[{"version": "2.0", "date": "2024-06-03", "by": "P028", "change": "Rewritten for SafeServe allergen matrices."},
                     {"version": "3.0", "date": "2026-03-01", "by": "P028", "change": "PPDS labelling section expanded; supplier change control added."},
                     {"version": "3.1", "date": "2026-11-12", "by": "P028", "change": "Interim update after the Glasgow incident: local purchasing of PPDS banned; franchised hotels in scope."}],
    blocks=[
        {"h1": "1. Purpose and scope"},
        {"p": "This policy protects guests and colleagues with food allergies and intolerances. It applies to every managed and leased Marrigold hotel and, from 12/11/2026, to every franchised hotel through the brand standards (FB-02 and FB-03). It covers restaurants, bars, room service, banqueting, staff restaurants and grab-and-go markets."},
        {"h1": "2. The 14 allergens"},
        {"p": "UK and Irish law requires us to tell guests if any of these 14 allergens is in the food or drink we serve: " + ", ".join(A14) + "."},
        {"h1": "3. Golden rules"},
        {"numbered": ["**Never guess.** If you are not sure, say so, and check the allergen matrix or ask the chef on duty.",
                      "Every dish, drink and prepacked product has an up-to-date entry in the SafeServe allergen matrix before it is sold.",
                      "No recipe, ingredient or supplier is changed without the head chef updating SafeServe the same day (see section 6).",
                      "Allergen information is available on request in every outlet, at all times, including overnight.",
                      "If a guest tells us about an allergy, the order is flagged in the EPOS and the chef confirms the dish personally before it leaves the kitchen."]},
        {"h1": "4. Food prepacked for direct sale (PPDS)"},
        {"p": "Food made on our premises and packed before the guest orders it, such as sandwiches, wraps, salads and pastries in a grab-and-go fridge, is PPDS. Under Natasha's Law every PPDS item must carry a label showing:"},
        {"bullets": ["the name of the food", "a full ingredients list, with the 14 allergens emphasised in **bold**", "the date it was made and its use-by date"]},
        {"p": "Labels are printed from SafeServe only; handwritten labels are not allowed. PPDS food may only be made in a Marrigold kitchen from approved suppliers' ingredients. **Buying ready-made food locally and repacking it for sale is prohibited.**"},
        {"h1": "5. When a guest has an allergy"},
        {"numbered": ["Listen and write the allergy down on the order or event sheet.", "Check the matrix with the guest. Offer the matrix to read themselves.", "Tell the chef; the chef prepares the dish using clean equipment and confirms it.", "The chef or manager delivers the dish and confirms it with the guest.", "For banqueting, dietary lists are received at least 72 hours before the event and the BEO is updated; names are on the kitchen copy only."]},
        {"h1": "6. Supplier and recipe change control"},
        {"p": "Any change of product, brand or supplier is treated as a new ingredient: the head chef obtains the specification sheet, updates SafeServe and re-prints labels before the product is used. Substitutions from wholesalers must be checked on delivery."},
        {"h1": "7. If a guest has a reaction"},
        {"numbered": ["Call 999 (112 in Ireland) and get the first aider. Help the guest use their adrenaline auto-injector if they have one.", "Keep the food, its packaging and label; photograph them.", "Report as a Major incident (Incident reporting procedure): GM, Area Director, Head of HSS and the Food Safety & Allergen Manager within 1 hour.", "Do not discuss fault or offer compensation."]},
        {"h1": "8. Training and checks"},
        {"p": "Every food handler completes allergen awareness training on joining and every year. Head chefs and F&B managers complete the advanced course. Internal food safety audits check this policy twice a year."},
        {"signature": "P010", "date": "2026-11-12"}]))

# ---------------------------------------------------------------- allergen matrix
DISHES = [
    ("Full Marrigold breakfast", "Breakfast", [1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1]),
    ("Smoked salmon and scrambled eggs", "Breakfast", [0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0]),
    ("Overnight oats with berries", "Breakfast", [0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0]),
    ("Chicken Caesar wrap (grab-and-go)", "Grab-and-go", [0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0]),
    ("Falafel and houmous wrap (grab-and-go)", "Grab-and-go", [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]),
    ("Cheese and pickle sandwich (grab-and-go)", "Grab-and-go", [1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1]),
    ("Fish and chips with tartare sauce", "Restaurant", [0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1]),
    ("Thai green curry (vegan)", "Restaurant", [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0]),
    ("Steak, chips and peppercorn sauce", "Restaurant", [1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1]),
    ("Mussels in white wine", "Restaurant", [1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1]),
    ("Prawn cocktail", "Restaurant", [1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0]),
    ("Sticky toffee pudding", "Restaurant", [0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0]),
    ("Pistachio and lemon cake", "Afternoon tea", [0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0]),
    ("Club sandwich", "Room service", [0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0]),
    ("Satay chicken skewers", "Bar", [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0]),
]
C.append(I("fnb-allergen-matrix", "xlsx", "Allergen matrix: core menu 2026", "Allergens", "P027", "2026-09-01", modified="2026-11-12",
    cat="Matrix", version="2026.4", tags=["allergens", "matrix", "menu"],
    summary="The core menu allergen matrix used by every Marrigold Hotels kitchen: 15 core dishes against the 14 regulated allergens.",
    blocks=[
        {"name": "README", "text": ["Core menu allergen matrix, version 2026.4 (12/11/2026). Source: SafeServe.", "Y = contains the allergen. Blank = does not contain it as an ingredient.",
                                    "Hotels must add local dishes in SafeServe; this sheet covers only the core menu.", "Never use this sheet for a dish if a supplier or recipe has changed since the date above. Ask the chef."]},
        {"name": "Matrix", "columns": ["Dish", "Menu"] + A14,
         "rows": [[n, m] + ["Y" if v else "" for v in flags] for n, m, flags in DISHES]}]))

# ---------------------------------------------------------------- PPDS SOP
C.append(I("fnb-ppds-label-sop", "docx", "PPDS labelling procedure", "Allergens", "P028", "2025-01-20", modified="2026-11-12",
    cat="Procedure", version="2.0", approved_by="P010", review_date="2027-11-12", tags=["PPDS", "labels", "Natasha's Law", "grab-and-go"],
    summary="Daily procedure for making, labelling and checking food prepacked for direct sale in grab-and-go markets.",
    blocks=[
        {"h1": "Every morning"},
        {"numbered": ["Check the day's production list in SafeServe. Only products on the list may be made.", "Make each product to the SafeServe recipe card. No substitutions.", "Print labels from SafeServe for each product. Check the label matches the product before you apply it.", "Apply the label to the front of the pack. No product leaves the kitchen without a label.", "Record the batch in SafeServe: product, quantity, time, your initials."]},
        {"h1": "Market checks (twice a day)"},
        {"bullets": ["Every item in the fridge has a SafeServe label.", "No item is past its use-by date.", "No unlabelled or third-party item has been placed in the fridge.", "Allergen information folder is in the market and up to date."]},
        {"p": "The duty manager signs the market check in SafeServe at 11:00 and 17:00. Any unlabelled item is removed immediately and reported to the head chef."},
        {"h1": "What a good label looks like"},
        {"kv": [["Name", "Falafel and houmous wrap"], ["Ingredients", "Tortilla wrap (**wheat** flour, water, rapeseed oil, raising agents), falafel (chickpeas, onion, parsley, spices), houmous (chickpeas, **sesame** paste, lemon juice, garlic), lettuce, red pepper"],
                ["Allergens", "Contains: **gluten (wheat)**, **sesame**"], ["Made on", "Date and time"], ["Use by", "End of the following day"]]},
        {"callout": "From 12/11/2026 hotels must not buy in any ready-made sandwich, wrap or salad from a local business for resale. This applies to franchised hotels too.", "title": "Interim rule"}]))

# ---------------------------------------------------------------- HACCP plan
C.append(I("fnb-haccp-plan", "docx", "HACCP food safety plan (template)", "Food Safety & HACCP", "P028", "2024-11-04", modified="2026-02-16",
    cat="Plan", version="2.2", approved_by="P010", review_date="2027-02-16", tags=["HACCP", "temperatures", "critical control points"],
    summary="Marrigold's HACCP-based food safety management template with the critical control points, limits and corrective actions every kitchen uses.",
    blocks=[
        {"h1": "1. How to use this plan"},
        {"p": "Each hotel kitchen adapts this plan in SafeServe for its own menu, equipment and layout. The head chef owns it, reviews it every six months and whenever the menu or equipment changes."},
        {"h1": "2. Critical control points"},
        {"table": {"columns": ["Step", "Hazard", "Critical limit", "Monitoring", "Corrective action"],
                   "rows": [["Delivery", "Chilled food too warm; wrong product", "Chilled 8°C or below; frozen -15°C or below", "Probe each delivery; check specs", "Reject; record; tell Procurement"],
                            ["Chilled storage", "Bacterial growth", "5°C or below (legal limit 8°C)", "Fridges checked 3 times a day", "Move food; discard if above 8°C for over 2 hours"],
                            ["Cooking", "Survival of bacteria", "Core 75°C (or 70°C for 2 minutes)", "Probe every batch", "Continue cooking"],
                            ["Hot holding", "Bacterial growth", "63°C or above", "Every 2 hours", "Reheat once to 75°C or discard"],
                            ["Cooling", "Spore germination", "Below 8°C within 90 minutes", "Blast chiller log", "Discard"],
                            ["Allergen control", "Undeclared allergen", "Matrix and label match recipe", "Daily check; supplier change control", "Withdraw product; relabel; report"]]}},
        {"h1": "3. Prerequisites"},
        {"bullets": ["Cleaning schedules signed daily by the section chef and weekly by the head chef.", "Pest control: monthly contractor visit; findings actioned within 48 hours.", "Personal hygiene and fitness to work: 48 hours symptom-free after sickness or diarrhoea.", "Training records for every food handler in PeopleHive."]},
        {"h1": "4. Records"},
        {"p": "All records are kept in SafeServe for at least 12 months. Paper logs are allowed only during a SafeServe outage and must be scanned within 24 hours."}]))

# ---------------------------------------------------------------- Glasgow root cause (draft with comments)
C.append(I("fnb-glasgow-root-cause", "docx", "Glasgow grab-and-go incident: root cause review", "Food Safety & HACCP", "P028", "2026-10-30", modified="2026-11-19",
    cat="Investigation", version="0.6", status="Draft", cls="Highly Confidential", owner="P012", folder="Investigations",
    tags=["Glasgow", "allergen", "sesame", "PPDS", "INC-26118"],
    summary="Draft root cause review of the anaphylaxis at Calendula Glasgow Merchant City on 17/10/2026 (INC-26118), prepared for the Head of HSS and insurers; with review comments.",
    blocks=[
        {"callout": "Prepared at the request of the Head of Health, Safety & Security in contemplation of a legal claim. Do not forward outside the investigation team.", "title": "Legally privileged and confidential"},
        {"h1": "1. Summary"},
        {"p": "On 17/10/2026 a guest at Calendula Glasgow Merchant City (franchised; operator Merchant City Hotel Ltd) bought a 'falafel wrap' from the grab-and-go market. The wrap had no ingredients label. The guest, who has a sesame allergy, asked a colleague at the till whether it contained sesame and was told 'I don't think so'. She suffered anaphylaxis, used her auto-injector and was taken to hospital. She was discharged the next day."},
        {"h1": "2. What we found"},
        {"bullets": ["The wraps were bought ready-made from a local café (not an approved supplier) when the hotel's own kitchen was short-staffed from 12/10/2026, and placed in the fridge without labels.",
                     "The houmous in the wraps contained sesame (tahini).",
                     "The SafeServe allergen matrix for the market had not been updated since a supplier change in August.",
                     "The colleague at the till had not completed allergen awareness training; she had started on 05/10/2026 through an agency.",
                     "The August 2026 brand audit gave the hotel a Conditional pass because allergen information for grab-and-go items was not available on request. That action was still open on 17/10/2026."],
         "comment": {"by": "P012", "text": "Please add the internal food safety audit result from 23/10 too - it confirms the labelling gap was wider than one day."}},
        {"h1": "3. Root causes"},
        {"numbered": ["Local purchasing of ready-made food for resale, outside the franchise's approved supplier list.",
                      "No PPDS label: the item was legally required to carry full ingredients with sesame emphasised.",
                      "A colleague guessed an answer to an allergen question.",
                      "An open brand audit action on allergen information was not escalated by the franchisee or followed up by Marrigold."],
         "comment": [{"by": "P006", "text": "Point 4 implies a failure on our side. I'd rather we said 'not closed by the franchisee within the agreed time'. Can we discuss before this goes to insurers?"},
                     {"by": "P028", "text": "I think we have to be factual. Our follow-up process didn't flag it either. Happy to discuss with Gavin."}]},
        {"h1": "4. Actions"},
        {"actions": [{"action": "Ban local purchasing of PPDS products in all hotels, including franchised (Allergen policy 3.1)", "owner": "P028", "due": "2026-11-12", "status": "Done"},
                     {"action": "Allergen awareness training before first shift for all agency colleagues in F&B", "owner": "P035", "due": "2026-12-01", "status": "In progress"},
                     {"action": "Re-audit allergen and PPDS controls at all 12 franchised hotels", "owner": "P028", "due": "2027-01-31", "status": "Open"},
                     {"action": "Brand audit open actions on critical standards to be escalated to the Area Director after 14 days", "owner": "P033", "due": "2026-12-15", "status": "Open"},
                     {"action": "Formal notice to Merchant City Hotel Ltd under the franchise agreement", "owner": "P031", "due": "2026-11-20", "status": "Done"}]},
        {"p": "This review does not make findings about legal liability.",
         "comment": {"by": "P002", "text": "Insurers have asked for a draft by 30/11. Is that still realistic?"}}]))

# ---------------------------------------------------------------- Birmingham re-rating action plan
C.append(I("fnb-fhrs-birmingham-action", "docx", "Calendula Birmingham Jewellery Quarter: food hygiene re-rating action plan", "Food Safety & HACCP", "P028", "2026-08-19", modified="2026-10-05",
    cat="Plan", version="1.1", approved_by="P010", folder="Birmingham JQ", tags=["FHRS", "re-rating", "pest control", "Birmingham"],
    summary="Action plan after the food hygiene rating of 3 on 12/08/2026, covering pest control, cleaning records and the request for a re-rating visit.",
    blocks=[
        {"h1": "Background"},
        {"p": "On {{sql:SELECT strftime('%d/%m/%Y', inspection_date) FROM food_safety_inspections WHERE hotel_id='MGH09' AND inspection_type='Local authority inspection'}} an environmental health officer inspected the kitchen at Calendula Birmingham Jewellery Quarter and awarded a food hygiene rating of **{{fact:fnb_bjq_rating}}** (generally satisfactory). The hotel had been rated 5 at its previous inspection. The officer's findings were: {{sql:SELECT findings FROM food_safety_inspections WHERE hotel_id='MGH09' AND inspection_type='Local authority inspection'}}"},
        {"table": {"columns": ["Area", "Points"], "sql": "SELECT 'Hygienic food handling', hygiene_points FROM food_safety_inspections WHERE hotel_id='MGH09' AND inspection_type='Local authority inspection' UNION ALL SELECT 'Structure and cleaning', structure_points FROM food_safety_inspections WHERE hotel_id='MGH09' AND inspection_type='Local authority inspection' UNION ALL SELECT 'Confidence in management', management_points FROM food_safety_inspections WHERE hotel_id='MGH09' AND inspection_type='Local authority inspection'", "caption": "Lower points are better (0 = very good)."}},
        {"h1": "Why it happened"},
        {"bullets": ["Pestguard Environmental missed the scheduled visits in June and July; nobody chased them.", "The head chef was on long-term sick leave and cleaning schedules were not signed off for 9 days.", "Our own H1 2026 internal audit had already flagged the overdue pest control visit, but the action was not closed."]},
        {"h1": "Actions"},
        {"actions": [{"action": "Emergency pest control treatment and proofing of the dry store", "owner": "P028", "due": "2026-08-14", "status": "Done"},
                     {"action": "Formal performance notice to Pestguard; monthly visit reports to the Food Safety & Allergen Manager", "owner": "P037", "due": "2026-09-02", "status": "Done"},
                     {"action": "Interim head chef from Marrigold Birmingham Brindleyplace; daily cleaning sign-off by the duty manager", "owner": "P010", "due": "2026-08-17", "status": "Done"},
                     {"action": "Internal audit to confirm improvements", "owner": "P028", "due": "2026-09-30", "status": "Done"},
                     {"action": "Request a re-rating visit from the local authority (fee paid)", "owner": "P028", "due": "2026-10-05", "status": "Done"}]},
        {"p": "The H2 2026 internal audit on 20/09/2026 scored {{sql:SELECT score_pct FROM food_safety_inspections WHERE hotel_id='MGH09' AND period='H2 2026'}}%. A re-rating visit was requested on 05/10/2026 and is expected within three months. Until then, the rating of 3 stays on the public website and the sticker must remain displayed at the entrance."}]))

# ---------------------------------------------------------------- scans
C.append(I("fnb-la-letter-scan", "scan", "Local authority inspection letter - Birmingham Jewellery Quarter", "Food Safety & HACCP", "P028", "2026-08-14", cat="Letter", folder="Birmingham JQ",
    summary="Scanned letter from the local authority environmental health service confirming the food hygiene rating of 3 and the right to appeal or request a re-rating.",
    quality="good", letterhead=False, show_title=False,
    blocks=[
        {"p": "**Environmental Health - Food and Safety Team**\nLocal Authority Offices, Birmingham"},
        {"p": "The General Manager\nCalendula Birmingham Jewellery Quarter"},
        {"p": "13 August 2026"},
        {"h2": "Food Hygiene Rating Scheme: inspection on 12 August 2026"},
        {"p": "Following my inspection I confirm your food hygiene rating is **3 - Generally satisfactory**. The main reasons were evidence of mouse activity in the dry store, two missed pest control visits and cleaning records not completed for nine days."},
        {"p": "You may appeal within 21 days, or request a re-rating visit once you have made the improvements listed in the enclosed report. You also have the right to reply, which will be published with your rating."},
        {"stamp": "Received", "date": "2026-08-14"},
        {"hand": "Copy to Nadia + Luca. Request re-rating once audit done. HS", "ink": "blue"}]))
C.append(I("fnb-temp-log-scan", "scan", "Fridge temperature log (paper) - Manchester Piccadilly banqueting kitchen", "Food Safety & HACCP", "P027", "2026-11-09", cat="Record", folder="Paper logs",
    summary="Handwritten fridge temperature log kept during a SafeServe outage, with one out-of-range reading and no corrective action recorded.",
    quality="poor",
    blocks=[
        {"form": [["Kitchen", "Banqueting - Manchester Piccadilly"], ["Week", "02/11/2026 - 08/11/2026"], ["Reason for paper log", "SafeServe tablets offline"]], "ink": "blue"},
        {"table": {"columns": ["Day", "Fridge 1 AM", "Fridge 1 PM", "Fridge 2 AM", "Fridge 2 PM", "Initials"],
                   "rows": [["Mon", "3", "4", "4", "4", "SO"], ["Tue", "3", "3", "5", "4", "SO"], ["Wed", "4", "4", "9", "", "JP"], ["Thu", "3", "4", "4", "5", "SO"], ["Fri", "3", "3", "4", "4", "SO"]]}},
        {"hand": "Wed fridge 2 - 9C?? door left open after delivery", "ink": "red"},
        {"signature": "P027", "date": "2026-11-09"}]))

# ---------------------------------------------------------------- menus and specs
C.append(I("fnb-winter-menu", "pdf", "Winter menu 2026/27: Marrigold Hotels restaurants", "Menus & Recipes", "P027", "2026-10-20", cat="Menu",
    tags=["menu", "winter", "allergens"], summary="The core winter restaurant menu for Marrigold Hotels, with prices and allergen codes.",
    blocks=[
        {"p": "*Served from 01/11/2026 to 28/02/2027 in every Marrigold Hotels restaurant. Prices include VAT. Please tell us about any allergies before you order.*"},
        {"h2": "Starters"},
        {"table": {"columns": ["Dish", "Price", "Allergens"], "rows": [["Roast parsnip and apple soup, sourdough", "£7.50", "Celery, gluten, milk"], ["Prawn cocktail, Marie Rose, brown bread", "£9.50", "Crustaceans, egg, mustard, celery"], ["Mussels in white wine and cream", "£10.00", "Molluscs, milk, celery, sulphites, gluten"]]}},
        {"h2": "Mains"},
        {"table": {"columns": ["Dish", "Price", "Allergens"], "rows": [["Fish and chips, tartare sauce, peas", "£18.50", "Fish, gluten, egg, mustard, sulphites"], ["8oz sirloin, chips, peppercorn sauce", "£29.00", "Milk, mustard, celery, sulphites"], ["Thai green curry with jasmine rice (vegan)", "£16.00", "Peanuts, soya, celery"], ["Roast chicken supreme, winter greens, gravy", "£21.00", "Celery, sulphites"]]}},
        {"h2": "Desserts"},
        {"table": {"columns": ["Dish", "Price", "Allergens"], "rows": [["Sticky toffee pudding, vanilla ice cream", "£8.00", "Gluten, egg, milk, soya"], ["Pistachio and lemon cake", "£7.50", "Gluten, egg, milk, tree nuts, lupin"]]}},
        {"p": "Full allergen information is available from your server at any time. Dishes are prepared in kitchens where all 14 allergens are present."}]))
C.append(I("fnb-supplier-spec-bread", "docx", "Supplier specification: bread and wraps", "Supplier Specifications", "P027", "2026-08-11", cat="Specification", approved_by="P010",
    tags=["specification", "bread", "wraps", "Fresh Fields"], summary="Product specification for bread, rolls and tortilla wraps supplied by Fresh Fields Foodservice, including allergen declarations.",
    blocks=[
        {"kv": [["Supplier", "Fresh Fields Foodservice Ltd"], ["Category", "Bakery"], ["Change", "Tortilla wraps changed from 'Sunfold' to 'Golden Mill' brand from 18/08/2026"], ["Approved by", "{{person:P027}}"]]},
        {"table": {"columns": ["Product", "Code", "Allergens (contains)", "May contain"],
                   "rows": [["Sourdough loaf 800g", "FF-B102", "Wheat (gluten)", "Sesame, soya"], ["Brioche bun", "FF-B118", "Wheat (gluten), egg, milk", "Sesame"], ["Tortilla wrap 12in (Golden Mill)", "FF-B140", "Wheat (gluten)", "Sesame, soya, milk"], ["Gluten-free roll", "FF-B155", "None of the 14", "Egg"]]}},
        {"callout": "The new Golden Mill wrap has a 'may contain sesame' warning that the old product did not. Hotels must update SafeServe recipes that use FF-B140 before first use.", "title": "Change alert"}]))

# ---------------------------------------------------------------- F&B performance
C.append(I("fnb-performance-q3", "xlsx", "F&B performance 2026", "F&B Performance", "P010", "2026-10-12", modified="2026-11-26", cat="Report", cls="Confidential",
    tags=["F&B", "revenue", "performance"], summary="Food and beverage revenue by hotel and month for 2026, with a per-occupied-room view.",
    blocks=[
        {"name": "README", "text": ["F&B revenue by hotel and month, January to November 2026 (November is flash).", "F&B per occupied room = F&B revenue / rooms sold.", "Source: hotel_month (Hostara and EPOS)."]},
        {"name": "By hotel", "sql": "SELECT hotel_name AS Hotel, brand AS Brand, SUM(fnb_revenue_gbp) AS \"F&B revenue\", ROUND(SUM(fnb_revenue_gbp)/SUM(rooms_sold),2) AS \"F&B per occupied room\" FROM hotel_month WHERE month BETWEEN '2026-01' AND '2026-11' GROUP BY hotel_name, brand ORDER BY 3 DESC",
         "format": {"F&B revenue": "gbp", "F&B per occupied room": "gbp2"}, "totals": ["F&B revenue"]},
        {"name": "By month", "sql": "SELECT month AS Month, SUM(fnb_revenue_gbp) AS \"F&B revenue\" FROM hotel_month WHERE month BETWEEN '2026-01' AND '2026-11' GROUP BY month ORDER BY month",
         "format": {"F&B revenue": "gbp"}, "chart": {"type": "column", "cat_col": "Month", "val_cols": ["F&B revenue"], "title": "F&B revenue by month, 2026"}}]))
C.append(I("fnb-christmas-menu-deck", "pptx", "Festive food and drink 2026", "Menus & Recipes", "P010", "2026-09-15", cat="Presentation",
    tags=["festive", "Christmas", "menus"], summary="Festive menus, party packages and allergen reminders for December 2026.",
    blocks=[
        {"layout": "title", "title": "Festive food and drink 2026", "subtitle": "Menus, packages and the things that go wrong in December", "meta": "{{person:P010}} and {{person:P027}}"},
        {"layout": "two_column", "title": "Party packages", "left": {"heading": "Festive lunch (from £32)", "bullets": ["Three courses", "Crackers and novelties", "Coffee and mince pies"]}, "right": {"heading": "Festive party night (from £49)", "bullets": ["Drinks reception", "Three courses", "DJ until 00:30"]}},
        {"layout": "bullets", "title": "Allergens at Christmas", "bullets": ["Dietary lists at least 72 hours before every party; update the BEO", "Mince pies and stuffing: check the new suppliers' specs in SafeServe", "Festive grab-and-go sandwiches must have SafeServe PPDS labels like everything else", "No home-made treats from colleagues in guest areas"],
         "notes": "This year more than ever: the Glasgow incident is a reminder that December pressure is when shortcuts happen."},
        {"layout": "kpis", "title": "Last December", "kpis": [{"value": "{{sql:SELECT printf('£%,d', CAST(SUM(fnb_revenue_gbp) AS INTEGER)) FROM hotel_month WHERE month='2024-12'}}", "label": "F&B revenue, December 2024"}, {"value": "{{sql:SELECT COUNT(*) FROM events WHERE event_type='Christmas party' AND event_date BETWEEN '2026-12-01' AND '2026-12-31'}}", "label": "Christmas parties booked for December 2026"}]}]))

# ---------------------------------------------------------------- image
C.append(I("fnb-menu-dev-whiteboard", "image", "Menu development whiteboard: spring 2027", "Menus & Recipes", "P027", "2026-11-16", cat="Photo",
    summary="Development kitchen whiteboard planning the spring 2027 menu, with allergen notes.", kind="whiteboard", heading="Spring 27 menu - dev kitchen",
    columns=[{"heading": "In", "items": ["Wild garlic risotto", "Hake, brown shrimp butter", "Rhubarb posset", "Lamb rump"]},
             {"heading": "Out", "items": ["~Mussels (supply)", "~Prawn cocktail", "Thai curry -> stays?"]},
             {"heading": "Allergens", "items": ["!Brown shrimp = crustacean", "!Posset - milk", "Vegan option per course", "Matrix by 15/01 - Nadia"]}],
    footer="GL - tasting 08/12"))

# ---------------------------------------------------------------- page
C.append({"id": "fnb-news-natashas-law-refresher", "type": "page", "site": "fnb", "news": True, "title": "Natasha's Law: a refresher for every kitchen",
    "author": "P028", "created": "2026-11-13",
    "summary": "After a serious allergic reaction at one of our hotels in October, we are tightening the rules on grab-and-go food. Here's what changes from today.",
    "blocks": [
        {"p": "In October a guest at one of our hotels had a serious allergic reaction after eating a grab-and-go wrap that had no label. She has recovered, but it should never have happened. This is a reminder of what the law requires and what we are changing."},
        {"h2": "What the law says"},
        {"p": "Food that is made and packed on the premises before a guest chooses it, like sandwiches, wraps and salads in a grab-and-go fridge, is 'prepacked for direct sale' (PPDS). It must have a label with the name of the food and a full ingredients list with the 14 allergens in **bold**."},
        {"h2": "What changes from 12 November"},
        {"bullets": ["No buying in ready-made food from local businesses to sell in our markets. Ever.", "Labels from SafeServe only; no handwritten labels.", "Market checks at 11:00 and 17:00, signed in SafeServe.", "Agency colleagues complete allergen awareness before their first shift in F&B.", "The rules apply to franchised hotels too."]},
        {"h2": "And the most important rule"},
        {"quote": "If a guest asks whether something contains an allergen and you're not sure, say so. Never guess.", "by": "Nadia Karim, Food Safety & Allergen Manager"},
        {"p": "The updated Allergen management policy (version 3.1) and PPDS labelling procedure are in the Allergens library."}]})

# ---------------------------------------------------------------- series: H2 2026 internal food safety audits
FSA_SQL = ("SELECT f.*, h.gm_name, h.city, h.area_director, "
           "(SELECT p.score_pct FROM food_safety_inspections p WHERE p.hotel_id = f.hotel_id AND p.period = 'H1 2026') AS h1_score, "
           "(SELECT l.fhrs_rating FROM food_safety_inspections l WHERE l.hotel_id = f.hotel_id AND l.inspection_type = 'Local authority inspection') AS la_rating, "
           "(SELECT strftime('%d/%m/%Y', l.inspection_date) FROM food_safety_inspections l WHERE l.hotel_id = f.hotel_id AND l.inspection_type = 'Local authority inspection') AS la_date, "
           "CASE f.internal_grade WHEN 'Green' THEN 'Green: the kitchen is well controlled. Keep the current routines and close any minor actions within 28 days.' "
           "WHEN 'Amber' THEN 'Amber: controls are mostly in place but there are gaps. Actions must be closed within 14 days and the head chef will be re-checked at the next visit.' "
           "ELSE 'Red: significant gaps in food safety controls. Actions must be closed within 7 days; the Food Safety & Allergen Manager will revisit within 30 days and the Area Director is informed.' END AS grade_text, "
           "CASE WHEN f.allergen_compliance = 'Compliant' AND f.ppds_labelling IN ('Compliant', 'Not applicable (no PPDS sold)') THEN 'Allergen controls and PPDS labelling met the standard.' "
           "ELSE 'Allergen or PPDS gaps found: ' || f.allergen_compliance || ' (allergens); ' || f.ppds_labelling || ' (PPDS). These are critical standards (FB-02, FB-03) and must be fixed immediately.' END AS allergen_text "
           "FROM food_safety_inspections f JOIN hotels h USING (hotel_id) WHERE f.period = 'H2 2026' ORDER BY f.inspection_date")
C.append({"id": "fnb-food-safety-audits", "type": "series", "site": "fnb", "library": "Food Safety & HACCP", "folder": "Internal audits H2 2026/{{row.region}}",
    "sql": FSA_SQL, "filename": "Food safety audit H2 2026 - {{row.hotel_id}} {{row.hotel_name}}", "author": "P028", "classification": "Confidential", "category": "Audit report",
    "tags": ["food safety", "internal audit", "H2 2026", "{{row.internal_grade}}"],
    "template": {"type": "docx", "title": "Internal food safety audit H2 2026: {{row.hotel_name}}", "created": "{{row.inspection_date}}", "modified": "{{row.inspection_date}}",
        "summary": "Internal food safety audit of {{row.hotel_name}} on {{row.inspection_date|date}}: {{row.score_pct}}% ({{row.internal_grade}}); allergens {{row.allergen_compliance}}; PPDS {{row.ppds_labelling}}.",
        "blocks": [
            {"kv": [["Audit reference", "{{row.inspection_id}}"], ["Hotel", "{{row.hotel_name}} ({{row.hotel_id}}), {{row.city}}"], ["Operating model", "{{row.operating_model}}"], ["Date", "{{row.inspection_date|date}}"],
                    ["Auditor", "{{row.inspector}}"], ["General manager", "{{row.gm_name}}"], ["Area director", "{{row.area_director}}"]]},
            {"h1": "Result"},
            {"p": "Score **{{row.score_pct}}%**, grade **{{row.internal_grade}}** (H1 2026: {{row.h1_score}}%). {{row.grade_text}}"},
            {"kv": [["Critical findings", "{{row.critical_findings}}"], ["Allergen compliance", "{{row.allergen_compliance}}"], ["PPDS labelling", "{{row.ppds_labelling}}"], ["Actions open", "{{row.actions_open}}"], ["Next audit due", "{{row.next_due|date}}"]]},
            {"h1": "Findings"},
            {"p": "{{row.findings}}"},
            {"p": "{{row.allergen_text}}"},
            {"h1": "Local authority position"},
            {"p": "Scheme: {{row.food_hygiene_scheme}}. Latest official result: **{{row.la_rating}}** ({{row.la_date}})."},
            {"h1": "Inspection history"},
            {"table": {"columns": ["Date", "Type", "Period", "Score %", "Grade / rating", "Findings"],
                       "sql": "SELECT strftime('%d/%m/%Y', inspection_date), inspection_type, COALESCE(period, '-'), COALESCE(score_pct, '-'), COALESCE(internal_grade, fhrs_rating), findings FROM food_safety_inspections WHERE hotel_id = '{{row.hotel_id}}' ORDER BY inspection_date"}},
            {"p": "Close all actions in SafeServe by the deadline for your grade. Contact {{person:P028}} with any questions."}]}})

# ---------------------------------------------------------------- facts
H2 = "period = 'H2 2026'"
F = [
    fact("fnb_bjq_rating", "Food safety", "What food hygiene rating did Calendula Birmingham Jewellery Quarter receive in August 2026?", "SELECT fhrs_rating FROM food_safety_inspections WHERE hotel_id='MGH09' AND inspection_type='Local authority inspection'", sources=["food_safety_inspections", "fnb-fhrs-birmingham-action", "fnb-la-letter-scan"]),
    fact("fnb_bjq_inspection_date", "Food safety", "When was the Birmingham Jewellery Quarter local authority inspection?", "SELECT inspection_date FROM food_safety_inspections WHERE hotel_id='MGH09' AND inspection_type='Local authority inspection'", "date", sources=["food_safety_inspections"]),
    fact("fnb_rerating_requested", "Food safety", "How many hotels have requested a food hygiene re-rating?", "SELECT COUNT(*) FROM food_safety_inspections WHERE rerating_requested = 1", "int", sources=["food_safety_inspections"]),
    fact("fnb_h2_audits", "Food safety", "How many internal food safety audits were carried out in H2 2026?", f"SELECT COUNT(*) FROM food_safety_inspections WHERE {H2}", "int", sources=["food_safety_inspections", "fnb-food-safety-audits"]),
    fact("fnb_h2_avg_score", "Food safety", "What was the average internal food safety audit score in H2 2026?", f"SELECT ROUND(AVG(score_pct),1) || '%' FROM food_safety_inspections WHERE {H2}", sources=["food_safety_inspections", "fnb-food-safety-audits"]),
    fact("fnb_h2_red", "Food safety", "How many hotels were graded Red in the H2 2026 internal food safety audits?", f"SELECT COUNT(*) FROM food_safety_inspections WHERE {H2} AND internal_grade = 'Red'", "int", sources=["fnb-food-safety-audits"]),
    fact("fnb_h2_amber", "Food safety", "How many hotels were graded Amber in H2 2026?", f"SELECT COUNT(*) FROM food_safety_inspections WHERE {H2} AND internal_grade = 'Amber'", "int", sources=["fnb-food-safety-audits"]),
    fact("fnb_h2_allergen_gaps", "Food safety", "How many H2 2026 audits found allergen or PPDS gaps?", f"SELECT COUNT(*) FROM food_safety_inspections WHERE {H2} AND (allergen_compliance <> 'Compliant' OR ppds_labelling NOT IN ('Compliant', 'Not applicable (no PPDS sold)'))", "int", sources=["fnb-food-safety-audits"]),
    fact("fnb_lowest_h2_hotel", "Food safety", "Which hotel had the lowest H2 2026 food safety audit score?", f"SELECT hotel_name || ' (' || score_pct || '%)' FROM food_safety_inspections WHERE {H2} ORDER BY score_pct LIMIT 1", sources=["fnb-food-safety-audits"]),
    fact("fnb_glasgow_h2_score", "Food safety", "What did Calendula Glasgow Merchant City score in its H2 2026 food safety audit?", f"SELECT score_pct || '% (' || internal_grade || ')' FROM food_safety_inspections WHERE hotel_id='MGH15' AND {H2}", sources=["fnb-food-safety-audits", "fnb-glasgow-root-cause"]),
    fact("fnb_ppds_label_contents", "Allergens", "What must a PPDS label show?", answer="The name of the food and a full ingredients list with the 14 allergens emphasised (bold), plus made-on and use-by dates; printed from SafeServe only", sources=["fnb-allergen-policy", "fnb-ppds-label-sop"]),
    fact("fnb_cook_hold_temps", "Food safety", "What are the cooking and hot-holding critical limits?", answer="Cook to a core of 75°C (or 70°C for 2 minutes); hot hold at 63°C or above; chill to 5°C or below (legal limit 8°C)", sources=["fnb-haccp-plan"]),
    fact("fnb_local_purchase_ban", "Allergens", "Can a hotel buy ready-made sandwiches or wraps locally to sell in its grab-and-go market?", answer="No. Since 12/11/2026 local purchasing of ready-made food for resale is banned in all hotels, including franchised ones (Allergen policy 3.1)", sources=["fnb-allergen-policy", "fnb-news-natashas-law-refresher"]),
    fact("fnb_dietary_list_deadline", "Allergens", "How far ahead must event dietary lists be received?", answer="At least 72 hours before the event; the BEO is updated and names appear on the kitchen copy only", sources=["fnb-allergen-policy"]),
]

SC = [
    {"id": "S02", "title": "A guest asks about allergens", "level": "Foundation", "module": "Finding answers with Copilot Chat", "persona": "P042",
     "context": "A guest at the Leeds City market asks Tasha Greenwood whether the falafel wrap is safe for someone with a sesame allergy, and what's in the club sandwich.",
     "goal": "Use Copilot to find the policy answer quickly, and understand why Copilot must not be used to decide whether a food is safe.",
     "task_steps": ["Ask Copilot what the allergen policy says to do when a guest asks about an allergen.", "Ask which core dishes contain sesame according to the matrix.", "Ask what a PPDS label must show.", "Discuss: what should Tasha actually say to the guest?"],
     "sample_prompts": ["According to our allergen policy, what should I do when a guest asks if a dish contains an allergen?", "Which dishes in the core allergen matrix contain sesame?", "What must the label on a grab-and-go wrap show under Natasha's Law?"],
     "success_criteria": ["Says never guess; check the matrix or ask the chef.", "Lists the falafel wrap, club sandwich and satay skewers as containing sesame.", "Describes the PPDS label correctly.", "Recognises the matrix is only valid if recipes and suppliers haven't changed (the bread spec change alert)."],
     "data_sources": ["fnb-allergen-policy", "fnb-allergen-matrix", "fnb-ppds-label-sop", "fnb-supplier-spec-bread"], "fact_ids": ["fnb_ppds_label_contents", "fnb_local_purchase_ban"],
     "trainer_notes": "Bring in the Golden Mill wrap specification: the 'may contain sesame' warning is not in the matrix. Copilot gives the documented answer; the guest needs the chef."},
    {"id": "S17", "title": "Food safety audit themes, H2 2026", "level": "Intermediate", "module": "Summarising many documents", "persona": "P028",
     "context": "Nadia Karim has to present the H2 2026 internal food safety audit results to the F&B leadership team and the board's December deep dive on franchise food safety.",
     "goal": "Summarise themes across 32 audit reports and check them against the data.",
     "task_steps": ["Ask Copilot to summarise the common findings across the H2 2026 audit reports.", "In Excel, use the food_safety_inspections data to count grades and allergen/PPDS gaps by operating model.", "Compare managed and franchised results.", "Draft three slides for the board."],
     "sample_prompts": ["Across the H2 2026 internal food safety audits, what are the most common findings? Group them into themes.", "Which hotels were graded Red or Amber, and what were their main findings?", "Create a table of H2 2026 audit scores by operating model and highlight allergen or PPDS gaps."],
     "success_criteria": ["Average score {{fact:fnb_h2_avg_score}} and {{fact:fnb_h2_red}} Red audits stated correctly.", "Identifies Calendula Glasgow Merchant City as the lowest ({{fact:fnb_glasgow_h2_score}}).", "Separates allergen/PPDS gaps as critical.", "Slides avoid any statement about legal liability."],
     "data_sources": ["fnb-food-safety-audits", "food_safety_inspections", "fnb-glasgow-root-cause"], "fact_ids": ["fnb_h2_audits", "fnb_h2_avg_score", "fnb_h2_red", "fnb_h2_allergen_gaps", "fnb_lowest_h2_hotel"],
     "trainer_notes": "Copilot may not read all 32 reports in one go; compare its answer with the Excel counts. That gap is the lesson."},
]

save(S, C, F, SC)
