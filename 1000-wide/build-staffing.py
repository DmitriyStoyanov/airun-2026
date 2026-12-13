import sys
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.chart import LineChart, Reference
from openpyxl.utils import get_column_letter as L

OUT = sys.argv[1]
M = 8
# role, level, shore, [m1..m8]
V = {}
V["Lean"] = dict(
 bet="Lean optimises for COST: more near/off-shore and Middle/Junior capacity, part-time on-shore leads, sub-vendor adapter built after a slower P0/P1. It accepts a longer P1 (+4 weeks), a thinner client-side presence (KT with a junior MRG team gets less coaching) and a weaker P0 baseline (Junior analyst).",
 timeline="P1 stretches 6 -> 10 weeks. Total 31 weeks (+4). Pilot start and day-90 review both slip 4 weeks. P0 gate, stop rule and 90-day pilot are unchanged.",
 phases=["P0","P1","P1","P1/P2","P2","P2","P3","P3 tail"],
 ramp=[0.25,0.50,0.75,1.0],
 rows=[
 ("Delivery manager","Senior","On",[.5,.5,.5,.5,.5,.5,.5,.25]),
 ("Tech lead","Senior","On",[.75,.75,.75,.75,.75,.75,.75,.25]),
 ("Business analyst","Middle","Near",[.5,.5,.5,.5,.25,.25,.25,0]),
 ("Data analyst (baseline, pilot vs control)","Junior","Off",[1,.5,.5,.5,.75,.75,.5,0]),
 ("Backend engineer (rules, messaging)","Senior","Near",[.5,.5,.5,.5,.25,.25,.25,0]),
 ("Backend engineer (rules, messaging)","Middle","Off",[0,1,1,1,.5,.5,.25,0]),
 ("Backend engineer (rules, messaging)","Junior","Off",[0,1,1,1,.25,.25,.25,0]),
 ("Integration engineer (contract, SAP read feed)","Senior","Near",[.5,.5,.5,.25,.25,.25,0,0]),
 ("QA engineer","Middle","Off",[0,.5,.5,1,.5,.5,.25,0]),
 ("DevOps engineer","Middle","Off",[.25,.25,.5,.5,.25,.25,.25,0]),
 ("Privacy and compliance advisor","Senior","On",[.25,.25,.25,.25,0,0,0,0]),
 ("N&N store-task adapter engineers [A]","Middle","Sub-vendor",[0,1,1,1,.25,.25,0,0]),
 ])
V["Balanced"] = dict(
 bet="Balanced optimises for PREDICTABLE DELIVERY: senior on-shore delivery manager and tech lead for the whole engagement, a Middle near-shore core, off-shore build and test capacity, sub-vendor adapter in parallel with core build. It accepts middle cost and no schedule gain.",
 timeline="On the plan in 02-solution.md: P0 4 + P1 6 + P2 13 + P3 4 = 27 weeks. No change.",
 phases=["P0","P1","P1/P2","P2","P2","P2/P3","P3 tail","-"],
 ramp=[0.30,0.60,1.0,1.0],
 rows=[
 ("Delivery manager","Senior","On",[1,1,1,1,1,1,.25,0]),
 ("Tech lead","Senior","On",[1,1,1,1,1,1,.25,0]),
 ("Business analyst","Middle","Near",[1,1,.5,.5,.5,.5,.25,0]),
 ("Data analyst / engineer (baseline, pilot vs control)","Middle","Near",[1,.5,.5,1,1,1,.25,0]),
 ("Backend engineer (rules, messaging)","Senior","Near",[1,1,1,.5,.5,.5,.25,0]),
 ("Backend engineer (rules, messaging)","Middle","Off",[0,1.5,1.5,.5,.5,.5,.25,0]),
 ("Integration engineer (contract, SAP read feed)","Senior","Near",[1,1,.5,.25,.25,.25,0,0]),
 ("QA engineer","Middle","Off",[0,.5,1,.5,.5,.5,.25,0]),
 ("DevOps engineer","Middle","Near",[.5,.5,.5,.25,.25,.5,.25,0]),
 ("Privacy and compliance advisor","Senior","On",[.25,.25,.25,0,0,0,0,0]),
 ("N&N store-task adapter engineers [A]","Middle","Sub-vendor",[0,2,1.5,.25,.25,0,0,0]),
 ])
