"""v3.1 specs (~30 s) for 7-13 Jan 2027: WorldCom (2002-2005), Iceland's banks (2008), BCCI (1991),
Argentina's corralito (2001), Dutch East India Company (1602-1799).
Facts checked 2026-12-26 (sources loaded with WebFetch):
- WorldCom: pbs.org 22 Jul 2002 (stock $64 in 1999, closed at 9 cents; filing listed over $107bn in assets; ~60,000
  workers), money.cnn.com 19 Jul 2002 (largest US bankruptcy; 60,000 people in 65 countries; $3.8bn of expenses
  improperly booked, revealed 25 June), irishtimes.com / cbsnews.com (an $11bn fraud; 25 years), en.wikipedia
  Bernie_Ebbers (guilty 15 March 2005 on 9 counts: conspiracy, securities fraud, 7 false filings; sentenced 13 July
  2005; bankruptcy 21-22 July 2002), ebsco research starter (whistleblowers led by internal auditor Cynthia Cooper).
- Iceland: wikiwand Icelandic_financial_crisis (bank assets > 11x GDP mid-2008; external debt €50bn, > 7x GDP;
  market cap -90%+; > half a million foreign depositors; largest banking collapse relative to the economy),
  en.wikipedia Timeline_of_the_Icelandic_financial_crisis (FME took Landsbanki 7 Oct, Glitnir 8 Oct, Kaupthing 9 Oct
  2008), pulse.ng/AFP 2018 (krona lost more than half its value; $2.1bn IMF package, first Western country since
  Britain in 1976; a quarter of Icelanders lost savings; Lehman 15 Sept 2008).
- BCCI: en.wikipedia Bank_of_Credit_and_Commerce_International (founded 1972, registered in Luxembourg, run from
  London/Karachi; 400+ branches in 78 countries, assets > $20bn, 7th-largest private bank; liquidation ordered
  5 July 1991, about a million depositors affected; police nickname; Dec 1991 guilty plea, $550m of US assets
  forfeited; losses est. $10-17bn; ~75% recovered by 2013), moneyweek.com (73 countries -> "70+"; phoney loans,
  new deposits paying old ones). No unconvicted individual is named.
- Argentina: batimes.com.ar (corralito announced 1 Dec 2001 by Cavallo, 250 pesos a week; ~$18bn withdrawn in 2001;
  dollar savings converted at 1.40 pesos; De la Rua resigned ~20 Dec), en.wikipedia Argentine_default (peg 1:1;
  record default of ~$100bn (CEPR) - page also gives $132bn -> "about $100 billion"; De la Rua fled by helicopter;
  Puerta, Rodriguez Saa, Duhalde -> "4 presidents in 2 weeks"; peso nearly 4 per dollar in 2002; poverty 57.5% Oct 2002).
- VOC: worldhistory.org (charter 1602; 1,143 investors in the August 1602 offering; dissolved 31 Dec 1799),
  en.wikipedia Dutch_East_India_Company (dividends ~18% of capital for almost 200 years; 4,785 ships 1602-1796;
  1780 war cut the fleet in half, damages up to f43m; possessions and debt taken over by the Batavian Republic),
  globalfinancialdata.com (no dividends after 1782; nationalised 1 March 1796)."""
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

