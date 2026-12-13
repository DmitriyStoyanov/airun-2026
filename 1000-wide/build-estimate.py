import sys
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
OUT = sys.argv[1]
wb = Workbook()
bold = Font(bold=True); hdr = PatternFill("solid", fgColor="D9E1F2"); inp = PatternFill("solid", fgColor="FFF2CC")
wrap = Alignment(wrap_text=True, vertical="top"); s = Side(style="thin", color="999999"); box = Border(left=s, right=s, top=s, bottom=s)
def head(ws, r, vals):
    for j, t in enumerate(vals):
        c = ws.cell(row=r, column=1+j, value=t); c.font = bold; c.fill = hdr; c.border = box; c.alignment = wrap
def widths(ws, w):
    for k, x in enumerate(w): ws.column_dimensions[chr(65+k)].width = x

# ---- staffing (Balanced, from 03-staffing.xlsx / build-staffing.py) ----
ROWS = [("Delivery manager","Senior","On",[1,1,1,1,1,1,.25,0]),("Tech lead","Senior","On",[1,1,1,1,1,1,.25,0]),
 ("Business analyst","Middle","Near",[1,1,.5,.5,.5,.5,.25,0]),("Data analyst / engineer","Middle","Near",[1,.5,.5,1,1,1,.25,0]),
 ("Backend engineer (rules, messaging)","Senior","Near",[1,1,1,.5,.5,.5,.25,0]),("Backend engineer (rules, messaging)","Middle","Off",[0,1.5,1.5,.5,.5,.5,.25,0]),
 ("Integration engineer","Senior","Near",[1,1,.5,.25,.25,.25,0,0]),("QA engineer","Middle","Off",[0,.5,1,.5,.5,.5,.25,0]),
 ("DevOps engineer","Middle","Near",[.5,.5,.5,.25,.25,.5,.25,0]),("Privacy and compliance advisor","Senior","On",[.25,.25,.25,0,0,0,0,0]),
 ("N&N store-task adapter engineers [A]","Middle","Sub-vendor",[0,2,1.5,.25,.25,0,0,0])]
RAMP = [.3,.6,1,1]
def phases(v): return [v[0], v[1]+.5*v[2], .5*v[2]+v[3]+v[4]+.5*v[5], .5*v[5]+v[6]+v[7]]
def ramploss(v):
    seen = 0; loss = 0
    for x in v:
        if x > 0: seen += 1; loss += x*(1-RAMP[min(seen,4)-1])
    return loss

# ---- Sheet 1: Diagnosis ----
ws = wb.active; ws.title = "1 Diagnosis"
ws["A1"] = "Diagnosis of the provided draft (10.W.5.draft.md): four planted defects. DRAFT, [A] = my assumption"; ws["A1"].font = bold
head(ws, 3, ["#", "Defect in the draft", "Why it fails", "Fix in this workbook"])
D = [(1,"'Margin & contingency: 25% of the impacted base (covers both our profit and any risk that materialises)'","One combined line lies about both. Negotiation cuts 'the 25%' and nobody knows whether profit or risk reserve went. Delivery breaks whichever way it is cut.","Two lines, two percentages: Contingency sized from the risk register (sheet 4), Margin as its own input (sheet 2)."),
 (2,"Risk 1 'Legacy-support contract expires before cutover', L4 x I5 = 20, mitigation '—'","The highest-scored risk in the draft has no mitigation. An unmitigated risk is a complaint, not a plan; it is a deal-breaker or it needs an owner and an action.","In my register every row has an active mitigation and an owner role (sheet 4). The draft's risk is a manufacturing-case risk, so it is not copied; the same rule is applied to MRG's own risks."),
 (3,"Assumption 'The team will be productive.'","Cannot be falsified, so it protects nothing. (The other two assumptions name a condition but no date or consequence if they fail.)","Every assumption has a number or a named condition, a test, an owner and what happens if it fails (sheet 5)."),
 (4,"'Commercial recommendation: Time & Materials'","The draft's own RFP note says the buyer prefers fixed price and the 12-month timeline is hard. T&M puts all the overrun on the buyer, so it fights the constraint. 'Flexibility for us' is not a reason a buyer accepts.","Hybrid: T&M with a cap for discovery, fixed price for the rest set at the discovery exit (sheet 6). It matches RFP section 4 'Commercial' for MRG.")]
