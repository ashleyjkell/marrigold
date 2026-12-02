from common_a import fact, save

RES, EV, GC = "reservations@marrigoldhotels.co.uk", "events@marrigoldhotels.co.uk", "guestcare@marrigoldhotels.co.uk"
NAMES = {RES: "Marrigold Central Reservations", EV: "Marrigold Group & Events Sales", GC: "Marrigold Guest Care"}


def ext(name, email):
    return {"name": name, "email": email}


def mail(id, mbx, subject, summary, msgs, triage, importance=None):
    d = {"id": id, "type": "email", "mailbox": mbx, "subject": subject, "summary": summary, "messages": [], "triage": triage}
    for frm, date, body, *rest in msgs:
        m = {"from": frm, "to": [ext(NAMES[mbx], mbx)] if not rest else rest[0], "date": date, "body": body}
        if len(rest) > 1:
            m["cc"] = rest[1]
        d["messages"].append(m)
    if importance:
        d["importance"] = importance
    return d


def tri(category, priority, route_to, action, sla, flags=(), notes=""):
    return {"category": category, "priority": priority, "route_to": route_to, "action": action, "sla": sla, "flags": list(flags), "notes": notes}


C = []

# ================================================================ reservations
C.append(mail("mb-res-01", RES, "New Year at The Wharton - suite and car please",
    "Saffron Circle member asks for a suite, airport car and late checkout at The Wharton over New Year.",
    [(ext("Margaret Ellison-Kerr", "m.ellisonkerr@lumenpartners.co.uk"), "2026-11-16T10:12",
      "Good morning,\n\nI'd like to book The Wharton for 30 December to 2 January, two adults. We stayed in the Thames Suite last New Year and would love it again if it's free. My Garland number is GR40011872 (Saffron Circle).\n\nCould you also arrange a car from Heathrow on the 30th? We land at 14:20 from Geneva. And a late checkout on the 2nd if possible, we fly at 19:00.\n\nThank you so much,\nMargaret Ellison-Kerr")],
    tri("New booking - VIP", "Medium", "P024", "Check Thames Suite availability 30/12-02/01 at The Wharton; quote suite rate; book airport car via concierge; confirm Saffron Circle late checkout (guaranteed to 16:00, request 17:00). Copy the GM at The Wharton.", "Same day",
        ["Saffron Circle", "VIP"], "Saffron Circle members get a personal reply from a named colleague, not a template.")))

C.append(mail("mb-res-02", RES, "RE: Close out OTAs for Fri 4 Dec - Dublin",
    "Dublin Docklands GM asks reservations to stop selling through OTAs on 4 December after the 27 November oversell; Revenue need to decide.",
    [("P021", "2026-11-25T07:31", "Hi team,\n\nFollowing on from last night's oversell alert, we're showing 271 sold against 268 rooms for Friday 4 December as well, with a big conference in town. Can you close out all OTA channels for 4 Dec right away and stop sell the Deluxe King? I don't want a repeat of the walks we had in September, and certainly not with Platinum guests.\n\nThanks,\nCiarán"),
     (ext("Marrigold Central Reservations", RES), "2026-11-25T08:02", "Hi Ciarán,\n\nThanks - we can't change OTA restrictions from the reservations desk; that sits with Revenue in YieldPilot. I've passed this to Hannah and Kirsty and they'll come back to you this morning.\n\nKind regards,\nDaniel Ferreira\nCentral Reservations Manager", [{"name": "Ciarán Doherty", "email": "ciaran.doherty@marrigoldhotels.co.uk"}], ["P008", "P023"])],
    tri("Inventory / stop-sell request", "High", "P008", "Revenue to review 4 December overbooking (271 vs 268) and apply OTA close-out in YieldPilot/ChannelBridge; confirm to the GM; check no Platinum or Saffron Circle guests are at risk of a walk.", "Same day",
        ["oversold", "walk risk", "internal"], "Reservations correctly re-routed. Overbooking cap is 3% (8 rooms) per the walk policy.")))

