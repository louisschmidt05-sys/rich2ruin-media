"""v3.1 specs (~30 s) for 24-30 Dec 2026: Penn Central (1970), Poseidon bubble (1969-70), ZZZZ Best (1987-89),
Continental Illinois (1984), Silicon Valley Bank (2023).
Facts checked 2026-12-12 (sources loaded with WebFetch):
- Penn Central: wikiwand Bankruptcy_of_Penn_Central (filed 21 June 1970; formed by merging the New York Central and
  Pennsylvania railroads ~2.5 years earlier; largest bankruptcy in US history at the time; Conrail took over in 1976),
  TIME 6 July 1970 "The Biggest Bankruptcy Ever" (parent assets nearly $7bn; railroad lost $182m in 1969; Nixon
  administration offered a $200m Defense-Department loan guarantee, then withdrew it), goldmansachs.com history
  ("sixth largest firm in the United States"; $87m of commercial paper in default; potential losses greater than
  Goldman's capital, threatening the firm).
- Poseidon: en.wikipedia.org Poseidon_bubble (shares $0.80 early Sept 1969; nickel found at Mount Windarra, WA, Sept
  1969; UK broker suggested up to $382 a share; intraday high $280 in Feb 1970; delisted 1976; mine produced 5.3 million
  tonnes of ore), firstlinks.com.au (80 cents -> almost $280 by Feb 1970, x350 in six months; $72 by April 1970;
  delisted 1976). Receivership year inconsistent (1974 vs 1976) -> not used.
- ZZZZ Best: en.wikipedia.org Barry_Minkow (founded at 16 in his parents' garage; insurance restoration division = 86%
  of revenue, fraudulent, verified by a fake company; Feb 1987 $18 a share = $280m; May 1987 LA Times story on credit card
  fraud; resigned July 1987; $100m lost by investors and lenders; guilty 14 Dec 1988; 25 years, $26m restitution),
  deseret.com 28 Mar 1989 (age 23, 25 years, $26m restitution, maximum sentence, "more than $100 million").
- Continental Illinois: fdic.gov History of the Eighties ch. 7 ("nation's seventh-largest bank"; assets $40.67bn end-1983;
  "$1 billion in participations from Penn Square"; largest bank resolution in US history), ebsco research starter (more
  than $6bn withdrawn in the week ending 17 May 1984; FDIC took 80% of Continental Illinois Corporation in July 1984),
  federalreservehistory.org (run began ~7 May 1984 amid rumours; Penn Square failed 1982; McKinney: "We have a new kind
  of bank. It is called too big to fail."; bought by Bank of America in 1994).
- SVB: fortune.com 11 Mar 2023 ($42bn attempted withdrawals on 9 March; $1.8bn loss on bond sale; biggest US bank failure
  since the financial crisis), wikiwand Silicon_Valley_Bank_collapse (seized 10 March 2023; $209bn assets; $100bn more
  expected to leave on 10 March; rising rates cut the value of long-term bonds; warnings by prominent investors; ~89% of
  deposits uninsured; 12 March guarantee of all deposits; First Citizens bought it; FDIC cost ~$20bn)."""
import glob, json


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
def cm(reel, prefix):
    """Commons file path (the fetcher truncates long names)."""
    m = sorted(glob.glob(f"images/{reel}/{glob.escape(prefix)}*"))
    if not m: raise SystemExit(f"missing image {reel}/{prefix}")
    return m[0]
RP = "Roger Puta photograph"

# ---------------------------------------------------------------- 36 Penn Central
R = "36_penncentral"; N = f"images/{R}/pixabay_"
def pc(prefix, cap, items=None, **kw):
    return full(cm(R, prefix), cap + PD, items, grain=True, **kw)