for i, r in enumerate(D):
    for j, v in enumerate(r): c = ws.cell(row=4+i, column=1+j, value=v); c.alignment = wrap; c.border = box
ws["A9"] = "Not a defect, but noted: the draft's own note says its FTE-months are 'illustrative'. I did not reconcile my numbers to the draft; I rebuilt the estimate on MRG's Balanced staffing variant (03-staffing.xlsx), as the kata allows."; ws["A9"].alignment = wrap
ws.merge_cells("A9:D9"); ws.row_dimensions[9].height = 45; widths(ws, [5, 45, 55, 60])
for r in range(4, 8): ws.row_dimensions[r].height = 95

# ---- Sheet 3: Effort (build before Estimate so refs are known) ----
we = wb.create_sheet("3 Effort")
we["A1"] = "Effort by role x phase, FTE-months. Source: Balanced variant of 03-staffing.xlsx (45.5 FTE-months allocated). Yellow = input [A]"; we["A1"].font = bold
we["A2"] = "Month to phase mapping (my rule, 4.33 weeks/month): P0 = M1; P1 = M2 + half M3; P2 = half M3 + M4 + M5 + half M6; P3 = half M6 + M7 + M8. Ramp loss = allocated x (1 - ramp) by month since the role joined, ramp 30/60/100/100%."
we["A2"].alignment = wrap; we.merge_cells("A2:N2"); we.row_dimensions[2].height = 45
head(we, 4, ["Role", "Level", "Shore", "P0", "P1", "P2", "P3", "Total FTE-m", "Rate $/FTE-m", "Labour cost $", "Ramp loss FTE-m", "Ramp cost $", "P0 cost $", "P1-P3 cost $"])
f = 5
for i, (role, lvl, sh, v) in enumerate(ROWS):
    r = f+i; p = phases(v)
    we.cell(row=r, column=1, value=role); we.cell(row=r, column=2, value=lvl); we.cell(row=r, column=3, value=sh)
    for k, x in enumerate(p): c = we.cell(row=r, column=4+k, value=round(x, 4)); c.fill = inp; c.number_format = "0.00"
    we.cell(row=r, column=8, value=f"=SUM(D{r}:G{r})").number_format = "0.00"
    we.cell(row=r, column=9, value=f'=VLOOKUP(B{r}&"|"&C{r},$A$21:$B$25,2,FALSE)').number_format = "#,##0"
    we.cell(row=r, column=10, value=f"=H{r}*I{r}").number_format = "#,##0"
    c = we.cell(row=r, column=11, value=round(ramploss(v), 4)); c.fill = inp; c.number_format = "0.00"
    we.cell(row=r, column=12, value=f"=K{r}*I{r}").number_format = "#,##0"
    we.cell(row=r, column=13, value=f"=D{r}*I{r}").number_format = "#,##0"
    we.cell(row=r, column=14, value=f"=J{r}-M{r}").number_format = "#,##0"
l = f+len(ROWS)-1; T = l+1
we.cell(row=T, column=1, value="Total").font = bold
for col in "DEFGHJKLMN":
    c = we[f"{col}{T}"]; c.value = f"=SUM({col}{f}:{col}{l})"; c.font = bold; c.number_format = "0.00" if col in "DEFGHK" else "#,##0"
we["A19"] = "Rate table, $ per FTE-month. PLACEHOLDERS: no EPAM rate card was available (kata fallback says 'standard EU rates', none given). Replace before use."; we["A19"].font = bold
head(we, 20, ["Key (level|shore)", "$ / FTE-month"])
for i, (k, x) in enumerate([("Senior|On", 18000), ("Senior|Near", 13000), ("Middle|Near", 10000), ("Middle|Off", 6500), ("Middle|Sub-vendor", 9000)]):
    we.cell(row=21+i, column=1, value=k); c = we.cell(row=21+i, column=2, value=x); c.fill = inp; c.number_format = "#,##0"