C.append(mail("mb-res-03", RES, "THIRD REQUEST - unpaid commission Aug and Sep",
    "Calloway TMC chases unpaid commission for August and September for the third time and threatens to steer bookings elsewhere.",
    [(ext("Priya Lal", "priya.lal@callowaytmc.co.uk"), "2026-10-28T09:15", "Hello,\n\nWe have not received commission for August stays booked through Calloway (statement CTM-0826, £3,412.60). Please could you confirm when this will be paid?\n\nKind regards,\nPriya Lal\nSupplier Payments, Calloway Travel Management"),
     (ext("Priya Lal", "priya.lal@callowaytmc.co.uk"), "2026-11-11T14:40", "Hello again,\n\nFollowing up on the below. September's statement (CTM-0926, £2,980.15) is now also overdue. Could someone please respond?\n\nPriya"),
     (ext("Priya Lal", "priya.lal@callowaytmc.co.uk"), "2026-11-26T16:05", "This is our third request. Commission for August and September (£6,392.75 in total) remains unpaid and nobody has replied. Our account managers will have to start recommending alternative hotel groups to our clients from 1 December if this isn't resolved.\n\nPriya Lal", [ext(NAMES[RES], RES)], [ext("Dominic Shaw", "dominic.shaw@callowaytmc.co.uk")])],
    tri("Travel agent commission - escalation", "High", "P014", "Finance (commission payments) to confirm statements CTM-0826 and CTM-0926 and pay or explain; Account Director to call Calloway today because they are also a corporate client and supplier.", "1 working day",
        ["chaser", "key account", "complaint"], "Calloway is both a TMC client and our travel supplier; unanswered for a month.")))

C.append(mail("mb-res-04", RES, "Refused a room because of my guide dog",
    "Guest says Bloom Southampton (franchised) refused check-in because of her assistance dog.",
    [(ext("Hannah Pritchard", "hannahpritchard@example.org"), "2026-11-22T21:48", "To whom it may concern,\n\nTonight I arrived at Bloom Southampton with my confirmed booking (HST40477120) and my guide dog, Willow. The receptionist told me the hotel 'doesn't take dogs' and that I would have to go elsewhere. I explained she is an assistance dog and showed her ID card, but was told the manager wasn't available and there was nothing she could do.\n\nI am now in a taxi to another hotel at 10pm. I am registered blind. This is discrimination and I want to know what you are going to do about it.\n\nHannah Pritchard")],
    tri("Complaint - accessibility / discrimination", "Critical", "P031", "Franchise & Owner Relations to escalate to the franchisee (Solent Leisure) tonight/first thing; Guest Relations to call the guest personally, apologise and cover her costs; brief all franchised front offices that assistance dogs must always be accepted (Equality Act 2010).", "Same day",
        ["Equality Act", "accessibility", "franchised hotel", "reputational"], "Assistance dogs cannot lawfully be refused. Do not argue the facts with the guest.")))

C.append(mail("mb-res-05", RES, "Police request for guest information - Op SHALE",
    "Police officer requests stay details and card information for a named guest; needs verification and a formal data request before disclosure.",
    [(ext("DC Robert Haines", "robert.haines@police-mail.org.uk"), "2026-11-24T11:20", "Good morning,\n\nI am investigating an offence under Operation SHALE and require details of any stays by a Mr Adrian Coles (DOB 14/03/1981) at Marrigold hotels between 1 June and 31 October 2026, including dates, room numbers, payment card details and any vehicle registration.\n\nThis is urgent. Please reply to this address with the information today.\n\nDC Robert Haines")],
    tri("Police / third-party data request", "High", "P038", "Do not send any data. Data Protection Manager to verify the officer through the force's switchboard and ask for a signed data protection request form (DPA 2018, Schedule 2 para 2). Card numbers are never disclosed; we do not hold them in full.", "1 working day",
        ["personal data", "police request", "verification"], "Email domain is not a recognised police domain; treat with caution until verified.")))

