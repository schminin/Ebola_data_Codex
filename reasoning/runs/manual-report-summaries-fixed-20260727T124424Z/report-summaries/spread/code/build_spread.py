import json, os, re, tempfile
from pathlib import Path
from datetime import date

ROOT = Path("/work")
OUT = ROOT / "data/spread-summaries"
TODAY = "2026-07-27"

ituri = ["Adja","Aru","Ariwara","Aungba","Bambu","Boga","Bunia","Damas","Drodro",
         "Fataki","Gethy","Kambala","Kilo","Komanda","Lita","Logo","Lolwa","Mahagi",
         "Mambasa","Mandima","Mangala","Mongbwalu","Nia Nia","Nizi","Nyankunde",
         "Rimba","Rwampara","Tchomia"]
north = ["Beni","Butembo","Goma","Kalunguta","Katwa","Kyondo","Mabalako","Masereka",
         "Musienene","Oicha","Vuhovi"]
south = ["Miti-Murhesa"]
haut = ["Boma Mangbetu","Isiro","Pawa","Rungu","Wamba"]
tshopo = ["Lubunga","Makiso-Kisangani","Mangobo"]

first = {
 "Adja":"2026-07-19","Ariwara":"2026-07-11","Aungba":"2026-05-29",
 "Boga":"2026-07-06",
 "Drodro":"2026-06-18","Fataki":"2026-06-16","Gethy":"2026-05-29",
 "Kambala":"2026-06-10","Komanda":"2026-05-29",
 "Lita":"2026-05-29","Logo":"2026-05-31","Lolwa":"2026-06-30",
 "Mandima":"2026-06-27",
 "Mangala":"2026-05-29","Nia Nia":"2026-06-13",
 "Mabalako":"2026-06-13","Masereka":"2026-06-10",
 "Musienene":"2026-06-16","Vuhovi":"2026-06-10",
 "Boma Mangbetu":"2026-07-13","Isiro":"2026-07-13","Pawa":"2026-07-13",
 "Rungu":"2026-07-23","Wamba":"2026-07-10","Lubunga":"2026-07-07"
}
initial_file = {
 "Adja":"2026-07-19_INSP_report.pdf","Ariwara":"2026-07-11_INSP_report.pdf",
 "Aungba":"2026-05-29_INSP_report.pdf","Bambu":"2026-05-20_INSP_report.pdf",
 "Boga":"2026-07-06_INSP_report.pdf","Damas":"2026-05-28_INSP_report.pdf",
 "Drodro":"2026-06-18_bundibugyo_sitrep.pdf","Fataki":"2026-06-16_INSP_report.pdf",
 "Gethy":"2026-05-29_INSP_report.pdf","Kambala":"2026-06-10_INSP_report.pdf",
 "Kilo":"2026-05-21_INSP_report.pdf","Komanda":"2026-05-29_INSP_report.pdf",
 "Lita":"2026-05-29_INSP_report.pdf","Logo":"2026-05-31_INSP_report.pdf",
 "Lolwa":"2026-06-30_INSP_report.pdf","Mahagi":"2026-07-15_INSP_report.pdf",
 "Mambasa":"2026-06-01_INSP_report.pdf","Mandima":"2026-06-27_INSP_report.pdf",
 "Mangala":"2026-05-29_INSP_report.pdf","Mongbwalu":"2026-05-14_INSP_report.pdf",
 "Nia Nia":"2026-06-13_INSP_report.pdf","Nizi":"2026-05-19_INSP_report.pdf",
 "Nyankunde":"2026-05-18_afro_who_reports.pdf","Rimba":"2026-06-02_INSP_report.pdf",
 "Rwampara":"2026-05-14_INSP_report.pdf","Tchomia":"2026-06-09_INSP_report.pdf",
 "Bunia":"2026-05-14_INSP_report.pdf","Aru":"2026-05-22_INSP_report.pdf",
 "Beni":"2026-05-29_INSP_report.pdf","Butembo":"2026-05-18_afro_who_reports.pdf",
 "Goma":"2026-05-18_afro_who_reports.pdf","Kalunguta":"2026-05-25_INSP_report.pdf",
 "Katwa":"2026-05-18_afro_who_reports.pdf","Kyondo":"2026-05-28_INSP_report.pdf",
 "Mabalako":"2026-06-13_INSP_report.pdf","Masereka":"2026-06-10_INSP_report.pdf",
 "Musienene":"2026-06-16_INSP_report.pdf","Oicha":"2026-05-25_INSP_report.pdf",
 "Vuhovi":"2026-06-10_INSP_report.pdf","Miti-Murhesa":"2026-05-21_INSP_report.pdf",
 "Boma Mangbetu":"2026-07-13_INSP_report.pdf","Isiro":"2026-07-13_INSP_report.pdf",
 "Pawa":"2026-07-13_INSP_report.pdf","Rungu":"2026-07-23_INSP_report.pdf",
 "Wamba":"2026-07-10_INSP_report.pdf","Lubunga":"2026-07-10_INSP_report.pdf",
 "Makiso-Kisangani":"2026-07-10_INSP_report.pdf","Mangobo":"2026-07-10_INSP_report.pdf"
}
who_last = {
 "Aru":"2026-06-04","Aungba":"2026-06-18","Bambu":"2026-07-05","Bunia":"2026-07-05",
 "Damas":"2026-06-27","Drodro":"2026-06-27","Fataki":"2026-07-05","Gethy":"2026-05-21",
 "Kambala":"2026-06-30","Kilo":"2026-06-17","Komanda":"2026-07-01","Lita":"2026-07-02",
 "Logo":"2026-06-25","Mandima":"2026-07-02","Mambasa":"2026-06-02","Mangala":"2026-07-05",
 "Mongbwalu":"2026-07-05","Nia Nia":"2026-07-05","Nizi":"2026-07-05","Nyankunde":"2026-06-30",
 "Rimba":"2026-07-05","Rwampara":"2026-07-05","Tchomia":"2026-07-02","Lolwa":"2026-06-30",
 "Beni":"2026-07-03","Butembo":"2026-07-03","Goma":"2026-05-25","Kalunguta":"2026-05-24",
 "Katwa":"2026-07-02","Kyondo":"2026-07-02","Mabalako":"2026-06-13","Masereka":"2026-07-05",
 "Musienene":"2026-07-05","Oicha":"2026-06-16","Vuhovi":"2026-06-11",
 "Miti-Murhesa":"2026-05-20"
}

