"""v3.1 specs (~30 s) for 17-23 Dec 2026: Herstatt (1974), Theranos (2003-2022), Creditanstalt (1931),
Thai baht / Asian crisis (1997), Barlow Clowes (1988-1992).
Facts checked 2026-12-05 (en.wikipedia.org not fetched; sources loaded with WebFetch):
- Herstatt: wikiwand Herstatt_bank (founded 1955; 35th largest German bank, assets > DM2bn; wrong bets on the dollar
  1973-74; losses DM470m vs capital DM44m; licence withdrawn 26 June 1974, closed 16:30 German time = 10:30 New York;
  banks had paid DM in Frankfurt and never received the dollars in New York; Basel Committee formed afterwards),
  bankunderground.co.uk (35th largest; licence withdrawn after German hours while the US day was under way;
  counterparties paid DM, did not receive USD), citeco.fr (Basel Committee formed shortly after), americanbanker.com.
- Theranos: fortune.com 2014 (valued > $9bn, Holmes 19 when she started it in 2003, dropped out of Stanford;
  Walgreens draws), ebsco research starter (valued $9bn in 2014; WSJ expose late 2015; ceased operations Sept 2018;
  convicted Jan 2022 on four counts), pbs.org (sentence over 11 years; tech "never worked"; few drops of blood;
  investors Ellison, Murdoch, Walton family; nearly $1bn raised), axios.com (135 months = 11 years 3 months).
- Creditanstalt: lse.ac.uk wp274 (27% of the financial system's total assets; Bodencreditanstalt failed 1929,
  absorbed by CA, effective 1 Jan 1930; losses announced 11 May 1931; creditor flight), ebsco research starter
  (Rothschilds held about a third; government guaranteed liabilities; BIS loan; Darmstaedter Bank failed July 1931),
  citeco.fr (Austria's largest bank), benzinga.com (11 May 1931; seen as the start / trigger of a global banking crisis).
- Baht: federalreservehistory.org (2 July 1997; growth > 5%, often near 10%; Korea close to default; $118bn of
  international loans), goldmansachs.com (floated 2 July 1997; baht -56% by Jan 1998; rupiah -81%, ringgit -46%;
  net private inflows $40.5bn 1994 -> $93bn 1996; reserves depleted defending the baht; $110bn support),
  cnbc.com (Thai stocks lost over three-quarters by end-1997; dollar more than doubled vs baht in under 6 months).
  Loan totals differ ($110bn / $118bn) -> "over $100 billion".
- Barlow Clowes: wikiwand Barlow_Clowes (gilts, "risk-free"; wound up May 1988 owing GBP190m; money diverted to
  Peter Clowes's extravagant lifestyle; convicted, 10 years; GBP153m compensation; ombudsman: 5 acts of
  maladministration), irishtimes.com (1992, 10 years for fraud), citywire.com (GBP153m compensation; 50 companies
  in 16 jurisdictions; 10 years), professionaladviser.com (yield well above what gilts paid).
  Investor count disputed (18,000 vs 14,250) -> "thousands of savers"."""
import json


def full(src, credit="Footage: Pixabay", items=None, **kw):
    d = {"type": "full", ("clip" if src.endswith(".mp4") else "img"): src, "credit": credit}
    if items: d["overlay"] = {"type": "stickers", "items": items}
    d.update(kw); return d
def S(text, style="yellow", y=880, at=0.1, size=64, x=540):
    return {"text": text, "style": style, "y": y, "at": at, "size": size, "x": x}
def L(text, shots, **kw): return {"text": text, "shots": shots, **kw}
def board(bg, items, **kw):
    d = {"type": "board", "bg": bg, "items": items}; d.update(kw); return d
def OUT(kind): return {"text": f"Follow Rich to Ruin for the next {kind}.", "scene": {"type": "outro"}}
def head(id_, fmt, lines):
    return {"id": id_, "style": "v3", "format": fmt, "lead_in": 0.06, "speed": 1.05, "voice": "af_heart", "pause": 0.25, "lines": lines}