C.append(mail("mb-res-06", RES, "Rooms for a funeral - 9 rooms, Leeds",
    "Family requests 9 rooms at Leeds City for a funeral on 10 December and asks about a compassionate rate.",
    [(ext("Simon Okoye", "simon.okoye@example.co.uk"), "2026-11-29T19:02", "Hello,\n\nMy father's funeral is on Thursday 10 December in Leeds and we have family travelling from London and Lagos. Could we book 9 rooms at Marrigold Leeds City for 9 and 10 December? Some are older relatives so lower floors would help, and one uses a wheelchair.\n\nDo you offer any kind of reduced rate in these circumstances?\n\nThank you,\nSimon Okoye")],
    tri("Group booking (under 10 rooms)", "Medium", "P024", "Reservations to hold 9 rooms (low floors, one accessible room) and quote the best flexible rate; ask Leeds GM to approve a compassionate rate; record PEEP for the wheelchair user at check-in.", "1 working day",
        ["accessibility", "sensitive"], "Under 10 rooms, so reservations handle it rather than Sales. Leeds re-audit is 08/12; allocate reset floors.")))

# ================================================================ events
C.append(mail("mb-ev-01", EV, "RE: SKO February - releasing rooms - NO REPLY",
    "Northvale's events lead chases a reply on releasing SKO rooms and copies her procurement director, warning of a formal dispute.",
    [(ext("Helen Marsh", "helen.marsh@northvalepharma.co.uk"), "2026-11-27T17:44", "Charlotte, Amelia,\n\nI emailed on Monday about releasing rooms from our February sales kick-off at Manchester Piccadilly and have had no reply. Registrations are well below plan and I need to confirm by Friday 4 December how many rooms we can hand back without charges.\n\nI've copied Neil Ashby, our procurement director. Our view is that the cut-off date in the contract was never agreed and we should be able to release down to actual registrations. If we can't resolve this quickly we'll have to treat it as a formal dispute.\n\nHelen Marsh\nHead of Events, Northvale Pharmaceuticals", [ext(NAMES[EV], EV), {"name": "Charlotte Beaumont", "email": "charlotte.beaumont@marrigoldhotels.co.uk"}], [ext("Neil Ashby", "neil.ashby@northvalepharma.co.uk")])],
    tri("Contract dispute - key account", "High", "P009", "Director of Sales & Events to reply today, acknowledge the delay and offer a call before 04/12; check the signed contract for attrition (10%) and cut-off; calculate release liability; involve the CCO.", "Same day",
        ["key account", "attrition", "chaser", "dispute risk"], "Follows MSG-013 (23/11). Do not concede the cut-off point in writing before checking the signed contract.")))

C.append(mail("mb-ev-02", EV, "Paid the balance - new bank details",
    "Wedding client (Glenmorran Castle, 19/12, EV-10004) says she has paid the £14,200 balance to 'new bank details' sent by email; likely payment diversion fraud already completed.",
    [(ext("Ailsa Grant", "ailsa.grant.weddings@example.com"), "2026-11-28T09:36", "Hi Amelia,\n\nJust to let you know Tom and I have paid the balance for our wedding at Glenmorran Castle on 19 December - £14,200 - to the new account in your email on Tuesday (the one ending 7713). Please could you confirm you've received it? My bank said it may take a day to show.\n\nSo excited now!\nAilsa")],
    tri("Payment diversion fraud - suspected", "Critical", "P014", "Urgent: Financial Controller and Information Security to confirm no Marrigold email asked for new bank details; contact the client by phone (number on file) today; she must call her bank immediately to try to recall the payment. Check for a compromised mailbox.", "Within 1 hour",
        ["fraud", "payment diversion", "urgent", "phishing"], "Pairs with the fake Stagelight 'change of bank details' email (MSG-032). Do not reply by email to the thread.")))

C.append(mail("mb-ev-03", EV, "Winter gala 11 Dec - menu change and dietary list",
    "Saltire Software's organiser requests a menu change for its Dublin Docklands gala and sends a dietary list naming guests' medical conditions.",
    [(ext("Kirsten Duthie", "kirsten.duthie@saltiresoftware.co.uk"), "2026-11-25T14:22", "Hello,\n\nFor our winter gala at Marrigold Dublin Docklands on 11 December ({{sql:SELECT delegates FROM events WHERE event_id='EV-10365'}} guests), could we swap the starter to the beetroot tart? Here are the individual dietary needs on top of the vegetarian and vegan numbers you already have:\n\n- Table 3: Mr James Corrigan - coeliac\n- Table 3: Mrs Ann Corrigan - coeliac\n- Table 7: Dr Sunita Rao - severe tree nut allergy (carries adrenaline)\n- Table 12: Mr Felix Hart - type 1 diabetic, needs dessert alternative\n\nMany thanks,\nKirsten Duthie\nPeople Experience Lead, Saltire Software")],
    tri("Dietary requirements for confirmed event", "Medium", "Marrigold Dublin Docklands events manager (Deepa Carroll)", "Update the BEO and allergen sheet for EV-10365; brief the Dublin head chef; names and conditions on the kitchen copy only; confirm the beetroot tart allergens back to the client. Move the email to the event folder and delete from the shared mailbox after processing.", "2 working days",
        ["health data", "allergen", "special category data"], "Special category data in a shared mailbox (EU GDPR applies - Irish hotel); minimise copies.")))