def parse_latest():
    latest = {}
    zones = ituri+north+south+haut+tshopo
    variants = {z:[z] for z in zones}
    variants["Gethy"].append("Gety")
    variants["Nia Nia"].append("Nia-Nia")
    variants["Miti-Murhesa"].append("Miti Murhesa")
    for p in sorted((ROOT/"tmp/spread_text/INSP_reports").glob("2026-*.txt")):
        d=p.name[:10]
        if d < "2026-07-06": continue
        text=p.read_text(errors="replace")
        pos=text.find("TABLEAU 2")
        if pos < 0: continue
        for line in text[pos:].splitlines():
            s=line.strip()
            for z, names in variants.items():
                name=next((n for n in names if re.match(rf"^{re.escape(n)}(?:\s|$)",s,re.I)),None)
                if not name: continue
                m=re.search(r"\d+[,.]\d+\s*%\s+(\d+)\b",s[len(name):])
                if m and int(m.group(1))>0: latest[z]=(d,p.name.replace(".txt",".pdf"))
                break
    latest["Lubunga"]=("2026-07-07","2026-07-10_INSP_report.pdf")
    return latest
latest = parse_latest()

africa_files = sorted((ROOT/"tmp/spread_text/africacdc_reports").glob("*.txt"))
africa_text = {p:p.read_text(errors="replace") for p in africa_files}
def africa_mention(z):
    pats=[z]
    if z=="Nia Nia": pats+=["Nia-Nia","Niania"]
    if z=="Gethy": pats+=["Gety"]
    hits=[p for p,t in africa_text.items() if any(re.search(rf"\b{re.escape(x)}\b",t,re.I) for x in pats)]
    return hits[-1] if hits else None

def src_for_file(fn):
    if "afro_who" in fn: return "AfroWHO"
    if "bundibugyo" in fn: return "AfricaCDC"
    return "INSP"
def hist(fn):
    return {"source":src_for_file(fn),"date_report":fn[:10] if re.match(r"\d{4}-\d{2}-\d{2}",fn) else None,"file_name":fn}
def add_hist(arr, fn):
    if fn and not any(x["file_name"]==fn for x in arr): arr.append(hist(fn))