penn = head("36_penncentral_v3", "RICH TO RUIN", [
 L("Nearly $7 billion in assets. America's biggest bankruptcy yet.", [
   pc("Penn Central (ex-New Haven) U25B", f"Maybrook, N.Y., 21 June 1970 · {RP}",
      [S("NEARLY $7 BILLION", "yellow", 760, 0.1, 80), S("BANKRUPT", "red", 890, 0.3, 90)]),
   full(N + "132508.mp4", items=[S("BIGGEST US BANKRUPTCY YET", "white", 880, 0.1, 60)]),
   full(N + "50458.mp4"),
   pc("PC 6142 (SD45)", f"Berwyn, PA, August 1970 · {RP}")],
   hl=["$7 billion", "biggest"], sfx=[["slam", 0.05]],
   say="Nearly seven billion dollars in assets. America's biggest bankruptcy yet."),
 L("1968: the Pennsylvania and New York Central railroads merge.", [
   pc("Penn Central at Grand Central", "Penn Central flag at Grand Central, 1968",
      [S("1968", "white", 760, 0.1, 80), S("TWO GIANTS MERGE", "yellow", 890, 0.3, 70)]),
   full(cm(R, "Map of a merged Penn Central"), "Map of the merged Penn Central, 1966" + PD, mode="fit"),
   full(N + "138271.mp4", items=[S("PENNSYLVANIA + NEW YORK CENTRAL", "white", 880, 0.1, 52)]),
   pc("Penn Central E8A 4036", f"Albany, February 1970 · {RP}")],
   hl=["1968:"], say="Nineteen sixty-eight: the Pennsylvania and New York Central railroads merge."),
 L("Penn Central: the sixth-largest company in America.", [
   full(N + "120547.mp4", items=[S("PENN CENTRAL", "white", 760, 0.1, 76), S("6TH-LARGEST US FIRM", "yellow", 890, 0.3, 66)]),
   pc("Penn Central GG-1", f"Baltimore, August 1970 · {RP}"),
   full(N + "15953.mp4", items=[S("20,000+ MILES OF TRACK", "white", 880, 0.1, 64)]),
   full(N + "191870.mp4")],
   hl=["sixth-largest"]),
 L("In 1969 alone, the railroad loses $182 million.", [
   full(N + "112484.mp4", items=[S("1969 LOSS: $182 MILLION", "red", 880, 0.1, 68)]),
   pc("Penn Central 4071", f"Chatham yard, April 1970 · {RP}"),
   full(N + "166289.mp4"),
   full(N + "90789.mp4")],
   hl=["$182 million"], say="In nineteen sixty-nine alone, the railroad loses a hundred eighty-two million dollars."),
 L("Washington offers a $200 million loan guarantee, then backs out.", [
   full(N + "1044.mp4", items=[S("$200M LOAN GUARANTEE", "yellow", 880, 0.1, 68)]),
   full(N + "5398.mp4", items=[S("OFFER WITHDRAWN", "red", 880, 0.1, 80)]),
   pc("Penn Central SW1 8441", f"Indianapolis, March 1970 · {RP}"),
   full(N + "219132.mp4")],
   hl=["$200 million"], say="Washington offers a two hundred million dollar loan guarantee, then backs out."),
 L("June 21, 1970: Penn Central files for bankruptcy.", [
   full(N + "133241.mp4", items=[S("JUNE 21, 1970", "white", 760, 0.1, 76), S("BANKRUPT", "red", 890, 0.3, 96)], flash=0.3, dim=0.15),
   flow(N + "48539.mp4", ["PENN CENTRAL CAN'T PAY", "$87M OF SHORT-TERM IOUs DEFAULT", "THE IOU MARKET FREEZES"], ["white", "red", "red"]),
   pc("View of Penn Central Oragneville", f"Baltimore roundhouse, August 1970 · {RP}")],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["bankruptcy."],
   say="June twenty-first, nineteen seventy: Penn Central files for bankruptcy."),
 L("The twist? Its unpaid IOUs threatened Goldman Sachs itself.", [
   full(N + "173613.mp4", items=[S("$87 MILLION UNPAID", "red", 880, 0.1, 76)]),
   full(N + "33805.mp4", items=[S("GOLDMAN SACHS AT RISK", "yellow", 880, 0.1, 70)]),
   pc("Judge John P. Fullam", "Judge John P. Fullam reviews the case, 1973"),
   full(N + "86573.mp4", items=[S("1976: TAKEN OVER BY CONRAIL", "white", 880, 0.1, 56)])],
   twist=True, hl=["Goldman Sachs"], sfx=[["slam", 1.3]]),
 OUT("fall")])

