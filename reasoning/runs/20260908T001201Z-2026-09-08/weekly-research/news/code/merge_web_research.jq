def add_source($s): if (.source | index($s)) then . else .source += [$s] end;
def add_history($h): if any(.source_history[]; .url == $h.url) then . else .source_history += [$h] end;

if $kind == "acceptance" then
  map(
    if .topic == "treatment-centre avoidance and late presentation" then
      add_source("Actualite.cd")
      | add_history({"agent":"news","source":"Actualite.cd","source_type":"news_outlet","url":"https://actualite.cd/2026/09/07/ebolardc-refus-disolement-evasions-et-menaces-les-goulots-detranglement-de-la-riposte","date_published":"2026-09-07","date_accessed":"2026-09-08","language":"fr"})
      | .acceptance_description += " Actualite.cd (7 September 2026), compiling response reports for 30 August–4 September, documented continued refusals of isolation in Ituri and reported that a confirmed patient left in Katwa while another in Lubero refused transfer to a transit centre. It did not establish rates or motives for the individual events."
    elif .topic == "safe-burial acceptance" then
      add_source("AP")
      | add_history({"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/79042056c1bd20cb1233a013fedf30d3","date_published":"2026-09-02","date_accessed":"2026-09-08","language":"en"})
      | add_history({"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/846983474cc923d7dbafcc4a26eeceef","date_published":"2026-09-07","date_accessed":"2026-09-08","language":"en"})
      | .acceptance_description += " AP (2 and 7 September 2026) reported continuing hostility toward burial teams in Ituri and said attacks since May have been linked to families being unable to perform customary rites; the reports did not quantify refusal or attack rates."
    else . end
  )
  + [
    {"source":["El País"],"source_history":[{"agent":"news","source":"El País","source_type":"news_outlet","url":"https://elpais.com/planeta-futuro/2026-09-05/sin-ir-al-colegio-por-miedo-al-ebola-en-el-epicentro-del-virus-es-mejor-un-nino-analfabeto-pero-vivo.html","date_published":"2026-09-05","date_accessed":"2026-09-08","language":"es"}],"geography":["Democratic Republic of the Congo","Ituri","Bunia"],"starting_date":"2026-09-01","end_date":null,"topic":"school attendance avoidance driven by Ebola fears","acceptance_description":"El País (5 September 2026) reported that, after schools reopened on 1 September in Bunia, some parents deliberately kept enrolled children at home because of fear of Ebola and distrust of the government’s school-safety assurances; some alleged that authorities were keeping schools open to benefit from humanitarian aid. The article also observed other pupils attending schools with entry precautions, so it documents a partial refusal rather than universal non-attendance.","direction":"falling_acceptance","confidence":"low"},
    {"source":["Actualite.cd"],"source_history":[{"agent":"news","source":"Actualite.cd","source_type":"news_outlet","url":"https://actualite.cd/2026/09/07/ebolardc-refus-disolement-evasions-et-menaces-les-goulots-detranglement-de-la-riposte","date_published":"2026-09-07","date_accessed":"2026-09-08","language":"fr"}],"geography":["Democratic Republic of the Congo","Tshopo"],"starting_date":"2026-09-04","end_date":null,"topic":"community opposition blocking a contact investigation","acceptance_description":"Actualite.cd (7 September 2026), compiling response reports, said that community opposition was still preventing a contact investigation from being opened around a confirmed case in Tshopo on 4 September. It distinguished this from two other unopened investigations where teams lacked addresses, so the report does not attribute all current tracing gaps there to resistance.","direction":"falling_acceptance","confidence":"low"}
  ]