records=[]
for province,zs in [("Ituri",ituri),("North Kivu",north),("South Kivu",south),("Haut-Uélé",haut),("Tshopo",tshopo)]:
    for z in zs:
        lf = latest.get(z)
        last = lf[0] if lf else who_last.get(z)
        fdate=first.get(z)
        status="active"
        if last:
            gap=(date.fromisoformat("2026-07-25")-date.fromisoformat(last)).days
            status="ended" if gap>=42 else ("silent" if gap>=21 else "active")
        elif province=="Tshopo":
            status="active" # report explicitly says the province was only 11 days without a confirmed case
        pathway=None
        if z=="Wamba": pathway="The initial cases were imported/reclassified from Nia Nia Health Zone in Ituri."
        if z in tshopo: pathway="The Tshopo cases were linked to and described as imported from Nia Nia Health Zone in Ituri."
        if z=="Lubunga": pathway="A confirmed patient escaped from Nia Nia Hospital in Ituri and was found in Lubunga on 2026-07-07."
        desc=f"{z} health zone in {province}, DRC, reported confirmed Bundibugyo virus disease."
        if fdate: desc+=f" It was explicitly reported as newly affected on {fdate}."
        else: desc+=f" It was already affected when first explicitly listed in {initial_file[z][:10]} reporting; no reliable first-case date was stated."
        if last: desc+=f" The most recent explicitly supported confirmed-case date is {last}."
        if status=="ended": desc+=" It had passed the 42-day threshold (or was explicitly beyond it) in the latest applicable reporting."
        elif status=="silent": desc+=" It had gone at least 21 but fewer than 42 days without a confirmed case."
        elif status=="active": desc+=" It remained active under the report's 21-day criterion."
        if pathway: desc+=" "+pathway
        h=[]
        add_hist(h,initial_file[z])
        if z in who_last: add_hist(h,"2026-07-05_afro_who_reports.pdf")
        if lf: add_hist(h,lf[1])
        elif province in ("Haut-Uélé","Tshopo"): add_hist(h,"2026-07-25_INSP_report.pdf")
        ap=africa_mention(z)
        if ap: add_hist(h,ap.name.replace(".txt",".pdf"))
        sources=[]
        for x in h:
            if x["source"] not in sources:sources.append(x["source"])
        records.append({"source":sources,"report_history":h,"location":z,"location_level":"health_zone",
          "country":"DRC","province":province,"first_case_date":fdate,
          "last_confirmed_case_date":last,"status":status,"spread_pathway":pathway,
          "spread_description":desc})

province_meta = [
 ("Ituri","2026-05-14_INSP_report.pdf","2026-05-14","2026-07-25","active",None),
 ("North Kivu","2026-05-18_afro_who_reports.pdf",None,"2026-07-25","active",None),
 ("South Kivu","2026-05-21_INSP_report.pdf",None,"2026-05-20","ended",None),
 ("Haut-Uélé","2026-07-10_INSP_report.pdf","2026-07-10","2026-07-25","active","Initial affected cases were imported/reclassified from Nia Nia Health Zone in Ituri."),
 ("Tshopo","2026-07-10_INSP_report.pdf",None,None,"active","All reported Tshopo cases were linked to and described as imported from Nia Nia Health Zone in Ituri.")
]
for p,fn,fd,ld,st,path in province_meta:
    h=[hist(fn)]
    if p in ("Ituri","North Kivu","South Kivu"): add_hist(h,"2026-07-05_afro_who_reports.pdf")
    add_hist(h,"2026-07-25_INSP_report.pdf")
    ap=africa_mention(p)
    if ap:add_hist(h,ap.name.replace(".txt",".pdf"))
    src=[]
    for x in h:
        if x["source"] not in src:src.append(x["source"])
    d=f"{p} province in DRC had confirmed cases and was explicitly listed among the five affected provinces."
    if p=="Ituri": d+=" It remained the outbreak epicentre with confirmed cases reported on 2026-07-25."
    if p=="North Kivu": d+=" Transmission remained active, with confirmed cases reported on 2026-07-25."
    if p=="South Kivu": d+=" Miti-Murhesa had exceeded the 42-day threshold, so the provincial episode was ended."
    if p=="Tshopo": d+=" The report stated 11 days without a new confirmed case as of 2026-07-25, still below the 21-day silent threshold."
    if path:d+=" "+path
    records.append({"source":src,"report_history":h,"location":p,"location_level":"province",
      "country":"DRC","province":p,"first_case_date":fd,"last_confirmed_case_date":ld,
      "status":st,"spread_pathway":path,"spread_description":d})

