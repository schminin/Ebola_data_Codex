def append_screened($source; $file):
  if any(.[]; .file_name == $file) then .
  else . + [{"source": $source, "date_of_screening": "2026-08-19", "file_name": $file}]
  end;

append_screened("AfricaCDC"; "2026-08-12_bundibugyo_sitrep.pdf")
| append_screened("AfricaCDC"; "2026-08-13_bundibugyo_sitrep.pdf")
| append_screened("AfricaCDC"; "2026-08-14_bundibugyo_sitrep.pdf")
| append_screened("AfricaCDC"; "2026-08-15_bundibugyo_sitrep.pdf")
| append_screened("AfroWHO"; "2026-08-16_afro_who_reports.pdf")