PD = " · public domain"
def flow(bg, steps, colors):
    items, y = [], 600
    for i, (t, c) in enumerate(zip(steps, colors)):
        items.append(S(t, c, y, 0.05 + 0.35 * i, 54))
        if i < len(steps) - 1: items.append(S("↓", "yellow", y + 120, 0.2 + 0.35 * i, 60))
        y += 240
    return board(bg, items, w=2)

# ---------------------------------------------------------------- 31 Herstatt
H = "images/31_herstatt/pixabay_"
herstatt = head("31_herstatt_v3", "RICH TO RUIN", [
 L("470 million marks lost. Its capital: just 44 million.", [
   full(H + "15413.mp4", items=[S("DM 470 MILLION LOST", "red", 760, 0.1, 76), S("CAPITAL: DM 44 MILLION", "white", 890, 0.3, 62)]),
   full(H + "31577.mp4", items=[S("> 10× ITS CAPITAL", "yellow", 880, 0.1, 80)]),
   full(H + "308080.mp4"),
   full(H + "36990.mp4")],
   hl=["470 million", "44 million."], sfx=[["slam", 0.05]],
   say="Four hundred seventy million marks lost. Its capital: just forty-four million."),
 L("Bankhaus Herstatt, Cologne: Germany's 35th-largest bank.", [
   full(H + "107772.mp4", items=[S("BANKHAUS HERSTATT", "white", 760, 0.1, 66), S("COLOGNE, GERMANY", "yellow", 890, 0.3, 60)]),
   full(H + "36991.mp4"),
   full(H + "8820.mp4", items=[S("35TH-LARGEST BANK", "yellow", 880, 0.1, 70)]),
   full(H + "8819.mp4")],
   hl=["35th-largest"], say="Bankhaus Herstatt, Cologne: Germany's thirty-fifth largest bank."),
 L("Its traders bet on the dollar, and guess wrong.", [
   full(H + "46922.mp4", items=[S("BETS ON THE DOLLAR", "yellow", 880, 0.1, 70)]),
   full(H + "204306.mp4"),
   full(H + "151868.mp4", items=[S("1973–1974", "white", 880, 0.1, 76)])],
   hl=["wrong."]),
 L("June 26, 1974: regulators shut it down at 4:30 p.m.", [
   full(H + "312087.mp4", items=[S("JUNE 26, 1974", "white", 760, 0.1, 70), S("LICENCE WITHDRAWN", "red", 890, 0.3, 72)]),
   full(H + "7998.mp4", items=[S("16:30 IN GERMANY", "yellow", 880, 0.1, 76)]),
   full(H + "3965.mp4"),
   full(H + "333339.mp4")],
   hl=["4:30"], say="June twenty-sixth, nineteen seventy-four: regulators shut it down at four thirty p.m."),
 L("In New York, it's 10:30 a.m. Banks already paid in marks.", [
   full(H + "30978.mp4", items=[S("NEW YORK: 10:30 A.M.", "yellow", 880, 0.1, 70)]),
   full(H + "272517.mp4"),
   full(H + "39249.mp4", items=[S("MARKS ALREADY PAID", "white", 880, 0.1, 70)]),
   full(H + "257351.mp4")],
   hl=["10:30"], say="In New York, it's ten thirty a.m. Banks already paid in marks."),
 L("The dollars they were owed never arrive.", [
   full(H + "231177.mp4", items=[S("DOLLARS NEVER DELIVERED", "red", 880, 0.1, 70)], flash=0.3, dim=0.15),
   flow(H + "74388.mp4", ["BANKS PAY MARKS IN FRANKFURT", "HERSTATT IS CLOSED", "DOLLARS DUE IN NEW YORK: NONE"], ["white", "red", "red"]),
   full(H + "219130.mp4")],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["never"]),
 L("The twist? Bankers still call it 'Herstatt risk'.", [
   full(H + "42489.mp4", items=[S("\"HERSTATT RISK\"", "yellow", 880, 0.1, 84)]),
   full(H + "219131.mp4", items=[S("NEXT: THE BASEL COMMITTEE", "white", 880, 0.1, 58)]),
   full(H + "7549.mp4")],
   twist=True, hl=["'Herstatt risk'."], sfx=[["slam", 1.3]]),
 OUT("fall")])