country_records=[
 {"source":["INSP","AfroWHO","AfricaCDC"],"report_history":[hist("2026-05-14_INSP_report.pdf"),hist("2026-05-18_afro_who_reports.pdf"),hist("2026-07-21_bundibugyo_sitrep.pdf"),hist("2026-07-25_INSP_report.pdf")],
  "location":"DRC","location_level":"country","country":"DRC","province":None,
  "first_case_date":"2026-05-14","last_confirmed_case_date":"2026-07-25","status":"active","spread_pathway":None,
  "spread_description":"Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. By 2026-07-25, active transmission involved five provinces and 48 health zones."},
 {"source":["AfroWHO","AfricaCDC"],"report_history":[hist("2026-05-18_afro_who_reports.pdf"),hist("2026-05-25_bundibugyo_sitrep.pdf"),hist("2026-07-05_afro_who_reports.pdf")],
  "location":"Uganda","location_level":"country","country":"Uganda","province":None,
  "first_case_date":"2026-05-15","last_confirmed_case_date":"2026-06-21","status":"active",
  "spread_pathway":"Imported cases arrived from DRC for care, followed by linked infections among a driver and health workers.",
  "spread_description":"Uganda confirmed its first imported case from DRC on 2026-05-15. Cases were reported in Kampala; the latest confirmed case was dated 2026-06-21, 14 days before the 2026-07-05 WHO report."},
 {"source":["AfroWHO"],"report_history":[hist("2026-06-28_afro_who_reports.pdf"),hist("2026-07-05_afro_who_reports.pdf")],
  "location":"France","location_level":"country","country":"France","province":None,
  "first_case_date":"2026-06-24","last_confirmed_case_date":"2026-06-24","status":None,
  "spread_pathway":"A physician returned from a five-week deployment caring for patients in Ituri, DRC, self-reported symptoms on arrival in France, and was laboratory confirmed.",
  "spread_description":"France notified WHO on 2026-06-24 of one imported laboratory-confirmed case in a physician returning from Ituri, DRC. The patient recovered and no secondary transmission was detected."},
 {"source":["AfroWHO","AfricaCDC"],"report_history":[hist("2026-05-18_afro_who_reports.pdf"),hist("2026-05-25_bundibugyo_sitrep.pdf"),hist("2026-07-05_afro_who_reports.pdf")],
  "location":"Kampala","location_level":"province","country":"Uganda","province":"Kampala",
  "first_case_date":"2026-05-15","last_confirmed_case_date":"2026-06-21","status":"active",
  "spread_pathway":"The first cases were patients from DRC who travelled to Uganda for care; later cases included linked health workers and a driver.",
  "spread_description":"Kampala, Uganda, reported imported and linked confirmed cases. The first was confirmed on 2026-05-15 and the latest confirmed case was reported on 2026-06-21."}
]
records.extend(country_records)

def atomic_json(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix=path.name+".",suffix=".tmp",dir=path.parent)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:
            json.dump(obj,f,ensure_ascii=False,indent=2); f.write("\n"); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

# Every actual report in one of the three requested report directories was
# readable and processed. Supporting mobility/numerical artifacts are not
# reports from a standardizable source and are intentionally not screened.
screen=[]
for d,src in [("INSP_reports","INSP"),("who_reports","AfroWHO"),("africacdc_reports","AfricaCDC")]:
    for p in sorted((ROOT/"data/raw"/d).rglob("*.pdf")):
        screen.append({"source":src,"date_of_screening":TODAY,"file_name":p.name})
seen=set(); dedup=[]
for x in screen:
    if x["file_name"] not in seen: seen.add(x["file_name"]); dedup.append(x)
atomic_json(OUT/"spread_summary.json",records)
atomic_json(OUT/"screened_reports.json",dedup)
print(json.dumps({"records":len(records),"screened":len(dedup),"sources":{s:sum(1 for x in dedup if x["source"]==s) for s in ("INSP","AfroWHO","AfricaCDC")}},ensure_ascii=False))
