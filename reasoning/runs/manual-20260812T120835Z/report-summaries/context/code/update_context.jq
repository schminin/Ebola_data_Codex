def history($date; $file): {
  source: "AfricaCDC",
  date_report: $date,
  file_name: $file
};
def add_history($date; $file):
  .report_history |= if any(.[]; .file_name == $file) then . else . + [history($date; $file)] end;

.[6] |= (
  .context_description += " Africa CDC reports on 8 and 9 August 2026 that Ituri's treatment-centre occupancy rose from 501 of 840 beds (60.0%) to 508 of 840 (61.0%), with Rwampara, ISTM, Nizi and Bambu saturated; Haut-Uele still had no standard treatment-centre capacity in its six affected health zones." |
  add_history("2026-08-09"; "2026-08-08_bundibugyo_sitrep.pdf") |
  add_history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")
)
| .[18] |= (
  .context_description += " Africa CDC reports national contact follow-up at 84.6% on 8 August and 86.7% on 9 August 2026, still below the 95% operational target; performance remained lower in Haut-Uele and North Kivu than in Ituri." |
  add_history("2026-08-09"; "2026-08-08_bundibugyo_sitrep.pdf") |
  add_history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")
)
| .[121] |= (
  .context_description += " Africa CDC identifies incomplete IPC/SDB and laboratory reporting in South Kivu as an operational risk on 9 August 2026." |
  add_history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")
)
| .[153] |= (
  .context_description += " Africa CDC reports that security constraints led to 15 postponed safe and dignified burials in Ituri on 8 August 2026 and 10 on 9 August." |
  add_history("2026-08-09"; "2026-08-08_bundibugyo_sitrep.pdf") |
  add_history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")
)
| .[156] |= (
  .context_description += " Africa CDC identifies incomplete IPC/SDB and laboratory reporting in Tshopo as an operational risk on 9 August 2026." |
  add_history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")
)
| .[163] |= (
  .context_description += " Africa CDC confirms on 8 and 9 August 2026 that the six affected health zones in Haut-Uele still lack a standard treatment centre." |
  add_history("2026-08-09"; "2026-08-08_bundibugyo_sitrep.pdf") |
  add_history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")
)
| .[165] |= (
  .context_description += " Africa CDC reports armed resistance affecting interventions in Isiro on 9 August 2026, adding a direct access constraint in Haut-Uele." |
  add_history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")
)
| . + [
  {
    source: ["AfricaCDC"],
    report_history: [history("2026-08-09"; "2026-08-08_bundibugyo_sitrep.pdf")],
    category: "health_system",
    location: "Haut-Uele Province",
    starting_date: "2026-08-08",
    end_date: null,
    context_description: "Delayed operationalisation of the Wamba, Pawa and Watsa sub-coordinations is listed by Africa CDC as an operational risk, constraining response coordination in Haut-Uele."
  },
  {
    source: ["AfricaCDC"],
    report_history: [history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")],
    category: "surveillance_data_quality",
    location: "Democratic Republic of the Congo",
    starting_date: "2026-08-09",
    end_date: null,
    context_description: "Africa CDC identifies weak alert escalation and incomplete contact listing around confirmed cases as key operational risks, limiting timely detection and follow-up."
  },
  {
    source: ["AfricaCDC"],
    report_history: [history("2026-08-10"; "2026-08-09_bundibugyo_sitrep.pdf")],
    category: "health_system",
    location: "Democratic Republic of the Congo",
    starting_date: "2026-08-09",
    end_date: null,
    context_description: "Africa CDC lists stockouts of supplies, personal protective equipment and water among the operational risks affecting the response."
  }
]
