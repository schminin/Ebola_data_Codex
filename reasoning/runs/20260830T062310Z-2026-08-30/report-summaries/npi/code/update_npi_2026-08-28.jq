def history:
  {
    source: "INSP",
    date_report: "2026-08-29",
    file_name: "2026-08-28_INSP_report.pdf"
  };

def update($index; $addition):
  .[$index].npi_description += $addition
  | if (.[$index].source | index("INSP")) == null then
      .[$index].source += ["INSP"]
    else .
    end
  | if ([.[$index].report_history[].file_name] | index("2026-08-28_INSP_report.pdf")) == null then
      .[$index].report_history += [history]
    else .
    end;

update(3; " On 28 August 2026, daily contact follow-up continued across the six affected provinces: 21,109 of 25,015 contacts were seen (84.4%), near the 85% operational threshold; coverage was 87.1% in Ituri, 100% in Tshopo, 81.4% in North Kivu, 78.6% in Haut-Uele and 60.9% in Bas-Uele.")
| update(4; " On 28 August 2026, safe and dignified burial teams in Ituri facilitated eight burials around the latest confirmed cases.")
| update(13; " On 28 August 2026, traveller screening, hand washing and prevention sensitization continued at points of entry and control in the six affected provinces: 263,678 travellers passed through the sites, with 97.8% screened and washing their hands and 99.0% sensitized. Operational coverage remained uneven, including only one of 11 strategic sites functioning continuously in Ituri.")
| update(24; " On 28 August 2026, risk communication around nine recent confirmed cases reached 218 people in Ituri; a community dialogue followed by a motorized caravan in the villages of Miala and Solenyama sensitized a further 385 people.")
| update(69; " On 28 August 2026, 29 of 33 identified IPC rings were opened in Ituri; 122 of 182 identified households and all seven targeted health facilities were decontaminated.")
| update(110; " On 28 August 2026, 15 health facilities in Makiso-Kisangani, Mangobo, Tshopo, Kabondo and Lubunga health zones received IPC follow-up and support, and 149 providers were briefed on implementing IPC measures.")
| update(113; " On 28 August 2026, Tshopo continued sensitization of people in health-care facilities, broadcast three radio programmes and prevention spots through four radio stations, and clarified three rumours.")
| update(140; " On 28 August 2026, close communication around 16 confirmed cases in North Kivu reached 68 household heads across Butembo, Oicha, Lubero, Kyondo, Kalunguta, Katwa, Beni and Vuhovi; 457 school heads were briefed ahead of the school reopening and 11 rumours were clarified.")
| update(148; " On 28 August 2026, safe and dignified burial teams in North Kivu carried out four burials of confirmed cases at the Bundji cemetery.")
| update(150; " On 28 August 2026, 13 rooms at Polyclinique ART were decontaminated.")