# ---------------------------------------------------------------- 37 Poseidon
P = "images/37_poseidon/pixabay_"
poseidon = head("37_poseidon_v3", "THE CRASH", [
 L("80 cents to $280 a share. Then it collapsed.", [
   full(P + "203504.mp4", items=[S("$0.80 → $280", "yellow", 760, 0.1, 92), S("THEN IT COLLAPSED", "red", 890, 0.3, 72)]),
   full(P + "5435.mp4"),
   full(P + "110727.mp4", items=[S("×350 IN 6 MONTHS", "yellow", 880, 0.1, 80)]),
   full(P + "166289.mp4")],
   hl=["80 cents", "$280"], sfx=[["slam", 0.05]],
   say="Eighty cents to two hundred eighty dollars a share. Then it collapsed."),
 L("September 1969: Poseidon finds nickel in Western Australia.", [
   full(P + "317977.mp4", items=[S("SEPTEMBER 1969", "white", 760, 0.1, 72), S("NICKEL FOUND", "yellow", 890, 0.3, 80)]),
   full(P + "203503.mp4", items=[S("POSEIDON NL", "white", 880, 0.1, 76)]),
   full(P + "110928.mp4", items=[S("MOUNT WINDARRA, W.A.", "yellow", 880, 0.1, 64)]),
   full(P + "159688.mp4")],
   hl=["nickel"], say="September nineteen sixty-nine: Poseidon finds nickel in Western Australia."),
 L("Nickel prices are soaring. Everyone wants a mining stock.", [
   full(P + "88226.mp4", items=[S("NICKEL PRICES SOARING", "yellow", 880, 0.1, 70)]),
   full(P + "213956.mp4"),
   full(P + "307615.mp4", items=[S("MINING SHARES BOOM", "white", 880, 0.1, 72)]),
   full(P + "5127.mp4")],
   hl=["soaring."]),
 L("A London broker suggests it could be worth $382.", [
   full(P + "348037.mp4", items=[S("BROKER: UP TO $382?", "yellow", 880, 0.1, 76)]),
   full(P + "5434.mp4"),
   full(P + "56376.mp4"),
   full(P + "1101.mp4")],
   hl=["$382."], say="A London broker suggests it could be worth three hundred eighty-two dollars."),
 L("February 1970: shares touch $280. Then they slide.", [
   full(P + "204381.mp4", items=[S("FEB 1970: $280", "yellow", 880, 0.1, 84)]),
   board(P + "144674.mp4", [S("SEPT 1969: $0.80", "white", 600, 0.05, 58), S("FEB 1970: $280", "yellow", 760, 0.35, 70),
                           S("APRIL 1970: $72", "red", 920, 0.7, 70), S("1976: DELISTED", "red", 1080, 1.05, 66)], w=2),
   full(P + "27151.mp4"),
   full(P + "308080.mp4")],
   hl=["$280."], say="February nineteen seventy: shares touch two hundred eighty dollars. Then they slide."),
 L("By April: $72. The mining boom is over.", [
   full(P + "223189.mp4", items=[S("APRIL 1970: $72", "red", 880, 0.1, 84)], flash=0.3, dim=0.15),
   full(P + "33805.mp4", items=[S("-74% IN TWO MONTHS", "red", 880, 0.1, 76)]),
   full(P + "137210.mp4"),
   full(P + "223170.mp4")],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["$72."],
   say="By April: seventy-two dollars. The mining boom is over."),
 L("The twist? The nickel was real. 5.3 million tonnes of ore.", [
   full(P + "40030.mp4", items=[S("THE NICKEL WAS REAL", "yellow", 880, 0.1, 74)]),
   full(P + "204497.mp4", items=[S("5.3 MILLION TONNES OF ORE", "white", 880, 0.1, 60)]),
   full(P + "258864.mp4", items=[S("1976: DELISTED", "red", 880, 0.1, 76)]),
   full(P + "144675.mp4")],
   twist=True, hl=["real."], sfx=[["slam", 1.3]],
   say="The twist? The nickel was real. Five point three million tonnes of ore."),
 OUT("crash")])

