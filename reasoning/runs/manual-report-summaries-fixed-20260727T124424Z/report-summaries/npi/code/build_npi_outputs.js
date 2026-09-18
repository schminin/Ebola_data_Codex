const fs = require("fs");
const path = require("path");

const root = "/work";
const rawRoot = path.join(root, "data/raw");
const outDir = path.join(root, "data/npi-summaries");
const screeningPath = path.join(outDir, "screened_reports.json");
const summaryPath = path.join(outDir, "npi_summary.json");

function readArray(file) {
  if (!fs.existsSync(file)) return [];
  const parsed = JSON.parse(fs.readFileSync(file, "utf8"));
  if (!Array.isArray(parsed)) throw new Error(`${file} is not a JSON array`);
  return parsed;
}

function walk(dir) {
  const result = [];
  for (const item of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, item.name);
    if (item.isDirectory()) result.push(...walk(full));
    else result.push(full);
  }
  return result;
}

function atomicWrite(file, value) {
  const tmp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, `${JSON.stringify(value, null, 2)}\n`, "utf8");
  fs.renameSync(tmp, file);
}

function h(source, date_report, file_name) {
  return { source, date_report, file_name };
}

function n(source, report_history, location, starting_date, npi_description, end_date = null) {
  return { source, report_history, location, starting_date, end_date, npi_description };
}

const A = "AfricaCDC";
const W = "AfroWHO";
const I = "INSP";