V["Fast"] = dict(
 bet="Fast optimises for TIME-TO-MARKET: senior capacity on-shore and pre-booked before kickoff, schema frozen early by an architect, N&N and core build in parallel, QA and DevOps from month 1. It accepts higher burn (more FTE-months), more key-person risk and a squeeze on test time. It cannot touch the P0 gate or the 90-day pilot.",
 timeline="P1 compresses 6 -> 4 weeks. Total 25 weeks (-2). Pilot starts 2 weeks earlier. P0 gate, stop rule and 90-day pilot are unchanged.",
 phases=["P0","P1","P2","P2","P2","P3","-","-"],
 ramp=[0.40,0.80,1.0,1.0],
 rows=[
 ("Delivery manager","Senior","On",[1,1,1,1,1,.75,0,0]),
 ("Tech lead","Senior","On",[1,1,1,1,1,.75,0,0]),
 ("Solution architect (schema freeze, spike)","Senior","On",[.75,.75,0,0,0,0,0,0]),
 ("Business analyst","Senior","On",[1,1,.5,.5,.5,.5,0,0]),
 ("Data analyst / engineer (baseline, pilot vs control)","Senior","Near",[1.5,.5,.5,1,1,.75,0,0]),
 ("Backend engineer (rules, messaging)","Senior","On",[0,1,.5,0,0,0,0,0]),
 ("Backend engineer (rules, messaging)","Senior","Near",[1,2,1,.5,.5,.5,0,0]),
 ("Backend engineer (rules, messaging)","Middle","Near",[0,2,1,.5,.5,.5,0,0]),
 ("Integration engineer (contract, SAP read feed)","Senior","Near",[1,1.5,.5,.25,.25,.25,0,0]),
 ("QA engineer","Middle","Near",[.5,2,1,.5,.5,.5,0,0]),
 ("DevOps engineer","Senior","Near",[1,.5,.5,.25,.25,.5,0,0]),
 ("Privacy and compliance advisor","Senior","On",[.5,.5,0,0,0,0,0,0]),
 ("N&N store-task adapter engineers [A]","Middle","Sub-vendor",[0,3,.5,.25,.25,0,0,0]),
 ])

bold=Font(bold=True); hdr=PatternFill("solid",fgColor="D9E1F2"); inp=PatternFill("solid",fgColor="FFF2CC")
thin=Side(style="thin",color="BBBBBB"); box=Border(left=thin,right=thin,top=thin,bottom=thin)
wrap=Alignment(wrap_text=True,vertical="top")
wb=Workbook(); wb.remove(wb.active)

# ---------- Diagnosis ----------
ws=wb.create_sheet("Diagnosis")
ws.column_dimensions["A"].width=16
for c,w in zip("BCDE",(34,34,34,34)): ws.column_dimensions[c].width=w
ws["A1"]="K 10.W.4 diagnosis of 10.W.4.draft.md (Manufacturing-modernization stand-in) - repaired for Case A (Meridian)"; ws["A1"].font=Font(bold=True,size=12)
ws["A2"]="Status: DRAFT (write mode). Cells shaded yellow and tags [A] are my assumptions, not Meridian or EPAM facts."
rows=[("Draft variant","Bet CLAIMED","Does the matrix support it?","Verdict","Repair"),
("Lean","A smaller team to keep cost down","No. 100% on-shore is the most expensive shore mix, so fewer people on the dearest rates is not a cost bet. Same role mix, month-1 full productivity.","Headcount only","Cost bet made real: near/off-shore and Middle/Junior mix, part-time on-shore leads, slower ramp (25/50/75/100), P1 +4 weeks."),
("Balanced","A mid-sized team for steady delivery","No. Same roles scaled by 1.4x, nothing that makes delivery steadier (no named predictability mechanism).","Headcount only","Predictability bet: senior DM + tech lead on-shore all the way, Middle core, standard ramp 30/60/100, sub-vendor in parallel with a gate, plan unchanged."),
("Fast","A bigger team to go faster","No. No timeline impact stated and no ramp, so extra heads are assumed productive on day 1. Real fast needs senior on-shore capacity early and parallel work.","Headcount only","Time bet: seniors pre-booked, schema frozen early, N&N and core in parallel, QA/DevOps from month 1. P1 6 -> 4 weeks (-2). Higher burn named."),
("Recommendation","Pick Balanced - it's the middle option","No rationale tied to the engagement. 'Middle' is not a reason.","No rationale","See Recommendation tab."),
("Also wrong","-","Role mix lists an ML engineer. Our solution is rules-first and AI only if pilot data beats the rules (02-solution.md §1, §7). Draft has no sub-vendor, privacy, or integration/contract role, and no data analyst for the P0 baseline.","Wrong shape of work","Roles rebuilt from the 4 phases in 02-solution.md.")]
for i,r in enumerate(rows):
    for j,v in enumerate(r):
        c=ws.cell(row=4+i,column=1+j,value=v); c.alignment=wrap; c.border=box
        if i==0: c.font=bold; c.fill=hdr