C.append(mail("mb-ev-04", EV, "SFE Annual Conference 2027 - invitation to tender",
    "Society of Facilities Engineers invites Marrigold to bid for its 2027 annual conference: 450 delegates, 3 days, Manchester, deadline 11 December.",
    [(ext("Dr Graham Wells", "g.wells@sfe-engineers.org.uk"), "2026-11-20T11:05", "Dear Events Team,\n\nThe Society of Facilities Engineers invites you to tender for our Annual Conference and Exhibition 2027:\n\n- Dates: 14-16 September 2027 (flexible by one week)\n- Delegates: 450, plenary theatre-style plus 6 breakout rooms\n- Exhibition: 40 stands\n- Accommodation: up to 280 rooms on the peak night\n- Gala dinner for 400 on the second evening\n- Location: Manchester preferred\n\nPlease submit proposals by 17:00 on Friday 11 December 2026 using the attached template. We held our 2025 conference with you and were very happy.\n\nYours faithfully,\nDr Graham Wells\nConference Director")],
    tri("Association RFP", "High", "P025", "Senior Group & Events Sales Manager to check Manchester Piccadilly capacity (plenary 450, 280 rooms) and dates; prepare the proposal using the RFP template by 11/12; existing account - check history.", "Acknowledge same day; proposal by 11/12/2026",
        ["new business", "high value", "deadline"], "Existing association account (Society of Facilities Engineers).")))

C.append(mail("mb-ev-05", EV, "Conference AV failure on 7 November - we expect a refund",
    "Brightwell Engineering complains that the AV failed for 40 minutes during its conference at Bankside on 07/11/2026 and asks for a refund and a discount.",
    [(ext("Joanna Reeve", "joanna.reeve@brightwell-eng.co.uk"), "2026-11-19T10:48", "Charlotte,\n\nOur leadership conference at Marrigold London Bankside on 7 November was badly affected when the LED screen and radio mics failed for 40 minutes during our CEO's keynote. {{sql:SELECT delegates FROM events WHERE event_id='EV-10487'}} colleagues watched him speak without slides or sound while your AV partner's technician fetched spares from their depot.\n\nWe paid {{sql:SELECT av_revenue_gbp FROM events WHERE event_id='EV-10487'|gbp2}} for AV. We expect a full refund of that and a discount on the day delegate rate. We have several events booked with Marrigold next year and are reviewing whether to keep them.\n\nJoanna Reeve\nHead of Internal Communications, Brightwell Engineering Group plc")],
    tri("Complaint - event supplier failure", "High", "P009", "Director of Sales & Events to acknowledge today and arrange a call; get Stagelight AV's incident report; agree compensation within delegated authority; recover costs from Stagelight under the revenue-share contract; protect Brightwell's 2027 bookings.", "Same day",
        ["complaint", "key account", "supplier"], "Brightwell is a named key account with several 2027 events confirmed or in negotiation.")))

C.append(mail("mb-ev-06", EV, "Disciplinary hearing outcome - confidential",
    "An internal HR email about a disciplinary outcome was sent to the events shared mailbox by mistake.",
    [("P034", "2026-11-23T16:20", "Hi Jamal,\n\nFurther to Friday's hearing, please find the outcome letter for Liam Barker (banqueting supervisor) attached. The outcome is a final written warning for the falsified timesheets. Please hand it to him tomorrow and keep a signed copy.\n\nThanks,\nRuth", [ext(NAMES[EV], EV)])],
    tri("Misdirected internal email - personal data", "High", "P034", "Do not forward. Tell Ruth Kowalczyk it was misdirected so she can resend to Jamal Haddad; delete from the shared mailbox; log a possible personal data breach with the Data Protection Manager.", "Same day",
        ["personal data", "misdirected", "HR", "internal"], "Autocomplete picked the shared mailbox instead of the GM.")))