const records = [
  n([I, W, A], [
    h(I, "2026-05-15", "2026-05-14_INSP_report.pdf"),
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(W, "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf")
  ], "national", "2026-05-14",
  "DRC response teams carried out alert management and investigations, active case finding, retrospective reviews of cases and community deaths, contact listing and follow-up, mortality surveillance, and community-based and cross-border surveillance across affected and at-risk areas."),

  n([I, W, A], [
    h(I, "2026-05-21", "2026-05-20_INSP_report.pdf"),
    h(W, "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
    h(A, "2026-05-28", "2026-05-28_bundibugyo_sitrep.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
    h(I, "2026-07-18", "2026-07-17_INSP_report.pdf"),
    h(I, "2026-07-26", "2026-07-25_INSP_report.pdf")
  ], "national", "2026-05-20",
  "DRC operated and progressively expanded points of entry and points of control in affected provinces, screening travellers for BVD symptoms, directing handwashing, providing Ebola messages, detecting alerts, and referring validated alerts. By 25 July, reporting covered Ituri, North Kivu, and Tshopo."),

  n([I, W, A], [
    h(I, "2026-05-18", "2026-05-17_INSP_report.pdf"),
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(A, "2026-05-26", "2026-05-26_bundibugyo_sitrep.pdf"),
    h(W, "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
    h(A, "2026-07-14", "2026-07-14_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-17",
  "Suspected and confirmed BVD cases in DRC were isolated in treatment or transit facilities, while standardized treatment and isolation capacity was established and expanded in affected health zones, including Bunia, Rwampara, Bambu, and Kasenyi."),

  n([W, I, A], [
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(I, "2026-05-21", "2026-05-20_INSP_report.pdf"),
    h(A, "2026-07-14", "2026-07-14_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-18",
  "DRC decentralized diagnostic testing through mobile and point-of-care laboratory capacity, including deployments to Bunia, Mongbwalu, Mahagi and later additional health zones, alongside expanded PCR and GeneXpert testing."),

  n([I, W, A], [
    h(I, "2026-05-15", "2026-05-14_INSP_report.pdf"),
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(A, "2026-05-26", "2026-05-26_bundibugyo_sitrep.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf")
  ], "national", "2026-05-14",
  "IPC measures were implemented and reinforced in DRC health facilities through screening and triage improvements, facility assessments, staff training and supervision, biomedical-waste management, hand hygiene, bio-cleaning, PPE use, and distribution of IPC supplies."),

  n([I, W, A], [
    h(I, "2026-05-20", "2026-05-19_INSP_report.pdf"),
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(A, "2026-05-26", "2026-05-26_bundibugyo_sitrep.pdf"),
    h(W, "2026-06-28", "2026-06-28_afro_who_reports.pdf"),
    h(A, "2026-07-21", "2026-07-21_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-19",
  "Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, health facilities, isolation rooms, ambulances and other transport vehicles in affected provinces."),

  n([I, W, A], [
    h(I, "2026-05-20", "2026-05-19_INSP_report.pdf"),
    h(W, "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(A, "2026-07-14", "2026-07-14_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-19",
  "Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected DRC provinces; response staff and local Red Cross teams were trained or briefed on SDB procedures."),

  n([I, W, A], [
    h(I, "2026-05-20", "2026-05-19_INSP_report.pdf"),
    h(W, "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
    h(A, "2026-05-28", "2026-05-28_bundibugyo_sitrep.pdf"),
    h(I, "2026-06-23", "2026-06-22_INSP_report.pdf")
  ], "national", "2026-05-19",
  "WASH measures in DRC included installing or supplying handwashing stations in health facilities, schools, examination centres, markets, points of entry and other public sites, providing chlorine and hygiene materials, and training staff in chlorine preparation and cleaning."),

  n([I, W, A], [
    h(I, "2026-05-15", "2026-05-14_INSP_report.pdf"),
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(A, "2026-05-26", "2026-05-26_bundibugyo_sitrep.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
    h(A, "2026-07-21", "2026-07-21_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-14",
  "DRC risk communication and community engagement used door-to-door visits, mass sensitization, educational talks, local radio and recorded messages, social listening, religious and community leaders, schools, markets and transport sites to explain BVD prevention, support alert reporting and contact follow-up, counter rumours, and promote isolation and safe burial."),

  n([I], [
    h(I, "2026-05-20", "2026-05-19_INSP_report.pdf")
  ], "Bunia health zone", "2026-05-19",
  "Triage was established at the Ituri Provincial Health Division entrance in Bunia, and surface technicians at Bunia General Referral Hospital were assigned and briefed to conduct entrance triage."),

  n([I], [
    h(I, "2026-05-25", "2026-05-24_INSP_report.pdf")
  ], "Ituri", "2026-05-24",
  "The military governor's preventive measures prohibited funeral wakes and transport of human remains in Ituri; the measures were being publicized through community communication."),

  n([I], [
    h(I, "2026-06-02", "2026-06-01_INSP_report.pdf")
  ], "Rwampara health zone", "2026-06-01",
  "Four health posts—Espoir, Tumaini, Uponyadji and La Solution—were temporarily closed and decontaminated; the Rwampara maternity facility was also decontaminated."),

  n([I], [
    h(I, "2026-06-01", "2026-05-31_INSP_report.pdf")
  ], "Rwampara health zone", "2026-05-31",
  "Ring IPC was organized around CME Nyankunde, identifying three health facilities, nine schools, nine churches and 1,496 households for targeted infection-prevention action."),

  n([I], [
    h(I, "2026-06-10", "2026-06-09_INSP_report.pdf")
  ], "Butembo health zone", "2026-06-09",
  "Eight healthcare workers were assessed after exposure in Butembo; six were classified as high risk and all eight were placed in quarantine."),

  n([W, A], [
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf")
  ], "national", "2026-05-18",
  "Uganda listed and monitored contacts of confirmed cases, used digital tools for contact tracing, and investigated cross-border exposure clusters; all contacts later completed 21 days of follow-up."),

  n([A, W], [
    h(A, "2026-05-27", "2026-05-27_bundibugyo_sitrep.pdf"),
    h(W, "2026-06-14", "2026-06-14_afro_who_reports.pdf")
  ], "national", "2026-05-27",
  "Uganda transferred high-risk contacts to designated quarantine or holding facilities and subjected high-risk contacts to mandatory 21-day follow-up."),

  n([W, A], [
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(A, "2026-05-27", "2026-05-27_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-18",
  "Uganda activated isolation facilities in high-risk districts and isolated suspected and confirmed cases at the Mulago Ebola Treatment Unit and other designated facilities."),

  n([W, A], [
    h(W, "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
    h(A, "2026-05-27", "2026-05-27_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-24",
  "Uganda strengthened IPC in quarantine and treatment settings through facility assessments, ETU decontamination, chlorine preparation, hand hygiene, screening, laundry, PPE management, staff training, supervision and healthcare-waste management."),

  n([A, W], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(W, "2026-06-14", "2026-06-14_afro_who_reports.pdf")
  ], "national", "2026-05-25",
  "Uganda enhanced surveillance and swabbing/reporting of non-trauma deaths nationwide, particularly in high-risk border districts and the Kampala metropolitan area."),

  n([W, A], [
    h(W, "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(W, "2026-06-28", "2026-06-28_afro_who_reports.pdf")
  ], "national", "2026-05-18",
  "Uganda conducted nationwide BVD risk communication and public-awareness activities through district health networks, community and religious leaders, schools, hotels, border communities and digital influencers, including messages on IPC and mass-gathering procedures."),

  n([A, W], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(W, "2026-05-31", "2026-05-31_afro_who_reports.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf")
  ], "national", "2026-05-25",
  "Uganda operated entry and exit screening at Entebbe International Airport and high-risk official and unofficial border crossings; screening was intensified along high-risk movement corridors after official crossings were temporarily closed."),

  n([A, W], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(W, "2026-06-14", "2026-06-14_afro_who_reports.pdf")
  ], "national", "2026-05-25",
  "A traveller self-screening form was introduced at Entebbe International Airport for entry and exit screening; mandatory digital Passenger Locator Forms subsequently remained in use for all inbound travellers."),

  n([A], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-25",
  "Uganda temporarily suspended cultural celebrations and large gatherings in high-risk border areas."),

  n([A, W], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(W, "2026-05-31", "2026-05-31_afro_who_reports.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf")
  ], "national", "2026-05-25",
  "Uganda suspended cross-border public transport with DRC for four weeks, except essential-goods and food transport; temporary Uganda–DRC travel restrictions and selected cross-border transport suspensions remained in place into July."),

  n([A], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-25",
  "The Government of Uganda temporarily suspended flights arriving from DRC."),

  n([A], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-25",
  "Uganda increased border-security patrols to reduce movement through porous border routes."),

  n([A], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-25",
  "Uganda suspended weekly markets in high-risk border sub-counties for four weeks."),

  n([A], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-25",
  "Uganda enforced IPC standard operating procedures in markets, schools, prisons, hotels and places of worship in border districts."),

  n([A], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-25",
  "Ugandan schools were to reopen with strict adherence to Ministry of Health standard operating procedures and support from nearby health facilities."),

  n([A], [
    h(A, "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
    h(A, "2026-05-28", "2026-05-28_bundibugyo_sitrep.pdf")
  ], null, "2026-05-25",
  "The USA, Bahrain, Jordan, Rwanda and Uganda applied travel restrictions to travellers who had been in DRC, Uganda or South Sudan during the previous 21–30 days; Canada was later included among countries maintaining such restrictions."),

  n([A], [
    h(A, "2026-05-27", "2026-05-27_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-26",
  "Canada announced a 90-day suspension of entry for travellers from DRC, Uganda and South Sudan, including holders of previously approved visas."),

  n([A], [
    h(A, "2026-05-27", "2026-05-27_bundibugyo_sitrep.pdf")
  ], "national", "2026-05-26",
  "Asymptomatic Canadian citizens and permanent residents who had travelled in DRC, Uganda or South Sudan during the previous 21 days were required to undergo 21 days of quarantine."),

  n([A], [
    h(A, "2026-06-24", "2026-06-24_bundibugyo_sitrep.pdf"),
    h(A, "2026-07-15", "2026-07-15_bundibugyo_sitrep.pdf")
  ], null, "2026-06-24",
  "Eighteen countries—ten outside Africa and eight within Africa—had introduced travel advisories, entry restrictions or screening, quarantine requirements, aviation interruptions, or other transport disruptions related to the outbreak."),

  n([W], [
    h(W, "2026-06-28", "2026-06-28_afro_who_reports.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf")
  ], "national", "2026-06-23",
  "In France, a symptomatic arriving traveller voluntarily reported illness at Charles de Gaulle Airport and was immediately isolated and transferred to a designated high-containment treatment facility."),

  n([W], [
    h(W, "2026-06-28", "2026-06-28_afro_who_reports.pdf"),
    h(W, "2026-07-05", "2026-07-05_afro_who_reports.pdf")
  ], "national", "2026-06-23",
  "France traced five passengers who had shared a flight with the imported case, placed them in quarantine, and monitored them for symptoms."),

  n([I], [
    h(I, "2026-05-26", "2026-05-26_INSP_report.pdf")
  ], "Bunia health zone", "2026-05-26",
  "Six handwashing stations were installed at Bunia central market as part of public-health action supported by market leaders and the city mayor."),

  n([I], [
    h(I, "2026-06-11", "2026-06-10_INSP_report.pdf")
  ], "South Kivu", "2026-06-10",
  "Handwashing stations were installed at five identified high-risk sites in Miti-Murhesa and Katana health zones."),

  n([I, W], [
    h(I, "2026-06-11", "2026-06-10_INSP_report.pdf"),
    h(W, "2026-06-14", "2026-06-14_afro_who_reports.pdf")
  ], "national", "2026-06-10",
  "DRC response teams sensitized public-transport passengers and workers at markets, parking areas, ports and control points, and screened public-transport passengers travelling from high-risk districts and cities."),

  n([I], [
    h(I, "2026-07-13", "2026-07-12_INSP_report.pdf")
  ], "South Kivu", "2026-07-12",
  "Ruzizi I and Ruzizi II points of entry were partially reopened while traveller screening and other point-of-entry controls remained active."),

  n([A], [
    h(A, "2026-06-02", "2026-06-02_bundibugyo_sitrep.pdf")
  ], "Nizi and Bambu health zones", "2026-05-31",
  "Field deployment of outbreak-response teams to Nizi and Bambu health zones was suspended because of insecurity.")
];

fs.mkdirSync(outDir, { recursive: true });
const existingSummary = readArray(summaryPath);
const existingScreened = readArray(screeningPath);
if (existingSummary.length !== 0 || existingScreened.length !== 0) {
  throw new Error("This build script expects absent or empty output arrays; refusing to overwrite existing data.");
}

const targetFiles = walk(rawRoot)
  .filter((file) => file.toLowerCase().endsWith(".pdf"))
  .filter((file) => /\/(INSP_reports|who_reports|africacdc_reports)\//.test(file))
  .sort();

const screened = targetFiles.map((file) => {
  let source;
  if (file.includes("/INSP_reports/")) source = I;
  else if (file.includes("/who_reports/")) source = W;
  else if (file.includes("/africacdc_reports/")) source = A;
  else throw new Error(`Unrecognized source for ${file}`);
  return {
    source,
    date_of_screening: "2026-07-27",
    file_name: path.basename(file)
  };
});

atomicWrite(summaryPath, records);
atomicWrite(screeningPath, screened);

const multiSourceUpdates = records.reduce((sum, record) => sum + record.source.length - 1, 0);
const appendedHistory = records.reduce((sum, record) => sum + record.report_history.length - 1, 0);
const revisedUpdates = appendedHistory - multiSourceUpdates;
process.stdout.write(JSON.stringify({
  records: records.length,
  screened: screened.length,
  multiSourceUpdates,
  appendedHistory,
  revisedUpdates
}, null, 2) + "\n");
