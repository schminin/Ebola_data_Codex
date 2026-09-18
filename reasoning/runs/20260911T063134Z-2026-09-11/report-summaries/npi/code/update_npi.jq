def history:
  {source:"INSP", date_report:"2026-09-10", file_name:"2026-09-09_INSP_report.pdf"};

def update_entry($index; $addition):
  .[$index] |= (
    .source = ((.source + ["INSP"]) | unique)
    | if any(.report_history[]?; .file_name == "2026-09-09_INSP_report.pdf")
      then .
      else .report_history += [history]
      end
    | if (.npi_description | contains($addition)) then .
      else .npi_description += $addition
      end
  );

update_entry(0; " On 9 September 2026, alert investigation continued across six affected provinces: 1,666 of 1,941 alerts were verified, and all 386 validated suspected alerts were investigated.")
| update_entry(3; " On 9 September 2026, daily contact follow-up covered 19,945 of 23,630 contacts (84.4%) across five provinces: 86.1% in North Kivu, 83.6% in Ituri, 80.3% in Bas-Uele, 83.5% in Tshopo and 79.7% in Haut-Uele.")
| update_entry(4; " On 9 September 2026, 77 safe and dignified burials were completed in Ituri.")
| update_entry(13; " On 9 September 2026, all strategic points of entry and control were functional across the reporting provinces; 270,138 travellers passed through them, of whom 98.2% were screened, 98.0% used handwashing facilities and 99.2% received prevention sensitization.")
| update_entry(69; " On 9 September 2026, 24 of 77 expected IPC rings were opened in Ituri; all 184 identified households and all five identified health facilities were decontaminated, and no household IPC kits were provided.")
| update_entry(110; " On 9 September 2026, IPC follow-up and support covered 12 health facilities in five Tshopo health zones, with 128 providers briefed on IPC measures.")
| update_entry(113; " On 9 September 2026, Tshopo risk communication reached 2,938 people through eight mass-sensitization activities in five Kisangani health zones and 35 people through two educational talks in Bafwasende and Mangobo; it also reached 1,432 market traders in Kabondo and 1,506 people in three schools in Makiso-Kisangani, with interactive radio programming and prevention spots broadcast.")
| update_entry(132; " On 9 September 2026, Haut-Uele conducted three mass-sensitization activities reaching 569 people and one educational talk reaching 33 people, while sensitization was intensified on the Wamba-PK18 corridor.")
| update_entry(139; " On 9 September 2026, five rooms, one latrine and one shower at the household of the 22nd confirmed case in Neema health area, Makiso-Kisangani health zone, were decontaminated.")
| update_entry(140; " On 9 September 2026, North Kivu risk communication reached 44,882 people through 14,695 household visits, 2,528 through 110 educational talks and 5,593 through 26 mass-communication activities; two community dialogues were also held.")
| update_entry(142; " On 9 September 2026, 47 of 54 expected IPC rings were opened in North Kivu, and one household IPC kit was provided in Manguredjipa.")
| update_entry(148; " On 9 September 2026, security personnel accompanied safe-and-dignified-burial teams for confirmed-case burials at the Bundji, Kyanzaba, Kimbangu and Masiani cemeteries in North Kivu.")