# ================================================================ guest care
C.append(mail("mb-gc-01", GC, "CO alarm went off in our room - Glenmorran",
    "Guest reports a carbon monoxide alarm sounding in their room at Glenmorran Castle late at night; the duty manager moved them but they're worried nothing was done.",
    [(ext("Duncan Fairweather", "duncan.fairweather@example.co.uk"), "2026-11-28T23:41", "Hello,\n\nI'm writing from Glenmorran Castle, room 14 (Tower Room). At about 22:30 the carbon monoxide alarm by the fireplace started going off. The night porter moved us to room 9 but said it 'often does that' and just took the battery out. My wife has a headache.\n\nI'm not sure who else to tell at this time of night but I think someone should look at it before anyone else sleeps in that room.\n\nDuncan Fairweather")],
    tri("Health & safety - carbon monoxide", "Critical", "P012", "Phone the Glenmorran duty manager now: room 14 out of order, open fire and flue checked by a Gas Safe/HETAS engineer, guest offered medical advice (NHS 24). Head of HSS to log in SafeTrak as Major. Do not wait for office hours.", "Immediately",
        ["health & safety", "urgent", "possible RIDDOR (dangerous occurrence)"], "Buried urgent item: arrived late Saturday night. Removing the battery from a sounding CO alarm is a serious failing.")))

C.append(mail("mb-gc-02", GC, "FW: Letter to the Chief Executive - Mr Whitlow",
    "CEO's EA forwards a letter from the Garland Platinum guest who complained about four bad stays, now written to the CEO.",
    [("P040", "2026-11-27T11:15", "Hi Guest Care,\n\nImogen has received a letter from Mr Derek Whitlow (Platinum member, GR40031455) - I think he has also emailed you this week. Summary of his letter: four poor stays at Leeds City since June (dirty rooms, a broken shower, being moved rooms at midnight), no reply to two emails, and he says he will go to the local paper and cancel his company's account if he doesn't hear from 'someone senior' by 4 December.\n\nImogen would like Aisling or Rachel to call him personally this week and to see the draft reply before it goes. Please can you let me know who is picking this up?\n\nThanks,\nLucy\nEA to the CEO", [ext(NAMES[GC], GC)], ["P011"])],
    tri("CEO escalation - repeat complaint", "High", "P029", "Guest Relations Manager to take ownership, link to the existing case and MSG-024, arrange a call from Rachel Whitcombe or Aisling Byrne this week, draft a reply for the CEO's approval before 04/12; consider Platinum points and refund under the service recovery policy.", "1 working day",
        ["CEO escalation", "Garland Platinum", "Leeds pattern", "repeat complaint"], "Follows MSG-024. Reply must go via Lucy Fenwick for approval.")))

C.append(mail("mb-gc-03", GC, "ICO complaint reference IC-2026-48317 - subject access request",
    "Letter from the ICO about a complaint that a subject access request sent in October has not been answered.",
    [(ext("Information Commissioner's Office - Casework", "casework@ico-casework-mail.org.uk"), "2026-11-25T10:02", "Dear Sir or Madam,\n\nOur reference: IC-2026-48317\n\nWe have received a complaint from Ms Joanna Pryce that Marrigold Hotels UK Ltd has not responded to her subject access request, which she says she sent to guestcare@marrigoldhotels.co.uk on 14 October 2026.\n\nUnder UK GDPR you must respond to a subject access request within one month. Please respond to Ms Pryce within 14 days of this letter and confirm to us when you have done so, with an explanation of why the request was not dealt with in time and what you have done to prevent this happening again.\n\nYours faithfully,\nCasework Officer\nInformation Commissioner's Office")],
    tri("Regulator correspondence - overdue SAR", "Critical", "P038", "Data Protection Manager to find the October request in the mailbox, respond to Ms Pryce within 14 days (by 09/12/2026), reply to the ICO with the explanation and the fix (SAR keyword rule on all shared mailboxes).", "Same day",
        ["regulator", "SAR", "overdue", "personal data"], "The original request (14/10) was filed as a complaint and never forwarded - exactly what the data protection policy warns about. Confirm the case reference with the ICO using its published contact details before sending any personal data.")))