widths(we, [38, 9, 11, 7, 7, 7, 7, 11, 12, 13, 12, 11, 11, 13])

# ---- Sheet 4: Risks ----
wr = wb.create_sheet("4 Risks")
wr["A1"] = "Risk register and contingency. Every row has an active mitigation. Scores and exposures are my estimates [A]"; wr["A1"].font = bold
wr["A2"] = "Probability from residual likelihood (after mitigation): L1 10% / L2 20% / L3 40% / L4 60% / L5 80% [A: my mapping]. Exposure = FTE-months of extra effort if the risk fires. Contingency = sum of probability x exposure, priced at the blended labour rate."
wr["A2"].alignment = wrap; wr.merge_cells("A2:K2"); wr.row_dimensions[2].height = 40
head(wr, 4, ["#", "Risk (source)", "L", "I", "L x I", "Active mitigation", "Owner (role)", "Residual L", "Prob.", "Exposure FTE-m", "Expected FTE-m"])
RK = [("R1","No usable store channel for the confirm-or-hold task, or SAP sync too slow for a rules check (01-qualification R1)",4,4,"Week-1 spike, one store, one task path, capped at 5 days, results only; fallback to customer messaging only (UC6) if it fails; decided at P0 exit","EPAM tech lead",3,3.0),
 ("R2","Fixed price on under-defined scope, overrun eats margin (01-qualification R2)",3,4,"Fixed price only after the signed P0 baseline; assumption register (sheet 5); change-request clause; separate contingency line","EPAM delivery manager",2,4.0),
 ("R3","N&N adapter late or below quality (02-solution section 3)",3,4,"Gate with named acceptor (EPAM tech lead), no silence = acceptance, 15% retention to P2 day 90, fallback to messaging only","EPAM tech lead",2,3.0),
 ("R4","Privacy & Legal basis for customer messages arrives late (02-solution assumption 4)",3,3,"Request filed in P0 week 1; P1 entry is gated on the answer; delay beyond 5 working days is client delay (day-for-day)","EPAM delivery manager",2,1.5),
 ("R5","MRG does not free the 3 named people at 20% (02-review concern 3, not yet in 02-solution)",3,3,"Names due by P0 exit; late = P1 moves day-for-day and is not an EPAM delay; written into the contract","MRG product lead + EPAM delivery manager",2,2.0)]
for i, (rid, txt, L, I, mit, own, rl, ex) in enumerate(RK):
    r = 5+i
    for j, v in enumerate([rid, txt, L, I, f"=C{r}*D{r}", mit, own]): c = wr.cell(row=r, column=1+j, value=v); c.alignment = wrap; c.border = box
    c = wr.cell(row=r, column=8, value=rl); c.fill = inp
    wr.cell(row=r, column=9, value=f"=CHOOSE(H{r},0.1,0.2,0.4,0.6,0.8)").number_format = "0%"
    c = wr.cell(row=r, column=10, value=ex); c.fill = inp
    wr.cell(row=r, column=11, value=f"=I{r}*J{r}").number_format = "0.00"
    wr.row_dimensions[r].height = 75
wr["J10"] = "Contingency FTE-m"; wr["J10"].font = bold
wr["K10"] = "=SUM(K5:K9)"; wr["K10"].number_format = "0.00"; wr["K10"].font = bold
wr["A12"] = "Risks R1 and R2 are the qualification memo's; R3 is the N&N gate. R3 of the memo (criterion 4 / references) is a bid-eligibility risk, not a delivery cost, so it is not priced here. Concerns 1 and 3 of 02-review.md are NOT yet applied to 02-solution.md; R5 and R4 assume they will be."
wr["A12"].alignment = wrap; wr.merge_cells("A12:K12"); wr.row_dimensions[12].height = 45
widths(wr, [5, 48, 5, 5, 6, 55, 22, 9, 7, 11, 11])

