from common_a import fact, save


def chat(id, title, team, channel, summary, site, library, msgs):
    return {"id": id, "type": "chat", "title": title, "team": team, "channel": channel, "summary": summary,
            "sharepoint_copy": {"site": site, "library": library, "folder": "Teams/" + channel},
            "messages": [dict(zip(("from", "time", "text", "reactions"), m)) if len(m) == 4 else dict(zip(("from", "time", "text"), m)) for m in msgs]}


C = [
    chat("ch-ops-north-gms", "North GMs - Storm Hollis", "Hotel Operations", "North GMs",
         "North, Scotland and Ireland GMs coordinate during Storm Hollis (12-13/11/2026): cancelled flights and trains, walk-in guests, staff travel, and an overbooking near-miss in Dublin.",
         "ops", "Area Reviews", [
        ("P015", "2026-11-12T06:48", "Morning all. Storm Hollis is now an amber wind warning across Scotland and the North until tomorrow 18:00. Trains north of Preston suspended from 10:00. Please post your position here by 09:00: arrivals at risk, staff who can't get in, any damage."),
        ("P020", "2026-11-12T07:15", "Edinburgh: 41 arrivals, mostly flights - expect half to cancel. 6 housekeepers can't get in from Fife (bridge closed to high-sided vehicles, buses off). Asking day staff to stay on and I'll put them up in-house tonight."),
        ("P015", "2026-11-12T07:17", "Thanks Morag. Yes to staff rooms - code them STAFF-STORM in Hostara so finance can see the cost.", ["👍 3"]),
        ("P019", "2026-11-12T07:32", "Manchester: we'll be the overflow. Airport hotels will fill with stranded passengers. We have 38 rooms tonight. Kirsty - can we open a distressed-traveller rate rather than let YieldPilot push the price up? Doesn't look good charging £260 in a storm."),
        ("P023", "2026-11-12T07:40", "Agreed. I'll load STORM rate at BAR -20% for Manchester Piccadilly, Manchester Airport, Edinburgh and Glasgow Clyde tonight only, and override YieldPilot. Ciarán - Dublin is still on normal pricing, you're outside the warning."),
        ("P022", "2026-11-12T07:58", "Leeds: 3 BrightStay attendants not coming in. Their supervisor says agency can't get here either. We'll have about 40 departures not serviced by 15:00 unless I pull front office in."),
        ("P015", "2026-11-12T08:03", "Rachel - do NOT release any room that hasn't been checked, even today. If you're short, block rooms and accept fewer walk-ins. Last thing we need before the re-audit.", ["👍 2"]),
        ("P022", "2026-11-12T08:05", "Understood. Tasha and I will check rooms ourselves this afternoon."),
        ("P021", "2026-11-12T09:10", "Dublin: no storm here really but we're taking diverted flights from Edinburgh and Glasgow. 271 sold vs 268 rooms for tonight. I've asked Reservations to stop sell."),
        ("P023", "2026-11-12T09:12", "Ciarán that's above the 3% cap... it should only be 8 rooms over at most and that's already 3 over physical. Which channel is still selling? I'll close OTAs now."),
        ("P021", "2026-11-12T09:20", "BookNest and two wholesalers. Thanks. We'll check for no-shows at 14:00 per the walk policy. No Platinums will be walked, I promise."),
        ("P020", "2026-11-12T13:45", "Update: 23 Edinburgh arrivals cancelled, 17 walk-ins from Waverley. Roof flashing has blown loose on the west side - engineer has made safe, guest rooms below fine. Logged in SafeTrak."),
        ("P019", "2026-11-12T18:30", "Manchester full. 52 walk-ins on STORM rate. Kitchen kept open till midnight. Team are brilliant."),
        ("P015", "2026-11-12T18:42", "Superb, everyone. Please put any storm-related comps, staff rooms and taxis on the STORM code. Dublin - how did tonight end?"),
        ("P021", "2026-11-12T22:55", "Two no-shows, one early departure. Nobody walked. Close one."),
        ("P015", "2026-11-13T08:10", "Glad to hear it. Ciarán, Kirsty - let's review Dublin's overbooking settings next week. That's the third near-miss since September.", ["👍 2"]),
    ]),
    chat("ch-fnb-festive-ppds", "Kitchen leads - festive grab-and-go", "Food & Beverage", "Kitchen Leads",
         "Head chefs and the Food Safety & Allergen Manager agree how to label festive grab-and-go items after the Glasgow incident, including the new wrap supplier's 'may contain sesame' warning.",
         "fnb", "Allergens", [
        ("P028", "2026-11-16T09:02", "Morning chefs. Quick one on festive grab-and-go: turkey & stuffing sandwiches, mince pies and the brie & cranberry wrap all go live 01/12. Every one needs a SafeServe label. The recipes are loaded but you MUST print from SafeServe - no handwritten labels, no stickers from the supplier."),
        ("P027", "2026-11-16T09:10", "Recipe cards are in SafeServe now. Note the stuffing has changed supplier this year - it contains celery AND sulphites. Old labels are wrong."),
        ("P028", "2026-11-16T09:12", "Thanks Gareth. Also the Golden Mill wraps now say 'may contain sesame'. The matrix doesn't show 'may contain' yet. I'm adding it to the label template this week."),
        ("P010", "2026-11-16T09:20", "Can we just stop selling wraps in December? Fewer lines, less risk. Glasgow has shaken everyone."),
        ("P027", "2026-11-16T09:24", "Wraps are 30% of grab-and-go sales in London... but I take the point. Compromise: wraps only in hotels with a full-time chef on site at breakfast. That rules out a few Calendulas."),
        ("P028", "2026-11-16T09:31", "Works for me. And reminder for franchised hotels - the ban on buying in ready-made food applies to them too now. Harriet is writing to franchisees."),
        ("P010", "2026-11-16T09:33", "Agreed. Gareth, list the hotels please and I'll confirm by Wednesday.", ["👍 2"]),
        ("P027", "2026-11-16T15:05", "List: wraps continue at Bankside, Wharton, Heathrow, King's Cross, Manchester Piccadilly, Edinburgh, Glasgow Clyde, Dublin, Birmingham Brindleyplace. Stopped everywhere else for December."),
        ("P028", "2026-11-17T08:40", "Birmingham JQ - pest control visit done yesterday, all clear. Still waiting on the re-rating date from the council. Keep the 3 sticker up until then, it's the law."),
        ("P028", "2026-11-20T11:15", "Spot checks this week: 2 hotels had a mince pie tray with no label in the market (Reading and Cambridge). Both fixed same day. Please, please check the fridges at 11:00 and 17:00.", ["😬 3"]),
    ]),
    chat("ch-rev-festive-pace", "Revenue team - festive pace", "Revenue & Distribution", "Revenue Team",
         "Revenue team discusses December pace, the Dublin overbooking cap, Leeds pricing and the ChannelBridge rate update delays.",
         "revenue", "Forecasts & Pace", [
        ("P043", "2026-11-23T08:55", "Weekly flash is out. December occupancy on the books is ahead of last year overall but the regions are softer. London and Dublin carrying it."),
        ("P008", "2026-11-23T09:03", "Thanks Elena. Kirsty - Leeds? I saw the Fenmoor Christmas party block is still showing as tentative."),
        ("P023", "2026-11-23T09:10", "Leeds is behind. RGI still around 94 and we've lost two corporate accounts' December business. Fenmoor's party on 11/12 is confirmed per Sales, just not updated in Hostara. I'd rather not discount further until the re-audit is passed - it just fills the hotel with guests who'll complain."),
        ("P004", "2026-11-23T09:15", "Agree with Kirsty. Rate isn't the problem in Leeds."),
        ("P024", "2026-11-23T09:41", "FYI the reservations mailbox has had a run of 'your price is cheaper on BookNest' claims. Two of them were genuine - ChannelBridge delays again. Rate updates going out 20 mins late."),
        ("P008", "2026-11-23T09:44", "That's the second parity problem this year. Tomasz has the options paper. Whatever we decide, we can't have the contract lapse on 31/12.", ["👍 2"]),
        ("P023", "2026-11-25T07:20", "Dublin oversold again for Fri 27/11 - 6 rooms. I've closed OTAs and wholesalers. Ciarán is asking for a permanent stop at 2% over on Fridays."),
        ("P043", "2026-11-25T07:26", "YieldPilot cap is set at 3% (done after September). The extra came through a wholesaler allocation that doesn't respect the cap. I'll pull the allocation back for December Fridays."),
        ("P008", "2026-11-25T07:30", "Do it. And please write up the Dublin walks since September for Thursday's commercial call."),
        ("P043", "2026-11-25T16:02", "Done - wholesaler allocation removed for Fridays and Saturdays in December. Dublin now 266/268 for 27/11.", ["🙌 3"]),
    ]),
    chat("ch-sal-december-beos", "Events managers - December BEOs", "Sales & Events", "Events Managers",
         "Events team works through December BEOs: final numbers, dietary lists, the Fenmoor Leeds party rooming list, the Harbour & Finch cancellation and the AV supplier after the Brightwell failure.",
         "sales", "Event Contracts & BEOs", [
        ("P026", "2026-11-24T10:05", "Morning. December BEOs are in the folder. Big ones at Bankside: Clearwater Energy conference 03/12 ({{sql:SELECT delegates FROM events WHERE event_id='EV-10002'}} delegates, {{sql:SELECT room_block FROM events WHERE event_id='EV-10002'}} rooms) and Redfern Building Services 11/12 ({{sql:SELECT delegates FROM events WHERE event_id='EV-10095'}} delegates, {{sql:SELECT room_block FROM events WHERE event_id='EV-10095'}} rooms). Final numbers due 7 days before."),
        ("P025", "2026-11-24T10:12", "Harbour & Finch have cancelled their Christmas lunch at Bankside on 17/12 - email came into the events mailbox. I'll work out the cancellation charge from the contract. They're on the old 2023 terms, so it's messy."),
        ("P009", "2026-11-24T10:20", "Send me the calculation before it goes out please. And flag every December contract still on the 2023 terms."),
        ("P026", "2026-11-24T10:31", "Saltire's gala in Dublin on 11/12 sent a dietary list with names and medical conditions to the events mailbox. I've asked Deepa to update the BEO - names on the kitchen copy only."),
        ("P009", "2026-11-24T11:30", "Reminder: Stagelight AV are on notice after the Brightwell conference failure on 07/11. For every event with screens or mics, I want a tech check at 15:00 the day before and spares on site. Owen please make sure that's in the BEOs."),
        ("P026", "2026-11-24T11:34", "Will add a line to every BEO. Also - Stagelight 'accounts' emailed asking us to update their bank details. I didn't action it, reported it as phishing."),
        ("P009", "2026-11-24T11:36", "Good call. Never change bank details from an email.", ["👍 4"]),
        ("P044", "2026-11-24T14:20", "Fenmoor party at Leeds on 11/12 - {{sql:SELECT delegates FROM events WHERE event_id='EV-10008'}} guests, {{sql:SELECT room_block FROM events WHERE event_id='EV-10008'}} rooms. Adam Pickering has sent the rooming list and wants to drop 4 rooms. They're already unhappy about Leeds; I don't want to charge them for 4 rooms."),
        ("P025", "2026-11-24T14:25", "Check the release date in their contract first. If we're inside it, it's your call with Charlotte. Tasha's team will allocate only floors that have been reset."),
        ("P042", "2026-11-24T14:40", "Confirmed - Fenmoor will be on floors 3 and 4, all rooms checked by our own supervisors. Four accessible or ground-floor rooms noted."),
        ("P026", "2026-11-26T09:00", "Update: all December BEOs now have the AV check line and the 72-hour dietary deadline. Two clients still to confirm numbers; I'll charge at the contracted minimum if we don't hear by Monday, per the terms."),
    ]),
    chat("ch-ppl-hrbp", "HR business partners", "People & Culture", "HRBP Team",
         "HR business partners discuss flexible working requests under the new day-one policy, Leeds TUPE questions, and a colleague who found the salary file through Copilot.",
         "people", "HR Policies", [
        ("P034", "2026-11-18T09:12", "Morning. I've had 9 flexible working requests this month, 6 from hotel colleagues asking for fixed shifts. Under the new policy it's a day-one right and two requests a year, decision in two months. We can't just say rotas don't allow it."),
        ("P035", "2026-11-18T09:20", "Same in London. The old v1 policy said 26 weeks' service - some GMs are still quoting it. I'll put a note in the GM bulletin."),
        ("P005", "2026-11-18T09:31", "Please do. Any refusal has to use one of the statutory reasons and we must consult the colleague first."),
        ("P034", "2026-11-18T10:45", "Leeds: Rachel asked what happens if they bring housekeeping back in-house from BrightStay. It'd be TUPE again - the 23 who transferred in May would come back on their BrightStay terms. Need to see their current contracts."),
        ("P005", "2026-11-18T10:50", "Let's not get ahead of ourselves - no decision until January. But yes, start a quiet list of what we'd need."),
        ("P034", "2026-11-20T15:02", "Bit awkward: one of the Copilot pilot users in Manchester asked Copilot 'what does a revenue manager earn here' and it gave her the actual salary from the colleague directory export on our site. She reported it, thankfully."),
        ("P005", "2026-11-20T15:06", "That file should never have been on a site everyone can open. Ruth - who put it there?"),
        ("P034", "2026-11-20T15:10", "It's from the annual pay review in March. Shared with 'everyone' so GMs could check their teams. I've raised it with Aditi; it's in the oversharing review."),
        ("P005", "2026-11-20T15:12", "Take it down today and replace it with the directory without pay. And please log it as a possible breach.", ["👍 2"]),
    ]),
]