# ---------------------------------------------------------------- 38 ZZZZ Best
Z = "images/38_zzzzbest/pixabay_"
zzzz = head("38_zzzzbest_v3", "THE SCAM", [
 L("A $280 million company. Its biggest jobs never existed.", [
   full(Z + "308077.mp4", items=[S("VALUED $280 MILLION", "yellow", 760, 0.1, 74), S("THE JOBS: FAKE", "red", 890, 0.3, 80)]),
   full(Z + "20269.mp4"),
   full(Z + "87397.mp4", items=[S("ZZZZ BEST", "white", 880, 0.1, 90)]),
   full(Z + "50628.mp4")],
   hl=["$280 million", "never existed."], sfx=[["slam", 0.05]],
   say="A two hundred eighty million dollar company. Its biggest jobs never existed."),
 L("Barry Minkow, 16, cleans carpets from his parents' garage.", [
   full(Z + "200276.mp4", items=[S("BARRY MINKOW, AGE 16", "white", 760, 0.1, 64), S("A GARAGE BUSINESS", "yellow", 890, 0.3, 66)]),
   full(Z + "34822.mp4", items=[S("CARPET CLEANING", "yellow", 880, 0.1, 72)]),
   full(Z + "32864.mp4", items=[S("LOS ANGELES", "white", 880, 0.1, 72)]),
   full(Z + "156473.mp4")],
   hl=["16,"], say="Barry Minkow, sixteen, cleans carpets from his parents' garage."),
 L("His star business: insurance restoration jobs. 86% of revenue.", [
   full(Z + "20267.mp4", items=[S("INSURANCE RESTORATION", "yellow", 880, 0.1, 66)]),
   full(Z + "10877.mp4", items=[S("86% OF REVENUE", "yellow", 880, 0.1, 80)]),
   full(Z + "42923.mp4"),
   full(Z + "125974.mp4")],
   hl=["86%"], say="His star business: insurance restoration jobs. Eighty-six percent of revenue."),
 L("The jobs were fake, 'verified' by a fake company.", [
   full(Z + "212508.mp4", items=[S("FORGED DOCUMENTS", "red", 880, 0.1, 74)]),
   full(Z + "9772.mp4", items=[S("A FAKE \"APPRAISER\"", "red", 880, 0.1, 74)]),
   full(Z + "41211.mp4", items=[S("JOB SITES = MAILBOXES", "white", 880, 0.1, 66)]),
   full(Z + "349087.mp4")],
   hl=["fake,"]),
 L("February 1987: $18 a share. Then a newspaper digs in.", [
   full(Z + "299527.mp4", items=[S("FEB 1987: $18 A SHARE", "yellow", 880, 0.1, 70)]),
   full(Z + "29263.mp4"),
   full(Z + "5398.mp4", items=[S("MAY 1987: L.A. TIMES STORY", "white", 880, 0.1, 58)]),
   full(Z + "312092.mp4")],
   hl=["$18"], say="February nineteen eighty-seven: eighteen dollars a share. Then a newspaper digs in."),
 L("July 1987: he quits. Investors and lenders lose $100 million.", [
   full(Z + "20275.mp4", items=[S("JULY 1987: HE RESIGNS", "white", 760, 0.1, 64), S("$100 MILLION LOST", "red", 890, 0.3, 80)], flash=0.3, dim=0.15),
   flow(Z + "1009.mp4", ["FAKE RESTORATION JOBS", "FAKE PROFITS", "$100M LOST BY INVESTORS & LENDERS"], ["white", "red", "red"]),
   full(Z + "172891.mp4"),
   full(Z + "20857.mp4")],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["$100 million."],
   say="July nineteen eighty-seven: he quits. Investors and lenders lose a hundred million dollars."),
 L("The twist? He was just 23 when he got 25 years.", [
   full(Z + "1985.mp4", items=[S("AGE 23", "white", 760, 0.1, 80), S("25 YEARS IN PRISON", "red", 890, 0.3, 76)]),
   full(Z + "162047.mp4", items=[S("$26 MILLION RESTITUTION", "yellow", 880, 0.1, 62)]),
   full("images/32_theranos/pixabay_254922.mp4"),
   full(Z + "53125.mp4")],
   twist=True, hl=["23", "25 years."], sfx=[["slam", 1.3]],
   say="The twist? He was just twenty-three when he got twenty-five years."),
 OUT("scam")])