# ---- Sheet 5: Assumptions ----
wa = wb.create_sheet("5 Assumptions")
wa["A1"] = "Assumption register. Each is bounded by a number or a named condition, with a test and a consequence [A]"; wa["A1"].font = bold
head(wa, 3, ["#", "Assumption (falsifiable)", "Test / evidence", "Owner (role)", "If it fails"])
AS = [("A1","At least 60% of counter cancellations in the 12-month Snowflake data are stock-driven","P0 baseline report signed by Head of Retail Ops","MRG Retail Ops","Stop and re-scope with MRG; P1-P3 fixed price is not issued"),
 ("A2","At least 14 of 20 pilot stores can receive and answer the store task on a device they already have","P0 spike (capped at 5 days) + P1 staging demo","EPAM tech lead","Pilot starts with messaging only in the remaining stores; change request if MRG wants the task path"),
 ("A3","SAP stock sync delay at pilot stores is 15 minutes or less","P0 spike, measured on one store","MRG Lead Architect","Rules check not offered as a recovery trigger; re-plan at P0 exit"),
 ("A4","Privacy & Legal answers the messaging legal-basis question within 10 working days of the request","Request date vs answer date","MRG Privacy & Legal","First 5 working days of delay absorbed by EPAM (priced on sheet 2); every day after is billed day-for-day"),
 ("A5","MRG names 3 people (product lead, Retail Ops contact, architect) at 20% or more of their time through P2, by P0 exit","Names in the P0 exit note; timesheet check monthly","MRG sponsor","P1 moves day-for-day; not an EPAM delay"),
 ("A6","From sprint 3 the team completes at least 80% of planned story points (ramp 30/60/100% is the plan)","Sprint report","EPAM tech lead","Two sprints below 80%: review staffing, then change request or scope cut; not absorbed silently"),
 ("A7","The pilot needs only the Phase 1 SAP read feed, not Phase 2 cross-channel inventory","Architecture note at P0 exit","MRG Lead Architect","Phase 2 data is a priced change request; P1 exit does not move without a signed change")]
for i, r in enumerate(AS):
    for j, v in enumerate(r): c = wa.cell(row=4+i, column=1+j, value=v); c.alignment = wrap; c.border = box
    wa.row_dimensions[4+i].height = 60
widths(wa, [5, 55, 38, 22, 55])

# ---- Sheet 2: Estimate ----
wx = wb.create_sheet("2 Estimate", 1)
wx["A1"] = "Estimate: MRG click & collect pickup-failure recovery pilot (Case A). Balanced variant. DRAFT; yellow = input [A]"; wx["A1"].font = bold
head(wx, 3, ["Line", "FTE-months", "Cost $", "Note"])
E = [
 ("1 Productive effort (labour minus ramp loss)", "='3 Effort'!H16-'3 Effort'!K16", "='3 Effort'!J16-'3 Effort'!L16", "Role x phase from sheet 3; rates are placeholders"),
 ("2 Impact: ramp-up (paid, not yet productive)", "='3 Effort'!K16", "='3 Effort'!L16", "Ramp 30/60/100%; lines 1+2 = the 45.5 FTE-months of 03-staffing.xlsx"),
 ("3 Impact: dependency wait (EPAM-absorbed part)", "=B21/21.65*B22", "=B3*0+B21/21.65*B22*'3 Effort'!B21", "First 5 working days of client delay, 4 senior seats idle at the Senior|On rate; beyond that billed day-for-day (A4)"),
 ("4 Impact: outsourced-capability coordination (N&N)", "=B23*'3 Effort'!H15", "=B4*0+B23*'3 Effort'!H15*'3 Effort'!B21", "Gate reviews and PR review by tech lead and DM, 15% of N&N effort, priced at Senior|On, on top of the allocation"),
 ("5 AI inference", 0, 0, "Zero by design: rules-first, no AI in the base scope (02-solution section 1). Not borrowed from M800 cart-api figures. AI only through a change request, then source from gateway logs"),
 ("6 Subtotal cost", "=SUM(B4:B8)", "=SUM(C4:C8)", ""),
 ("7 Contingency (from risk register, sheet 4)", "='4 Risks'!K10", "=B10*('3 Effort'!J16/'3 Effort'!H16)", "Expected value at residual risk, priced at the blended labour rate"),
 ("8 Cost + contingency", "=B9+B10", "=C9+C10", ""),
 ("9 Margin (separate line, input %)", "", "=C11*B24", "Margin is its own percentage; it is not a buffer"),
 ("10 PRICE (indicative)", "", "=C11+C12", "To be re-quoted at P0 exit once the baseline is signed"),
]
for i, (a, b, c_, d) in enumerate(E):
    r = 4+i
    wx.cell(row=r, column=1, value=a); x = wx.cell(row=r, column=2, value=b); x.number_format = "0.00"
    y = wx.cell(row=r, column=3, value=c_); y.number_format = "#,##0"; wx.cell(row=r, column=4, value=d).alignment = wrap
    if a.startswith(("6", "8", "10")): 
        for q in range(1, 4): wx.cell(row=r, column=q).font = bold