# ---------------------------------------------------------------- 46 WorldCom
W = "images/46_worldcom/pixabay_"
def wp(i, items=None, **kw): return full(W + f"{i}.mp4", items=items, **kw)
worldcom = head("46_worldcom_v3", "THE SCAM", [
 L("$64 a share. Three years later: 9 cents.", [
   wp(46922, [S("$64 → 9¢", "yellow", 760, 0.1, 96), S("WORLDCOM", "red", 890, 0.3, 90)]),
   wp(204292),
   wp(120177, [S("1999: $64 A SHARE", "white", 880, 0.1, 70)]),
   wp(5438, [S("JULY 2002: 9 CENTS", "red", 880, 0.1, 70)])],
   hl=["$64", "9 cents."], sfx=[["slam", 0.05]],
   say="Sixty-four dollars a share. Three years later: nine cents."),
 L("WorldCom: a telecom giant with 60,000 employees.", [
   wp(43511, [S("WORLDCOM", "white", 760, 0.1, 84), S("60,000 EMPLOYEES", "yellow", 890, 0.3, 72)]),
   wp(14906),
   wp(371755, [S("65 COUNTRIES", "white", 880, 0.1, 76)]),
   wp(190319, offset=3)],
   hl=["60,000"], say="WorldCom: a telecom giant with sixty thousand employees."),
 L("Its books hid an $11 billion accounting fraud.", [
   wp(5441, [S("$11 BILLION", "red", 880, 0.1, 96)]),
   wp(9788),
   wp(293084, [S("ACCOUNTING FRAUD", "yellow", 880, 0.1, 72)]),
   wp(10822)],
   hl=["$11 billion"], say="Its books hid an eleven billion dollar accounting fraud."),
 L("Billions in costs were hidden to fake profits.", [
   wp(5619, [S("COSTS HIDDEN", "red", 880, 0.1, 84)]),
   wp(1046),
   flow(W + "33805.mp4", ["REAL COSTS", "HIDDEN IN THE BOOKS", "= FAKE PROFITS"], ["white", "red", "yellow"]),
   wp(50625)],
   hl=["fake profits."]),
 L("June 2002: an internal audit team finds it.", [
   wp(242599, [S("JUNE 2002", "white", 760, 0.1, 80), S("INTERNAL AUDIT", "yellow", 890, 0.3, 76)]),
   wp(377885),
   wp(197208, [S("$3.8 BILLION FOUND FIRST", "yellow", 880, 0.1, 62)]),
   wp(14900)],
   hl=["internal audit"], say="June two thousand two: an internal audit team finds it."),
 L("July 2002: bankrupt. $107 billion, a US record.", [
   wp(245898, [S("JULY 2002", "white", 760, 0.1, 80), S("BANKRUPT", "red", 890, 0.3, 100)], flash=0.3, dim=0.15),
   flow(W + "166289.mp4", ["JUNE 25: $3.8B REVEALED", "JULY 21: BANKRUPT", "$107B OF ASSETS"], ["white", "red", "red"]),
   wp(266592),
   wp(165790, [S("LARGEST US BANKRUPTCY (THEN)", "yellow", 880, 0.1, 54)])],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["bankrupt.", "$107 billion,"],
   say="July two thousand two: bankrupt. One hundred seven billion dollars, a US record."),
 L("The twist? CEO Bernie Ebbers got 25 years.", [
   wp(1985, [S("GUILTY: MARCH 2005", "white", 880, 0.1, 72)]),
   wp(162047, [S("25 YEARS", "red", 880, 0.1, 100)]),
   wp(254922, [S("FRAUD, CONSPIRACY, FALSE FILINGS", "yellow", 880, 0.1, 50)]),
   wp(314558)],
   twist=True, hl=["25 years."], sfx=[["slam", 1.3]],
   say="The twist? CEO Bernie Ebbers got twenty-five years."),
 OUT("scam")])