# ---------------------------------------------------------------- 40 Continental Illinois
K = "images/40_continental/pixabay_"
conti = head("40_continental_v3", "RICH TO RUIN", [
 L("America's seventh-largest bank. Over $6 billion gone in one week.", [
   full(K + "56836.mp4", items=[S("7TH-LARGEST US BANK", "white", 760, 0.1, 66), S("$6 BILLION GONE IN A WEEK", "red", 890, 0.3, 62)]),
   full(K + "132378.mp4"),
   full(K + "299575.mp4", items=[S("CHICAGO, MAY 1984", "yellow", 880, 0.1, 70)]),
   full(K + "109146.mp4")],
   hl=["seventh-largest", "$6 billion"], sfx=[["slam", 0.05]],
   say="America's seventh-largest bank. Over six billion dollars gone in one week."),
 L("Continental Illinois, Chicago: about $40 billion in assets.", [
   full(K + "65306.mp4", items=[S("CONTINENTAL ILLINOIS", "white", 760, 0.1, 64), S("≈ $40 BILLION ASSETS", "yellow", 890, 0.3, 68)]),
   full(K + "175694.mp4"),
   full(K + "6782.mp4")],
   hl=["$40 billion"], say="Continental Illinois, Chicago: about forty billion dollars in assets."),
 L("It buys $1 billion of oil loans from Oklahoma's Penn Square.", [
   full(K + "220153.mp4", items=[S("$1 BILLION OF OIL LOANS", "yellow", 880, 0.1, 66)]),
   full(K + "43629.mp4", items=[S("FROM PENN SQUARE BANK", "white", 880, 0.1, 64)]),
   full(K + "59139.mp4")],
   hl=["$1 billion"], say="It buys a billion dollars of oil loans from Oklahoma's Penn Square."),
 L("1982: Penn Square fails. The oil loans go bad.", [
   full(K + "166289.mp4", items=[S("1982: PENN SQUARE FAILS", "red", 880, 0.1, 66)]),
   full(K + "141606.mp4", items=[S("BAD OIL LOANS", "red", 880, 0.1, 80)]),
   full(K + "153460.mp4")],
   hl=["fails."], say="Nineteen eighty-two: Penn Square fails. The oil loans go bad."),
 L("May 1984: rumors spread. Big depositors pull their money.", [
   full(K + "5398.mp4", items=[S("MAY 1984: RUMORS", "white", 880, 0.1, 76)]),
   full(K + "172894.mp4", items=[S("DEPOSITORS PULL OUT", "red", 880, 0.1, 72)]),
   full(K + "2241.mp4"),
   full(K + "251574.mp4")],
   hl=["rumors"], say="May nineteen eighty-four: rumors spread. Big depositors pull their money."),
 L("July 1984: the government takes 80% of the bank.", [
   full(K + "33805.mp4", items=[S("JULY 1984", "white", 760, 0.1, 76), S("FDIC TAKES 80%", "red", 890, 0.3, 84)], flash=0.3, dim=0.15),
   flow(K + "30154.mp4", ["BAD OIL LOANS", "> $6 BILLION WITHDRAWN IN A WEEK", "FDIC OWNS 80% OF THE BANK"], ["white", "red", "red"]),
   full(K + "184784.mp4")],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["80%"],
   say="July nineteen eighty-four: the government takes eighty percent of the bank."),
 L("The twist? A congressman named it: 'too big to fail'.", [
   full(K + "239278.mp4", items=[S("\"TOO BIG TO FAIL\"", "yellow", 880, 0.1, 86)]),
   full(K + "30511.mp4", items=[S("REP. STEWART McKINNEY, 1984", "white", 880, 0.1, 54)]),
   full(K + "166247.mp4", items=[S("1994: SOLD TO BANK OF AMERICA", "white", 880, 0.1, 54)]),
   full(K + "11971.mp4")],
   twist=True, hl=["'too big to fail'."], sfx=[["slam", 1.3]]),
 OUT("fall")])