wx["C6"] = "=B6*'3 Effort'!B21"; wx["C6"].number_format = "#,##0"
wx["C7"] = "=B7*'3 Effort'!B21"; wx["C7"].number_format = "#,##0"
wx["A20"] = "Inputs"; wx["A20"].font = bold
IN = [(21, "Dependency wait absorbed, working days", 5, "0"), (22, "Idle senior seats during that wait", 4, "0"), (23, "Coordination overhead on N&N effort", 0.15, "0%"), (24, "Margin % of cost + contingency [A: no EPAM policy used]", 0.15, "0%")]
for r, t, v, nf in IN:
    wx.cell(row=r, column=1, value=t); c = wx.cell(row=r, column=2, value=v); c.fill = inp; c.number_format = nf
# fix rows 6,7 (lines 3,4) to use inputs cleanly
wx["B6"] = "=B21/21.65*B22"; wx["B7"] = "=B23*'3 Effort'!H15"
wx["A26"] = "Checks"; wx["A26"].font = bold
CK = [(27, "Contingency as % of cost", "=C10/C9", "0.0%"), (28, "Rule of thumb in the kata", "15-20% (not a standard)", None), (29, "Margin as % of price", "=C12/C13", "0.0%"),
      (30, "Price vs $1.0M ceiling [A, from 100 brief], headroom $", "=1000000-C13", "#,##0"), (31, "Lines 1+2 vs 03-staffing.xlsx Balanced (45.5)", "=B4+B5", "0.00")]
for r, t, v, nf in CK:
    wx.cell(row=r, column=1, value=t); c = wx.cell(row=r, column=2, value=v)
    if nf: c.number_format = nf
wx["A33"] = "Sheet 3 row 16 is the total row; rates in sheet 3 are placeholders, so every dollar figure here is a structure demo, not a quote."; wx["A33"].alignment = wrap
wx.merge_cells("A33:D33"); wx.row_dimensions[33].height = 30
widths(wx, [52, 14, 14, 70])
for r in range(4, 14): wx.row_dimensions[r].height = 32; wx.cell(row=r, column=1).alignment = wrap

# ---- Sheet 6: Commercial ----
wc = wb.create_sheet("6 Commercial")
wc["A1"] = "Commercial model. RFP constraint (00-rfp.md section 4): fixed price for the pilot preferred, T&M accepted for discovery [A, my RFP]"; wc["A1"].font = bold
head(wc, 3, ["Model", "Risk fit", "Cash-flow fit", "Buyer fit", "Verdict"])
CM = [("T&M", "Poor for EPAM's margin story, good for scope uncertainty. Buyer carries all overrun.", "Smooth monthly invoices", "Fights the stated fixed-price preference", "No"),
      ("Fixed price now", "Worst: price set before the baseline, before store channel and sync are known (qualification R1, R2)", "Milestone-heavy, retention to day 90", "Matches the preference on paper", "No: this is the deal-breaker if tied to the 70% target"),
      ("Hybrid: T&M with cap for P0, fixed for P1-P3 set at P0 exit  <-- RECOMMENDED", "Unknowns are priced as time, knowns as a fixed scope; contingency sized from the register", "P0 monthly, then milestones; N&N retention to P2 day 90", "Respects 'fixed price for the pilot'; discovery on T&M is accepted in the RFP", "Yes")]
