def history:
  {"source":"INSP","date_report":"2026-09-02","file_name":"2026-09-01_INSP_report.pdf"};

def add_history:
  if any(.report_history[]; .file_name == "2026-09-01_INSP_report.pdf")
  then .
  else .report_history += [history]
  end;

def update($i; $suffix):
  .[$i].context_description += $suffix
  | .[$i] |= add_history;

update(37; " On 1 September 2026, INSP recorded 17 further refusals of isolation at Ebola treatment centres in Ituri and two suspected cases escaped the hospital at Mangala at night, confirming continued reluctance to accept care.")
| update(63; " On 1 September 2026, 42 bodies in Ituri were not swabbed because of community resistance, with resistance also reported at Bambu, Mandima and Fataki, continuing to limit post-mortem ascertainment.")
| update(150; " On 1 September 2026, point-of-entry/control reporting completeness in Haut-Uele was 54.5%, and four points (Dusu, Apodo, PK10 road to Poko and Gossamu) did not report, continuing to limit surveillance visibility.")
| update(191; " On 1 September 2026, North Kivu's overall treatment-bed occupancy was still over capacity at 105.5% (232 patients for 220 beds), confirming continued strain.")
| update(197; " On 1 September 2026, the Bambu Ebola treatment centre for confirmed patients and the Nizi centre, Kigonze transit centre and Lolwa transit centre for suspected patients were saturated.")
| update(202; " On 1 September 2026, Magambe point of control in Haut-Uele recorded refusals by 3% of travellers for screening and 13% for handwashing.")
| update(207; " It remained non-functional for security reasons on 1 September 2026.")
| update(209; " The same shortage was still reported on 1 September 2026.")
| update(210; " On 1 September 2026, Nzebi, Pont Ituri, Makoko 2 and Foner Mambasa points of control were on strike because personnel had not been paid, disrupting operations.")
| update(213; " The absence of isolation facilities remained on 1 September 2026.")
| . + [
  {
    "source": ["INSP"],
    "report_history": [history],
    "category": "surveillance_data_quality",
    "location": "Bas-Uele Province",
    "starting_date": "2026-09-01",
    "end_date": null,
    "context_description": "Contact follow-up around confirmed cases in Bas-Uele remained low because there were insufficient teams dedicated to this work, reducing the reliability and completeness of outbreak monitoring."
  },
  {
    "source": ["INSP"],
    "report_history": [history],
    "category": "surveillance_data_quality",
    "location": "South Kivu Province",
    "starting_date": "2026-09-01",
    "end_date": null,
    "context_description": "Point-of-entry/control operations were suboptimal and reporting completeness was low in South Kivu (55.5%), limiting visibility of surveillance performance."
  },
  {
    "source": ["INSP"],
    "report_history": [history],
    "category": "health_system",
    "location": "Tshopo Province",
    "starting_date": "2026-09-01",
    "end_date": null,
    "context_description": "Infection-prevention capacity in Tshopo was constrained by insufficient IPC supplies in health facilities and a broken incinerator at Makiso-Kisangani General Referral Hospital."
  },
  {
    "source": ["INSP"],
    "report_history": [history],
    "category": "community_behavior",
    "location": "North Kivu Province",
    "starting_date": "2026-09-01",
    "end_date": null,
    "context_description": "Officials in North Kivu were resisting compliance with the health protocol at points of control, weakening adherence to response safeguards."
  },
  {
    "source": ["INSP"],
    "report_history": [history],
    "category": "health_system",
    "location": "Ituri Province",
    "starting_date": "2026-09-01",
    "end_date": null,
    "context_description": "Psychosocial and mental-health support around recent confirmed cases had limited coverage in Ituri, reaching only 6 of the 10 health zones that reported cases (60%)."
  },
  {
    "source": ["INSP"],
    "report_history": [history],
    "category": "health_system",
    "location": "Tshopo Province",
    "starting_date": "2026-09-01",
    "end_date": null,
    "context_description": "Wanie-Rukula and Bafwasende Health Zones in Tshopo lacked psychosocial and mental-health providers, limiting support capacity."
  }
]