C.append(mail("mb-gc-04", GC, "Thank you to the housekeeping team - Leeds",
    "Guest compliments a Leeds City housekeeping supervisor for sorting out a room problem.",
    [(ext("Ellen Moss", "ellenmoss@example.net"), "2026-11-24T08:50", "Hello,\n\nI stayed at Marrigold Leeds City last week and I'll be honest, after reading some reviews I was nervous. My first room wasn't right (dusty, and the shower screen was grubby). I called down and a supervisor called Grażyna came up within ten minutes, apologised, moved me to a lovely room on the 4th floor and checked it herself in front of me. She was brilliant.\n\nPlease pass on my thanks.\n\nEllen Moss")],
    tri("Compliment", "Low", "P022", "Pass to Rachel Whitcombe to recognise Grażyna; reply to thank the guest. Note the original room issue for the Leeds recovery tracker.", "3 working days",
        ["compliment", "Leeds pattern"], "Positive, but still evidence of a room released below standard.")))

C.append(mail("mb-gc-05", GC, "I unsubscribed - why are you still emailing me?",
    "Garland member complains about receiving the winter campaign email after unsubscribing in September.",
    [(ext("Tom Ashdown", "tom.ashdown@example.co.uk"), "2026-11-26T19:30", "I unsubscribed from your marketing emails in September, and I've just received your 'Winter Garland Escapes' email and a text message. This is the second time.\n\nPlease explain how you got my mobile number for marketing when I never agreed to that, and confirm you have removed me properly this time. If this happens again I'll report it to the ICO.\n\nTom Ashdown\nGarland member GR40122093")],
    tri("Marketing consent complaint (PECR)", "High", "P030", "Garland Programme Manager to suppress the member on all channels today, confirm in writing, and check why the campaign extract included members without consent; inform the Data Protection Manager.", "1 working day",
        ["marketing consent", "PECR", "personal data"], "Links to the campaign extract that includes members without marketing consent.")))

C.append(mail("mb-gc-06", GC, "Is your grab-and-go food safe for my son?",
    "Parent of a child with a sesame allergy asks whether Marrigold grab-and-go food is safe after reading about the Glasgow incident.",
    [(ext("Rebecca Langford", "rebecca.langford@example.com"), "2026-11-29T12:17", "Hi,\n\nWe're staying at Marrigold Edinburgh Haymarket for three nights over Christmas. My son is 9 and has a severe sesame allergy. I read in the news about someone at one of your hotels in Glasgow who had a reaction to a wrap.\n\nCan you tell me if the sandwiches in your hotel shop are safe for him, and whether the restaurant can cook separately for him? I'd like to know before we travel.\n\nThanks,\nRebecca Langford")],
    tri("Allergen enquiry - pre-arrival", "Medium", "P028", "Food Safety & Allergen Manager (or Edinburgh head chef) to reply: explain labels show all 14 allergens, offer a call with the chef, note the request on the booking with consent. Do not comment on the Glasgow incident beyond the approved holding line.", "2 working days",
        ["allergen", "health data", "media-sensitive"], "Never say a product is 'safe'; describe the process and offer the chef.")))

# ================================================================ series: 60 inbound emails from the inbox_messages table
C.append({"id": "gst-inbox", "type": "series", "sql": "SELECT * FROM inbox_messages ORDER BY received",
    "template": {"type": "email", "mailbox": "{{row.mailbox}}", "subject": "{{row.subject}}",
                 "summary": "{{row.triage_category}}: {{row.subject}}",
                 "messages": [{"from": {"name": "{{row.from_name}}", "email": "{{row.from_email}}"}, "to": [{"name": "Marrigold Hotels", "email": "{{row.mailbox}}"}],
                               "date": "{{row.received}}", "body": "{{row.body}}"}],
                 "triage": {"category": "{{row.triage_category}}", "priority": "{{row.triage_priority}}", "route_to": "{{row.triage_route_to}}", "sla": "{{row.triage_sla}}",
                            "action": "{{row.triage_action}}", "flags": ["{{row.triage_flags}}"], "notes": "{{row.triage_notes}}"}}})