# ---------------------------------------------------------------- 39 SVB
V = "images/39_svb/pixabay_"
svb = head("39_svb_v3", "THE CRASH", [
 L("$42 billion pulled out in one day. The bank was gone the next.", [
   full(V + "304045.mp4", items=[S("$42 BILLION OUT IN 1 DAY", "red", 760, 0.1, 66), S("GONE THE NEXT DAY", "white", 890, 0.3, 70)]),
   full(V + "18392.mp4", items=[S("SILICON VALLEY BANK", "yellow", 880, 0.1, 68)]),
   full(V + "9490.mp4"),
   full(V + "33805.mp4")],
   hl=["$42 billion", "gone"], sfx=[["slam", 0.05]],
   say="Forty-two billion dollars pulled out in one day. The bank was gone the next."),
 L("Silicon Valley Bank: $209 billion, the startups' bank.", [
   full(V + "171998.mp4", items=[S("$209 BILLION IN ASSETS", "yellow", 880, 0.1, 70)]),
   full(V + "262071.mp4", items=[S("THE STARTUPS' BANK", "white", 880, 0.1, 74)]),
   full(V + "23355.mp4"),
   full(V + "260580.mp4")],
   hl=["$209 billion,"], say="Silicon Valley Bank: two hundred nine billion dollars, the startups' bank."),
 L("It parked deposits in long-term bonds. Then rates rose.", [
   full(V + "41263.mp4", items=[S("DEPOSITS → LONG-TERM BONDS", "white", 880, 0.1, 58)]),
   full(V + "31251.mp4", items=[S("INTEREST RATES RISE", "red", 880, 0.1, 72)]),
   full(V + "209838.mp4"),
   full(V + "240062.mp4")],
   hl=["rates rose."]),
 L("March 2023: it sells bonds at a $1.8 billion loss.", [
   full(V + "166289.mp4", items=[S("MARCH 2023", "white", 760, 0.1, 76), S("$1.8 BILLION LOSS", "red", 890, 0.3, 80)]),
   full(V + "3133.mp4"),
   full(V + "268230.mp4", items=[S("BOND SALE AT A LOSS", "yellow", 880, 0.1, 70)]),
   full(V + "380334.mp4")],
   hl=["$1.8 billion"], say="March twenty twenty-three: it sells bonds at a one point eight billion dollar loss."),
 L("Big investors warn startups to pull their money out.", [
   full(V + "202987.mp4", items=[S("\"PULL YOUR MONEY\"", "red", 880, 0.1, 76)]),
   full(V + "47743.mp4"),
   full(V + "134872.mp4", items=[S("A RUN BY SMARTPHONE", "yellow", 880, 0.1, 70)]),
   full(V + "36705.mp4")],
   hl=["warn"]),
 L("March 10: regulators seize it. $100 billion more was leaving.", [
   full(V + "150883.mp4", items=[S("MARCH 10, 2023", "white", 760, 0.1, 72), S("SEIZED", "red", 890, 0.3, 96)], flash=0.3, dim=0.15),
   flow(V + "16401.mp4", ["BOND LOSS: $1.8 BILLION", "MARCH 9: $42 BILLION OUT", "MARCH 10: $100 BILLION MORE QUEUED"], ["white", "red", "red"]),
   full(V + "390146.mp4")],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["seize", "$100 billion"],
   say="March tenth: regulators seize it. A hundred billion dollars more was leaving."),
 L("The twist? About 89% of deposits weren't insured. All were covered.", [
   full(V + "120177.mp4", items=[S("≈ 89% UNINSURED", "red", 880, 0.1, 80)]),
   full(V + "30084.mp4", items=[S("ALL DEPOSITS GUARANTEED", "yellow", 880, 0.1, 64)]),
   full(V + "178648.mp4", items=[S("FDIC COST: ≈ $20 BILLION", "white", 880, 0.1, 62)]),
   full(V + "377885.mp4")],
   twist=True, hl=["89%", "covered."], sfx=[["slam", 1.3]],
   say="The twist? About eighty-nine percent of deposits weren't insured. All were covered."),
 OUT("crash")])

if __name__ == "__main__":
    for spec in (penn, poseidon, zzzz, conti, svb):
        json.dump(spec, open(f"specs/{spec['id']}.json", "w"), indent=1, ensure_ascii=False)
        print("wrote", spec["id"])