# ---------------------------------------------------------------- 32 Theranos
T = "images/32_theranos/pixabay_"
theranos = head("32_theranos_v3", "THE SCAM", [
 L("A $9 billion blood-test startup. Its founder got 11 years.", [
   full(T + "189681.mp4", items=[S("VALUED $9 BILLION", "yellow", 760, 0.1, 76), S("FOUNDER: 11 YEARS", "red", 890, 0.3, 80)]),
   full(T + "162047.mp4", items=[S("THERANOS", "white", 880, 0.1, 84)]),
   full(T + "44580.mp4"),
   full(T + "254922.mp4")],
   hl=["$9 billion", "11 years."], sfx=[["slam", 0.05]],
   say="A nine billion dollar blood-test startup. Its founder got eleven years."),
 L("2003: Elizabeth Holmes, 19, drops out of Stanford.", [
   full(T + "3576.mp4", items=[S("2003", "white", 760, 0.1, 76), S("STANFORD DROPOUT, 19", "yellow", 890, 0.3, 66)]),
   full(T + "44424.mp4", items=[S("ELIZABETH HOLMES", "white", 880, 0.1, 66)]),
   full(T + "45986.mp4"),
   full(T + "21617.mp4")],
   hl=["Stanford."], say="Two thousand three: Elizabeth Holmes, nineteen, drops out of Stanford."),
 L("The pitch: lab tests from a few drops of blood.", [
   full(T + "69526.mp4", items=[S("A FEW DROPS OF BLOOD", "yellow", 880, 0.1, 70)]),
   full(T + "131701.mp4"),
   full(T + "67764.mp4")],
   hl=["few drops"]),
 L("2014: investors value it at $9 billion.", [
   full(T + "76396.mp4", items=[S("2014", "white", 760, 0.1, 76), S("VALUED > $9 BILLION", "yellow", 890, 0.3, 70)]),
   full(T + "197486.mp4"),
   full(T + "216233.mp4", items=[S("TESTS IN WALGREENS STORES", "white", 880, 0.1, 58)]),
   full(T + "76395.mp4")],
   hl=["$9 billion."], say="Twenty fourteen: investors value it at nine billion dollars."),
 L("Late 2015: an exposé. The technology never worked.", [
   full(T + "262188.mp4", items=[S("LATE 2015: NEWSPAPER EXPOSÉ", "white", 880, 0.1, 58)]),
   full(T + "216230.mp4", items=[S("THE TECH NEVER WORKED", "red", 880, 0.1, 70)]),
   full(T + "5451.mp4"),
   full(T + "69528.mp4")],
   hl=["never worked."], say="Late twenty fifteen: an exposé. The technology never worked."),
 L("2018: shut down. 2022: Holmes convicted of fraud.", [
   full(T + "26799.mp4", items=[S("2018: SHUT DOWN", "red", 880, 0.1, 80)], flash=0.3),
   flow(T + "65552.mp4", ["NEARLY $1 BILLION RAISED", "TECH NEVER WORKED", "JAN 2022: GUILTY OF FRAUD"], ["yellow", "red", "red"]),
   full(T + "25598.mp4", items=[S("11 YEARS, 3 MONTHS", "red", 880, 0.1, 76)])],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["convicted"],
   say="Twenty eighteen: shut down. Twenty twenty-two: Holmes convicted of fraud."),
 L("The twist? Murdoch, Ellison and the Waltons had invested.", [
   full(T + "54904.mp4", items=[S("RUPERT MURDOCH", "white", 760, 0.1, 64), S("LARRY ELLISON", "white", 880, 0.3, 64)]),
   full(T + "72883.mp4", items=[S("THE WALTON FAMILY", "yellow", 880, 0.1, 66)]),
   full(T + "216231.mp4"),
   full(T + "352552.mp4")],
   twist=True, hl=["invested."], sfx=[["slam", 1.3]]),
 OUT("scam")])