ws["A11"]="Fixed in all three variants (so they cannot be the bet): P0 baseline report + stop rule (under 60% = stop), fixed price only after P0 exit, 90-day pilot, N&N acceptance note by the EPAM tech lead (02-solution.md §2, §3). The pilot alone is 13 of 27 weeks, so no staffing choice can compress more than the P0/P1/P3 slices."
ws["A11"].alignment=wrap; ws.merge_cells("A11:E11"); ws.row_dimensions[11].height=60

# ---------- variant tabs ----------
meta={}
for name,v in V.items():
    ws=wb.create_sheet(name); n=len(v["rows"])
    ws.column_dimensions["A"].width=48; ws.column_dimensions["B"].width=10; ws.column_dimensions["C"].width=12
    for k in range(M): ws.column_dimensions[L(4+k)].width=8
    ws.column_dimensions["L"].width=13
    ws["A1"]=f"{name} variant - Meridian click & collect pickup-failure recovery pilot (Case A). DRAFT, [A] = assumption"; ws["A1"].font=Font(bold=True,size=12)
    ws["A2"]="BET: "+v["bet"]; ws["A3"]="TIMELINE: "+v["timeline"]
    for r in (2,3):
        ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=12); ws.cell(row=r,column=1).alignment=wrap
    ws.row_dimensions[2].height=62; ws.row_dimensions[3].height=34
    ws["A4"]="Phase by month (from 02-solution.md, weeks per month 4.33)"
    for k,p in enumerate(v["phases"]): ws.cell(row=4,column=4+k,value=p).alignment=Alignment(horizontal="center")
    ws["A5"]="Ramp: share of full productivity in month 1 / 2 / 3 / 4+ since a role joins [A, planning rule of thumb]"
    for k,x in enumerate(v["ramp"]):
        c=ws.cell(row=5,column=4+k,value=x); c.fill=inp; c.number_format="0%"
    H=7
    for j,t in enumerate(["Role","Level","Shore"]+[f"M{k+1}" for k in range(M)]+["FTE-months"]):
        c=ws.cell(row=H,column=1+j,value=t); c.font=bold; c.fill=hdr; c.border=box
    f=H+1; l=H+n
    for i,(role,lvl,shore,vals) in enumerate(v["rows"]):
        r=f+i
        ws.cell(row=r,column=1,value=role); ws.cell(row=r,column=2,value=lvl); ws.cell(row=r,column=3,value=shore)
        for k,x in enumerate(vals):
            c=ws.cell(row=r,column=4+k,value=x); c.fill=inp; c.number_format="0.00"
        ws.cell(row=r,column=12,value=f"=SUM(D{r}:K{r})").number_format="0.00"
    T=l+1
    ws.cell(row=T,column=1,value="Total allocated FTE").font=bold
    for k in range(M):
        col=L(4+k); ws.cell(row=T,column=4+k,value=f"=SUM({col}{f}:{col}{l})").number_format="0.00"
    ws.cell(row=T,column=12,value=f"=SUM(L{f}:L{l})").number_format="0.00"
    for c in range(1,13): ws.cell(row=T,column=c).font=bold
    # effective block
    EH=T+2
    ws.cell(row=EH-1,column=1,value="Productive capacity after ramp-up (allocated FTE x ramp by months since the role joined)").font=bold
    for j,t in enumerate(["Role","Level","Shore"]+[f"M{k+1}" for k in range(M)]+["Eff. FTE-months"]):
        c=ws.cell(row=EH,column=1+j,value=t); c.font=bold; c.fill=hdr; c.border=box
    for i in range(n):
        r=EH+1+i; src=f+i
        ws.cell(row=r,column=1,value=f"=A{src}"); ws.cell(row=r,column=2,value=f"=B{src}"); ws.cell(row=r,column=3,value=f"=C{src}")
        for k in range(M):
            col=L(4+k)
            ws.cell(row=r,column=4+k,value=f'=IF({col}{src}=0,0,{col}{src}*INDEX($D$5:$G$5,MIN(COUNTIF($D{src}:{col}{src},">0"),4)))').number_format="0.00"
        ws.cell(row=r,column=12,value=f"=SUM(D{r}:K{r})").number_format="0.00"
    ef=EH+1; el=EH+n; ET=el+1
    ws.cell(row=ET,column=1,value="Total productive FTE").font=bold
    for k in range(M):
        col=L(4+k); ws.cell(row=ET,column=4+k,value=f"=SUM({col}{ef}:{col}{el})").number_format="0.00"
    ws.cell(row=ET,column=12,value=f"=SUM(L{ef}:L{el})").number_format="0.00"
    for c in range(1,13): ws.cell(row=ET,column=c).font=bold
    # metrics
    S=ET+2
    mets=[("Peak allocated FTE",f"=MAX(D{T}:K{T})","0.0"),
      ("Total FTE-months (allocated)",f"=L{T}","0.0"),
      ("Productive FTE-months (after ramp)",f"=L{ET}","0.0"),
      ("Lost to ramp-up (FTE-months)",f"=L{T}-L{ET}","0.0"),
      ("On-shore share",f'=SUMIF($C${f}:$C${l},"On",$L${f}:$L${l})/$L${T}',"0%"),
      ("Near-shore share",f'=SUMIF($C${f}:$C${l},"Near",$L${f}:$L${l})/$L${T}',"0%"),
      ("Off-shore share",f'=SUMIF($C${f}:$C${l},"Off",$L${f}:$L${l})/$L${T}',"0%"),
      ("Sub-vendor share",f'=SUMIF($C${f}:$C${l},"Sub-vendor",$L${f}:$L${l})/$L${T}',"0%"),
      ("Senior share",f'=SUMIF($B${f}:$B${l},"Senior",$L${f}:$L${l})/$L${T}',"0%"),
      ("Max blended rate per FTE-month that fits the $1.0M ceiling (USD) [A: whole ceiling = labour, no run cost, no rate card]",f"=1000000/L{T}","#,##0")]
    ws.cell(row=S-1,column=1,value="Summary").font=bold
    for i,(a,fx,nf) in enumerate(mets):
        ws.cell(row=S+i,column=1,value=a).alignment=wrap
        c=ws.cell(row=S+i,column=2,value=fx); c.number_format=nf
    meta[name]=dict(T=T,ET=ET,S=S)
    ch=LineChart(); ch.title="Allocated vs productive FTE by month"; ch.height=7; ch.width=16
    ch.add_data(Reference(ws,min_col=3,max_col=11,min_row=T),from_rows=True,titles_from_data=False)
    ch.add_data(Reference(ws,min_col=3,max_col=11,min_row=ET),from_rows=True,titles_from_data=False)
    # simpler: build refs without the shore column
    ch=LineChart(); ch.title="Allocated vs productive FTE by month"; ch.height=7; ch.width=16
    from openpyxl.chart import Series
    for row,t in ((T,"Allocated"),(ET,"Productive")):
        s=Series(Reference(ws,min_col=4,max_col=11,min_row=row),title=t); ch.series.append(s)
    ch.set_categories(Reference(ws,min_col=4,max_col=11,min_row=H))
    ws.add_chart(ch,f"D{S}")

