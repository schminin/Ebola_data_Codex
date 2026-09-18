if (type != "array") then error("pharma_summary.json must be an array")
elif (.[10].location != "Rwankole") then error("expected Rwankole record at index 10")
else
  .[10].source |= (if index("AfricaCDC") then . else . + ["AfricaCDC"] end)
  | .[10].report_history |=
      (if any(.[]; .file_name == "2026-08-04_bundibugyo_sitrep.pdf") then .
       else . + [{
         "source": "AfricaCDC",
         "date_report": "2026-08-05",
         "file_name": "2026-08-04_bundibugyo_sitrep.pdf"
       }]
       end)
end