# ---------------------------------------------------------------- 33 Creditanstalt
C = "images/33_creditanstalt/"; CP = C + "pixabay_"; V = "images/03_crash_1929/ValleyTo1940_"
VT = "Valley Town (1940) · Prelinger Archives, public domain"
credit = head("33_creditanstalt_v3", "THE CRASH", [
 L("Austria's biggest bank held 27% of its banking. It failed.", [
   full(C + "Credit-Anstalt für Handel und Gewerbe 1858.jpg", "Creditanstalt share, 1858" + PD,
        [S("27% OF AUSTRIA'S BANKING ASSETS", "yellow", 760, 0.1, 56), S("MAY 1931: IT FAILS", "red", 890, 0.3, 76)], bw=True, grain=True),
   full(V + "1053.mp4", VT, bw=True, grain=True),
   full(CP + "165407.mp4"),
   full(V + "1118.mp4", VT, bw=True, grain=True)],
   hl=["27%", "failed."], sfx=[["slam", 0.05]],
   say="Austria's biggest bank held twenty-seven percent of its banking. It failed."),
 L("Creditanstalt, Vienna. A third owned by the Rothschilds.", [
   full(CP + "2102.mp4", items=[S("CREDITANSTALT", "white", 760, 0.1, 70), S("VIENNA", "yellow", 890, 0.3, 70)]),
   full(C + "Palais Rothschild, 1931.jpg", "Palais Rothschild, Vienna, 1931" + PD, [S("ROTHSCHILDS: ≈ 1/3", "yellow", 880, 0.1, 70)], bw=True, grain=True),
   full(C + "Louis Freiherr von Rothschild (1882–1955) ~1930 © Georg Fayer (1892–1950) OeNB 1.jpg",
        "Louis von Rothschild, c. 1930, Georg Fayer" + PD, bw=True, grain=True, cy=0.3),
   full(CP + "13392.mp4")],
   hl=["Rothschilds."]),
 L("1929: it absorbs a failed rival, the Bodencreditanstalt.", [
   full(C + "Creditanstalt, Wiener Zeitung, November 7, 1855 (1).jpeg", "Wiener Zeitung, 1855" + PD,
        [S("1929", "white", 760, 0.1, 76), S("RIVAL ALREADY FAILED", "red", 890, 0.3, 68)], grain=True),
   full(CP + "69279.mp4"),
   full(C + "Freyung Banks.jpg", "Freyung, Vienna (today)" + PD),
   full(CP + "12564.mp4")],
   hl=["failed"], say="Nineteen twenty-nine: it absorbs a failed rival, the Bodencreditanstalt."),
 L("May 11, 1931: it announces huge losses.", [
   full(CP + "11186.mp4", items=[S("MAY 11, 1931", "white", 880, 0.1, 76)]),
   full(V + "1209.mp4", VT, [S("HUGE LOSSES", "red", 880, 0.1, 84)], bw=True, grain=True),
   full(C + "Karl Marx Hof (ca. 1930).jpg", "Vienna, c. 1930" + PD, bw=True, grain=True),
   full(CP + "277099.mp4")],
   hl=["huge losses."], say="May eleventh, nineteen thirty-one: it announces huge losses."),
 L("Depositors flee. The state guarantees its debts.", [
   full(V + "1248.mp4", VT, [S("DEPOSITORS FLEE", "red", 880, 0.1, 80)], bw=True, grain=True, flash=0.3),
   flow(CP + "203449.mp4", ["HUGE LOSSES", "SAVERS PULL THEIR MONEY", "STATE GUARANTEES THE DEBTS"], ["red", "red", "yellow"]),
   full(V + "1274.mp4", VT, bw=True, grain=True)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["flee."]),
 L("July: Germany's Darmstädter Bank fails too.", [
   full(C + "Darmstaedter und Nationalbank 1928.jpg", "Darmstädter und Nationalbank share, 1928" + PD,
        [S("JULY 1931", "white", 760, 0.1, 76), S("DARMSTÄDTER BANK FAILS", "red", 890, 0.3, 64)], grain=True),
   full(C + "Darmstaedter und nationalbank.jpg", "Darmstädter und Nationalbank seal" + PD, mode="fit"),
   full("images/03_crash_1929/Unemployed_marching_to_see_Mitchell,_1931.jpg", "Unemployed march, 1931" + PD, bw=True, grain=True)],
   hl=["fails"]),
 L("The twist? Historians call it the spark of 1931's crisis.", [
   full(CP + "45157.mp4", items=[S("THE SPARK OF 1931", "yellow", 880, 0.1, 80)]),
   full(V + "78.mp4", VT, bw=True, grain=True),
   full("images/03_crash_1929/White_Angel_Breadline,_San_Francisco,_1932,_by_Dorothea_Lange,_3.jpg", "Dorothea Lange, 1932" + PD, bw=True, grain=True)],
   twist=True, hl=["spark"], sfx=[["slam", 1.3]],
   say="The twist? Historians call it the spark of nineteen thirty-one's crisis."),
 OUT("crash")])

# ---------------------------------------------------------------- 34 Baht
B = "images/34_baht/pixabay_"
baht = head("34_baht_v3", "THE CRASH", [
 L("Thai stocks lost over 75%. The baht lost 56%.", [
   full(B + "143645.mp4", items=[S("THAI STOCKS: OVER -75%", "red", 760, 0.1, 70), S("THE BAHT: -56%", "red", 890, 0.3, 80)]),
   full(B + "33805.mp4"),
   full(B + "381015.mp4", items=[S("THAILAND, 1997", "white", 880, 0.1, 70)]),
   full(B + "211998.mp4")],
   hl=["75%.", "56%."], sfx=[["slam", 0.05]],
   say="Thai stocks lost over seventy-five percent. The baht lost fifty-six percent."),
 L("Before 1997, Asia's tigers grew up to 10% a year.", [
   full(B + "113775.mp4", items=[S("GROWTH: OFTEN NEAR 10% A YEAR", "yellow", 880, 0.1, 56)]),
   full(B + "206315.mp4"),
   full(B + "123149.mp4"),
   full(B + "29021.mp4")],
   hl=["10%"], say="Before nineteen ninety-seven, Asia's tigers grew up to ten percent a year."),
 L("Foreign money floods in. Thailand burns reserves defending the baht.", [
   full(B + "59269.mp4", items=[S("FOREIGN INFLOWS", "white", 760, 0.1, 64), S("$40.5B → $93B (1994–96)", "yellow", 890, 0.3, 60)]),
   full(B + "30450.mp4"),
   full(B + "5438.mp4", items=[S("RESERVES DRAINED", "red", 880, 0.1, 76)]),
   full(B + "245355.mp4")],
   hl=["reserves"]),
 L("July 2, 1997: Thailand lets the baht go.", [
   full(B + "30949.mp4", items=[S("JULY 2, 1997", "white", 760, 0.1, 70), S("THE BAHT FLOATS", "yellow", 890, 0.3, 76)]),
   full(B + "31787.mp4"),
   full(B + "86350.mp4"),
   full(B + "30001.mp4")],
   hl=["go."], say="July second, nineteen ninety-seven: Thailand lets the baht go."),
 L("By January, the baht has lost 56%.", [
   full(B + "30945.mp4", items=[S("-56% VS THE DOLLAR", "red", 880, 0.1, 74)], flash=0.3),
   board(B + "30951.mp4", [S("BAHT VALUE (JULY 1997 = 100)", "white", 400, 0.0, 44), S("JULY 1997 → JAN 1998", "yellow", 490, 0.2, 44)],
         points=[100, 44], show_from=0, show_to=1, red_from=0, labels={"0": "100", "1": "44"}, w=2),
   full(B + "338956.mp4")],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["56%."],
   say="By January, the baht has lost fifty-six percent."),
 L("Contagion: Indonesia's rupiah loses 81%. Korea nears default.", [
   full(B + "163786.mp4", items=[S("INDONESIA: RUPIAH -81%", "red", 880, 0.1, 66)]),
   full(B + "90716.mp4"),
   full(B + "23258.mp4", items=[S("SOUTH KOREA: NEAR DEFAULT", "red", 880, 0.1, 60)]),
   full(B + "114731.mp4", items=[S("MALAYSIA: RINGGIT -46%", "red", 880, 0.1, 64)])],
   hl=["81%."], say="Contagion: Indonesia's rupiah loses eighty-one percent. Korea nears default."),
 L("The twist? The rescue loans topped $100 billion.", [
   full(B + "337459.mp4", items=[S("INTERNATIONAL RESCUE LOANS", "white", 760, 0.1, 58), S("> $100 BILLION", "yellow", 890, 0.3, 84)]),
   full(B + "21118.mp4"),
   full(B + "279955.mp4"),
   full(B + "163784.mp4")],
   twist=True, hl=["$100 billion."], sfx=[["slam", 1.3]],
   say="The twist? The rescue loans topped a hundred billion dollars."),
 OUT("crash")])

# ---------------------------------------------------------------- 35 Barlow Clowes
P = "images/35_barlowclowes/pixabay_"
barlow = head("35_barlowclowes_v3", "THE SCAM", [
 L("'Safe' government bonds. £190 million owed. Ten years in prison.", [
   full(P + "287386.mp4", items=[S("\"SAFE\" GOVERNMENT BONDS", "yellow", 760, 0.1, 62), S("£190 MILLION OWED", "red", 890, 0.3, 76)]),
   full(P + "109887.mp4"),
   full(P + "1335.mp4", items=[S("10 YEARS IN PRISON", "red", 880, 0.1, 76)]),
   full(P + "19248.mp4")],
   hl=["£190 million", "Ten years"], sfx=[["slam", 0.05]],
   say="Safe government bonds. A hundred and ninety million pounds owed. Ten years in prison."),
 L("Barlow Clowes, Britain: thousands of savers buy 'gilts'.", [
   full(P + "239150.mp4", items=[S("BARLOW CLOWES", "white", 760, 0.1, 70), S("UK INVESTMENT FIRM", "yellow", 890, 0.3, 60)]),
   full(P + "365401.mp4", items=[S("THOUSANDS OF SAVERS", "yellow", 880, 0.1, 70)]),
   full(P + "377024.mp4"),
   full(P + "29162.mp4")],
   hl=["thousands"]),
 L("The promised yield beat what gilts actually paid.", [
   full(P + "50826.mp4", items=[S("YIELD ABOVE GILTS", "yellow", 880, 0.1, 76)]),
   full(P + "362244.mp4"),
   full(P + "43869.mp4")],
   hl=["beat"]),
 L("The money funds Peter Clowes's lavish lifestyle instead.", [
   full(P + "23064.mp4", items=[S("PETER CLOWES", "white", 760, 0.1, 66), S("LAVISH LIFESTYLE", "red", 890, 0.3, 72)]),
   full(P + "1996.mp4"),
   full(P + "91774.mp4", items=[S("50 COMPANIES, 16 JURISDICTIONS", "white", 880, 0.1, 54)]),
   full(P + "119443.mp4")],
   hl=["lavish lifestyle"]),
 L("May 1988: the High Court winds it up.", [
   full(P + "18792.mp4", items=[S("MAY 1988", "white", 760, 0.1, 76), S("WOUND UP: £190M OWED", "red", 890, 0.3, 66)], flash=0.3),
   flow(P + "126285.mp4", ["SAVERS' MONEY", "\"SAFE\" GILTS?", "DIVERTED TO CLOWES"], ["white", "yellow", "red"]),
   full(P + "1334.mp4")],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["winds it up."],
   say="May nineteen eighty-eight: the High Court winds it up."),
 L("1992: Peter Clowes is convicted and gets ten years.", [
   full(P + "198889.mp4", items=[S("1992: CONVICTED", "white", 760, 0.1, 70), S("10 YEARS", "red", 890, 0.3, 90)]),
   full(P + "108946.mp4"),
   full(P + "34258.mp4")],
   hl=["ten years."], say="Nineteen ninety-two: Peter Clowes is convicted and gets ten years."),
 L("The twist? Taxpayers paid £153 million in compensation.", [
   full(P + "287393.mp4", items=[S("TAXPAYERS PAID £153M", "yellow", 880, 0.1, 74)]),
   full(P + "286089.mp4", items=[S("OMBUDSMAN: 5 ACTS OF", "white", 760, 0.1, 58), S("MALADMINISTRATION", "red", 890, 0.3, 64)]),
   full(P + "119436.mp4"),
   full(P + "202368.mp4")],
   twist=True, hl=["£153 million"], sfx=[["slam", 1.3]],
   say="The twist? Taxpayers paid a hundred and fifty-three million pounds in compensation."),
 OUT("scam")])

if __name__ == "__main__":
    for spec in (herstatt, theranos, credit, baht, barlow):
        json.dump(spec, open(f"specs/{spec['id']}.json", "w"), indent=1, ensure_ascii=False)
        print("wrote", spec["id"])