# ---------- Recommendation ----------
ws=wb.create_sheet("Recommendation")
ws.column_dimensions["A"].width=44
for c in "BCD": ws.column_dimensions[c].width=16
ws["A1"]="Comparison and recommendation (numbers pull from the variant tabs)"; ws["A1"].font=Font(bold=True,size=12)
hd=["Metric","Lean","Balanced","Fast"]
for j,t in enumerate(hd):
    c=ws.cell(row=3,column=1+j,value=t); c.font=bold; c.fill=hdr
lab=[("Peak allocated FTE",0,"0.0"),("Total FTE-months",1,"0.0"),("Productive FTE-months",2,"0.0"),("Lost to ramp-up",3,"0.0"),("On-shore share",4,"0%"),("Near-shore share",5,"0%"),("Off-shore share",6,"0%"),("Sub-vendor share",7,"0%"),("Senior share",8,"0%"),("Max blended rate under $1.0M (USD) [A]",9,"#,##0")]
for i,(a,off,nf) in enumerate(lab):
    ws.cell(row=4+i,column=1,value=a)
    for j,name in enumerate(["Lean","Balanced","Fast"]):
        c=ws.cell(row=4+i,column=2+j,value=f"='{name}'!B{meta[name]['S']+off}"); c.number_format=nf