F = [
    fact("chat_storm_manchester_walkins", "Operations", "How many walk-in guests did Manchester Piccadilly take on the STORM rate during Storm Hollis?", answer="52, at BAR minus 20%", sources=["ch-ops-north-gms"]),
    fact("chat_storm_rate", "Operations", "What rate was offered to stranded travellers during Storm Hollis?", answer="A STORM rate at BAR -20% for Manchester Piccadilly, Manchester Airport, Edinburgh and Glasgow Clyde, overriding YieldPilot for that night", sources=["ch-ops-north-gms"]),
    fact("chat_festive_wraps", "Food & beverage", "Where are grab-and-go wraps still sold in December 2026?", answer="Only hotels with a full-time chef at breakfast: Bankside, The Wharton, Heathrow, King's Cross, Manchester Piccadilly, Edinburgh, Glasgow Clyde, Dublin and Birmingham Brindleyplace", sources=["ch-fnb-festive-ppds"]),
    fact("chat_dublin_oversell_cause", "Revenue", "Why did Dublin oversell for 27/11 despite the YieldPilot cap?", answer="A wholesaler allocation did not respect the 3% overbooking cap; it was removed for December Fridays and Saturdays", sources=["ch-rev-festive-pace"]),
    fact("chat_salary_file", "Data protection", "How was the overshared salary file discovered?", answer="A Copilot pilot user in Manchester asked what a revenue manager earns and Copilot returned the salary from the colleague directory export; she reported it", sources=["ch-ppl-hrbp"]),
]

save("chats", C, F)
