"""v3.1 specs (~30 s) for 31 Dec 2026 - 6 Jan 2027: Union Générale (1882), Panic of 1837, Baring crisis (1890),
Equity Funding (1973), Raj Rajaratnam / Galleon (2009-2011).
Facts checked 2026-12-19 (sources loaded with WebFetch):
- Union Générale: wikiwand Paris_Bourse_crash_of_1882 (shares 500 francs in 1879 -> over 3,000 at the peak; cash price
  3,040 -> 800 francs between 5 and 14 January 1882; 7 of 60 brokers completely bankrupt; Banque de France loan prevented
  the closure of the exchange; recession until the end of the decade), citeco.fr (Catholic bank founded 1878),
  The Spectator 23 Dec 1882 (Bontoux trial: guilty, five years' imprisonment, appealed).
- Panic of 1837: wikiwand Panic_of_1837 (Specie Circular of 1836, Jackson executive order: western land only for gold
  and silver; cotton -25% in Feb-March 1837; depositors rushed banks; 10 May 1837 New York banks ran out of gold and
  silver and suspended specie payments; 343 of 850 banks closed entirely, 62 partially; New York losses nearly $100m
  within two months; Van Buren became president in March 1837, weeks before; recession nearly seven years).
- Baring crisis: bankunderground.co.uk 2016 (liabilities £15.7m end Oct 1890, capital £4m; £8.3m of Argentine
  securities; helped channel £140m to Argentina 1885-1890; guarantee fund £17.1m; Lidderdale governor; Banque de France
  £3m gold; rescue announced 15 Nov 1890), wikiwand Panic_of_1890 (Argentine GDP -11% 1890-91; Rothschild: London
  private banking might have collapsed), cityam.com (Barings founded 1762; 1995 losses £827m; bought by ING for £1).
- Equity Funding: wikiwand Equity_Funding (more than 60,000 bogus policies sold to reinsurers; claimed assets $500m by
  1972; computer system dedicated to fictitious policies; stock over $28 on 9 March 1973; bankrupt 5 April 1973;
  Secrist and Dirks exposed it; Dirks charged, acquitted by the Supreme Court; Goldblum 8 years; 22 convicted or
  pleaded guilty), moneyweek.com (faked deaths of fake policyholders; investors lost about $300m; SEC suspended trading).
- Rajaratnam: npr.org 13 Oct 2011 (11 years, the longest insider trading sentence; $10m fine; more than $60m of
  profits/avoided losses), money.cnn.com (guilty 11 May 2011 on all 14 counts; $53.8m forfeiture), abajournal.com
  (billionaire; wiretaps never before used against significant insider trading on Wall Street), pbs.org (arrested
  Friday 16 Oct 2009; case built on wiretaps). Galleon size disputed ($3.7bn PBS vs $7bn CNN) -> "billions"."""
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
    m = sorted(glob.glob(f"images/{reel}/{glob.escape(prefix)}*"))
    if not m: raise SystemExit(f"missing image {reel}/{prefix}")
    return m[0]

