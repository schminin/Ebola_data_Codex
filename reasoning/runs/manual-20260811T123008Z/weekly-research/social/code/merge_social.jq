def append_source($s): if (.source | index($s)) then . else .source += [$s] end;
def append_history($h): if (.source_history | map(.url) | index($h.url)) then . else .source_history += [$h] end;

map(
  if .topic == "care-seeking and trust" then
    append_source("IFRC community feedback")
    | append_history({"agent":"social","source":"IFRC community feedback","source_type":"social_media","url":"https://www.ifrc.org/fr/press-release/la-confiance-est-essentielle-pour-mettre-fin-a-l-epidemie-d-ebola-en-republique-democratique-du-congo-affirme-l-ifrc","date_published":"2026-06-18","date_accessed":"2026-08-11","language":"fr"})
  elif .topic == "safe-burial acceptance" then
    append_source("IFRC community feedback")
    | append_history({"agent":"social","source":"IFRC community feedback","source_type":"social_media","url":"https://www.ifrc.org/fr/press-release/la-confiance-est-essentielle-pour-mettre-fin-a-l-epidemie-d-ebola-en-republique-democratique-du-congo-affirme-l-ifrc","date_published":"2026-06-18","date_accessed":"2026-08-11","language":"fr"})
  elif .topic == "prevention-message acceptance" then
    append_source("Bunia Actualité")
    | append_history({"agent":"social","source":"Bunia Actualité (community-relay reporting)","source_type":"social_media","url":"https://buniaactualite.cd/ituri-ebola-la-population-comprend-progressivement-lexistence-du-virus/","date_published":"2026-06-29","date_accessed":"2026-08-11","language":"fr"})
    | .acceptance_description += " A 29 June Bunia Actualité report, drawing on community relays in Andisoma and Solenyama-Centre, described growing recognition of Ebola and uptake of barrier measures after local sensitisation; this is reported community-worker testimony, not a population-wide measure."
  elif .topic == "outbreak-denial and Ebola-business narratives" then
    append_source("Studio Hirondelle RDC")
    | append_history({"agent":"social","source":"Studio Hirondelle RDC (social-media fact-check)","source_type":"social_media","url":"https://www.studiohirondellerdc.org/recherches-scientifiques-these-ebola-laboratoire-rdc","date_published":"2026-06-19","date_accessed":"2026-08-11","language":"fr"})
  else . end
)
| . + [
  {
    "source":["TikTok","IFRC community feedback"],
    "source_history":[
      {"agent":"social","source":"TikTok (reported by Data-Check fact-check)","source_type":"social_media","url":"https://data-check.org/rdc-comment-la-desinformation-freine-la-riposte-contre-ebola/","date_published":"2026-07-01","date_accessed":"2026-08-11","language":"fr"},
      {"agent":"social","source":"IFRC community feedback","source_type":"social_media","url":"https://www.ifrc.org/fr/press-release/la-confiance-est-essentielle-pour-mettre-fin-a-l-epidemie-d-ebola-en-republique-democratique-du-congo-affirme-l-ifrc","date_published":"2026-06-18","date_accessed":"2026-08-11","language":"fr"}
    ],
    "geography":["Ituri","Democratic Republic of the Congo"],
    "starting_date":"2026-05-17",
    "end_date":null,
    "topic":"unproven home-remedy narratives",
    "acceptance_description":"A 1 July Data-Check review documented public TikTok videos in Lingala and Swahili, posted from 17 May and again on 13 June, promoting unproven plant, tobacco or cannabis mixtures as Ebola prevention or treatment; these are misinformation claims, not medical advice. Independent IFRC community feedback published 18 June also reported social-media claims that herbal remedies could prevent Ebola. Both sources describe these claims as contributing to distrust and resistance to timely referral, but do not measure how many people acted on them.",
    "direction":"n/a",
    "confidence":"med"
  },
  {
    "source":["Radio Okapi"],
    "source_history":[
      {"agent":"social","source":"Radio Okapi (local radio report of social-media rumours)","source_type":"social_media","url":"https://www.radiookapi.net/2026/07/08/actualite/societe/des-rumeurs-sur-ebola-affectent-lactivite-des-bouchers-bunia","date_published":"2026-07-08","date_accessed":"2026-08-11","language":"fr"}
    ],
    "geography":["Bunia","Ituri","Democratic Republic of the Congo"],
    "starting_date":null,
    "end_date":null,
    "topic":"food-safety misinformation",
    "acceptance_description":"Radio Okapi reported on 8 July that public social-media messages falsely claimed beef carried Ebola. Bunia butchers said residents were avoiding butcher shops; veterinary authorities said there was no scientific basis for the claim concerning meat from controlled slaughterhouses. This is a local misinformation signal about risk perception, not evidence of food-borne Ebola transmission.",
    "direction":"n/a",
    "confidence":"med"
  },
  {
    "source":["Radio Okapi"],
    "source_history":[
      {"agent":"social","source":"Radio Okapi (local radio report of social-media rumours)","source_type":"social_media","url":"https://www.radiookapi.net/2026/06/16/actualite/societe/ebola-en-ituri-des-acteurs-socio-politiques-sensibilisent-la-population","date_published":"2026-06-16","date_accessed":"2026-08-11","language":"fr"}
    ],
    "geography":["Djugu","Iga-Barrière","Lopa","Mabanga","Mongbwalu","Pluto","Ituri","Democratic Republic of the Congo"],
    "starting_date":null,
    "end_date":null,
    "topic":"Ebola-related xenophobia",
    "acceptance_description":"Radio Okapi reported on 16 June that Djugu civil-society and political actors had documented social-media messages falsely blaming people from North and South Kivu for Ebola. They said some local residents were targeting migrant young people working in small trades in several Djugu localities. This is a reported stigma and social-cohesion risk, not evidence that the targeted people introduced infection.",
    "direction":"n/a",
    "confidence":"med"
  }
]