for i, r in enumerate(CM):
    for j, v in enumerate(r): c = wc.cell(row=4+i, column=1+j, value=v); c.alignment = wrap; c.border = box
    wc.row_dimensions[4+i].height = 75
wc["A8"] = "Recommendation (one line)"; wc["A8"].font = bold
wc["A9"] = "Hybrid: P0 on T&M with a cap, P1-P3 at a fixed price issued after the signed baseline; the 70% target is a measured goal reviewed at day 90, never a payment condition. MRG carries the discovery and client-delay risk (T&M, day-for-day slips, Phase 2 change requests); EPAM carries delivery-effort risk inside the fixed price and its contingency."
wc["A9"].alignment = wrap; wc.merge_cells("A9:E9"); wc.row_dimensions[9].height = 60
wc["A11"] = "Indicative split (placeholder rates)"; wc["A11"].font = bold
wc["A12"] = "P0 T&M cap = P0 labour x (1 + margin)"; wc["B12"] = "='3 Effort'!M16*(1+'2 Estimate'!B24)"
wc["A13"] = "P1-P3 fixed price (indicative) = total price - P0 cap"; wc["B13"] = "='2 Estimate'!C13-B12"
wc["A14"] = "Contingency inside the fixed part (not billed separately)"; wc["B14"] = "='2 Estimate'!C10*(1+'2 Estimate'!B24)"
for r in (12, 13, 14): wc[f"B{r}"].number_format = "#,##0"
wc["A16"] = "Decision-framing matrix is optional step 7 of the kata; the circled row is the Hybrid row. No fixed-price offer is valid before A1 passes (baseline stock-driven share at least 60%)."
wc["A16"].alignment = wrap; wc.merge_cells("A16:E16"); wc.row_dimensions[16].height = 35
widths(wc, [48, 45, 30, 40, 36])

# ---- Sheet 7: Open ----
wo = wb.create_sheet("7 Open")
txt = ["All rates are placeholders: no EPAM rate card, so every $ figure shows structure, not a quote. Replace the yellow rates on sheet 3.",
 "Margin 15% is mine; EPAM's Fix Bid Deal Review margin policy was not used.",
 "FTE-months come from my own K 10.W.4 Balanced variant (also all assumptions: levels, shore mix, N&N).",
 "Risk likelihood, the L-to-probability mapping and the exposures are my estimates; contingency is expected value, so it may sit below the 15-20% rule of thumb. Decide whether to reserve more (a P80 view) before using it.",
 "Concerns 1 and 3 of 02-review.md are not applied in 02-solution.md; R4, R5, A4, A5 assume they will be. Concern 1 (P0 exit schema freeze, 5-day spike cap, Phase 2 as change request) affects A2 and A7.",
 "Not sourced from M900 / M600 / M800 packs: the 900-wide risk register is about cart-api threats, not delivery risk, and the 800 cost figures are for cart-api, so I did not borrow them.",
 "No fresh-session review of this estimate yet (the kata does not require one).",
 "RFP 00-rfp.md section 6 date conflict (day-90 review vs kickoff + 90) is still unfixed and affects the price validity and the day-90 retention."]
for i, t in enumerate(txt):
    c = wo.cell(row=1+i, column=1, value=f"{i+1}. {t}"); c.alignment = wrap; wo.row_dimensions[1+i].height = 45
wo.column_dimensions["A"].width = 130
wb.save(OUT)
