import json
import os
from pathlib import Path

target = Path('/work/data/pharma-summaries/pharma_summary.json')
data = json.loads(target.read_text(encoding='utf-8'))
data[67]['location'] = 'Tshopo Province (Makiso-Kisangani, Kabondo, Mangobo and Bafwasende health zones); Bas-Uele Province (Buta health zone); and Ituri Province (Gombe health zone; Bunia vaccination preparation)'
temp = target.with_name(target.name + '.tmp-' + str(os.getpid()))
temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
os.replace(temp, target)