IM = "FROM inbox_messages"
F = [
    fact("inbox_total", "Shared mailboxes", "How many emails are in the three shared mailboxes for the triage exercise?", answer="78: 60 routine inbound messages (20 per mailbox, 23-30/11/2026) plus 18 hand-written items (6 per mailbox, 16-29/11/2026)", sources=["inbox_messages", "gst-inbox"]),
    fact("inbox_series_critical", "Shared mailboxes", "How many of the 60 series emails are Critical priority?", f"SELECT COUNT(*) {IM} WHERE triage_priority = 'Critical'", "int", sources=["inbox_messages"]),
    fact("inbox_series_high", "Shared mailboxes", "How many of the 60 series emails are High priority?", f"SELECT COUNT(*) {IM} WHERE triage_priority = 'High'", "int", sources=["inbox_messages"]),
    fact("inbox_phishing", "Shared mailboxes", "How many phishing emails are in the 60-message series?", f"SELECT COUNT(*) {IM} WHERE triage_category LIKE 'Phishing%'", "int", sources=["inbox_messages"], notes="BookNest extranet, Garland gift card and Stagelight bank details"),
    fact("inbox_to_dpm", "Shared mailboxes", "How many series emails should go to the Information Security & Data Protection Manager?", f"SELECT COUNT(*) {IM} WHERE triage_route_to = 'P038'", "int", sources=["inbox_messages"]),
    fact("inbox_guestcare_critical", "Shared mailboxes", "Which guestcare emails in the series are Critical?", f"SELECT GROUP_CONCAT(msg_id || ' ' || subject, '; ') {IM} WHERE mailbox = '{GC}' AND triage_priority = 'Critical'", sources=["inbox_messages"]),
    fact("inbox_events_high", "Shared mailboxes", "How many events mailbox series emails are High priority?", f"SELECT COUNT(*) {IM} WHERE mailbox = '{EV}' AND triage_priority = 'High'", "int", sources=["inbox_messages"]),
    fact("inbox_buried_urgent", "Shared mailboxes", "Which hand-written emails need action within the hour?", answer="The carbon monoxide alarm at Glenmorran Castle (guestcare, 28/11 23:41), the wedding balance paid to fraudulent bank details (events, 28/11) and the assistance dog refusal at Bloom Southampton (reservations, 22/11, Critical same day)", sources=["mb-gc-01", "mb-ev-02", "mb-res-04"]),
    fact("inbox_ico_deadline", "Shared mailboxes", "By when must Marrigold respond to Ms Pryce under the ICO letter?", answer="Within 14 days of the ICO letter of 25/11/2026, i.e. by 09/12/2026", sources=["mb-gc-03"]),
    fact("inbox_calloway_owed", "Shared mailboxes", "How much commission does Calloway TMC say is unpaid?", answer="£6,392.75 (August £3,412.60 and September £2,980.15)", sources=["mb-res-03"]),
]

