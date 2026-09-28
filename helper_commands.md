# run daily scheduler manually
sudo /usr/local/sbin/ebola-codex-nightly

# to watch it while it runs
sudo ls -lt /var/log/ebola-codex
sudo find /var/lib/ebola-codex/runs -maxdepth 2 -type f -print

# rerunning pipeline completely:

RUN_ID="manual-$(date -u +%Y%m%dT%H%M%SZ)"
RUN_STATE="/var/lib/ebola-codex/runs/$RUN_ID"
COLLECT_STATUS="$RUN_STATE/collect-status.json"

sudo install -d -m 0700 -o root -g root "$RUN_STATE"
printf '%s\n' "$RUN_ID" | sudo tee "$RUN_STATE/run-id" >/dev/null
sudo chmod 0600 "$RUN_STATE/run-id"

sudo /opt/pipeline/collect-data.sh "$RUN_ID" "$COLLECT_STATUS"

sudo /opt/pipeline/orchestrate.py weekly-research "$RUN_ID" 2>&1 | tee "/tmp/${RUN_ID}-research.log"
sudo /opt/pipeline/orchestrate.py report-summaries "$RUN_ID" 2>&1 | tee "/tmp/${RUN_ID}-report-summaries.log"
sudo /opt/pipeline/orchestrate.py mobility-summary "$RUN_ID" 2>&1 | tee "/tmp/${RUN_ID}-mobility-summary.log"
sudo /opt/pipeline/orchestrate.py weekly-research-flexible "$RUN_ID" 2>&1 | tee "/tmp/${RUN_ID}-research-flexible.log"
sudo /opt/pipeline/orchestrate.py forecasts "$RUN_ID" 2>&1 | tee "/tmp/${RUN_ID}-forecasts.log"

sudo /opt/pipeline/orchestrate.py summarize-run "$RUN_ID" \
  --workflow-log /home/iru-mls/Desktop/agent_workflow_log.txt



# checking status of current go

# counting how many biorisk flags were raised by a model. 


# pull from repo
sudo env \
  GIT_SSH_COMMAND="ssh -i /opt/pipeline/deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new" \
  git -C /opt/Ebola_data_Codex pull --ff-only origin main

# investigating one run

## find out run id
sudo find /opt/pipeline/failed-runs -mindepth 1 -maxdepth 1 -type d -newermt '2026-08-12 09:00 UTC' -printf '%TY-%Tm-%Td %TH:%TM %p\n' | sort

## print error message/log
D=/opt/pipeline/failed-runs/20260812T092718Z-offline-435261
sudo python3 - "$D" <<'PY'
import json, sys
from pathlib import Path

root = Path(sys.argv[1])
print("files:")
for p in sorted(root.rglob("*")):
    if p.is_file():
        print(" ", p.relative_to(root))

def scan(path):
    print(f"\n== {path.relative_to(root)} ==")
    with path.open(encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f, 1):
            try:
                obj = json.loads(line)
            except Exception:
                continue
            text = json.dumps(obj, ensure_ascii=False)
            if any(s in text.lower() for s in [
                "turn.failed", '"type": "error"', '"type": "error"',
                "flagged", "capacity", "timeout", "websocket",
                "service unavailable", "rate limit", "failed", "error"
            ]):
                print(f"line {i}: {text[:3000]}")

for name in ["events.jsonl"]:
    p = root / name
    if p.exists():
        scan(p)

for p in sorted((root / "session").rglob("*.jsonl")) if (root / "session").exists() else []:
    scan(p)
PY


# reauthenticate to slots
First, check what needs reauth:

bash
```
sudo /opt/pipeline/check-auth.sh
sudo tail -20 /var/log/ebola-codex/auth-check.log
```


For an online slot failure, reauthenticate that exact slot:

bash
```
sudo /opt/pipeline/check-auth.sh NN
```

Replace NN with 01 through 07. If all online slots need refresh:

bash
```
for slot in 01 02 03 04 05 06 07; do
  /opt/pipeline/login-auth-slot.sh "$slot"
done
```


The docs are explicit: each slot must get its own fresh browser login; do not copy one auth.json into other slots. See lines 263-268 (line 263) and the 401 note at line 6510 (line 6510).

For the offline stream, rerun the browser login and install the refreshed auth.json into /opt/codex-home:

bash
```
AUTH_BOOTSTRAP="$(mktemp -d)"
chmod 0700 "$AUTH_BOOTSTRAP"
cat > "$AUTH_BOOTSTRAP/config.toml" <<'EOF'
cli_auth_credentials_store = "file"
EOF

CODEX_HOME="$AUTH_BOOTSTRAP" /usr/local/bin/codex login
CODEX_HOME="$AUTH_BOOTSTRAP" /usr/local/bin/codex login status

sudo install -m 0600 -o codexagent -g codexagent \
  "$AUTH_BOOTSTRAP/auth.json" /opt/codex-home/auth.json

rm -rf "$AUTH_BOOTSTRAP"
```


Then rerun:
bash
```
sudo /opt/pipeline/check-auth.sh
```