# ---------------------------------------------------------------- 47 Iceland 2008
I = "images/47_iceland/pixabay_"
def ip(i, items=None, **kw): return full(I + f"{i}.mp4", items=items, **kw)
iceland = head("47_iceland_v3", "THE CRASH", [
 L("Three banks, worth 11 times their country's economy.", [
   ip(91362, [S("BANKS = 11× GDP", "yellow", 760, 0.1, 90), S("ICELAND, 2008", "red", 890, 0.3, 84)]),
   ip(264833),
   ip(354820, [S("3 BANKS", "white", 880, 0.1, 90)]),
   ip(4853)],
   hl=["11 times"], sfx=[["slam", 0.05]],
   say="Three banks, worth eleven times their country's economy."),
 L("Iceland: a tiny island with giant banks.", [
   ip(255532, [S("ICELAND", "white", 760, 0.1, 90), S("GIANT BANKS", "yellow", 890, 0.3, 84)]),
   ip(47617),
   ip(17399, [S("KAUPTHING · LANDSBANKI · GLITNIR", "white", 880, 0.1, 44)]),
   ip(264488)],
   hl=["giant banks."]),
 L("They owed €50 billion abroad: seven times GDP.", [
   ip(5433, [S("€50 BILLION OWED", "red", 880, 0.1, 80)]),
   ip(133366),
   ip(21439, [S("500,000+ FOREIGN SAVERS", "yellow", 880, 0.1, 62)]),
   ip(216470, [S("7× GDP", "red", 880, 0.1, 96)])],
   hl=["€50 billion"], say="They owed fifty billion euros abroad: seven times GDP."),
 L("September 2008: Lehman falls. Credit freezes.", [
   ip(3376, [S("SEPT 15, 2008", "white", 760, 0.1, 80), S("LEHMAN FALLS", "red", 890, 0.3, 84)]),
   ip(147533),
   ip(150938, [S("CREDIT FREEZES", "yellow", 880, 0.1, 80)]),
   ip(112643)],
   hl=["Lehman", "freezes."], say="September two thousand eight: Lehman falls. Credit freezes."),
 L("October 7 to 9: all three banks collapse.", [
   ip(281226, [S("OCT 7-9, 2008", "white", 760, 0.1, 80), S("3 BANKS GONE", "red", 890, 0.3, 96)], flash=0.3, dim=0.15),
   flow(I + "166289.mp4", ["OCT 7: LANDSBANKI", "OCT 8: GLITNIR", "OCT 9: KAUPTHING"], ["red", "red", "red"]),
   ip(150945),
   ip(8594)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["collapse."],
   say="October seventh to ninth: all three banks collapse."),
 L("The krona loses over half its value.", [
   ip(110975, [S("KRÓNA: -50%+", "red", 880, 0.1, 96)]),
   ip(91260, offset=2),
   board(I + "33805.mp4", [S("STOCK MARKET VALUE", "white", 680, 0.05, 66), S("-90%+", "red", 860, 0.35, 120)], w=2),
   ip(109791, [S("A QUARTER OF ICELANDERS LOST SAVINGS", "yellow", 880, 0.1, 44)])],
   hl=["half"]),
 L("The twist? The first Western IMF bailout since 1976.", [
   ip(16401, [S("$2.1B IMF LOAN", "yellow", 880, 0.1, 84)]),
   ip(373945, [S("FIRST SINCE BRITAIN, 1976", "white", 880, 0.1, 66)]),
   ip(353828, [S("BIGGEST BANK COLLAPSE VS ECONOMY", "red", 880, 0.1, 48)]),
   ip(74183)],
   twist=True, hl=["IMF", "1976."], sfx=[["slam", 1.3]],
   say="The twist? The first Western IMF bailout since nineteen seventy-six."),
 OUT("crash")])

# ---------------------------------------------------------------- 48 BCCI
B = "images/48_bcci/pixabay_"
def bp(i, items=None, **kw): return full(B + f"{i}.mp4", items=items, **kw)
bcci = head("48_bcci_v3", "RICH TO RUIN", [
 L("Over 70 countries. $20 billion. Shut in one day.", [
   bp(132378, [S("$20B BANK · 70+ COUNTRIES", "yellow", 760, 0.1, 60), S("SHUT IN ONE DAY", "red", 890, 0.3, 80)]),
   bp(5194),
   bp(21438, [S("BCCI", "white", 880, 0.1, 100)]),
   bp(287386)],
   hl=["70", "$20 billion.", "one day."], sfx=[["slam", 0.05]],
   say="Over seventy countries. Twenty billion dollars. Shut in one day."),
 L("1972: BCCI opens. Registered in Luxembourg, run from London.", [
   bp(131213, [S("1972", "white", 760, 0.1, 90), S("BCCI OPENS", "yellow", 890, 0.3, 84)]),
   bp(78179, [S("LUXEMBOURG", "white", 880, 0.1, 80)]),
   bp(29162, [S("LONDON", "white", 880, 0.1, 84)]),
   bp(27023)],
   hl=["1972:"], say="Nineteen seventy-two: BCCI opens. Registered in Luxembourg, run from London."),
 L("It grows to over 400 offices worldwide.", [
   bp(10854, [S("400+ OFFICES", "yellow", 880, 0.1, 90)]),
   bp(29760),
   bp(134789),
   bp(3473, [S("7TH-LARGEST PRIVATE BANK", "white", 880, 0.1, 58)])],
   hl=["400"], say="It grows to over four hundred offices worldwide."),
 L("But it hides losses. New deposits pay old ones.", [
   bp(349087, [S("HIDDEN LOSSES", "red", 880, 0.1, 84)]),
   bp(13477, offset=2, items=[S("PHONEY LOANS", "red", 880, 0.1, 84)]),
   flow(B + "33805.mp4", ["LOSSES HIDDEN", "NEW DEPOSITS IN", "OLD DEPOSITORS PAID"], ["red", "white", "yellow"]),
   bp(59138)],
   hl=["hides losses."]),
 L("July 5, 1991: regulators shut it down.", [
   bp(20459, [S("JULY 5, 1991", "white", 760, 0.1, 80), S("SHUT DOWN", "red", 890, 0.3, 100)], flash=0.3, dim=0.15),
   flow(B + "166289.mp4", ["COURT: LIQUIDATE", "OFFICES CLOSED", "≈1 MILLION DEPOSITORS HIT"], ["white", "red", "red"]),
   bp(214855),
   bp(21472)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["shut it down."],
   say="July fifth, nineteen ninety-one: regulators shut it down."),
 L("Police nicknamed it the Bank of Crooks and Criminals.", [
   bp(15129, [S("\"BANK OF CROOKS AND CRIMINALS\"", "red", 880, 0.1, 50)]),
   bp(51592, offset=2),
   bp(109146, [S("LOSSES: $10-17 BILLION (EST.)", "yellow", 880, 0.1, 56)]),
   bp(212509)],
   hl=["Crooks", "Criminals."]),
 L("The twist? The bank itself pleaded guilty in the US.", [
   bp(164603, [S("DEC 1991: GUILTY PLEA", "white", 880, 0.1, 70)]),
   bp(165407, [S("$550M OF US ASSETS FORFEITED", "yellow", 880, 0.1, 54)]),
   bp(277099),
   bp(76497, [S("≈75% RECOVERED BY 2013", "white", 880, 0.1, 62)])],
   twist=True, hl=["pleaded guilty"], sfx=[["slam", 1.3]]),
 OUT("fall")])

# ---------------------------------------------------------------- 49 Argentina 2001
A = "images/49_argentina/pixabay_"
def ap(i, items=None, **kw): return full(A + f"{i}.mp4", items=items, **kw)
argentina = head("49_argentina_v3", "THE CRASH", [
 L("250 pesos a week. From your own bank account.", [
   ap(153458, [S("250 PESOS A WEEK", "yellow", 760, 0.1, 80), S("YOUR OWN MONEY", "red", 890, 0.3, 84)]),
   ap(153460),
   ap(170042, [S("ARGENTINA", "white", 880, 0.1, 90)]),
   ap(172892)],
   hl=["250 pesos"], sfx=[["slam", 0.05]],
   say="Two hundred fifty pesos a week. From your own bank account."),
 L("Argentina, 2001: one peso is worth one dollar.", [
   ap(19309, [S("2001", "white", 760, 0.1, 90), S("1 PESO = $1", "yellow", 890, 0.3, 96)]),
   ap(197211),
   ap(62610, offset=2, items=[S("A FIXED PEG", "white", 880, 0.1, 80)]),
   ap(265446)],
   hl=["one dollar."], say="Argentina, two thousand one: one peso is worth one dollar."),
 L("Savers pull $18 billion out of the banks.", [
   ap(59137, [S("$18 BILLION WITHDRAWN", "red", 880, 0.1, 70)]),
   ap(6387),
   ap(50627, [S("IN 2001 ALONE", "white", 880, 0.1, 80)]),
   ap(84973)],
   hl=["$18 billion"], say="Savers pull eighteen billion dollars out of the banks."),
 L("December 1: accounts frozen. They call it the corralito.", [
   ap(138498, [S("DEC 1, 2001", "white", 760, 0.1, 80), S("\"CORRALITO\"", "yellow", 890, 0.3, 90)]),
   ap(1735),
   ap(6714, [S("WITHDRAWALS CAPPED", "red", 880, 0.1, 76)]),
   ap(174006)],
   hl=["frozen.", "corralito."], say="December first: accounts frozen. They call it the corralito."),
 L("December 20: riots, and the president resigns.", [
   ap(192687, [S("DEC 20, 2001", "white", 760, 0.1, 80), S("PRESIDENT RESIGNS", "red", 890, 0.3, 76)], flash=0.3, dim=0.15),
   flow(A + "166289.mp4", ["DEC 19: RIOTS", "DEC 20: DE LA RÚA QUITS", "4 PRESIDENTS IN 2 WEEKS"], ["white", "red", "red"]),
   ap(267228, [S("HE FLEES BY HELICOPTER", "yellow", 880, 0.1, 66)]),
   ap(74678)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["riots,", "resigns."],
   say="December twentieth: riots, and the president resigns."),
 L("Then a record default: about $100 billion.", [
   ap(257593, [S("RECORD DEFAULT", "red", 880, 0.1, 90)]),
   ap(91260, offset=2),
   board(A + "33805.mp4", [S("≈ $100 BILLION", "yellow", 680, 0.05, 96), S("NOT REPAID", "red", 860, 0.35, 90)], w=2),
   ap(38579)],
   hl=["record default:", "$100 billion."], say="Then a record default: about one hundred billion dollars."),
 L("The twist? Their dollars were turned into pesos at 1.40.", [
   ap(153461, [S("$1 SAVED → 1.40 PESOS", "yellow", 880, 0.1, 66)]),
   ap(268218, [S("THEN: NEARLY 4 PESOS PER $", "red", 880, 0.1, 58)]),
   ap(137550),
   ap(63970, [S("POVERTY: 57% (OCT 2002)", "white", 880, 0.1, 62)])],
   twist=True, hl=["pesos", "1.40."], sfx=[["slam", 1.3]],
   say="The twist? Their dollars were turned into pesos at one point four."),
 OUT("crash")])

# ---------------------------------------------------------------- 50 VOC
R = "50_voc"; V = f"images/{R}/pixabay_"
def vc(prefix, cap, items=None, **kw): return full(cm(R, prefix), cap + PD, items, grain=True, **kw)
def vp(i, items=None, **kw): return full(V + f"{i}.mp4", items=items, grain=True, **kw)
voc = head("50_voc_v3", "RICH TO RUIN", [
 L("18% a year, for almost 200 years. Then: bankrupt.", [
   vc("Abraham_Storck_-_Het_retourschip_Pieter", "Abraham Storck, a VOC ship, c. 1700",
      [S("≈18% A YEAR", "yellow", 760, 0.1, 90), S("THEN BANKRUPT", "red", 890, 0.3, 86)], mode="fit"),
   vp(151265, bw=True),
   vc("VOC_ship_Phenix", "The VOC ship Phenix, detail"),
   vp(30087, [S("DUTCH EAST INDIA COMPANY", "white", 880, 0.1, 54)])],
   hl=["18%", "bankrupt."], sfx=[["slam", 0.05]],
   say="Eighteen percent a year, for almost two hundred years. Then: bankrupt."),
 L("1602: the Dutch East India Company is born.", [
   vc("The_IJ_at_Amsterdam", "Willem van de Velde II, the IJ at Amsterdam",
      [S("1602", "white", 760, 0.1, 96), S("THE VOC", "yellow", 890, 0.3, 100)], mode="fit"),
   vp(30088),
   vc("Haven_van_Amsterdam_met_het_wachthuis,_RP-P-1884-A-8070", "Amsterdam harbour, 18th-century print", mode="fit"),
   vp(99964)],
   hl=["1602:"], say="Sixteen-oh-two: the Dutch East India Company is born."),
 L("The public can buy shares. 1,143 do.", [
   vp(107240, [S("SHARES FOR THE PUBLIC", "yellow", 880, 0.1, 66)]),
   vp(329349, [S("1,143 FIRST INVESTORS", "white", 880, 0.1, 66)]),
   vp(105673),
   vc("Bickerseiland", "Bickerseiland, Amsterdam, 18th-century print", mode="fit")],
   hl=["shares.", "1,143"], say="The public can buy shares. One thousand one hundred forty-three do."),
 L("Its 4,785 ships bring spices home from Asia.", [
   vc("Anoniem_(schilder)_-_Het_retourschip_Popkensburg", "Anonymous, the VOC ship Popkensburg",
      [S("4,785 SHIPS", "yellow", 880, 0.1, 90)], mode="fit"),
   vp(11690, [S("SPICES FROM ASIA", "white", 880, 0.1, 76)]),
   vc("De_handelsloge_van_de_VOC_in_Hougly", "Hendrik van Schuylenburgh, VOC lodge in Bengal, 1665", mode="fit"),
   vp(21198),
   vc("Dutch_VOC_ships_in_Chittagong", "VOC ships at Chittagong", mode="fit")],
   hl=["4,785 ships"], say="Its four thousand seven hundred eighty-five ships bring spices home from Asia."),
 L("1780: war with Britain cuts its fleet in half.", [
   vc("Dominic_Serres_-_The_Battle_of_the_Dogger_Bank", "Dominic Serres, Battle of the Dogger Bank, 1781",
      [S("1780: WAR WITH BRITAIN", "white", 760, 0.1, 66), S("FLEET HALVED", "red", 890, 0.3, 90)], mode="fit", flash=0.3, dim=0.15),
   flow(V + "166289.mp4", ["1780: WAR", "FLEET CUT IN HALF", "UP TO ƒ43M OF DAMAGE"], ["white", "red", "red"]),
   vc("Richard_Paton", "Richard Paton, Battle of the Dogger Bank, 1781", mode="fit"),
   vp(1971)],
   big=True, big_at=0.3, big_sfx="crash", drop=True, hl=["1780:", "half."],
   say="Seventeen eighty: war with Britain cuts its fleet in half."),
 L("After 1782: no more dividends. Debts pile up.", [
   vc("Zeeslag_bij_Doggersbank,_1781,_RP-P-OB", "Sea battle at the Dogger Bank, 1781 print",
      [S("NO DIVIDENDS AFTER 1782", "red", 880, 0.1, 60)], mode="fit"),
   vp(11186),
   board(V + "33805.mp4", [S("1602-1782: ≈18% A YEAR", "yellow", 640, 0.05, 56), S("AFTER 1782: 0%", "red", 820, 0.35, 76),
                          S("1796: STATE TAKES OVER", "white", 1000, 0.7, 56)], w=2),
   vp(111280)],
   hl=["no more dividends."], say="After seventeen eighty-two: no more dividends. Debts pile up."),
 L("The twist? The Dutch state inherited its debts.", [
   vc("Jan_Verbruggen_1766", "Jan Verbruggen, VOC yacht and East Indiaman, 1766",
      [S("DISSOLVED: 31 DEC 1799", "white", 880, 0.1, 66)], mode="fit"),
   vp(8625),
   vc("Anonymous_The_Noord-Nieuwland", "The Noord-Nieuwland in Table Bay, 1762",
      [S("ITS DEBTS → THE STATE", "yellow", 880, 0.1, 70)], mode="fit"),
   vp(106037)],
   twist=True, hl=["inherited its debts."], sfx=[["slam", 1.3]]),
 OUT("fall")])

if __name__ == "__main__":
    for spec in (worldcom, iceland, bcci, argentina, voc):
        json.dump(spec, open(f"specs/{spec['id']}.json", "w"), indent=1, ensure_ascii=False)
        print("wrote", spec["id"])
