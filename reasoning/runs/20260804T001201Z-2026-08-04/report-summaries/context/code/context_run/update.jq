def hist($source; $date; $file):
  {source: $source, date_report: $date, file_name: $file};

def addhist($idx; $source; $date; $file):
  if ([.[ $idx ].report_history[]?.file_name] | index($file)) == null then
    .[ $idx ].report_history += [hist($source; $date; $file)]
  else . end;

def addsource($idx; $source):
  if (.[ $idx ].source | index($source)) == null then
    .[ $idx ].source += [$source]
  else . end;

# Burial-related resistance: incorporate the new Africa CDC magnitude and
# the more recent INSP status while retaining the underlying significance.
.[2].context_description = "Reluctance toward post-mortem swabbing and safe and dignified burial activities delays confirmation, contributes to under-ascertainment and disrupts key response activities. Africa CDC reported that only 56% of daily burial alerts were completed on 30 July, with 12 failures due to community opposition. On 2 August, INSP reported 82% completion, but nine refusals persisted in Nia-Nia, Mandima, Bunia and Nyankunde."
| addhist(2; "AfricaCDC"; "2026-07-31"; "2026-07-30_bundibugyo_sitrep.pdf")
| addhist(2; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Current reconciliation and internal-consistency problems.
| addsource(14; "INSP")
| .[14].context_description = "Epidemiological and operational data remain provisional and subject to revision through laboratory investigation, reclassification, retrospective geographic allocation, data harmonization and batch reporting. On 2 August, INSP documented retrospective reclassification of North Kivu totals, internally inconsistent frontline-worker totals and outcomes in Ituri, and stale Haut-Uélé care tables whose patient movements did not reconcile."
| addhist(14; "AfricaCDC"; "2026-08-01"; "2026-07-31_bundibugyo_sitrep.pdf")
| addhist(14; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Contact follow-up fell and remained materially incomplete.
| .[16].context_description = "Contact follow-up remained below the 95% operational target and declined from 80.1% to 79.2% nationally on 2 August. Performance was 82.1% in Ituri, 74.7% in North Kivu, 66.7% in Haut-Uélé and 100% in South Kivu, while Tshopo did not report; Mangala, Fataki and Bunia accounted for 76.5% of Ituri contacts not seen, and Kambala, Logo and Damas had no contacts listed despite reported infections, leaving transmission chains at risk of remaining undetected."
| addhist(16; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Late detection: add INSP corroboration and its current North Kivu signal.
| addsource(20; "INSP")
| .[20].context_description = "Deaths continued to occur predominantly before access to designated treatment centres, indicating persistent delays in detection, referral, isolation and specialized care. On 2 August, INSP attributed North Kivu's markedly higher reported fatality to very late detection: 48% of the day's suspected patients were community deaths and mortality within treatment centres was 35%."
| addhist(20; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Treatment capacity remained above capacity in North Kivu and at several
# Ituri facilities, with more current occupancy and facility detail.
| .[21].context_description = "Standardized treatment and transit capacity remained insufficient. On 2 August, bed occupancy was 131.9% in North Kivu, where the stated 141-bed capacity had not been reported for seven cycles. Six Ituri treatment facilities were at or above capacity for confirmed patients, including Nizi at 278%, ISTM at 123% and CME at 104%; the report linked inadequate capacity to admission delays and increased healthcare-associated transmission risk."
| addhist(21; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Africa CDC independently reported the national triage constraint.
| addsource(22; "AfricaCDC")
| addhist(22; "AfricaCDC"; "2026-07-31"; "2026-07-30_bundibugyo_sitrep.pdf")

# Add the newly reported Ituri transport constraint to the existing national
# ambulance/transport factor.
| .[25].context_description = "Insufficient ambulances and transport resources continued to delay transfer and isolation of suspected patients. On 1 August, North Kivu had five ambulances against 30 required, no hearses against 20 required, 50 functional motorcycles against 100 expected and six of seven required vehicles. On 2 August, Ituri reported that three of its 34 ambulances were out of service and ambulance reporting completeness was only 50%."
| addhist(25; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Africa CDC independently described sustained border-corridor mobility.
| addsource(40; "AfricaCDC")
| addhist(40; "AfricaCDC"; "2026-07-31"; "2026-07-30_bundibugyo_sitrep.pdf")

# Alert investigation improved overall, but missing provincial reporting and
# incomplete North Kivu zone coverage continued to distort the national view.
| .[44].context_description = "The proportion of alerts investigated within 24 hours rose to 92.0% nationally on 2 August, but the total covered only three provinces because Haut-Uélé again supplied no alert-management indicators and Tshopo transmitted no reporting deck. Performance was 81.5% in Ituri, 99.6% in North Kivu and 100% in South Kivu; North Kivu's reporting completeness covered only 25 of 34 health zones (73.5%)."
| addhist(44; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Tshopo's missing current deck broadened the existing reporting gap.
| .[51].context_description = "Tshopo's current surveillance picture remained incomplete on 2 August: the province transmitted no reporting deck, so alert, contact-follow-up and points-of-entry/control indicators were unavailable and excluded from national totals; it also reported no specimens for 1 August."
| addhist(51; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Africa CDC independently reported the Ituri essential-services resource need.
| addsource(52; "AfricaCDC")
| addhist(52; "AfricaCDC"; "2026-07-31"; "2026-07-30_bundibugyo_sitrep.pdf")

# Haut-Uélé's renewed alert-reporting gap persisted into the next day.
| .[54].context_description = "Haut-Uélé still provided no alert-management slide or indicators on 2 August, so its alert data remained unavailable and excluded from the national totals, sustaining the renewed gap in the epidemiological picture."
| addhist(54; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# Burial-pillar reporting improved but remained only half complete.
| .[55].context_description = "Burial-pillar reporting completeness in Ituri improved from 13 of 32 health zones (40.6%) on 1 August to 16 of 32 (50%) on 2 August, but still limited the completeness of community-death ascertainment."
| addhist(55; "INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")

# New, distinct and explicitly resolved community-behaviour factor.
| . + [{
    source: ["INSP"],
    report_history: [hist("INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")],
    category: "community_behavior",
    location: "South Kivu Province",
    starting_date: "2026-08-02",
    end_date: "2026-08-02",
    context_description: "South Kivu reported that all rumours collected by the response had been resolved within 72 hours."
  }]
