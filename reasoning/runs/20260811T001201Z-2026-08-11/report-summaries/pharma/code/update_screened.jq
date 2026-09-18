if (type != "array") then error("screened_reports.json must be an array")
else
  reduce [
    "2026-08-04_bundibugyo_sitrep.pdf",
    "2026-08-05_bundibugyo_sitrep.pdf",
    "2026-08-06_bundibugyo_sitrep.pdf",
    "2026-08-07_bundibugyo_sitrep.pdf"
  ][] as $file (.;
    if any(.[]; .file_name == $file) then .
    else . + [{
      "source": "AfricaCDC",
      "date_of_screening": "2026-08-11",
      "file_name": $file
    }]
    end)
end
