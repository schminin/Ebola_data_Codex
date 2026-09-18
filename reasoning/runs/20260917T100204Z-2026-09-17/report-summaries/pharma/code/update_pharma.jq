def add_history($record):
  if any(.report_history[]?; .file_name == $record.file_name) then .
  else .report_history += [$record]
  end;

map(
  if (.pharma_description | startswith("Admission and clinical management of suspected and confirmed Bundibugyo virus disease patients")) then
    .location = "national (Ituri, North Kivu, Haut-Uele, Bas-Uele, Tshopo and South Kivu provinces)"
    | .pharma_description += " INSP reported on 14 September 2026 (published 15 September) that inpatient clinical management continued for 485 patients in Ituri, 348 in North Kivu and 76 in Haut-Uele, with one confirmed patient receiving care at HGR Ganga in Bas-Uele. On 15 September 2026 (published 16 September), the corresponding figures were 461, 373, 63 and two; clinical management also continued for patients in Tshopo and South Kivu. Status at reporting: ongoing, with North Kivu capacity near saturation."
    | add_history({source:"INSP",date_report:"2026-09-15",file_name:"2026-09-14_INSP_report.pdf"})
    | add_history({source:"INSP",date_report:"2026-09-16",file_name:"2026-09-15_INSP_report.pdf"})
  elif (.pharma_description | startswith("Supply of medicines to the affected health zones by the PDSS programme management unit")) then
    .location = "Ituri Province (Bunia, Ariwara, Damas, Kilo, Bambu, Mongbwalu and Rwampara health zones), North Kivu Province (Butembo, Kalunguta, Katwa, Beni and Mutwanga health zones), and Tshopo Province (Tshopo health zone)"
    | .pharma_description += " INSP reported on 14 September 2026 (published 15 September) receipt of medicines from the UG-PDSS project for Tshopo health zone; status at reporting: received."
    | add_history({source:"INSP",date_report:"2026-09-15",file_name:"2026-09-14_INSP_report.pdf"})
  elif .location == "Butembo Health Zone (North Kivu Province) - CTE Matanda" then
    .pharma_description += " INSP reported on 14 September 2026 (published 15 September) that construction of the CTE at Matanda Hospital continued; status at reporting: ongoing."
    | add_history({source:"INSP",date_report:"2026-09-15",file_name:"2026-09-14_INSP_report.pdf"})
  elif .location == "Musienene health zone (North Kivu Province)" then
    .pharma_description += " INSP reported on 14 September 2026 (published 15 September) that works on the CT at Musienene General Referral Hospital had begun; status at reporting: under construction."
    | add_history({source:"INSP",date_report:"2026-09-15",file_name:"2026-09-14_INSP_report.pdf"})
  elif .location == "Haut-Uele Province" and (.pharma_description | startswith("Acquisition of case-management")) then
    .pharma_description += " INSP reported on 15 September 2026 (published 16 September) receipt of 522 kg of case-management materials and equipment supplied by WHO, and unloading of a 7,646-kg consignment of case-management kits supplied by UNICEF; status at reporting: received."
    | add_history({source:"INSP",date_report:"2026-09-16",file_name:"2026-09-15_INSP_report.pdf"})
  elif .location == "Tshopo Province" and (.pharma_description | startswith("Experimental treatment in Tshopo Province")) then
    .pharma_description += " INSP reported on 15 September 2026 (published 16 September) that 137 people in Tshopo Province had received experimental treatment, including 18 confirmed cases and 119 people receiving post-exposure prophylaxis; 81 treatments had ended, 11 had been interrupted and 27 were ongoing. Status at reporting: ongoing."
    | add_history({source:"INSP",date_report:"2026-09-16",file_name:"2026-09-15_INSP_report.pdf"})
  elif (.pharma_description | startswith("Launch of the compassionate Ebola vaccination process using Ervebo")) then
    .location = "Tshopo Province (Makiso-Kisangani, Kabondo, Mangobo, Tshopo, Lubunga and Bafwasende health zones); Bas-Uele Province (Buta and Ganga health zones); Ituri Province (Gombe health zone; Bunia vaccination preparation); Haut-Uele Province (Isiro); and Sud Ubangi Province"
    | .pharma_description += " INSP reported on 14 September 2026 (published 15 September) that 2,460 of 11,703 targeted people had been vaccinated in Tshopo Province; 500 Ervebo doses had been received in Buta, Bas-Uele, and preparation for vaccination in Bunia, Ituri, remained planned to start on 15 September. The report also recorded support for Ervebo deployment to Buta and Isiro and shipment of 500 doses to Bafwasende. On 15 September 2026 (published 16 September), INSP reported 2,544 vaccinated in Tshopo; 450 of 500 Ervebo doses received in Buta had been deployed to Ganga for vaccination of frontline people, with 50 retained in Buta. Sud Ubangi had acquired 300 Ervebo doses and was preparing to begin vaccination of frontline people. Status at reporting: ongoing in Tshopo and expanding or in preparation elsewhere."
    | add_history({source:"INSP",date_report:"2026-09-15",file_name:"2026-09-14_INSP_report.pdf"})
    | add_history({source:"INSP",date_report:"2026-09-16",file_name:"2026-09-15_INSP_report.pdf"})
  else .
  end
)