elif $kind == "effectiveness" then
  map(
    if .topic == "contact tracing coverage" then
      add_history({"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/69420bb2a0b2f7b3613f220b324088b6","date_published":"2026-09-03","date_accessed":"2026-09-08","language":"en"})
      | .effectiveness_description += " AP (3 September 2026) reported that 81% of listed contacts were followed but only 19% of contacts expected from recently confirmed cases had been traced, explicitly illustrating the same denominator problem rather than resolving it."
    elif .topic == "safe and dignified burial capacity" then
      add_source("AP")
      | add_history({"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/69420bb2a0b2f7b3613f220b324088b6","date_published":"2026-09-03","date_accessed":"2026-09-08","language":"en"})
      | .effectiveness_description += " AP (3 September 2026) reported that gaps remained in how burials were carried out and that teams had been attacked repeatedly in Ituri and elsewhere, without measuring service coverage or completion."
    elif .topic == "strategy shift to a village-centred community response" then
      add_source("AP")
      | add_history({"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/69420bb2a0b2f7b3613f220b324088b6","date_published":"2026-09-03","date_accessed":"2026-09-08","language":"en"})
      | .effectiveness_description += " AP (3 September 2026) independently reported the planned village-centred approach as a response to weak community surveillance and engagement; it reported no outcome data."
    elif .topic == "risk communication and community engagement (RCCE)" then
      add_source("Actualite.cd")
      | add_history({"agent":"news","source":"Actualite.cd","source_type":"news_outlet","url":"https://actualite.cd/2026/09/07/ebolardc-refus-disolement-evasions-et-menaces-les-goulots-detranglement-de-la-riposte","date_published":"2026-09-07","date_accessed":"2026-09-08","language":"fr"})
      | .effectiveness_description += " Actualite.cd (7 September 2026) reported that response reports recorded some rumour and refusal follow-up in North Kivu and Tshopo, but said they rarely specified the content or origin of the rumours and did not establish sustained behaviour change."
    else . end
  )
  + [
    {"source":["AP","El País"],"source_history":[{"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/32efe12c400db42f99d554799498bc52","date_published":"2026-09-01","date_accessed":"2026-09-08","language":"en"},{"agent":"news","source":"El País","source_type":"news_outlet","url":"https://elpais.com/planeta-futuro/2026-09-05/sin-ir-al-colegio-por-miedo-al-ebola-en-el-epicentro-del-virus-es-mejor-un-nino-analfabeto-pero-vivo.html","date_published":"2026-09-05","date_accessed":"2026-09-08","language":"es"}],"geography":["Democratic Republic of the Congo","Ituri","Bunia"],"starting_date":"2026-09-01","end_date":null,"topic":"school prevention coverage after reopening","effectiveness_description":"AP (1 September 2026) reported low turnout at some public schools in Ituri, a parent saying she saw no increased prevention measures, and constraints from inadequate clean water and funding. El País (5 September 2026) reported that in-person classes resumed even in high-risk areas after a previously announced remote-learning plan was reversed, while available funding did not cover all schools selected for basic water, sanitation and hygiene support. Neither outlet reported transmission outcomes in schools, so implementation impact remains too early to assess.","direction":"too_early","confidence":"med"}
  ]
elif $kind == "other" then
  map(
    if .topic == "reported school-reopening concerns" then
      add_source("El País")
      | add_history({"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/32efe12c400db42f99d554799498bc52","date_published":"2026-09-01","date_accessed":"2026-09-08","language":"en"})
      | add_history({"agent":"news","source":"El País","source_type":"news_outlet","url":"https://elpais.com/planeta-futuro/2026-09-05/sin-ir-al-colegio-por-miedo-al-ebola-en-el-epicentro-del-virus-es-mejor-un-nino-analfabeto-pero-vivo.html","date_published":"2026-09-05","date_accessed":"2026-09-08","language":"es"})
      | .finding_description = "AP (28 August 2026) reported that parents and teachers in Ituri, including a teachers' union meeting in Bunia, urged authorities to reassess or delay the planned 1 September school reopening because they believed protective measures were inadequate. AP (1 September) then reported that schools reopened despite those concerns, with low turnout at some public schools; El País (5 September) similarly reported that some Bunia parents kept children home and that in-person classes were also resumed in high-risk areas after the initial remote-learning plan was reversed. Neither later report describes a final attendance level across the province."
    elif .topic == "response funding pledges and appeals as reported" then
      add_history({"agent":"news","source":"Al Jazeera","source_type":"news_outlet","url":"https://www.aljazeera.com/amp/news/2026/9/2/who-chief-warns-ebola-response-must-ramp-up-to-stem-drc-outbreak","date_published":"2026-09-02","date_accessed":"2026-09-08","language":"en"})
      | .finding_description += " Al Jazeera (2 September 2026) reported the WHO chief describing a response funding gap of more than US$1 billion. The outlet did not state the gap's accounting basis, how it relates to the earlier US$1.4 billion appeal, or which resources had actually been disbursed."
    else . end
  )
  + [
    {"source":["Actualite.cd"],"source_history":[{"agent":"news","source":"Actualite.cd","source_type":"news_outlet","url":"https://actualite.cd/2026/09/07/ebolardc-refus-disolement-evasions-et-menaces-les-goulots-detranglement-de-la-riposte","date_published":"2026-09-07","date_accessed":"2026-09-08","language":"fr"}],"geography":["Democratic Republic of the Congo","North Kivu","Katwa","Lubero"],"starting_date":null,"end_date":null,"topic":"reported threat to a Katwa treatment centre and patient resistance","finding_description":"Actualite.cd (7 September 2026), compiling response reports dated 30 August–4 September, reported that a confirmed patient left in Katwa, another in Lubero refused transfer to a transit centre, and people threatened to burn a treatment centre under construction in Katwa. The article did not date the individual incidents more precisely, identify the people making the threat, or report whether the centre was damaged.","direction":null,"confidence":"low"}
  ]
else . end
