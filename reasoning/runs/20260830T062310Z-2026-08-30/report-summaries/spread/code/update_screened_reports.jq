if any(.[]; .file_name == $file) then .
else . + [{source: "INSP", date_of_screening: "2026-08-30", file_name: $file}]
end
