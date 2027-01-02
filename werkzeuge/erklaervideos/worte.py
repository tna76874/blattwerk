"""worte.py: macht aus einem Satz mit Ziffern und Zeichen den gesprochenen Satz. sprechbar("7 · 6 + 5 = 47") = "sieben mal sechs plus fünf ist siebenundvierzig".
Wo das nicht passt, steht im Satz [gesprochen|gezeigt]. beide(satz) gibt (gesprochen, Untertitel)."""
import re
E = "null ein zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn".split(); Z = "- - zwanzig dreißig vierzig fünfzig sechzig siebzig achtzig neunzig".split()
def _u(n):      # unter tausend, am Ende „ein“
    h, r = divmod(n, 100); w = E[h] + "hundert" if h else ""
    if r: w += E[r] if r < 20 else (E[r % 10] + "und" if r % 10 else "") + Z[r // 10]
    return w
def zahl(n, ende="s"):
    """ende: was hinter „ein“ steht, also eins, ein oder eine"""
    if n == 0: return "null"
    t = []
    for g, e, m in ((10 ** 12, "Billion", "Billionen"), (10 ** 9, "Milliarde", "Milliarden"), (10 ** 6, "Million", "Millionen")):
        k, n = divmod(n, g)
        if k: t.append("eine " + e if k == 1 else zahl(k) + " " + m)
    k, r = divmod(n, 1000); w = (_u(k) + "tausend" if k else "") + (_u(r) if r else "")
    if r % 100 == 1: w += ende
    return " ".join(t + [w] if w else t)
EIN = {"km": "Kilometer", "m": "Meter", "dm": "Dezimeter", "cm": "Zentimeter", "mm": "Millimeter", "km²": "Quadratkilometer", "m²": "Quadratmeter", "dm²": "Quadratdezimeter", "cm²": "Quadratzentimeter", "mm²": "Quadratmillimeter", "m³": "Kubikmeter", "dm³": "Kubikdezimeter", "cm³": "Kubikzentimeter", "mm³": "Kubikmillimeter",
       "kg": "Kilogramm", "g": "Gramm", "mg": "Milligramm", "t": "Tonnen", "l": "Liter", "ml": "Milliliter", "h": "Stunden", "min": "Minuten", "s": "Sekunden", "€": "Euro", "ct": "Cent", "%": "Prozent", "°C": "Grad Celsius", "°": "Grad", "ha": "Hektar", "a": "Ar", "N/cm": "Newton pro Zentimeter", "N/kg": "Newton pro Kilogramm", "m/s": "Meter pro Sekunde", "km/h": "Kilometer pro Stunde",
       "mSv": "Millisievert", "Bq": "Becquerel", "kWh": "Kilowattstunden", "T": "Tesla", "mT": "Millitesla", "μT": "Mikrotesla", "A": "Ampere", "mA": "Milliampere", "V": "Volt", "kV": "Kilovolt", "mV": "Millivolt", "N": "Newton", "mN": "Millinewton", "cN": "Zentinewton", "kN": "Kilonewton", "Hz": "Hertz", "dB": "Dezibel", "kHz": "Kilohertz", "MHz": "Megahertz", "GHz": "Gigahertz", "Ω": "Ohm", "kΩ": "Kiloohm", "J": "Joule", "mJ": "Millijoule", "kJ": "Kilojoule", "eV": "Elektronenvolt", "keV": "Kiloelektronenvolt", "W": "Watt", "kW": "Kilowatt", "C": "Coulomb", "nC": "Nanocoulomb", "mC": "Millicoulomb", "μC": "Mikrocoulomb", "fC": "Femtocoulomb", "nN": "Nanonewton", "mF": "Millifarad", "F": "Farad", "μF": "Mikrofarad", "nF": "Nanofarad", "H": "Henry", "mH": "Millihenry", "Vs": "Voltsekunden", "mVs": "Millivoltsekunden", "nm": "Nanometer", "μm": "Mikrometer", "μs": "Mikrosekunden", "ms": "Millisekunden", "K": "Kelvin", "N/m": "Newton pro Meter", "m/s²": "Meter pro Quadratsekunde", "V/m": "Volt pro Meter", "kV/m": "Kilovolt pro Meter"}
WEIBLICH = {"kWh": "Kilowattstunde", "t": "Tonne", "h": "Stunde", "min": "Minute", "s": "Sekunde"}; NENNER = {2: "Halbe", 3: "Drittel", 7: "Siebtel", 8: "Achtel", 16: "Sechzehntel", 100: "Hundertstel", 1000: "Tausendstel"}
HOCH = {"²": "zwei", "³": "drei", "⁴": "vier", "⁵": "fünf", "⁶": "sechs", "⁷": "sieben", "⁸": "acht", "⁹": "neun", "⁰": "null", "ⁿ": "n", "ˣ": "x"}
GR = {"π": "Pi", "α": "Alpha", "β": "Beta", "γ": "Gamma", "δ": "Delta", "μ": "My", "σ": "Sigma", "φ": "Phi", "Φ": "Phi", "λ": "Lambda", "ω": "Omega", "Δ": "Delta ", "ε": "Epsilon"}
def _komma(a, b, ende="s"): return zahl(int(a.replace(" ", "")), ende) + (" Komma " + " ".join(zahl(int(c)) for c in b) if b else "")
def _bruch(a, b):
    if (a, b) == (1, 2): return "ein halb"
    return zahl(a, "") + " " + NENNER.get(b, (zahl(b) + ("tel" if b % 100 < 20 and b % 100 else "stel")).capitalize())
def sprechbar(t):
    t = re.sub(r"(?<=\d)(?=[xynabkrπ](?![a-zäöüß²]))|(?<=\d)(?=[xynabkr]²)|(?<=π)(?=[a-z])", "  ", t); t = re.sub(r"(?<!\d )(?<!\d)\b([a-ln-zA-Z])²", r"\1 Quadrat", t)
    t = re.sub(r"\b(mit|von|aus|nach|bei|zu|seit) 1 (km|mm|cm|dm|m|kg|g|l|ml|m²|cm²|h|min|s|t)\b(?! bis)", lambda m: f"{m[1]} eine" + ("r " + WEIBLICH[m[2]] if m[2] in WEIBLICH else "m " + EIN[m[2]]), t); t = re.sub(r"\b(mit|von|aus|nach|bei|zu) 1 (Meter|Zenti|Dezi|Milli|Kilo|Liter|Kubik|Quadrat|Gramm|Prozent)", r"\1 einem \2", t)
    R = r"(\d{1,3}(?: \d{3})+|\d+)"; U = "|".join(sorted(map(re.escape, EIN), key=len, reverse=True))
    t = re.sub(r"\(([−+][\d, ]*\d)\)", r"\1", t); t = re.sub(r"(\d+):(\d\d) Uhr", lambda m: zahl(int(m[1]), "") + " Uhr" + (" " + zahl(int(m[2])) if int(m[2]) else ""), t); t = re.sub(r"(\d+) Uhr", lambda m: zahl(int(m[1]), "") + " Uhr", t)
    t = re.sub(r"(?<![\d,])(\d+)/(\d+)(?!,?\d)", lambda m: _bruch(int(m[1]), int(m[2])), t)
    t = re.sub(r"([a-zA-Z])('+)", lambda m: m[1] + {1: " Strich", 2: " zwei Strich", 3: " drei Strich"}[len(m[2])], t); t = re.sub(r"\b([A-Za-z](?: (?:zwei |drei )?Strich)?)\(([^()|]*)\)", r"\1 von \2", t)
    t = re.sub(r"(\d+),(\d\d) ?€", lambda m: (zahl(int(m[1]), "") + " Euro " if int(m[1]) else "") + (zahl(int(m[2]), "") + (" Cent" if not int(m[1]) else "") if int(m[2]) else ""), t)
    t = re.sub(R + r"(?:,(\d+))? ?(" + U + r")(?![A-Za-zäöüß²³/])", lambda m: (_komma(m[1], m[2], "e" if m[3] in WEIBLICH else "") + " " + (WEIBLICH.get(m[3], EIN[m[3]]) if m[1] == "1" and not m[2] else EIN[m[3]])), t)
    t = re.sub(r"(?<![\da-zäöüß,])(?<!\d )1 (?=[A-ZÄÖÜ][a-zäöü])", "ein ", t); t = re.sub(R + r"(?:,(\d+))?", lambda m: _komma(m[1], m[2]), t)
    t = re.sub("[" + "".join(HOCH) + "]", lambda m: " hoch " + HOCH[m[0]], t)
    for a, b in ((" · ", " mal "), (" + ", " plus "), (" − ", " minus "), (" : ", " geteilt durch "), (" = ", " ist "), (" ≈ ", " ist ungefähr "), (" < ", " ist kleiner als "), (" > ", " ist größer als "), (" ≤ ", " ist höchstens "), (" ≥ ", " ist mindestens "), ("√", "Wurzel "), ("±", "plus minus "), ("−", "minus "), ("+", "plus ")): t = t.replace(a, b)
    for a, b in GR.items(): t = t.replace(a, b)
    t = re.sub(r"(^|[.!?:] )([a-zäöü])(?=[a-zäöüß]{2})", lambda m: m[1] + m[2].upper() if m[1] != ": " else m[0], t); return re.sub(" +", " ", re.sub(r"(?<=[a-zäöüß])-(?=mal\b|fach|stellig|er-)", "", t))
def beide(s):
    """Nie eine Ziffer oder ein Rechenzeichen in den gesprochenen Satz lassen: Die Stimme liest sie falsch."""
    zeig = re.sub(r"\[([^|\]]*)\|([^\]]*)\]", r"\2", s); q = re.split(r"\[([^|\]]*)\|[^\]]*\]", s); g = "".join(a if i % 2 else sprechbar("\2" + a + "\2").replace("\2", "") for i, a in enumerate(q))
    g = g[0].upper() + g[1:]; assert not (k := re.search(r"[0-9=+−²³√·€%(){}|/<>'°²$\[\]]", g)), (k[0], g); return g, zeig
