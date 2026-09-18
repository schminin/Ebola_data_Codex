def history($source; $date; $file): {
  source: $source,
  date_report: $date,
  file_name: $file
};

def add_history($i; $source; $date; $file):
  if any(.[$i].report_history[]; .file_name == $file) then .
  else .[$i].report_history += [history($source; $date; $file)]
  end;

def add_source($i; $source):
  if .[$i].source | index($source) then .
  else .[$i].source += [$source]
  end;

def add_text($i; $text): .[$i].context_description += $text;

def who_hist($i): add_history($i; "AfroWHO"; "2026-08-23"; "2026-08-23_afro_who_reports.pdf");
def insp2_hist($i): add_history($i; "INSP"; "2026-09-03"; "2026-09-02_INSP_report.pdf");
def insp3_hist($i): add_history($i; "INSP"; "2026-09-04"; "2026-09-03_INSP_report.pdf");

. 
| add_text(17; " WHO reported on 23 August 2026 that the small national decline in reported cases should be interpreted cautiously because reporting delays and retrospective data reconciliation may be influencing it; 250 cumulative deaths had not yet been assigned to a health zone, further limiting interpretation of health-zone mortality patterns.")
| who_hist(17)
| add_text(128; " As of 23 August 2026, children aged under five accounted for 17% of reported cases but 29% of deaths in epidemiological week 34, confirming disproportionate mortality in this age group.")
| who_hist(128)
| add_text(141; " During the seven days to 23 August 2026, 56.6% of reported deaths occurred in the community; WHO states that this continued to signal challenges with early detection, referral and timely access to treatment.")
| who_hist(141)
| add_text(49; " WHO's rapid risk assessment as of 20 August 2026 continued to rate the risk of further spread as very high within the Democratic Republic of the Congo and high for neighbouring land-border countries, citing sustained transmission, geographic expansion, high mortality, population mobility, insecurity and persistent response challenges.")
| who_hist(49)
| add_source(197; "AfroWHO")
| who_hist(197)
| add_text(214; " On 2 September 2026, contact follow-up in Bas-Uele was 67.0%, and on 3 September it was 69.6%; INSP continued to attribute the low follow-up around confirmed cases to too few dedicated teams.")
| insp2_hist(214)
| insp3_hist(214)
| add_text(207; " It remained non-functional for security reasons on 2 and 3 September 2026.")
| insp2_hist(207)
| insp3_hist(207)
| add_text(210; " On 2 September, Nzebi, Frigo, Galay, Pont Ituri, Makoko 2, Mabakese, Bey and Foner Mambasa points of control were reported on strike for non-payment; on 3 September the report again named Nzebi, Frigo, Galay and Bey.")
| insp2_hist(210)
| insp3_hist(210)
| add_text(209; " The shortage persisted on 2 and 3 September; on 3 September, only 20 of 27 identified IPC rings (74.1%) were opened in Ituri.")
| insp2_hist(209)
| insp3_hist(209)
| add_text(191; " North Kivu treatment capacity was again over capacity on 2 September (118.6% occupancy) and remained over capacity on 3 September (102.7%); the latter day, 51.7% of patients were managed in non-standard health facilities.")
| insp2_hist(191)
| insp3_hist(191)
| add_text(202; " Magambe point of control recorded a 12% refusal rate for handwashing on 2 September and 209 refusals of screening (5%) on 3 September.")
| insp2_hist(202)
| insp3_hist(202)
| add_text(218; " On 2 September 2026, coverage was limited to 5 of the 9 Ituri health zones that reported recent confirmed cases (55.6%).")
| insp2_hist(218)
| add_text(219; " On 3 September 2026, Tshopo reported no psychosocial providers in three health zones.")
| insp3_hist(219)
| add_text(152; " On 3 September 2026, Bafwasende still had no standard Ebola treatment centre; Tshopo had lacked safe blood for six days and its capacity for biochemical and haematological testing remained insufficient.")
| insp3_hist(152)
| add_text(37; " On 2 September, Ituri reported 21 refusals of isolation at treatment centres and 11 bodies not swabbed because of community resistance; on 3 September, 21 isolation refusals persisted in Rwampara, Bunia, Tchomia and Lolwa, and nine bodies remained unswabbed because of resistance in Bambu, Fataki and Mandima.")
| insp2_hist(37)
| insp3_hist(37)
| add_text(188; " On 2 and 3 September 2026, resistance in Tshopo persisted against investigations, specimen collection, isolation and transfer to treatment centres; it also blocked opening an IPC ring around the twentieth confirmed case.")
| insp2_hist(188)
| insp3_hist(188)
| add_text(177; " On 3 September 2026, a confirmed patient escaped from the Tshopo treatment centre on the fourth day of hospitalisation.")
| insp3_hist(177)
| add_text(199; " On 3 September 2026, insufficient psychosocial staff was reported in Boma Mangbetu; 19 recovered patients had also left Isiro treatment centre without a kit.")
| insp3_hist(199)
| . += [
  {
    source: ["AfroWHO"],
    report_history: [history("AfroWHO"; "2026-08-23"; "2026-08-23_afro_who_reports.pdf")],
    category: "health_system",
    location: "Democratic Republic of the Congo",
    starting_date: "2026-08-23",
    end_date: null,
    context_description: "Healthcare-worker infections remained a major concern: WHO reported 155 confirmed infections and 45 deaths among health workers as of 23 August 2026, indicating persistent health-care-associated transmission risk and workforce depletion."
  },
  {
    source: ["INSP"],
    report_history: [history("INSP"; "2026-09-04"; "2026-09-03_INSP_report.pdf")],
    category: "health_system",
    location: "Bas-Uele Province",
    starting_date: "2026-09-03",
    end_date: null,
    context_description: "Infection-prevention capacity in Bas-Uele remained inadequate: no IPC rings had been opened or households decontaminated, six health zones had not been trained in IPC, and the Ganga and Viadana general referral hospitals lacked functional triage."
  },
  {
    source: ["INSP"],
    report_history: [history("INSP"; "2026-09-04"; "2026-09-03_INSP_report.pdf")],
    category: "security_access",
    location: "Kalunguta Health Zone",
    starting_date: "2026-09-03",
    end_date: null,
    context_description: "A response team was assaulted in Mataba health area of Kalunguta Health Zone, North Kivu, during the reporting period ending 3 September 2026, creating a direct safety and access constraint."
  }
]