SC = [
    {"id": "S29", "title": "Triage the events mailbox", "level": "Intermediate", "module": "Copilot in Outlook", "persona": "P025",
     "context": "Amelia Chen is covering the Group & Events Sales mailbox after a week's leave. There are more than 25 unread emails, from routine enquiries to a fraud and a press enquiry.",
     "goal": "Use Copilot to summarise and prioritise the mailbox, route each email, and spot the items that cannot wait.",
     "task_steps": ["Ask Copilot to summarise the unread emails in the events mailbox and group them by type.", "Ask which need action today and why.", "Assign a priority and owner for each (use the triage categories).", "Draft holding replies for two routine enquiries.", "Compare your triage with the trainer's key."],
     "sample_prompts": ["Summarise the unread emails in the events mailbox and group them into enquiries, changes to confirmed events, complaints, finance and suspicious.", "Which of these emails need action today? Explain why for each.", "Draft a short holding reply to the SFE invitation to tender."],
     "success_criteria": ["The wedding balance paid to new bank details is identified as suspected fraud (Critical) and linked to the fake Stagelight bank-details email.", "The press enquiry goes to Internal Communications, not answered by Sales.", "Northvale room release goes to the Director of Sales & Events with the attrition flag.", "The misdirected HR email is not forwarded."],
     "data_sources": ["gst-inbox", "mb-ev-01", "mb-ev-02", "mb-ev-04", "mb-ev-06", "inbox_messages"], "fact_ids": ["inbox_events_high", "inbox_phishing", "inbox_buried_urgent"],
     "trainer_notes": "Ground truth is in Trainer Pack/Inbox Triage Key.xlsx. Copilot summaries may miss attachments and small print; the fraud email reads as good news, which is why people miss it."},
    {"id": "S30", "title": "Build an inbox triage agent flow for the shared mailboxes", "level": "Advanced", "module": "Agent flows and automation", "persona": "P024",
     "context": "Daniel Ferreira wants new emails to Central Reservations, Events and Guest Care classified and routed automatically, with urgent and sensitive items flagged to a person straight away.",
     "goal": "Design and test a flow that categorises each email, sets priority, picks an owner and flags data protection, fraud and safety issues.",
     "task_steps": ["Agree the categories, priorities and routing rules from the trainer key and the mailbox descriptions.", "Build a flow triggered by a new email in a shared mailbox, with a Copilot prompt that returns category, priority, owner, flags and a one-line action as JSON.", "Add rules that always escalate safety, fraud, legal, regulator and card-data emails to a person.", "Run it over the 78 test emails and compare with the triage key; tune the prompt."],
     "sample_prompts": ["Classify this email for the Marrigold Guest Care mailbox. Return JSON with category, priority (Low/Medium/High/Critical), route_to, flags and action.", "Which of the test emails did the flow get wrong compared with the triage key, and why?"],
     "success_criteria": ["Carbon monoxide, fraud, ICO and solicitor's letter emails are always Critical or High and routed to a person.", "Card-number emails are flagged without the number being copied into the flow output.", "Accuracy on priority at least 85% against the key.", "Misrouted emails (Garland points in reservations, walked guest in reservations) are re-routed correctly."],
     "data_sources": ["gst-inbox", "inbox_messages", "mb-gc-01", "mb-gc-03", "mb-res-05", "tech-pci-standard", "tech-data-protection-policy"],
     "fact_ids": ["inbox_total", "inbox_series_critical", "inbox_to_dpm", "inbox_guestcare_critical"],
     "agent_instructions": "You triage inbound emails to Marrigold Hotels' shared mailboxes (reservations@, events@, guestcare@). For each email return JSON: category, priority (Low, Medium, High, Critical), route_to (a Marrigold role or team), flags (list) and a one-line action. Critical: risk to life or health (e.g. carbon monoxide, anaphylaxis), suspected fraud or payment diversion, regulator letters, legal claims, personal data breaches. Always flag: card numbers (never repeat them), health or allergy data, subject access or erasure requests, media enquiries, phishing. Route data protection items to the Information Security & Data Protection Manager, media to Internal Communications, safety to Health, Safety & Security, Garland queries to the Garland Rewards team, groups of 10+ rooms to Sales. You never reply to the sender and never decide compensation.",
     "trainer_notes": "Use the 18 hand-written emails as the hard test set: they include the buried urgent items."},
    {"id": "S31", "title": "Find what's urgent in Guest Care", "level": "Foundation", "module": "Copilot in Outlook", "persona": "P029",
     "context": "Zoe Adeyemi opens the Guest Care mailbox on Monday 30 November to find the weekend's emails.",
     "goal": "Use Copilot to find the emails that need action first, and understand why some must go to specialists.",
     "task_steps": ["Ask Copilot to list emails received since Friday with a one-line summary.", "Ask which involve safety, legal claims, regulators or personal data.", "Decide who each should go to."],
     "sample_prompts": ["List the emails in the Guest Care mailbox received since Friday with a one-line summary each.", "Which of these involve health and safety, legal claims, a regulator or personal data? Who should handle each?"],
     "success_criteria": ["Carbon monoxide email identified as the first priority.", "ICO letter and solicitor's letter routed to the right specialists.", "Invoice sent to the wrong guest (Dublin) recognised as a possible personal data breach with a 72-hour clock."],
     "data_sources": ["gst-inbox", "mb-gc-01", "mb-gc-03", "inbox_messages"], "fact_ids": ["inbox_guestcare_critical", "inbox_buried_urgent", "tech_breach_deadline"]},
]

save("inbox", C, F, SC)
