import re
from pathlib import Path

zones = [
    "Adja","Aru","Ariwara","Aungba","Bambu","Boga","Bunia","Damas","Drodro",
    "Fataki","Gethy","Gety","Kambala","Kilo","Komanda","Lita","Logo","Lolwa",
    "Mahagi","Mambasa","Mandima","Mangala","Mongbwalu","Nia Nia","Nia-Nia",
    "Nizi","Nyankunde","Rimba","Rwampara","Tchomia","Beni","Butembo","Goma",
    "Kalunguta","Katwa","Kyondo","Mabalako","Masereka","Musienene","Oicha",
    "Vuhovi","Miti-Murhesa","Miti Murhesa","Boma Mangbetu","Isiro","Pawa",
    "Rungu","Wamba","Lubunga","Makiso-Kisangani","Mangobo"
]
canon = {"Gety":"Gethy","Nia-Nia":"Nia Nia","Miti Murhesa":"Miti-Murhesa"}
latest = {}
for p in sorted(Path("tmp/spread_text/INSP_reports").glob("2026-*.txt")):
    date = p.name[:10]
    if date < "2026-07-06":
        continue
    text = p.read_text(errors="replace")
    pos = text.find("TABLEAU 2")
    if pos < 0:
        continue
    text = text[pos:]
    for line in text.splitlines():
        s = line.strip()
        for z in zones:
            if not re.match(rf"^{re.escape(z)}(?:\s|$)", s, re.I):
                continue
            rest = s[len(z):]
            # A daily-case value follows the CFR percentage. Blank daily cells
            # produce no token after that percentage in the extracted table.
            m = re.search(r"\d+[,.]\d+\s*%\s+(\d+)\b", rest)
            if m and int(m.group(1)) > 0:
                latest[canon.get(z,z)] = (date, int(m.group(1)), p.name, s)
            break
for z in sorted(latest):
    print(z, *latest[z][:3], sep="\t")