r=4+len(lab)
ws.cell(row=r,column=1,value="Timeline vs 27-week plan")
for j,t in enumerate(["+4 weeks","on plan","-2 weeks"]): ws.cell(row=r,column=2+j,value=t)
ws.cell(row=r+1,column=1,value="Bet")
for j,t in enumerate(["cost","predictable delivery","time-to-market"]): ws.cell(row=r+1,column=2+j,value=t)
REC=r+3
ws.cell(row=REC,column=1,value="Recommendation").font=bold
ws.cell(row=REC+1,column=1,value="Recommend BALANCED (27 weeks, ~45.5 FTE-months, peak ~10). Why: (1) The commercial model is fixed price after the P0 baseline, which rewards predictability over speed (01-qualification.md deal-breaker; 02-solution.md P0 exit). (2) MRG's product team is junior and knowledge transfer is scored in the RFP, so Lean's thinner on-shore and client-side coverage costs more than it saves. (3) Fast buys only 2 weeks because the 90-day pilot (13 of 27 weeks) and the P0 gate cannot be staffed away; it costs ~11% more FTE-months, a peak of ~17 against ~10, ~73% senior capacity (key-person risk) and books the team before the P0 stop rule (under 60% stock-driven = stop) has fired. (4) Lean saves FTE-months (~13% under Balanced, more once off-shore rates are applied) but slips the pilot 4 weeks and uses a Junior analyst on the baseline that everything else depends on. Fallback: staff Balanced through P0, then reconsider a Fast uplift for P1 only after the signed baseline, since the stop rule makes any earlier burn a bet on an unmeasured number. Cost is not computed: no rate card. Treat the max blended rate row as a ceiling check once a card exists.").alignment=wrap
ws.merge_cells(start_row=REC+1,start_column=1,end_row=REC+1,end_column=4); ws.row_dimensions[REC+1].height=230
ws.cell(row=REC+3,column=1,value="Open: no EPAM rate card or real grade ladder, so no dollar cost and no check against the $1.0M ceiling (itself an [A] from the 100 brief). On/near/off-shore mix, levels, ramp percentages, N&N and all FTE numbers are mine. Dmitry to confirm or change.").alignment=wrap
ws.merge_cells(start_row=REC+3,start_column=1,end_row=REC+3,end_column=4); ws.row_dimensions[REC+3].height=60
wb.save(OUT)

# ---------- Python-side check of the formulas ----------
def calc(v):
    rows=v["rows"]; ramp=v["ramp"]
    tot=[sum(r[3][k] for r in rows) for k in range(M)]
    fm=sum(tot); eff=0
    for r in rows:
        seen=0
        for x in r[3]:
            if x>0:
                seen+=1; eff+=x*ramp[min(seen,4)-1]
    sh=lambda key,i: sum(sum(r[3]) for r in rows if r[i]==key)/fm
    return dict(peak=max(tot),fm=fm,eff=eff,loss=fm-eff,on=sh("On",2),near=sh("Near",2),off=sh("Off",2),sub=sh("Sub-vendor",2),sen=sh("Senior",1),rate=1e6/fm,monthly=tot)
for n,v in V.items():
    d=calc(v); print(n,{k:(round(x,2) if not isinstance(x,list) else x) for k,x in d.items()})
