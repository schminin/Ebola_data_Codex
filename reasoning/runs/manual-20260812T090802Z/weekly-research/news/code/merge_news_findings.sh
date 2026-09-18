#!/usr/bin/env bash
set -euo pipefail

research_root=/work/data/web_research
accessed=2026-08-12
ap7='{"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/ebola-congo-unpaid-workers-strikes-c676ddd7dadf8517426962d6cf855efd","date_published":"2026-08-07","date_accessed":"2026-08-12","language":"en"}'
ap11='{"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/congo-ebola-outbreak-2316ac0838e4383ea443584adc267136","date_published":"2026-08-11","date_accessed":"2026-08-12","language":"en"}'
ap10='{"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/congo-ebola-outbreak-who-health-virus-c4f179c021836ee2c9319e660010452a","date_published":"2026-08-10","date_accessed":"2026-08-12","language":"en"}'
ap6='{"agent":"news","source":"AP","source_type":"news_outlet","url":"https://apnews.com/article/congo-ebola-outbreak-ituri-tedros-tshisekedi-kinshasa-555dadc59c3a976974bb0e492c8ad524","date_published":"2026-08-06","date_accessed":"2026-08-12","language":"en"}'
lemonde='{"agent":"news","source":"Le Monde","source_type":"news_outlet","url":"https://www.lemonde.fr/en/le-monde-africa/article/2026/08/06/as-ebola-spreads-in-drc-declining-international-aid-exposes-the-vulnerable_6756213_124.html","date_published":"2026-08-06","date_accessed":"2026-08-12","language":"en"}'
elpais='{"agent":"news","source":"El País","source_type":"news_outlet","url":"https://elpais.com/planeta-futuro/2026-08-10/vivir-morir-y-sobrevivir-a-la-epidemia-de-ebola-de-crecimiento-mas-rapido-jamas-registrado-de-la-historia.html","date_published":"2026-08-10","date_accessed":"2026-08-12","language":"es"}'

atomic_jq() {
  local file=$1
  shift
  local scratch="$research_root/.${file}.$$.tmp"
  jq "$@" "$research_root/$file" > "$scratch"
  mv "$scratch" "$research_root/$file"
}

atomic_jq acceptance_summary.json \
  --argjson ap7 "$ap7" --argjson ap10 "$ap10" --argjson ap11 "$ap11" --argjson elpais "$elpais" '
  def attach($s):
    if (.source | index($s.source)) then . else .source += [$s.source] end |
    if (.source_history | map(.url) | index($s.url)) then . else .source_history += [$s] end;
  map(if .topic == "treatment-centre avoidance and late presentation" then
        (attach($ap7) | attach($ap10) | attach($ap11) | attach($elpais) |
         if (.geography | index("Kigonze")) then . else .geography += ["Kigonze"] end |
         .acceptance_description += " More recent reporting strengthens the late-presentation signal. AP (7 August 2026) reported rumours that health workers profit from the outbreak or hospitals withhold care, and said misinformation has made early care-seeking and contact tracing harder; AP (10 and 11 August) again reported people, including some pregnant women, avoiding health centres and said late or absent symptom reporting remains a problem. El País (10 August, reporting from Kigonze displacement camp in Bunia) reported mobile-clinic staff saying many people declined referral to specialised centres, and described a displaced resident who feared hospital care and instead obtained medicine at a pharmacy. These reports do not quantify refusal or late-presentation rates.")
      elif .topic == "refusal of barrier measures; local-leader engagement as proposed remedy" then
        (attach($ap7) |
         .acceptance_description += " AP (7 August 2026) adds an Ituri response-worker account that some communities continue to resist regular handwashing and other basic prevention measures; the same worker said awareness work can lead to threats or assault. AP did not quantify the resistance.")
      else . end)'

atomic_jq effectiveness_summary.json \
  --argjson ap7 "$ap7" --argjson ap10 "$ap10" --argjson ap6 "$ap6" --argjson elpais "$elpais" '
  def attach($s):
    if (.source | index($s.source)) then . else .source += [$s.source] end |
    if (.source_history | map(.url) | index($s.url)) then . else .source_history += [$s] end;
  map(if .topic == "treatment-centre service disruption from response-worker strikes" then
        (attach($ap7) |
         .effectiveness_description += " AP (7 August 2026) adds that hundreds of response workers continued reporting for duty despite unpaid wages, but says strikes and workers walking off the job had disrupted care. It reports the response operations manager saying a mobile-money payment process was under way and arrears were expected to be cleared; AP did not independently verify that resolution.")
      elif .topic == "contact tracing coverage" then
        (attach($ap10) | attach($ap6) | attach($elpais) |
         .effectiveness_description += " El País (10 August 2026) reports contact follow-up at 75 percent nationally and 59 percent in Ituri, both below the 95 percent target it cites, and says MSF reported that nine in ten patients admitted to its Bunia treatment centre were not previously on contact lists. The article does not state an as-of date for these three indicators, and its measures are not directly reconciled with the other coverage metrics above.")
      else . end)'

atomic_jq other_findings_summary.json \
  --argjson ap10 "$ap10" --argjson ap6 "$ap6" --argjson lemonde "$lemonde" --argjson elpais "$elpais" '
  def attach($s):
    if (.source | index($s.source)) then . else .source += [$s.source] end |
    if (.source_history | map(.url) | index($s.url)) then . else .source_history += [$s] end;
  map(if .topic == "revision of the outbreak\u0027s start date to February 2026" then attach($ap10)
      elif .topic == "response funding pledges and appeals as reported" then attach($ap6)
      elif .topic == "reported decline in US aid to DR Congo" then
        (attach($lemonde) |
         .finding_description += " Le Monde (6 August 2026) reports that the aid cuts forced organisations to scale back and quotes a Kinshasa-based humanitarian official saying community disease-surveillance projects had been halted in 2025 and that stronger funding could have enabled a faster response; the article does not independently establish that counterfactual.")
      elif .topic == "reporting discrepancy: contact-tracing coverage" then
        (attach($elpais) |
         .finding_description += " El País (10 August 2026) introduces further unreconciled indicators: it reports 75 percent follow-up nationally and 59 percent in Ituri, while attributing to MSF a finding that nine in ten admissions at its Bunia treatment centre were not on prior contact lists. The article gives no as-of date for these measures and does not reconcile their different denominators with the earlier figures. Flagged as an additional coverage-measure discrepancy, not as a resolved estimate.")
      else . end)'

atomic_jq screened_sources.json \
  --argjson ap7 "$ap7" --argjson ap11 "$ap11" --argjson ap10 "$ap10" --argjson ap6 "$ap6" --argjson lemonde "$lemonde" --argjson elpais "$elpais" '
  def screening($s): {agent: $s.agent, source_type: $s.source_type, source: $s.source, url: $s.url, date_published: $s.date_published, date_accessed: $s.date_accessed};
  . as $old | reduce [$ap7, $ap11, $ap10, $ap6, $lemonde, $elpais][] as $s
    (. ; if any(.[]; .url == $s.url) then . else . + [screening($s)] end)'