# ---------------------------------------------------------------- 41 Union Générale
R = "41_uniongenerale"; N = f"images/{R}/pixabay_"
def ug(prefix, cap, items=None, **kw): return full(cm(R, prefix), cap + PD, items, grain=True, **kw)
def px(i, items=None, **kw): return full(N + f"{i}.mp4", items=items, bw=True, grain=True, **kw)
BOURSE = "Paris Bourse, 19th-century print"
union = head("41_uniongenerale_v3", "RICH TO RUIN", [
 L("3,040 francs a share. Nine days later: 800.", [
   ug("Intérieur de la Bourse. La corbeille", "Honoré Daumier, Croquis de Bourse",
      [S("3,040 → 800 FRANCS", "yellow", 760, 0.1, 80), S("IN 9 DAYS", "red", 890, 0.3, 90)]),
   px(62461, [S("PARIS, JANUARY 1882", "white", 880, 0.1, 64)]),
   ug("Intérieur de la Bourse de Paris. IFF", "Interior of the Paris Bourse, c. 1830", mode="fit"),
   px(151868)],
   hl=["3,040", "800."], sfx=[["slam", 0.05]],
   say="Three thousand and forty francs a share. Nine days later: eight hundred."),
 L("1878: a new Catholic bank opens. The Union Générale.", [
   ug("Gezicht op het beursgebouw te Parijs, RP-P-2018-3236", BOURSE,
      [S("1878", "white", 760, 0.1, 84), S("UNION GÉNÉRALE", "yellow", 890, 0.3, 76)], mode="fit"),
   px(36071, [S("A CATHOLIC BANK", "yellow", 880, 0.1, 72)]),
   px(30121),
   px(41146)],
   hl=["1878:"], say="Eighteen seventy-eight: a new Catholic bank opens. The Union Générale."),
 L("In 1879, its shares sell for 500 francs.", [
   ug("Gezicht op het beursgebouw te Parijs, RP-P-2018-3233", BOURSE,
      [S("1879: 500 FRANCS", "yellow", 880, 0.1, 80)], mode="fit"),
   px(207982),
   px(28201, [S("A SHARE", "white", 880, 0.1, 72)]),
   px(136740)],
   hl=["500 francs."], say="In eighteen seventy-nine, its shares sell for five hundred francs."),
 L("Then the price climbs past 3,000 francs.", [
   ug("Handelaars in de Beurs van Parijs", "Traders at the Paris Bourse, 19th-century print",
      [S("OVER 3,000 FRANCS", "yellow", 880, 0.1, 76)], mode="fit"),
   board(N + "33805.mp4", [S("1879: 500 F", "white", 640, 0.05, 66), S("JAN 5, 1882: 3,040 F", "yellow", 820, 0.35, 66),
                          S("JAN 14, 1882: 800 F", "red", 1000, 0.7, 66)], w=2),
   ug("Gezicht op het beursgebouw te Parijs, RP-P-2018-3234", BOURSE, mode="fit"),
   px(130878, [S("×6 IN ABOUT 3 YEARS", "yellow", 880, 0.1, 70)])],
   hl=["3,000"], say="Then the price climbs past three thousand francs."),
 L("January 1882: the shares collapse. So does the bank.", [
   px(165790, [S("JANUARY 1882", "white", 760, 0.1, 76), S("COLLAPSE", "red", 890, 0.3, 96)], flash=0.3, dim=0.15),
   flow(N + "166289.mp4", ["JAN 5: 3,040 FRANCS", "JAN 14: 800 FRANCS", "THE BANK GOES UNDER"], ["yellow", "red", "red"]),
   ug("Intérieur de la bourse - DPLA", "Honoré Daumier, the brokers' corbeille", mode="fit"),
   px(62457)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["collapse."],
   say="January eighteen eighty-two: the shares collapse. So does the bank."),
 L("Seven stockbrokers go bust. The Banque de France steps in.", [
   ug("Gezicht op het beursgebouw te Parijs, RP-P-2018-3237", BOURSE,
      [S("7 BROKERS BANKRUPT", "red", 880, 0.1, 78)], mode="fit"),
   px(172472),
   px(198079, [S("BANQUE DE FRANCE LOAN", "yellow", 880, 0.1, 66)]),
   px(17399, [S("THE BOURSE STAYS OPEN", "white", 880, 0.1, 66)])],
   hl=["Seven", "Banque de France"]),
 L("The twist? Its founder got five years in prison.", [
   px(20773, [S("FOUNDER: PAUL EUGÈNE BONTOUX", "white", 880, 0.1, 54)]),
   px(55607, [S("DEC 1882: 5 YEARS", "red", 880, 0.1, 80)]),
   px(141825, [S("FRANCE: A SLUMP UNTIL THE LATE 1880s", "yellow", 880, 0.1, 50)]),
   px(28035)],
   twist=True, hl=["five years"], sfx=[["slam", 1.3]]),
 OUT("fall")])

# ---------------------------------------------------------------- 42 Panic of 1837
R = "42_panic1837"; P = f"images/{R}/pixabay_"
def pn(prefix, cap, items=None, **kw): return full(cm(R, prefix), cap + PD, items, grain=True, **kw)
def pp(i, items=None, **kw): return full(P + f"{i}.mp4", items=items, bw=True, grain=True, **kw)
panic = head("42_panic1837_v3", "THE CRASH", [
 L("850 American banks. 343 closed for good.", [
   pn("The times panic 1837", "\"The Times\", 1837 lithograph",
      [S("850 US BANKS", "white", 760, 0.1, 84), S("343 CLOSED", "red", 890, 0.3, 96)], mode="fit"),
   pp(20459),
   pn("Panic1837", "Whig poster on the 1837 depression", mode="fit"),
   full(P + "69279.mp4", items=[S("62 MORE FAILED PARTLY", "yellow", 880, 0.1, 66)])],
   hl=["850", "343"], sfx=[["slam", 0.05]],
   say="Eight hundred fifty American banks. Three hundred forty-three closed for good."),
 L("1836: public land, payable in gold or silver only.", [
   full(P + "164394.mp4", items=[S("1836", "white", 760, 0.1, 84), S("GOLD OR SILVER ONLY", "yellow", 890, 0.3, 72)]),
   pp(28365, [S("THE SPECIE CIRCULAR", "white", 880, 0.1, 70)]),
   pn("Specie-banknote-philadelphia", "Philadelphia fractional note, 1837", mode="fit"),
   pp(784)],
   hl=["gold", "silver"], say="Eighteen thirty-six: public land, payable in gold or silver only."),
 L("Early 1837: cotton prices fall 25%.", [
   pp(219313, [S("COTTON -25%", "red", 880, 0.1, 90)]),
   pp(30333, [S("FEB-MARCH 1837", "white", 880, 0.1, 74)]),
   board(P + "33805.mp4", [S("1836: LAND FOR GOLD ONLY", "white", 620, 0.05, 56), S("1837: COTTON -25%", "red", 800, 0.35, 62),
                          S("MAY 1837: BANKS SUSPEND", "red", 980, 0.7, 60)], w=2),
   pp(17285)],
   hl=["25%."], say="Early eighteen thirty-seven: cotton prices fall twenty-five percent."),
 L("Depositors rush the banks to get their money out.", [
   pn("6 cents. Humbug glory bank", "\"Humbug Glory Bank\" satirical note, 1837", mode="fit"),
   pp(145508, [S("BANK RUNS", "red", 880, 0.1, 90)]),
   pn("New edition of MacBeth", "\"Bank-oh's! Ghost\", 1837 cartoon", mode="fit"),
   pp(20265)],
   hl=["rush"]),
 L("May 10, 1837: New York's banks run out of gold and silver.", [
   pp(107240, [S("MAY 10, 1837", "white", 760, 0.1, 80), S("NO GOLD. NO SILVER.", "red", 890, 0.3, 76)], flash=0.3, dim=0.15),
   flow(P + "166289.mp4", ["NEW YORK BANKS RUN DRY", "COIN PAYMENTS SUSPENDED", "343 OF 850 US BANKS CLOSE"], ["white", "red", "red"]),
   pn("Mock Shinplaster", "Mock \"shinplaster\" note, 1837", mode="fit"),
   pp(22070)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["May 10,", "gold"],
   say="May tenth, eighteen thirty-seven: New York's banks run out of gold and silver."),
 L("In two months, New York loses nearly $100 million.", [
   pn("Uncle Sam Sick", "\"Uncle Sam Sick with La Grippe\", 1837", [S("≈ $100 MILLION LOST", "red", 880, 0.1, 74)], mode="fit"),
   full(P + "107242.mp4", bw=True, grain=True),
   pp(27197, [S("IN JUST 2 MONTHS", "white", 880, 0.1, 74)]),
   pp(159611)],
   hl=["$100 million."], say="In two months, New York loses nearly a hundred million dollars."),
 L("The twist? It hit weeks after Van Buren took office.", [
   pn("Martin Van Buren MET", "Martin Van Buren, c. 1837", [S("PRESIDENT SINCE MARCH 1837", "yellow", 880, 0.1, 58)]),
   pn("Capitol fashions for 1837", "\"Capitol Fashions for 1837\", cartoon", mode="fit"),
   pp(20458, [S("A SLUMP OF NEARLY 7 YEARS", "red", 880, 0.1, 62)]),
   pp(130878)],
   twist=True, hl=["Van Buren"], sfx=[["slam", 1.3]]),
 OUT("crash")])

# ---------------------------------------------------------------- 43 Baring crisis 1890
R = "43_baring1890"; B = f"images/{R}/pixabay_"
AGN = "Archivo General de la Nación Argentina 1890 aprox Buenos Aires, "
def bc(prefix, cap, items=None, **kw): return full(cm(R, prefix), cap + PD, items, grain=True, **kw)
def bp(i, items=None, **kw): return full(B + f"{i}.mp4", items=items, bw=True, grain=True, **kw)
baring = head("43_baring1890_v3", "RICH TO RUIN", [
 L("£15.7 million owed. Only £4 million of capital.", [
   bc("Barings circular letter of credit", "Baring Brothers letter of credit, 1892",
      [S("OWED: £15.7 MILLION", "red", 760, 0.1, 74), S("CAPITAL: £4 MILLION", "yellow", 890, 0.3, 70)], mode="fit"),
   bp(200245),
   bc("Entrance to Bishopsgate", "Bishopsgate, London, 1890 · Philip Norman", [S("LONDON, 1890", "white", 880, 0.1, 74)]),
   full(B + "19742.mp4")],
   hl=["£15.7 million", "£4 million"], sfx=[["slam", 0.05]],
   say="Fifteen point seven million pounds owed. Only four million of capital."),
 L("Barings: a London bank since 1762.", [
   bc("BaringBaringWall", "Francis Baring (left) with John Baring and Charles Wall",
      [S("BARINGS", "white", 760, 0.1, 84), S("SINCE 1762", "yellow", 890, 0.3, 84)], mode="fit"),
   bp(202370),
   full(B + "18792.mp4"),
   bp(197658, [S("128 YEARS OLD", "yellow", 880, 0.1, 80)])],
   hl=["1762."], say="Barings: a London bank since seventeen sixty-two."),
 L("It channels £140 million into Argentina in five years.", [
   bc(AGN + "Puerto", "Port of Buenos Aires, c. 1890", [S("£140 MILLION", "yellow", 760, 0.1, 84), S("INTO ARGENTINA", "white", 890, 0.3, 72)]),
   bc(AGN + "Desembarco", "Buenos Aires, c. 1890"),
   bp(111330, [S("1885 → 1890", "white", 880, 0.1, 80)]),
   bc(AGN + "Plaza de mayo", "Plaza de Mayo, Buenos Aires, c. 1890")],
   hl=["£140 million"], say="It channels a hundred forty million pounds into Argentina in five years."),
 L("Then Argentina falters. Barings is stuck with £8.3 million.", [
   bc(AGN + "casa de Gobierno", "Casa Rosada, Buenos Aires, c. 1890", [S("ARGENTINA: GDP -11%", "red", 880, 0.1, 72)]),
   bc(AGN + "Recova Nueva", "Buenos Aires, c. 1890", [S("£8.3M STUCK AT BARINGS", "red", 880, 0.1, 66)]),
   bp(74678),
   bp(311)],
   hl=["£8.3 million"], say="Then Argentina falters. Barings is stuck with eight point three million pounds."),
 L("November 1890: Barings faces bankruptcy.", [
   bp(16160, [S("NOVEMBER 1890", "white", 760, 0.1, 76), S("BANKRUPTCY LOOMS", "red", 890, 0.3, 80)], flash=0.3, dim=0.15),
   flow(B + "166289.mp4", ["ARGENTINA FALTERS", "BARINGS CAN'T PAY £15.7M", "ALL OF LONDON AT RISK"], ["white", "red", "red"]),
   bc("Borough station, 1890", "Borough station, London, 1890", mode="fit"),
   bp(28236)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["bankruptcy."],
   say="November eighteen ninety: Barings faces bankruptcy."),
 L("The Bank of England raises a £17.1 million rescue fund.", [
   bc("William lidderdale", "William Lidderdale, c. 1891 · Walery", [S("BANK OF ENGLAND GOVERNOR", "white", 880, 0.1, 60)], cy=0.3),
   full(B + "165407.mp4", items=[S("£17.1 MILLION FUND", "yellow", 880, 0.1, 76)]),
   bp(21472, [S("LONDON'S BANKS CHIP IN", "white", 880, 0.1, 66)]),
   full(B + "277099.mp4", items=[S("+ £3M GOLD FROM FRANCE", "yellow", 880, 0.1, 66)])],
   hl=["£17.1 million"], say="The Bank of England raises a seventeen point one million pound rescue fund."),
 L("The twist? 105 years later, one trader sank Barings for good.", [
   full(B + "204306.mp4", items=[S("1995: £827M LOST", "red", 880, 0.1, 80)]),
   full(B + "5438.mp4", items=[S("ONE ROGUE TRADER", "white", 880, 0.1, 74)]),
   full(B + "33805.mp4", items=[S("SOLD TO ING FOR £1", "yellow", 880, 0.1, 78)]),
   bp(102852)],
   twist=True, hl=["105 years", "one trader"], sfx=[["slam", 1.3]],
   say="The twist? A hundred and five years later, one trader sank Barings for good."),
 OUT("fall")])

# ---------------------------------------------------------------- 44 Equity Funding
E = "images/44_equityfunding/pixabay_"
def ep(i, items=None, **kw): return full(E + f"{i}.mp4", items=items, **kw)
equity = head("44_equityfunding_v3", "THE SCAM", [
 L("Over 60,000 insurance policies. The customers didn't exist.", [
   ep(349087, [S("60,000+ POLICIES", "yellow", 760, 0.1, 80), S("ALL FAKE", "red", 890, 0.3, 96)]),
   ep(1334, [S("EQUITY FUNDING, 1973", "white", 880, 0.1, 66)]),
   ep(165790)],
   hl=["60,000", "didn't exist."], sfx=[["slam", 0.05]],
   say="Over sixty thousand insurance policies. The customers didn't exist."),
 L("Equity Funding claimed $500 million in assets.", [
   ep(91744, [S("CLAIMED: $500 MILLION", "yellow", 880, 0.1, 72)]),
   ep(87146, [S("A WALL STREET DARLING", "white", 880, 0.1, 66)]),
   ep(7128)],
   hl=["$500 million"], say="Equity Funding claimed five hundred million dollars in assets."),
 L("One computer system existed only to invent policies.", [
   ep(107140, [S("A COMPUTER FOR FAKES", "red", 880, 0.1, 72)]),
   ep(5364),
   ep(8573, [S("FICTITIOUS POLICIES", "yellow", 880, 0.1, 70)]),
   ep(28320)],
   hl=["invent"]),
 L("It sold fakes to reinsurers, and faked deaths for payouts.", [
   ep(13477, [S("SOLD TO REINSURERS", "yellow", 880, 0.1, 72)]),
   ep(163333, [S("FAKE DEATHS", "red", 880, 0.1, 90)]),
   ep(50826),
   ep(1210, [S("DEATH BENEFITS COLLECTED", "white", 880, 0.1, 60)])],
   hl=["faked deaths"]),
 L("March 1973: ex-employee Ron Secrist blows the whistle.", [
   ep(5393, [S("MARCH 1973", "white", 760, 0.1, 80), S("A WHISTLEBLOWER", "yellow", 890, 0.3, 74)]),
   ep(131992),
   ep(88697, [S("MARCH 9: STOCK OVER $28", "yellow", 880, 0.1, 66)]),
   ep(170043)],
   hl=["whistle."], say="March nineteen seventy-three: ex-employee Ron Secrist blows the whistle."),
 L("April 5, 1973: bankrupt. Investors lose about $300 million.", [
   ep(33805, [S("APRIL 5, 1973", "white", 760, 0.1, 76), S("BANKRUPT", "red", 890, 0.3, 96)], flash=0.3, dim=0.15),
   flow(E + "166289.mp4", ["THE SEC HALTS TRADING", "APRIL 5: BANKRUPTCY", "INVESTORS: ≈ $300M LOST"], ["white", "red", "red"]),
   ep(25832),
   ep(5438, [S("22 CONVICTED OR PLEADED GUILTY", "yellow", 880, 0.1, 54)])],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["bankrupt.", "$300 million."],
   say="April fifth, nineteen seventy-three: bankrupt. Investors lose about three hundred million dollars."),
 L("The twist? The analyst who exposed it got charged.", [
   ep(72883, [S("THE ANALYST: CHARGED", "red", 880, 0.1, 74)]),
   ep(312092, [S("LATER ACQUITTED BY THE SUPREME COURT", "yellow", 880, 0.1, 50)]),
   ep(1335, [S("THE BOSS: 8 YEARS", "white", 880, 0.1, 76)])],
   twist=True, hl=["got charged."], sfx=[["slam", 1.3]]),
 OUT("scam")])

# ---------------------------------------------------------------- 45 Raj Rajaratnam / Galleon
G = "images/45_rajaratnam/pixabay_"
def gp(i, items=None, **kw): return full(G + f"{i}.mp4", items=items, **kw)
galleon = head("45_rajaratnam_v3", "THE SCAM", [
 L("Over $60 million from secret tips. Then the tapes played.", [
   gp(107142, [S("$60M+ FROM SECRET TIPS", "yellow", 760, 0.1, 70), S("CAUGHT ON TAPE", "red", 890, 0.3, 84)]),
   gp(287988),
   gp(33219, [S("FBI WIRETAPS", "red", 880, 0.1, 84)]),
   gp(10866)],
   hl=["$60 million", "tapes"], sfx=[["slam", 0.05]],
   say="Over sixty million dollars from secret tips. Then the tapes played."),
 L("Raj Rajaratnam ran Galleon, a hedge fund worth billions.", [
   gp(202824, [S("GALLEON GROUP", "white", 760, 0.1, 80), S("BILLIONS MANAGED", "yellow", 890, 0.3, 76)]),
   gp(307616),
   gp(272511, [S("NEW YORK", "white", 880, 0.1, 80)]),
   gp(366409)],
   hl=["billions."]),
 L("Insiders fed him secrets before the news went public.", [
   gp(202987, [S("INSIDE TIPS", "red", 880, 0.1, 88)]),
   gp(191304),
   gp(188102, [S("TRADE BEFORE THE NEWS", "yellow", 880, 0.1, 70)]),
   gp(142363)],
   hl=["secrets"]),
 L("But the FBI was listening. Wiretaps, a first for Wall Street.", [
   gp(8576, [S("COURT-APPROVED WIRETAPS", "yellow", 880, 0.1, 64)]),
   gp(118788),
   gp(156078, [S("A FIRST FOR INSIDER TRADING", "white", 880, 0.1, 58)]),
   gp(238449)],
   hl=["listening.", "Wiretaps,"]),
 L("October 2009: the billionaire is arrested.", [
   gp(336086, [S("OCTOBER 2009", "white", 760, 0.1, 80), S("ARRESTED", "red", 890, 0.3, 96)]),
   gp(10853),
   gp(17257),
   gp(7260)],
   hl=["arrested."], say="October two thousand nine: the billionaire is arrested."),
 L("May 2011: guilty on all 14 counts.", [
   gp(72883, [S("MAY 2011", "white", 760, 0.1, 80), S("GUILTY", "red", 890, 0.3, 100)], flash=0.3, dim=0.15),
   flow(G + "33805.mp4", ["TIPS FROM INSIDERS", "TRADES BEFORE THE NEWS", "GUILTY ON 14 COUNTS"], ["white", "red", "red"]),
   gp(86347)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["guilty", "14 counts."],
   say="May twenty eleven: guilty on all fourteen counts."),
 L("The twist? 11 years: a record for insider trading.", [
   gp(19799, [S("11 YEARS IN PRISON", "red", 880, 0.1, 80)]),
   gp(5438, [S("$10M FINE + $53.8M FORFEITED", "yellow", 880, 0.1, 58)]),
   gp(308077, [S("LONGEST INSIDER-TRADING SENTENCE", "white", 880, 0.1, 52)]),
   gp(88697)],
   twist=True, hl=["11 years:", "record"], sfx=[["slam", 1.3]],
   say="The twist? Eleven years: a record for insider trading."),
 OUT("scam")])

if __name__ == "__main__":
    for spec in (union, panic, baring, equity, galleon):
        json.dump(spec, open(f"specs/{spec['id']}.json", "w"), indent=1, ensure_ascii=False)
        print("wrote", spec["id"])
