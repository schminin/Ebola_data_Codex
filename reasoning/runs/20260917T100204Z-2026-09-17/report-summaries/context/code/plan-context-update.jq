def history($date; $file; $source):
  {source: $source, date_report: $date, file_name: $file};

.[181] |= (
  .context_description += " National contact follow-up improved to 89.3% on 14 September 2026, but fell to 87.4% on 15 September; it remained below target in Sud Ubangi (41.0%), Bas-Uele (78.5% then 67.9%), Tshopo (79.3% then 75.5%) and Haut-Uele (83.1% then 81.1%)."
  | .report_history += [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP"), history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[150] |= (
  .context_description += " On 14 September 2026, contact follow-up in Haut-Uele improved to 83.1% but remained below the 85% threshold; it fell to 81.1% on 15 September. Point-of-entry/control reporting remained incomplete at 63.6% (7 of 11 reports) on both days because Dusu, Apodo, Aungba and Gossamu lacked connectivity."
  | .report_history += [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP"), history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[156] |= (
  .context_description += " On 14 September 2026, point-of-entry/control reporting completeness in Tshopo fell to 44.4% (8 of 18 reports); by 15 September it had recovered to 60.0% (18 of 30), but only 18 of 30 planned sites were active. On 15 September, a body at Horizon Medical Centre in Makiso-Kisangani was not swabbed because no sampling team was mobilised, leaving the death untested."
  | .report_history += [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP"), history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[206] |= (
  .context_description += " On 15 September 2026, only 14 of 41 Bas-Uele points of control and reinforced points of entry (34.1%) were active; sites also lacked trained health personnel and faced mobility and connectivity problems, further limiting surveillance capacity."
  | .report_history += [history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[214] |= (
  .context_description += " On 14 September 2026, Bas-Uele contact follow-up was 78.5% (146 of 186 contacts); it fell to 67.9% (169 of 249) on 15 September, remaining below the 85% threshold."
  | .report_history += [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP"), history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[191] |= (
  .context_description += " On 14 September 2026, North Kivu treatment occupancy reached 152.6%, with 45% of hospitalised patients managed outside designated treatment centres and no beds available in Butembo or Katwa. On 15 September, occupancy eased to 94.7% but remained near saturation; 42.1% of hospitalised patients were still outside designated structures and no beds were available in Butembo or Katwa."
  | .report_history += [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP"), history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[209] |= (
  .context_description += " On 14 September 2026, only 21 of 57 expected infection-prevention rings (36.8%) were opened; Nizi decontamination teams were on strike over non-payment, and Lita lacked PPE. On 15 September, ring opening remained low (26 of 42, 61.9%), shortages of decontamination teams persisted in Komanda and Mangala, and Lita still lacked PPE."
  | .report_history += [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP"), history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[232] |= (
  .context_description += " On 14 September 2026, a validated intercepted body at the Uguro point of control in Mahagi Health Zone was not swabbed. On 15 September, ten bodies in Fataki and Mandima Health Zones were not swabbed because of insufficient inputs and teams and because families refused, limiting death ascertainment."
  | .report_history += [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP"), history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[166] |= (
  .context_description += " On 14 September 2026, among 13 highly exposed frontline personnel at Bafwandambo Health Centre, only one had accepted vaccination and the others had refused, indicating limited acceptance of this response measure."
  | .report_history += [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP")]
)
| .[176] |= (
  .context_description += " On 15 September 2026, one safe and dignified burial in Haut-Uele could not be performed because of community resistance."
  | .report_history += [history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| .[216] |= (
  .context_description += " On 15 September 2026, most essential-service facilities in Bafwasende remained without PPE, sustaining the infection-prevention capacity gap."
  | .report_history += [history("2026-09-16"; "2026-09-15_INSP_report.pdf"; "INSP")]
)
| . += [
  {
    source: ["AfricaCDC"],
    report_history: [history("2026-09-10"; "2026-09-09_bundibugyo_sitrep.pdf"; "AfricaCDC")],
    category: "risk_assessment",
    location: "South Ubangi Province",
    starting_date: "2026-09-07",
    end_date: null,
    context_description: "Africa CDC assessed the epidemiological risk as High after a traveller used public river transport and stayed in multiple high-transmission provinces; local response capacity also lacked sampling kits and faced difficulty tracing all contacts from the river journey."
  },
  {
    source: ["INSP"],
    report_history: [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP")],
    category: "community_behavior",
    location: "Rwampara Health Zone",
    starting_date: "2026-09-14",
    end_date: null,
    context_description: "At the Dele point of control, a person whose alert was validated refused transfer, limiting isolation and containment in Rwampara Health Zone."
  },
  {
    source: ["INSP"],
    report_history: [history("2026-09-15"; "2026-09-14_INSP_report.pdf"; "INSP")],
    category: "health_system",
    location: "North Kivu Province",
    starting_date: "2026-09-14",
    end_date: null,
    context_description: "The North Kivu IPC/WASH workforce faced an incentive-roster mismatch: 86.6% of pillar members were not aligned on the INSP motivation list, constraining the availability and motivation of infection-prevention personnel."
  }
]
