def hist: {
  "source": "INSP",
  "date_report": "2026-07-31",
  "file_name": "2026-07-30_INSP_report.pdf"
};

def addhist: .report_history += [hist];
def addinsp: .source = ((.source + ["INSP"]) | unique);

.[4] |= (addhist |
  .context_description = "Community fear, anxiety and hostility toward outbreak-control measures produced refusals and resistance around health facilities and burial activities, disrupting control efforts and increasing the risk of undetected transmission. On 30 July, 14 resistance incidents were recorded in Bunia and none had been resolved.") |
.[16] |= (addhist |
  .context_description = "Contact follow-up remained below the 95% target and fell by 3.4 percentage points from the previous day to 75.3% nationally on 30 July. Performance was 75.5% in Ituri, 74.7% in North Kivu, 80.6% in Haut-Uélé and 66.2% in Tshopo; Mahagi, Kambala and Boga in Ituri and Kabondo in Tshopo were at 0%, leaving transmission chains at risk of remaining undetected.") |
.[18] |= (addhist |
  .context_description = "Local diagnostic capacity remained insufficient, with proximity laboratories still needed in Rwampara, Fataki, Bambu-mine, Boga and Mambasa. On 30 July, only one of 13 planned laboratories in Haut-Uélé was operational; in Tshopo, non-compliant specimens and specimens arriving without investigation forms impaired the reliability and timeliness of testing.") |
.[21] |= (addhist |
  .context_description = "Standardized treatment and transit capacity remained insufficient. On 30 July, bed occupancy reached 143.3% in North Kivu, while six Ituri facilities were at or above capacity for confirmed patients—including Nizi at 322% and Lita at 140%—and three Ituri transit centres were saturated for suspected patients. The report linked inadequate capacity to admission delays and increased healthcare-associated transmission risk.") |
.[23] |= (addhist |
  .context_description = "Persistent shortages of IPC inputs—including PPE, chlorine, household/base kits and hygiene supplies—limit safe operations and contribute to a high risk of healthcare-associated infection. On 30 July, no North Kivu health zone was free of IPC-input stockouts, while only 15% of assessed facilities nationally had functional triage units.") |
.[24] |= (addhist |
  .context_description = "Health facilities continued to lack essential generic medicines and other medical inputs, weakening continuity and overall quality of care. On 30 July, only four of 11 health zones in North Kivu had supplies for holistic case management.") |
.[25] |= (addhist |
  .context_description = "Insufficient ambulances and transport resources continued to delay transfer and isolation of suspected patients. On 30 July, North Kivu had 5 ambulances against 30 required and no hearses against 20 required; Tshopo had 4 liaison vehicles and 4 motorcycles against needs of 10 and 27 respectively, and had received only half of the promised fuel delivery.") |
.[26] |= (addhist |
  .context_description = "Infections among healthcare and frontline personnel persisted in Ituri, North Kivu and Haut-Uélé; together with IPC implementation and PPE gaps, this indicates ongoing occupational and nosocomial exposure and erosion of an already fragile workforce. In North Kivu, eight of nine personnel-exposure assessments conducted on 30 July were rated high risk.") |
.[44] |= (addinsp | addhist |
  .context_description = "The proportion of alerts investigated within 24 hours recovered from 80.1% on 27 July to 84.1% on 30 July but remained incomplete. Performance was particularly low in Ituri (70.0%) and Tshopo (33.8%), and South Kivu supplied no data.") |
.[45] |= (addinsp | addhist |
  .context_description = "Severe facility-level IPC gaps persisted in North Kivu. Assessments reported scores of 22.5% on 27 July and 51.6% at a Beni facility on 30 July; no health zone was free of IPC-input stockouts, reporting completeness covered only four of 11 health zones, and eight of nine personnel-exposure assessments were high risk.") |
. += [
  {
    "source": ["INSP"],
    "report_history": [hist],
    "category": "community_behavior",
    "location": "North Kivu Province",
    "starting_date": "2026-07-30",
    "end_date": null,
    "context_description": "Refusals continued to impede detection and referral in North Kivu: 2.7% of travellers refused screening and handwashing, rising to 25% at the Mususa point of control, and a couple under care refused transfer to the referral hospital and requested home sampling."
  },
  {
    "source": ["INSP"],
    "report_history": [hist],
    "category": "security_access",
    "location": "Kasitu, North Kivu Province",
    "starting_date": "2026-07-29",
    "end_date": null,
    "context_description": "A burial team accompanied by security services was attacked during the burial of a confirmed case in Kasitu; community members handled the body and warning shots were required to disperse the attackers, disrupting safe operations."
  },
  {
    "source": ["INSP"],
    "report_history": [hist],
    "category": "security_access",
    "location": "Boma Mangbetu health zone",
    "starting_date": "2026-07-30",
    "end_date": null,
    "context_description": "A clinically recovered patient threatened healthcare staff in Boma Mangbetu. Police security had been obtained for the laboratory but not for the treatment centres, leaving staff and care operations exposed."
  },
  {
    "source": ["INSP"],
    "report_history": [hist],
    "category": "surveillance_data_quality",
    "location": "South Kivu Province",
    "starting_date": "2026-07-30",
    "end_date": null,
    "context_description": "South Kivu transmitted no provincial report for 30 July, leaving all daily flow indicators unavailable and creating a current gap in the epidemiological picture."
  },
  {
    "source": ["INSP"],
    "report_history": [hist],
    "category": "health_system",
    "location": "Haut-Uélé Province",
    "starting_date": "2026-07-30",
    "end_date": null,
    "context_description": "Treatment capacity and staffing were strained in Haut-Uélé: the Wamba treatment centre was operating at 125% capacity for confirmed patients, while the Boma Mangbetu treatment centre lacked personnel."
  }
]
