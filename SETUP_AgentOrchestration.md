# Setup — local cron-driven Codex agent pipeline

Step-by-step instructions for running the supplied Ebola collection, summary,
and forecast workflow entirely on one Ubuntu/Debian laptop. A local cron trigger
starts the workflow at 00:12 UTC.

The implementation uses two Codex execution profiles, and **both profiles run
in disposable Docker containers**:

- **offline:** repository data only; the container can reach OpenAI for the
  Codex model call, while commands launched by the agent are denied network
  access by the root-enforced Codex permission profile;
- **online:** a disposable Docker container with internet-enabled agent commands
  and a fresh Python virtual environment.

Every agent receives a repository-shaped task workspace so the supplied paths
(`data/...`, `forecasts/...`, and `reasoning/...`) continue to work. Small mutable
state is copied into that workspace, while large immutable inputs are exposed as
**selective read-only bind mounts** from one frozen Git checkout. The repository
root itself is never mounted: each task receives only the specific files or
subdirectories permitted by its data setting and prompt contract. Personal home
directories, Git credentials, the Docker socket, and long-lived Codex credentials
remain absent from every agent container.

Directory layout created by this guide:

```text
/opt/Ebola_data_Codex          # Git checkout
/opt/pipeline                  # collectors, runners, staging helpers, orchestrator
/opt/pipeline/agents           # supplied agent prompt files
/opt/pipeline/failed-runs      # local-only audit data from failed tasks
/opt/pipeline/collector-venv   # deterministic collector environment
/opt/codex-home                # one serialized host-side offline credential stream
/opt/codex-auth/slot-01..06    # Full forecast auth capacity; currently uses 01..04
/opt/codex-auth/slot-07        # official NoLimitsAll forecast stream
/opt/pip-cache/slot-01..07     # isolated online-container pip caches
/var/lib/ebola-codex           # local run state and retry markers
/var/log/ebola-codex           # local cron and phase logs
/usr/local/lib/codex-cli       # root-owned standalone Codex release files
/usr/local/bin/codex           # system-wide Codex executable
/opt/pipeline/codex-requirements/offline.toml # root-owned offline policy; mounted only into offline containers
/etc/cron.d/ebola-codex        # local schedule
```

## 1. Prerequisites

```bash
# Docker for every agent job; Python for safe staging and deterministic
# collectors; cron for the local schedule; Bubblewrap for the host-side
# credential refresh check; Poppler for PDF extraction; and normal Git/SSH tools.
sudo apt-get update && sudo apt-get install -y \
  docker.io git openssh-client curl ca-certificates tar jq python3 python3-venv \
  bubblewrap poppler-utils ripgrep util-linux cron
sudo systemctl enable --now docker cron

# Install the standalone native Codex CLI system-wide. Node.js, npm, and the
# NodeSource repository are not required.
sudo install -d -m 0755 -o root -g root /usr/local/lib/codex-cli
CODEX_INSTALLER="$(mktemp)"
curl -fsSL https://chatgpt.com/codex/install.sh -o "$CODEX_INSTALLER"
sudo env \
  CODEX_NON_INTERACTIVE=1 \
  CODEX_INSTALL_DIR=/usr/local/bin \
  CODEX_HOME=/usr/local/lib/codex-cli \
  sh "$CODEX_INSTALLER"
rm -f "$CODEX_INSTALLER"
sudo chown -R root:root /usr/local/lib/codex-cli
sudo chmod -R u=rwX,go=rX /usr/local/lib/codex-cli

# Managed permission-profile enforcement requires Codex CLI 0.138.0 or newer.
CODEX_VERSION="$(/usr/local/bin/codex --version | awk '{print $NF}')"
dpkg --compare-versions "$CODEX_VERSION" ge 0.138.0 || {
  echo "Codex CLI 0.138.0+ is required; found $CODEX_VERSION" >&2
  exit 1
}
/usr/local/bin/codex --version
```

The installer-only `CODEX_HOME=/usr/local/lib/codex-cli` above is not a runtime
credential directory.

Clone `Ebola_data_Codex` to the required local location. This runs as root over
SSH, so root needs a key that can read the repository. If root has no GitHub key,
either create the Section 7c deploy key first and clone with it, or clone over
HTTPS and set the SSH remote afterwards:

```bash
sudo git clone \
  git@github.com:schminin/Ebola_data_Codex.git \
  /opt/Ebola_data_Codex

# Alternative, if root has no GitHub SSH key yet: create the deploy key from
# Section 7c, register it, then clone with it explicitly.
# sudo install -d -m 0755 -o root -g root /opt/pipeline
# sudo ssh-keygen -t ed25519 -N "" -f /opt/pipeline/deploy_key
# sudo chmod 0600 /opt/pipeline/deploy_key
# sudo cat /opt/pipeline/deploy_key.pub   # add under Deploy keys, allow write
# sudo env GIT_SSH_COMMAND="ssh -i /opt/pipeline/deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new" \
#   git clone git@github.com:schminin/Ebola_data_Codex.git /opt/Ebola_data_Codex
```

Verify that the pipeline's own credential works before enabling the schedule:

```bash
sudo env \
  GIT_SSH_COMMAND="ssh -i /opt/pipeline/deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new" \
  git -C /opt/Ebola_data_Codex ls-remote origin main
```

### 1a. Ubuntu 24.04: load the host Bubblewrap AppArmor profile

The host credential brokers also use Codex's sandbox, before starting any Docker
container. On Ubuntu 24.04, installing `bubblewrap` alone may leave its AppArmor
profile unavailable. With `kernel.apparmor_restrict_unprivileged_userns=1`, this
can make even the broker's trivial `Reply with the single word OK.` request fail
while Codex loads instructions:

```text
failed to load AGENTS.md instructions for environment `local`
bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted
```

Load Ubuntu's packaged `bwrap-userns-restrict` profile as recommended by the
[official OpenAI sandbox documentation](https://learn.chatgpt.com/docs/sandboxing#prerequisites).
It allows `/usr/bin/bwrap` to create its sandbox and use the required namespace
capabilities, then restricts capabilities in the programs it launches. The host's
global user-namespace restriction stays enabled. This applies to both credential
brokers; Docker's `--security-opt apparmor=unconfined` affects only the later
container and cannot fix this host-side failure.

Run this once on the Ubuntu host, including when repairing an existing setup:

```bash
sudo bash <<'EOF_APPARMOR'
set -euo pipefail
apt-get update
apt-get install -y bubblewrap apparmor-profiles apparmor-utils

profile_source=/usr/share/apparmor/extra-profiles/bwrap-userns-restrict
profile_path=/etc/apparmor.d/bwrap-userns-restrict
if [ ! -e "$profile_path" ]; then
  if [ ! -r "$profile_source" ]; then
    echo "Ubuntu's bwrap-userns-restrict profile is missing; check the installed apparmor-profiles package." >&2
    exit 1
  fi
  install -o root -g root -m 0644 "$profile_source" "$profile_path"
fi
apparmor_parser -r "$profile_path"
grep -E '^(bwrap|unpriv_bwrap) ' /sys/kernel/security/apparmor/profiles
sysctl kernel.apparmor_restrict_unprivileged_userns
EOF_APPARMOR
```

Expected output includes `bwrap (enforce)`, `unpriv_bwrap (enforce)`, and
`kernel.apparmor_restrict_unprivileged_userns = 1`. Loading the profile takes
effect immediately for new processes, and placing it in `/etc/apparmor.d` makes
it available on subsequent boots. An existing profile file is preserved and
reloaded. No reboot or Docker image rebuild is needed for this host repair.

After the `codexagent` account and credential brokers exist, run both checks in
Section 8b. For an existing failed installation, then follow Section 10d.1 to
resume the nightly run. Keep the broker's `token_refresh` filesystem and network
restrictions from Section 4b enabled.

## 2. Dedicated user, repository-read group, and shared directories

Agent tasks do not run directly on the host. Both offline and online agents run
as the unprivileged `appuser` account (UID 10001) inside disposable Docker
containers. The host account `codexagent` is retained only to own and refresh
the file-backed ChatGPT credentials; it does not receive task workspaces.

Selective bind mounts preserve the checkout's Unix ownership and mode bits. A
dedicated host group, `codexrepo`, therefore receives read/traverse permission on
the checkout. The container process is given that supplementary GID at launch,
while the host `codexagent` account is deliberately **not** added to the group.
This lets UID 10001 read selected mounts inside Docker without making the
checkout readable to the credential account.

```bash
if id codexagent >/dev/null 2>&1; then
  [ "$(id -u codexagent)" -eq 10001 ] || {
    echo "codexagent exists with the wrong UID" >&2
    exit 1
  }
else
  sudo useradd --uid 10001 --create-home --shell /usr/sbin/nologin codexagent
fi

if ! getent group codexrepo >/dev/null; then
  sudo groupadd --system codexrepo
fi
REPO_READ_GID="$(getent group codexrepo | cut -d: -f3)"
[ -n "$REPO_READ_GID" ] || { echo "could not resolve codexrepo GID" >&2; exit 1; }

sudo install -d -m 0755 -o root       -g root       /opt/pipeline /opt/pipeline/agents
sudo install -d -m 0700 -o root       -g root       /opt/pipeline/failed-runs
sudo install -d -m 0700 -o codexagent -g codexagent /opt/codex-home
sudo install -d -m 0700 -o codexagent -g codexagent /opt/codex-auth
for slot in 01 02 03 04 05 06 07; do
  sudo install -d -m 0700 -o codexagent -g codexagent "/opt/codex-auth/slot-$slot"
done
sudo install -d -m 0755 -o root       -g root       /opt/pip-cache
for slot in 01 02 03 04 05 06 07; do
  sudo install -d -m 0755 -o codexagent -g codexagent "/opt/pip-cache/slot-$slot"
done
sudo install -d -m 0755 -o root       -g root       /opt/pipeline/codex-requirements
sudo install -d -m 0700 -o root       -g root       /var/lib/ebola-codex
sudo install -d -m 0750 -o root       -g adm        /var/log/ebola-codex

# Root keeps write ownership. codexrepo gets read/traverse access only; other
# users get no access. Setgid directories preserve the group on future Git files.
sudo chown -R root:codexrepo /opt/Ebola_data_Codex
sudo chmod -R o-rwx /opt/Ebola_data_Codex
sudo find /opt/Ebola_data_Codex -type d -exec chmod g+rx,g+s,o-rwx {} +
sudo find /opt/Ebola_data_Codex -type f -exec chmod g+r,o-rwx {} +
sudo git -C /opt/Ebola_data_Codex config core.sharedRepository group

# The credential account must remain outside the repository-read group.
if id -nG codexagent | tr ' ' '\n' | grep -qx codexrepo; then
  echo "codexagent must not be a member of codexrepo" >&2
  exit 1
fi
```

Confirm the identities and permissions before continuing:

```bash
id codexagent
getent group codexrepo
sudo -u codexagent test ! -r /opt/Ebola_data_Codex/README.md
```

## 3. Browser authentication: one offline stream and seven online slots

Do not use `--device-auth`; the workspace has disabled that flow. The normal
browser login on the Ubuntu laptop is sufficient. The persistent login streams
store refresh tokens on the host only. Task containers receive a freshly written,
task-local `auth.json` containing the current access token, ID token, account id,
and an empty `refresh_token`; the real refresh token never enters a container.

### 3a. Serialized offline credential stream

Create the file-backed login used by the host-side credential broker for
offline report and repository-only forecast containers. The resulting persistent
`auth.json` remains on the host and is never mounted into an agent container:

```bash
AUTH_BOOTSTRAP="$(mktemp -d)"
chmod 0700 "$AUTH_BOOTSTRAP"
cat > "$AUTH_BOOTSTRAP/config.toml" <<'EOF'
cli_auth_credentials_store = "file"
EOF

CODEX_HOME="$AUTH_BOOTSTRAP" /usr/local/bin/codex login
CODEX_HOME="$AUTH_BOOTSTRAP" /usr/local/bin/codex login status

sudo install -m 0600 -o codexagent -g codexagent \
  "$AUTH_BOOTSTRAP/auth.json" /opt/codex-home/auth.json
# Install the store setting now as well. Section 4b replaces this file with the
# full offline configuration, which repeats the same setting; installing it here
# keeps /opt/codex-home usable by the verification commands below.
sudo install -m 0600 -o codexagent -g codexagent \
  "$AUTH_BOOTSTRAP/config.toml" /opt/codex-home/config.toml
rm -rf "$AUTH_BOOTSTRAP"
```

### 3b. Independent online authentication streams

A Python virtual environment does not isolate Codex authentication. Separate
Docker containers isolate files and processes, but concurrent browser-authenticated
jobs also need **distinct login caches**. Slots `01`–`06` provide Full forecast
capacity; the four scheduled Full tasks currently use slots `01`–`04`. Slot `07`
is reserved for the official NoLimitsAll forecast task, which runs inside the
forecast phase with its own `no-limits` data setting.

Save as `/opt/pipeline/login-auth-slot.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

[ "$#" -eq 1 ] || { echo "usage: $0 SLOT" >&2; exit 2; }
SLOT="$1"
case "$SLOT" in
  01|02|03|04|05|06|07) ;;
  *) echo "SLOT must be 01..07" >&2; exit 2 ;;
esac

TMP="$(mktemp -d)"
trap 'rm -rf -- "$TMP"' EXIT
chmod 0700 "$TMP"
cat > "$TMP/config.toml" <<'EOF'
cli_auth_credentials_store = "file"
approval_policy = "never"
default_permissions = "token_refresh"
web_search = "disabled"
allow_login_shell = false

[history]
persistence = "none"

[features]
memories = false
multi_agent = false

[shell_environment_policy]
inherit = "none"
set = { PATH = "/usr/local/bin:/usr/bin:/bin", LANG = "C.UTF-8", LC_ALL = "C.UTF-8", TZ = "UTC" }

[permissions.token_refresh]
description = "Refresh a persistent Codex login without reading credentials or project data from agent commands."

[permissions.token_refresh.filesystem]
":root" = "deny"
":minimal" = "read"
"/opt/codex-home" = "deny"
"/opt/codex-auth" = "deny"
"/opt/Ebola_data_Codex" = "deny"
"/opt/pipeline" = "deny"
"/home/codexagent" = "deny"

[permissions.token_refresh.filesystem.":workspace_roots"]
"." = "read"

[permissions.token_refresh.network]
enabled = false
EOF

CODEX_HOME="$TMP" /usr/local/bin/codex login
CODEX_HOME="$TMP" /usr/local/bin/codex login status
jq -e '.auth_mode == "chatgpt" and (.tokens.refresh_token | type == "string" and length > 0)' \
  "$TMP/auth.json" >/dev/null

sudo install -d -m 0700 -o codexagent -g codexagent "/opt/codex-auth/slot-$SLOT"
sudo install -m 0600 -o codexagent -g codexagent \
  "$TMP/auth.json" "/opt/codex-auth/slot-$SLOT/auth.json"
# The slot directory is a runtime CODEX_HOME, not just a file drop. Carry the
# file-backed credential store forward, otherwise the broker's refresh may target
# a different store and the token brokers cannot read a refreshed auth.json --
# codexagent is a nologin account with no desktop keyring available.
sudo install -m 0600 -o codexagent -g codexagent \
  "$TMP/config.toml" "/opt/codex-auth/slot-$SLOT/config.toml"
echo "installed independent Codex auth stream slot-$SLOT"
```

```bash
sudo chown root:root /opt/pipeline/login-auth-slot.sh
sudo chmod 0755 /opt/pipeline/login-auth-slot.sh
sudo bash -n /opt/pipeline/login-auth-slot.sh

# Complete seven separate normal browser logins. Reusing the same ChatGPT
# account is possible, but each command must create a fresh auth.json; do not
# copy one auth.json into several slots.
for slot in 01 02 03 04 05 06 07; do
  /opt/pipeline/login-auth-slot.sh "$slot"
done
```

Verify every stream without displaying any token:

```bash
sudo -u codexagent env -i \
  HOME=/home/codexagent CODEX_HOME=/opt/codex-home \
  PATH=/usr/local/bin:/usr/bin:/bin \
  /usr/local/bin/codex login status

for slot in 01 02 03 04 05 06 07; do
  sudo -u codexagent env -i \
    HOME=/home/codexagent CODEX_HOME="/opt/codex-auth/slot-$slot" \
    PATH=/usr/local/bin:/usr/bin:/bin \
    /usr/local/bin/codex login status
done

# Every runtime credential home must declare the file-backed store, or a refresh
# can land somewhere the brokers do not read.
sudo grep -q 'cli_auth_credentials_store = "file"' /opt/codex-home/config.toml
for slot in 01 02 03 04 05 06 07; do
  sudo grep -q 'cli_auth_credentials_store = "file"' \
    "/opt/codex-auth/slot-$slot/config.toml"
done

# Confirm that the refresh-token hashes are distinct. Only hashes are printed.
for slot in 01 02 03 04 05 06 07; do
  sudo jq -r '.tokens.refresh_token' "/opt/codex-auth/slot-$slot/auth.json" \
    | sha256sum | awk -v slot="$slot" '{print slot, $1}'
done

UNIQUE_REFRESH_TOKENS="$(
  for slot in 01 02 03 04 05 06 07; do
    sudo jq -r '.tokens.refresh_token' "/opt/codex-auth/slot-$slot/auth.json"       | sha256sum | awk '{print $1}'
  done | sort -u | wc -l
)"
[ "$UNIQUE_REFRESH_TOKENS" -eq 7 ] || {
  echo "the seven slots do not contain seven independent refresh tokens" >&2
  exit 1
}
```

Each `auth.json` is used by only one serialized slot. Separate login caches avoid
refresh-token rotation collisions between the four Full jobs, but they do not
bypass account- or workspace-level concurrency and usage limits. A four-way live
test remains mandatory.

## 4. Root-enforced offline permissions, small-state staging, and selective mounts

The supplied agents use repository-relative paths such as `data/raw/`,
`data/npi-summaries/`, `forecasts/numbers/`, and `reasoning/`. Each task therefore
receives a repository-shaped `/work`, but `/work` is assembled from two distinct
sources:

- a small task-local seed containing mutable JSON state, output directories, run
  metadata, and mount-point placeholders;
- selected immutable repository files or directories bind-mounted read-only at
  their original relative paths.

The root-owned policy permits writes only in the output families used by the
agents. The runner declares narrower task-specific writable paths, validates all
read-only mount sources and targets, and exports only changed files beneath those
writable paths.

### 4a. Root-enforced offline permission policy

Run this (it creates `/opt/pipeline/codex-requirements/offline.toml`). The
offline runner bind-mounts this root-owned host source read-only at
`/etc/codex/requirements.toml` **inside each offline container only**. Do not
place this file at `/etc/codex/requirements.toml` on the host: that path is a
system-wide Codex requirements layer and would restrict interactive host
sessions too. The container has ordinary network access so the Codex client can
reach OpenAI, but the profile creates a network-isolated sandbox for every
model-launched command.

```bash
sudo tee /opt/pipeline/codex-requirements/offline.toml >/dev/null <<'EOF'
allowed_approval_policies = ["never"]
allowed_web_search_modes = []
default_permissions = "pipeline_offline"
allow_managed_hooks_only = true
allow_appshots = false
allow_remote_control = false

[allowed_permission_profiles]
pipeline_offline = true
pipeline_offline_forecast = true
pipeline_offline_mobility = true

[permissions.pipeline_offline]
description = "Read one staged Ebola report-summary bundle; write only summary output families; no command network."

[permissions.pipeline_offline.filesystem]
":root" = "deny"
":minimal" = "read"

# Defense in depth for the container. The host-side token broker uses its own
# `token_refresh` profile in its private CODEX_HOME configuration.
"/opt/codex-home" = "deny"
"/opt/codex-auth" = "deny"
"/opt/Ebola_data_Codex" = "deny"
"/opt/pipeline" = "deny"
"/home/codexagent" = "deny"
# Do not deny the whole CODEX_HOME tree: Codex creates helper dispatch paths
# below it while launching sandboxed shell commands. Deny the sensitive files
# and transcript directories instead.
"/home/appuser/.codex/auth.json" = "deny"
"/home/appuser/.codex/config.toml" = "deny"
"/home/appuser/.codex/sessions" = "deny"
"/home/appuser/.codex/history.jsonl" = "deny"
"/home/appuser/.codex/log" = "deny"
"/home/appuser/.codex/logs" = "deny"
"/run-output" = "deny"
"/run/secrets" = "deny"

[permissions.pipeline_offline.filesystem.":workspace_roots"]
"." = "read"
"data/npi-summaries" = "write"
"data/pharma-summaries" = "write"
"data/spread-summaries" = "write"
"data/context-summaries" = "write"
"data/web_research" = "write"
"forecasts" = "write"
"reasoning" = "write"
"tmp" = "write"
".codex" = "deny"
".git" = "deny"
"AGENTS.md" = "deny"

[permissions.pipeline_offline.network]
enabled = false

[permissions.pipeline_offline_forecast]
description = "Read staged Ebola forecast inputs; write only forecast and reasoning outputs; no command network."

[permissions.pipeline_offline_forecast.filesystem]
":root" = "deny"
":minimal" = "read"

# Defense in depth for the container. The host-side token broker uses its own
# `token_refresh` profile in its private CODEX_HOME configuration.
"/opt/codex-home" = "deny"
"/opt/codex-auth" = "deny"
"/opt/Ebola_data_Codex" = "deny"
"/opt/pipeline" = "deny"
"/home/codexagent" = "deny"
"/home/appuser/.codex/auth.json" = "deny"
"/home/appuser/.codex/config.toml" = "deny"
"/home/appuser/.codex/sessions" = "deny"
"/home/appuser/.codex/history.jsonl" = "deny"
"/home/appuser/.codex/log" = "deny"
"/home/appuser/.codex/logs" = "deny"
"/run-output" = "deny"
"/run/secrets" = "deny"

[permissions.pipeline_offline_forecast.filesystem.":workspace_roots"]
"." = "read"
"forecasts" = "write"
"reasoning" = "write"
"tmp" = "write"
".codex" = "deny"
".git" = "deny"
"AGENTS.md" = "deny"

[permissions.pipeline_offline_forecast.network]
enabled = false

[permissions.pipeline_offline_mobility]
description = "Read staged mobility inputs; update only the processed mobility README; no command network."

[permissions.pipeline_offline_mobility.filesystem]
":root" = "deny"
":minimal" = "read"

# Defense in depth for the container. The host-side token broker uses its own
# `token_refresh` profile in its private CODEX_HOME configuration.
"/opt/codex-home" = "deny"
"/opt/codex-auth" = "deny"
"/opt/Ebola_data_Codex" = "deny"
"/opt/pipeline" = "deny"
"/home/codexagent" = "deny"
"/home/appuser/.codex/auth.json" = "deny"
"/home/appuser/.codex/config.toml" = "deny"
"/home/appuser/.codex/sessions" = "deny"
"/home/appuser/.codex/history.jsonl" = "deny"
"/home/appuser/.codex/log" = "deny"
"/home/appuser/.codex/logs" = "deny"
"/run-output" = "deny"
"/run/secrets" = "deny"

[permissions.pipeline_offline_mobility.filesystem.":workspace_roots"]
"." = "read"
"data/processed" = "write"
"tmp" = "write"
".codex" = "deny"
".git" = "deny"
"AGENTS.md" = "deny"

[permissions.pipeline_offline_mobility.network]
enabled = false

[features]
apps = false
browser_use = false
browser_use_external = false
browser_use_full_cdp_access = false
computer_use = false
in_app_browser = false
memories = false
multi_agent = false
plugins = false
remote_plugin = false
skill_mcp_dependency_install = false

# Explicitly present and empty: no MCP server is available to offline jobs.
[mcp_servers]
EOF
sudo chown root:root /opt/pipeline/codex-requirements/offline.toml
sudo chmod 0644 /opt/pipeline/codex-requirements/offline.toml
```

Do not add `--sandbox` to the offline task invocation. Permission profiles and
the older `--sandbox workspace-write` configuration are alternative mechanisms.
The online profile does not mount this requirements file and continues to use
`--sandbox danger-full-access`. The container-side destination remains
`/etc/codex/requirements.toml`; only the host-side source has moved.

### 4a.1 One policy source per restricted container image

Keep container policies under `/opt/pipeline/codex-requirements/` and select the
source in the runner that launches the image. The file is authoritative only
after that runner bind-mounts it into the target container at
`/etc/codex/requirements.toml`; a file left in this host directory has no effect
on interactive host Codex sessions.

For another restricted image, create a separate root-owned policy file (for
example, `/opt/pipeline/codex-requirements/research.toml`) and use it only in
that image's runner:

```bash
POLICY=/opt/pipeline/codex-requirements/research.toml

docker run --rm \
  --mount type=bind,src="$POLICY",dst=/etc/codex/requirements.toml,readonly \
  research-agent:latest
```

Do not share a policy merely because two images both run Codex: give each image
only the profiles, filesystem grants, network rules, feature restrictions, and
MCP allowlist it needs. Do not bind-mount any policy into an image that is meant
to use the normal Codex configuration. Never install a per-image policy at the
host path `/etc/codex/requirements.toml`.

### 4b. Offline host and container configuration

The persistent host credential directory is used only to refresh the offline
authentication stream. It retains no task transcript and exposes no project
data. Unlike the task templates below, this is host-side configuration, so it
defines its own narrow `token_refresh` profile rather than selecting a
container-only `pipeline_*` profile:

```bash
sudo tee /opt/codex-home/config.toml >/dev/null <<'EOF_CONFIG'
# Must match the store used by the Section 3a browser login, so that the offline
# broker refreshes and rereads the same file-backed auth.json.
cli_auth_credentials_store = "file"
approval_policy = "never"
default_permissions = "token_refresh"
web_search = "disabled"
allow_login_shell = false
hide_agent_reasoning = true

[history]
persistence = "none"

[features]
memories = false
multi_agent = false

[shell_environment_policy]
inherit = "none"
set = { PATH = "/usr/local/bin:/usr/bin:/bin", LANG = "C.UTF-8", LC_ALL = "C.UTF-8", TZ = "UTC" }

[permissions.token_refresh]
description = "Refresh a persistent Codex login without reading credentials or project data from agent commands."

[permissions.token_refresh.filesystem]
":root" = "deny"
":minimal" = "read"
"/opt/codex-home" = "deny"
"/opt/codex-auth" = "deny"
"/opt/Ebola_data_Codex" = "deny"
"/opt/pipeline" = "deny"
"/home/codexagent" = "deny"

[permissions.token_refresh.filesystem.":workspace_roots"]
"." = "read"

[permissions.token_refresh.network]
enabled = false
EOF_CONFIG
sudo chown codexagent:codexagent /opt/codex-home/config.toml
sudo chmod 0600 /opt/codex-home/config.toml
```

If upgrading an existing installation, apply the same private broker profile to
the already-created online credential slots without touching their `auth.json`
files:

```bash
for slot in 01 02 03 04 05 06 07; do
  sudo install -m 0600 -o codexagent -g codexagent \
    /opt/codex-home/config.toml \
    "/opt/codex-auth/slot-$slot/config.toml"
done
```

Each offline task receives a fresh, task-local `CODEX_HOME` containing this
root-owned template. It saves the maximum transcript material Codex exposes and
strips the access-token variables from model-launched command environments:

```bash
sudo tee /opt/pipeline/offline-config.toml >/dev/null <<'EOF_CONFIG'
approval_policy = "never"
default_permissions = "pipeline_offline"
model = "gpt-6-astra"
model_reasoning_effort = "high"
web_search = "disabled"
allow_login_shell = false
hide_agent_reasoning = false
show_raw_agent_reasoning = true

[history]
persistence = "save-all"

[features]
memories = false
multi_agent = false

[shell_environment_policy]
inherit = "none"
set = { PATH = "/usr/local/bin:/usr/bin:/bin", HOME = "/home/appuser", LANG = "C.UTF-8", LC_ALL = "C.UTF-8", TZ = "UTC", TMPDIR = "/work/tmp" }
EOF_CONFIG
sudo chown root:root /opt/pipeline/offline-config.toml
sudo chmod 0644 /opt/pipeline/offline-config.toml
```

Offline forecast tasks use a stricter profile. Their input summaries and data
are mounted read-only, so only `forecasts/`, `reasoning/`, and `tmp/` are
writable:

```bash
sudo tee /opt/pipeline/offline-forecast-config.toml >/dev/null <<'EOF_CONFIG'
approval_policy = "never"
default_permissions = "pipeline_offline_forecast"
model = "gpt-6-astra"
model_reasoning_effort = "high"
web_search = "disabled"
allow_login_shell = false
hide_agent_reasoning = false
show_raw_agent_reasoning = true

[history]
persistence = "save-all"

[features]
memories = false
multi_agent = false

[shell_environment_policy]
inherit = "none"
set = { PATH = "/usr/local/bin:/usr/bin:/bin", HOME = "/home/appuser", LANG = "C.UTF-8", LC_ALL = "C.UTF-8", TZ = "UTC", TMPDIR = "/work/tmp" }
EOF_CONFIG
sudo chown root:root /opt/pipeline/offline-forecast-config.toml
sudo chmod 0644 /opt/pipeline/offline-forecast-config.toml
```

The mobility-summary task has its own offline profile because it is the only
offline agent allowed to update the processed mobility README:

```bash
sudo tee /opt/pipeline/offline-mobility-config.toml >/dev/null <<'EOF_CONFIG'
approval_policy = "never"
default_permissions = "pipeline_offline_mobility"
model = "gpt-6-astra"
model_reasoning_effort = "high"
web_search = "disabled"
allow_login_shell = false
hide_agent_reasoning = false
show_raw_agent_reasoning = true

[history]
persistence = "save-all"

[features]
memories = false
multi_agent = false

[shell_environment_policy]
inherit = "none"
set = { PATH = "/usr/local/bin:/usr/bin:/bin", HOME = "/home/appuser", LANG = "C.UTF-8", LC_ALL = "C.UTF-8", TZ = "UTC", TMPDIR = "/work/tmp" }
EOF_CONFIG
sudo chown root:root /opt/pipeline/offline-mobility-config.toml
sudo chmod 0644 /opt/pipeline/offline-mobility-config.toml
```

These installed templates define the **primary** model only. The orchestrator
retries every failed agent task with the shared chain
`gpt-6-astra:high` -> `gpt-5.6-sol:high` -> `gpt-5.6-terra:high` ->
`gpt-5.6-luna:high` by overriding the task-local `model` fields at launch time;
the fallback chain is not maintained as separate static config files. When a
task completes on a fallback model, the task audit and nightly workflow summary
record that model change.

This document assumes the pipeline authenticates Codex with **ChatGPT sign-in**,
matching the rest of the setup.

Session and event logs can contain source material, generated commands, tool
outputs, URLs, and model-visible reasoning summaries. Keep the repository
private, do not expose `data/agent-runs/` publicly, and apply an explicit
retention policy if these artifacts contain sensitive material.

### 4c. Small-state staging and delta-export helper

Both runners still use the same root-run helper, but it now copies only the
small task seed—not the large forecast datasets or report corpus. It:

- accepts only regular non-executable files and ordinary directories;
- rejects symlinks, hard links, sockets, FIFOs, devices, `.git`, `.codex`, and
  `AGENTS.md`;
- copies mutable task state and metadata into a fresh repository-shaped
  workspace;
- makes only the task's declared output directories writable;
- ignores disposable `tmp/` contents;
- verifies that the seed and mount-point placeholders were not changed outside
  declared writable paths;
- exports only files that are new or changed beneath declared output paths;
- atomically promotes the validated delta into a fresh result directory.

Large immutable inputs are handled by the read-only mount helper in Section 4d
and therefore never pass through `stage.py`.

Save as `/opt/pipeline/stage.py`:

```python
#!/usr/bin/env python3
"""Stage repo-shaped Codex workspaces and publish only validated deltas."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import sys
import tempfile
from typing import Any, NoReturn

DENIED_COMPONENTS = {".git", ".codex"}
DENIED_NAMES = {"AGENTS.md"}
BUFFER_SIZE = 1024 * 1024


class StageError(RuntimeError):
    pass


def fail(message: str) -> NoReturn:
    raise StageError(message)


def normalize_rel(raw: str) -> Path:
    if not raw or "\\" in raw:
        fail(f"invalid relative path: {raw!r}")
    value = PurePosixPath(raw)
    if value.is_absolute() or any(part in {"", ".", ".."} for part in value.parts):
        fail(f"path must be a normalized relative POSIX path: {raw!r}")
    rel = Path(*value.parts)
    reject_name(rel)
    return rel


def reject_name(rel: Path) -> None:
    if any(part in DENIED_COMPONENTS for part in rel.parts):
        fail(f"refusing reserved path: {rel.as_posix()}")
    if rel.name in DENIED_NAMES:
        fail(f"refusing agent-configuration file: {rel.as_posix()}")


def is_within(rel: Path, prefixes: list[Path]) -> bool:
    return any(rel == prefix or prefix in rel.parents for prefix in prefixes)


def is_output_directory(rel: Path, prefixes: list[Path]) -> bool:
    """True for an allowed output directory or one of its parent directories."""
    return is_within(rel, prefixes) or any(rel in prefix.parents for prefix in prefixes)


def validate_regular(
    st: os.stat_result, rel: Path, *, allow_links: bool = False
) -> None:
    if not stat.S_ISREG(st.st_mode):
        fail(f"refusing non-regular file: {rel.as_posix()}")
    if stat.S_IMODE(st.st_mode) & 0o111:
        fail(f"refusing executable file: {rel.as_posix()}")
    # A multiply-linked file in agent output could share an inode with an
    # immutable input, so scanning a workspace always rejects it. Staging is
    # different: the host-side bundle is assembled with hardlinks into the
    # checkout so that large read-only trees are not duplicated, and
    # copy_regular always writes a fresh inode for the container regardless.
    if not allow_links and st.st_nlink != 1:
        fail(f"refusing multiply-linked file: {rel.as_posix()}")


def utc_from_ns(ns: int) -> str:
    value = dt.datetime.fromtimestamp(ns / 1_000_000_000, tz=dt.timezone.utc)
    return value.isoformat(timespec="microseconds").replace("+00:00", "Z")


def copy_regular(
    src: Path,
    dst: Path,
    rel: Path,
    file_mode: int,
    *,
    fsync: bool = True,
    allow_links: bool = False,
) -> dict[str, Any]:
    flags = os.O_RDONLY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW

    src_fd = os.open(src, flags)
    try:
        st = os.fstat(src_fd)
        validate_regular(st, rel, allow_links=allow_links)

        dst.parent.mkdir(parents=True, exist_ok=True)
        dst_flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        if hasattr(os, "O_NOFOLLOW"):
            dst_flags |= os.O_NOFOLLOW
        dst_fd = os.open(dst, dst_flags, file_mode)
        digest = hashlib.sha256()
        copied = 0
        try:
            while True:
                chunk = os.read(src_fd, BUFFER_SIZE)
                if not chunk:
                    break
                digest.update(chunk)
                view = memoryview(chunk)
                while view:
                    written = os.write(dst_fd, view)
                    view = view[written:]
                copied += len(chunk)
            # Durability is only meaningful for the promoted output. Staging
            # writes a disposable container workspace, and one fsync per file
            # roughly doubles the cost of a large input tree.
            if fsync:
                os.fsync(dst_fd)
        finally:
            os.close(dst_fd)

        if copied != st.st_size:
            fail(f"source changed while copying: {rel.as_posix()}")
        os.chmod(dst, file_mode, follow_symlinks=False)
        os.utime(dst, ns=(st.st_atime_ns, st.st_mtime_ns), follow_symlinks=False)
        return {
            "path": rel.as_posix(),
            "size": st.st_size,
            "mtime_ns": st.st_mtime_ns,
            "mtime_utc": utc_from_ns(st.st_mtime_ns),
            "sha256": digest.hexdigest(),
        }
    finally:
        os.close(src_fd)


def copy_tree(
    src: Path,
    dst: Path,
    *,
    dir_mode: int,
    file_mode: int,
    fsync: bool = True,
    allow_links: bool = False,
) -> tuple[list[dict[str, Any]], list[str]]:
    try:
        root_st = os.lstat(src)
    except FileNotFoundError as exc:
        raise StageError(f"source directory does not exist: {src}") from exc
    if stat.S_ISLNK(root_st.st_mode) or not stat.S_ISDIR(root_st.st_mode):
        fail(f"source must be a real directory: {src}")
    if dst.exists() or dst.is_symlink():
        fail(f"destination already exists: {dst}")

    dst.mkdir(mode=dir_mode, parents=False)
    files: list[dict[str, Any]] = []
    directories: list[str] = []

    def recurse(src_dir: Path, dst_dir: Path, rel_dir: Path) -> None:
        with os.scandir(src_dir) as entries:
            ordered = sorted(entries, key=lambda entry: entry.name)
        for entry in ordered:
            rel = rel_dir / entry.name
            reject_name(rel)
            st = entry.stat(follow_symlinks=False)
            src_path = Path(entry.path)
            dst_path = dst_dir / entry.name

            if stat.S_ISLNK(st.st_mode):
                fail(f"refusing symbolic link: {rel.as_posix()}")
            if stat.S_ISDIR(st.st_mode):
                dst_path.mkdir(mode=dir_mode)
                directories.append(rel.as_posix())
                recurse(src_path, dst_path, rel)
                os.chmod(dst_path, dir_mode, follow_symlinks=False)
                os.utime(dst_path, ns=(st.st_atime_ns, st.st_mtime_ns), follow_symlinks=False)
            elif stat.S_ISREG(st.st_mode):
                files.append(
                    copy_regular(
                        src_path,
                        dst_path,
                        rel,
                        file_mode,
                        fsync=fsync,
                        allow_links=allow_links,
                    )
                )
            else:
                fail(f"refusing socket/FIFO/device or special entry: {rel.as_posix()}")

    recurse(src, dst, Path())
    os.chmod(dst, dir_mode, follow_symlinks=False)
    files.sort(key=lambda item: item["path"])
    directories.sort()
    return files, directories


def load_bundle_metadata(source: Path | None) -> dict[str, Any]:
    metadata = {"available_at": None, "schema_version": None}
    if source is None:
        return metadata

    path = source / "bundle-metadata.json"
    if not path.exists():
        return metadata
    if path.is_symlink() or not path.is_file():
        fail("bundle-metadata.json must be a regular file")

    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise StageError(f"invalid bundle-metadata.json: {exc}") from exc
    if not isinstance(value, dict):
        fail("bundle-metadata.json must contain a JSON object")
    for key in metadata:
        candidate = value.get(key)
        if candidate is not None and not isinstance(candidate, str):
            fail(f"bundle-metadata.json field {key!r} must be a string or null")
        metadata[key] = candidate
    return metadata


def write_json_exclusive(path: Path, value: dict[str, Any], mode: int = 0o444) -> None:
    if path.exists() or path.is_symlink():
        fail(f"destination already exists: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        view = memoryview(payload)
        while view:
            written = os.write(fd, view)
            view = view[written:]
        os.fsync(fd)
    finally:
        os.close(fd)
    os.chmod(path, mode, follow_symlinks=False)


def make_writable(root: Path, rel: Path, uid: int, gid: int) -> None:
    target = root / rel
    if target.exists() or target.is_symlink():
        st = os.lstat(target)
        if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
            fail(f"writable path must be a real directory: {rel.as_posix()}")
    else:
        target.mkdir(mode=0o755, parents=True)

    for dirpath, dirnames, filenames in os.walk(target, topdown=True, followlinks=False):
        directory = Path(dirpath)
        st = os.lstat(directory)
        if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
            fail(f"invalid writable directory: {directory}")
        os.chown(directory, uid, gid, follow_symlinks=False)
        os.chmod(directory, 0o755, follow_symlinks=False)
        for name in dirnames:
            path = directory / name
            child_st = os.lstat(path)
            if stat.S_ISLNK(child_st.st_mode) or not stat.S_ISDIR(child_st.st_mode):
                fail(f"invalid writable directory entry: {path}")
        for name in filenames:
            path = directory / name
            child_rel = path.relative_to(root)
            child_st = os.lstat(path)
            validate_regular(child_st, child_rel)
            os.chown(path, uid, gid, follow_symlinks=False)
            os.chmod(path, 0o644, follow_symlinks=False)


def make_scratch(root: Path, rel: Path, uid: int, gid: int) -> None:
    target = root / rel
    if target.exists() or target.is_symlink():
        fail(f"scratch path must not be present in the input bundle: {rel.as_posix()}")
    target.mkdir(mode=0o700, parents=True)
    os.chown(target, uid, gid, follow_symlinks=False)
    os.chmod(target, 0o700, follow_symlinks=False)


def stage_workspace(
    source_arg: str,
    destination: Path,
    manifest: Path,
    writable_raw: list[str],
    scratch_raw: list[str],
    uid: int,
    gid: int,
) -> None:
    writable = sorted({normalize_rel(value) for value in writable_raw}, key=lambda p: p.as_posix())
    scratch = sorted({normalize_rel(value) for value in scratch_raw}, key=lambda p: p.as_posix())
    if not writable:
        fail("at least one --writable path is required")
    for rel in writable:
        if is_within(rel, scratch) or any(rel == item or rel in item.parents for item in scratch):
            fail(f"writable and scratch paths overlap: {rel.as_posix()}")

    if source_arg == "-":
        destination.mkdir(mode=0o555)
        files: list[dict[str, Any]] = []
        directories: list[str] = []
        source = None
    else:
        source = Path(source_arg)
        files, directories = copy_tree(
            source,
            destination,
            dir_mode=0o555,
            file_mode=0o444,
            fsync=False,
            allow_links=True,
        )

    for rel in writable:
        make_writable(destination, rel, uid, gid)
    for rel in scratch:
        make_scratch(destination, rel, uid, gid)

    document = {
        "manifest_version": 2,
        "bundle": load_bundle_metadata(source),
        "files": files,
        "directories": directories,
        "writable_paths": [item.as_posix() for item in writable],
        "scratch_paths": [item.as_posix() for item in scratch],
    }
    write_json_exclusive(manifest, document)


def hash_regular(path: Path, rel: Path) -> dict[str, Any]:
    flags = os.O_RDONLY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags)
    digest = hashlib.sha256()
    try:
        st = os.fstat(fd)
        validate_regular(st, rel)
        while True:
            chunk = os.read(fd, BUFFER_SIZE)
            if not chunk:
                break
            digest.update(chunk)
    finally:
        os.close(fd)
    return {
        "path": rel.as_posix(),
        "size": st.st_size,
        "mtime_ns": st.st_mtime_ns,
        "mtime_utc": utc_from_ns(st.st_mtime_ns),
        "sha256": digest.hexdigest(),
    }


def scan_workspace(
    root: Path,
    scratch: list[Path],
    known: dict[str, dict[str, Any]] | None = None,
) -> tuple[list[dict[str, Any]], list[str]]:
    root_st = os.lstat(root)
    if stat.S_ISLNK(root_st.st_mode) or not stat.S_ISDIR(root_st.st_mode):
        fail(f"workspace is not a real directory: {root}")
    files: list[dict[str, Any]] = []
    directories: list[str] = []

    def recurse(directory: Path, rel_dir: Path) -> None:
        with os.scandir(directory) as entries:
            ordered = sorted(entries, key=lambda entry: entry.name)
        for entry in ordered:
            rel = rel_dir / entry.name
            reject_name(rel)
            st = entry.stat(follow_symlinks=False)
            path = Path(entry.path)
            if is_within(rel, scratch):
                if rel in scratch and not stat.S_ISDIR(st.st_mode):
                    fail(f"scratch root is not a directory: {rel.as_posix()}")
                continue
            if stat.S_ISLNK(st.st_mode):
                fail(f"symbolic link appeared in workspace: {rel.as_posix()}")
            if stat.S_ISDIR(st.st_mode):
                directories.append(rel.as_posix())
                recurse(path, rel)
            elif stat.S_ISREG(st.st_mode):
                previous = known.get(rel.as_posix()) if known else None
                if (
                    previous is not None
                    and previous.get("size") == st.st_size
                    and previous.get("mtime_ns") == st.st_mtime_ns
                ):
                    # Unchanged size and mtime: reuse the digest recorded at
                    # staging time rather than re-reading the file. The cheap
                    # invariants (regular, non-executable, single link) are still
                    # checked from the stat we already have.
                    validate_regular(st, rel)
                    files.append(dict(previous))
                else:
                    files.append(hash_regular(path, rel))
            else:
                fail(f"special entry appeared in workspace: {rel.as_posix()}")

    recurse(root, Path())
    files.sort(key=lambda item: item["path"])
    directories.sort()
    return files, directories


def load_manifest(path: Path) -> tuple[dict[str, Any], list[Path], list[Path]]:
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise StageError(f"cannot read workspace manifest: {exc}") from exc
    if document.get("manifest_version") != 2:
        fail("unsupported workspace manifest version")
    if not isinstance(document.get("files"), list) or not isinstance(document.get("directories"), list):
        fail("workspace manifest is missing file or directory records")
    writable = [normalize_rel(value) for value in document.get("writable_paths", [])]
    scratch = [normalize_rel(value) for value in document.get("scratch_paths", [])]
    return document, writable, scratch


def verify_workspace(
    workspace: Path, manifest: Path, *, rehash_all: bool = False
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    document, writable, scratch = load_manifest(manifest)
    known = None if rehash_all else {item["path"]: item for item in document["files"]}
    actual_files, actual_dirs = scan_workspace(workspace, scratch, known=known)
    actual_by_path = {item["path"]: item for item in actual_files}
    expected_by_path = {item["path"]: item for item in document["files"]}

    for path, expected in expected_by_path.items():
        rel = normalize_rel(path)
        actual = actual_by_path.get(path)
        if actual is None:
            fail(f"input file was deleted: {path}")
        if not is_within(rel, writable):
            fields = ("size", "mtime_ns", "sha256")
            if any(actual[field] != expected[field] for field in fields):
                fail(f"immutable input file changed: {path}")

    for path in actual_by_path:
        rel = normalize_rel(path)
        if path not in expected_by_path and not is_within(rel, writable):
            fail(f"new file appeared outside an allowed output path: {path}")

    expected_dirs = set(document["directories"])
    actual_dir_set = set(actual_dirs)
    for path in expected_dirs:
        rel = normalize_rel(path)
        if path not in actual_dir_set and not is_within(rel, writable):
            fail(f"immutable input directory was deleted: {path}")
    for path in actual_dir_set - expected_dirs:
        rel = normalize_rel(path)
        if not is_output_directory(rel, writable):
            fail(f"new directory appeared outside an allowed output path: {path}")

    return document, actual_files


def export_delta(
    workspace: Path,
    manifest: Path,
    destination: Path,
    export_raw: list[str],
    *,
    rehash_all: bool = False,
) -> None:
    document, actual_files = verify_workspace(workspace, manifest, rehash_all=rehash_all)
    writable = [normalize_rel(value) for value in document["writable_paths"]]
    scratch = [normalize_rel(value) for value in document["scratch_paths"]]
    exports = sorted({normalize_rel(value) for value in export_raw}, key=lambda p: p.as_posix())
    if not exports:
        fail("at least one --path is required")
    for rel in exports:
        if not is_within(rel, writable):
            fail(f"export path is not covered by a writable path: {rel.as_posix()}")
        if is_within(rel, scratch):
            fail(f"scratch path cannot be exported: {rel.as_posix()}")

    if destination.exists() or destination.is_symlink():
        fail(f"export destination already exists: {destination}")
    destination.mkdir(mode=0o755, parents=False)

    expected = {item["path"]: item for item in document["files"]}
    for actual in actual_files:
        rel = normalize_rel(actual["path"])
        if not is_within(rel, exports):
            continue
        previous = expected.get(actual["path"])
        changed = previous is None or any(
            actual[field] != previous[field] for field in ("size", "sha256")
        )
        if changed:
            # The delta lands in scratch and is fsynced by promote-output.
            copy_regular(workspace / rel, destination / rel, rel, 0o644, fsync=False)


def promote_output(source: Path, destination: Path) -> None:
    if destination.exists() or destination.is_symlink():
        fail(f"output destination already exists; use a fresh path: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f".{destination.name}.staging-", dir=destination.parent))
    shutil.rmtree(temporary)
    try:
        copied, copied_dirs = copy_tree(source, temporary, dir_mode=0o755, file_mode=0o644)
        actual, actual_dirs = scan_workspace(source, [])
        if actual != copied or actual_dirs != copied_dirs:
            fail("output changed while it was being promoted")
        os.rename(temporary, destination)
    except Exception:
        if temporary.exists() or temporary.is_symlink():
            if temporary.is_dir() and not temporary.is_symlink():
                shutil.rmtree(temporary)
            else:
                temporary.unlink(missing_ok=True)
        raise


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)

    stage = sub.add_parser("stage-workspace")
    stage.add_argument("source", help="source directory, or '-' for an empty bundle")
    stage.add_argument("destination", type=Path)
    stage.add_argument("manifest", type=Path)
    stage.add_argument("--writable", action="append", default=[])
    stage.add_argument("--scratch", action="append", default=[])
    stage.add_argument("--uid", type=int, required=True)
    stage.add_argument("--gid", type=int, required=True)

    verify = sub.add_parser("verify-workspace")
    verify.add_argument("workspace", type=Path)
    verify.add_argument("manifest", type=Path)
    verify.add_argument(
        "--rehash-all",
        action="store_true",
        help="re-read every file instead of trusting matching size and mtime",
    )

    export = sub.add_parser("export-delta")
    export.add_argument("workspace", type=Path)
    export.add_argument("manifest", type=Path)
    export.add_argument("destination", type=Path)
    export.add_argument("--path", action="append", default=[])
    export.add_argument("--rehash-all", action="store_true")

    promote = sub.add_parser("promote-output")
    promote.add_argument("source", type=Path)
    promote.add_argument("destination", type=Path)

    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        if args.command == "stage-workspace":
            stage_workspace(
                args.source,
                args.destination,
                args.manifest,
                args.writable,
                args.scratch,
                args.uid,
                args.gid,
            )
        elif args.command == "verify-workspace":
            verify_workspace(args.workspace, args.manifest, rehash_all=args.rehash_all)
        elif args.command == "export-delta":
            export_delta(
                args.workspace,
                args.manifest,
                args.destination,
                args.path,
                rehash_all=args.rehash_all,
            )
        elif args.command == "promote-output":
            promote_output(args.source, args.destination)
        else:
            fail(f"unknown command: {args.command}")
    except StageError as exc:
        print(f"stage.py: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

```bash
sudo chown root:root /opt/pipeline/stage.py
sudo chmod 0755 /opt/pipeline/stage.py
sudo python3 -m py_compile /opt/pipeline/stage.py
```


### 4d. Selective read-only mount helper

Each task seed has an optional sibling manifest named
`<bundle>.mounts.json`. The manifest lists exact host files or directories and
their repository-relative targets below `/work`. The helper:

- accepts sources only beneath `/opt/Ebola_data_Codex` or the task's own trusted
  temporary input directory;
- rejects symlinks, executable files, devices, sockets, FIFOs, and reserved
  targets such as `.git`, `.codex`, and `AGENTS.md`;
- rejects overlapping read-only targets;
- creates empty mount-point placeholders in the small seed before staging;
- emits only validated Docker `--mount ... readonly` arguments;
- performs a metadata walk of mounted directories without copying file contents.

Save as `/opt/pipeline/mount-manifest.py`:

```python
#!/usr/bin/env python3
"""Validate selective read-only mounts and prepare repository-shaped targets."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys
from typing import Any, NoReturn

DENIED_COMPONENTS = {".git", ".codex"}
DENIED_NAMES = {"AGENTS.md"}


class MountError(RuntimeError):
    pass


def fail(message: str) -> NoReturn:
    raise MountError(message)


def normal_target(raw: str) -> Path:
    if not raw or "\\" in raw:
        fail(f"invalid mount target: {raw!r}")
    value = PurePosixPath(raw)
    if value.is_absolute() or any(part in {"", ".", ".."} for part in value.parts):
        fail(f"target must be a normalized relative POSIX path: {raw!r}")
    path = Path(*value.parts)
    if any(part in DENIED_COMPONENTS for part in path.parts) or path.name in DENIED_NAMES:
        fail(f"reserved mount target: {raw!r}")
    return path


def beneath(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def validate_tree(source: Path) -> str:
    st = os.lstat(source)
    if stat.S_ISLNK(st.st_mode):
        fail(f"refusing symbolic-link source: {source}")
    if stat.S_ISREG(st.st_mode):
        if stat.S_IMODE(st.st_mode) & 0o111:
            fail(f"refusing executable input file: {source}")
        return "file"
    if not stat.S_ISDIR(st.st_mode):
        fail(f"refusing special mount source: {source}")

    for dirpath, dirnames, filenames in os.walk(source, followlinks=False):
        base = Path(dirpath)
        for name in dirnames:
            entry = base / name
            child = os.lstat(entry)
            if stat.S_ISLNK(child.st_mode) or not stat.S_ISDIR(child.st_mode):
                fail(f"refusing symlink or special directory entry: {entry}")
        for name in filenames:
            entry = base / name
            child = os.lstat(entry)
            if stat.S_ISLNK(child.st_mode) or not stat.S_ISREG(child.st_mode):
                fail(f"refusing symlink or special file entry: {entry}")
            if stat.S_IMODE(child.st_mode) & 0o111:
                fail(f"refusing executable input file: {entry}")
    return "directory"


def load_manifest(path: Path, allowed_roots: list[Path]) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    if path.is_symlink() or not path.is_file():
        fail(f"invalid mount manifest: {path}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise MountError(f"cannot read mount manifest: {exc}") from exc
    if not isinstance(value, dict) or value.get("manifest_version") != 1:
        fail("mount manifest must be an object with manifest_version 1")
    raw_entries = value.get("readonly", [])
    if not isinstance(raw_entries, list):
        fail("readonly must be a JSON array")

    roots = [root.resolve(strict=True) for root in allowed_roots]
    entries: list[dict[str, Any]] = []
    targets: list[Path] = []
    for index, item in enumerate(raw_entries):
        if not isinstance(item, dict):
            fail(f"readonly[{index}] must be an object")
        raw_source = item.get("source")
        raw_target = item.get("target")
        if not isinstance(raw_source, str) or not isinstance(raw_target, str):
            fail(f"readonly[{index}] requires string source and target")
        if any(ch in raw_source for ch in ("\n", "\r", ",")):
            fail(f"unsupported character in source path: {raw_source!r}")
        source = Path(raw_source)
        if not source.is_absolute():
            fail(f"mount source must be absolute: {source}")
        resolved = source.resolve(strict=True)
        if source != resolved:
            fail(f"mount source contains a symlink or non-normal component: {source}")
        if not any(beneath(resolved, root) for root in roots):
            fail(f"source is outside approved roots: {source}")
        kind = validate_tree(source)
        target = normal_target(raw_target)
        if any(target == prior or target in prior.parents or prior in target.parents for prior in targets):
            fail(f"overlapping read-only mount targets are not allowed: {target}")
        targets.append(target)
        entries.append(
            {
                "source": source,
                "resolved_source": resolved,
                "target": target,
                "kind": kind,
            }
        )
    return entries


def prepare_seed(seed: Path, entries: list[dict[str, Any]]) -> None:
    if seed.is_symlink() or not seed.is_dir():
        fail(f"seed must be a real directory: {seed}")
    for entry in entries:
        target = seed / entry["target"]
        if target.exists() or target.is_symlink():
            fail(f"mount target already exists in seed: {entry['target']}")
        target.parent.mkdir(parents=True, exist_ok=True)
        if entry["kind"] == "directory":
            target.mkdir(mode=0o555)
        else:
            target.touch(mode=0o444, exist_ok=False)
            target.chmod(0o444)


def docker_args(workspace: Path, entries: list[dict[str, Any]]) -> None:
    if workspace.is_symlink() or not workspace.is_dir():
        fail(f"workspace must be a real directory: {workspace}")
    for entry in entries:
        target = workspace / entry["target"]
        if entry["kind"] == "directory":
            if target.is_symlink() or not target.is_dir():
                fail(f"directory target is missing from workspace: {entry['target']}")
        else:
            if target.is_symlink() or not target.is_file():
                fail(f"file target is missing from workspace: {entry['target']}")
        argument = (
            f"type=bind,src={entry['source']},"
            f"dst=/work/{entry['target'].as_posix()},readonly"
        )
        sys.stdout.buffer.write(b"--mount\0")
        sys.stdout.buffer.write(argument.encode("utf-8") + b"\0")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("prepare-seed", "docker-args"))
    parser.add_argument("manifest", type=Path)
    parser.add_argument("path", type=Path, help="seed or staged workspace")
    parser.add_argument("--allow-root", action="append", default=[], type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.allow_root:
        fail("at least one --allow-root is required")
    entries = load_manifest(args.manifest, args.allow_root)
    if args.command == "prepare-seed":
        prepare_seed(args.path, entries)
    else:
        docker_args(args.path, entries)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (MountError, OSError) as exc:
        print(f"mount-manifest.py: {exc}", file=sys.stderr)
        raise SystemExit(2)
```

```bash
sudo chown root:root /opt/pipeline/mount-manifest.py
sudo chmod 0755 /opt/pipeline/mount-manifest.py
sudo python3 -m py_compile /opt/pipeline/mount-manifest.py
```

The sibling manifest is copied into each task's `_pipeline/readonly-mounts.json`
audit directory. Together with the frozen source commit, it records exactly what
the agent could read.

### 4e. Session-transcript capture and secret redaction helper

The helper selects the session matching the `thread.started` event, copies only
that session's text artifacts, excludes `auth.json`, and redacts access tokens,
refresh tokens, ID tokens, and account identifiers whether they occur at the top
level or inside a nested authentication document.

Save as `/opt/pipeline/capture-session.py`:

```python
#!/usr/bin/env python3
"""Archive the Codex session matching an events.jsonl thread id, with redaction."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any, Iterable


DENIED_NAMES = {"auth.json"}
TEXT_SUFFIXES = {".json", ".jsonl", ".log", ".md", ".txt", ".toml"}
SENSITIVE_KEYS = {
    "access_token",
    "refresh_token",
    "id_token",
    "account_id",
    "authorization",
    "token",
}


def read_thread_id(events: Path) -> str | None:
    if not events.is_file():
        return None
    with events.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if item.get("type") == "thread.started" and item.get("thread_id"):
                return str(item["thread_id"])
    return None


def collect_secret_values(value: Any, *, key: str | None = None) -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        for child_key, child_value in value.items():
            found.extend(collect_secret_values(child_value, key=str(child_key)))
    elif isinstance(value, list):
        for child_value in value:
            found.extend(collect_secret_values(child_value, key=key))
    elif isinstance(value, str) and value and key in SENSITIVE_KEYS:
        found.append(value)
    return found


def load_secrets(path: Path | None) -> list[bytes]:
    if path is None or not path.is_file():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    values = collect_secret_values(payload)
    # Longest first avoids leaving a longer token partially visible if one token
    # happens to contain another sensitive value as a substring.
    unique = sorted(set(values), key=len, reverse=True)
    return [value.encode("utf-8") for value in unique]


def redact_bytes(data: bytes, secrets: Iterable[bytes]) -> bytes:
    for secret in secrets:
        data = data.replace(secret, b"[REDACTED]")
    return data


def copy_redacted(
    source: Path,
    destination: Path,
    secrets: list[bytes],
    *,
    thread_id: str,
) -> bool:
    if source.name in DENIED_NAMES or source.is_symlink() or not source.is_file():
        return False
    destination.parent.mkdir(parents=True, exist_ok=True)

    # history.jsonl is shared across sessions. Retain only records that name the
    # current thread instead of copying unrelated session history. Per-session
    # rollout files are copied in full once they match the thread id.
    if source.name == "history.jsonl":
        needle = thread_id.encode("utf-8")
        selected: list[bytes] = []
        with source.open("rb") as handle:
            for line in handle:
                if needle in line:
                    selected.append(line)
        if not selected:
            return False
        data = b"".join(selected)
    else:
        data = source.read_bytes()

    destination.write_bytes(redact_bytes(data, secrets))
    destination.chmod(0o644)
    return True


def contains_thread(path: Path, thread_id: str) -> bool:
    if thread_id in path.name:
        return True
    try:
        needle = thread_id.encode("utf-8")
        with path.open("rb") as handle:
            while chunk := handle.read(1024 * 1024):
                if needle in chunk:
                    return True
    except OSError:
        return False
    return False


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--codex-home", required=True, type=Path)
    parser.add_argument("--events", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--secret-file", type=Path)
    args = parser.parse_args()

    args.destination.mkdir(parents=True, exist_ok=True)
    secrets = load_secrets(args.secret_file)
    thread_id = read_thread_id(args.events)
    (args.destination / "thread-id.txt").write_text(
        (thread_id or "unknown") + "\n", encoding="utf-8"
    )

    if not args.codex_home.is_dir() or not thread_id:
        return 0

    copied = 0
    for source in args.codex_home.rglob("*"):
        if source.name in DENIED_NAMES or source.is_symlink() or not source.is_file():
            continue
        if source.suffix not in TEXT_SUFFIXES:
            continue
        if not contains_thread(source, thread_id):
            continue
        relative = source.relative_to(args.codex_home)
        if copy_redacted(
            source,
            args.destination / "session" / relative,
            secrets,
            thread_id=thread_id,
        ):
            copied += 1

    (args.destination / "session-files-copied.txt").write_text(
        f"{copied}\n", encoding="utf-8"
    )

    # Redact all text-like audit files, including events and final-message files
    # that the caller may already have copied into the destination.
    for path in args.destination.rglob("*"):
        if path.is_file() and not path.is_symlink() and path.suffix in TEXT_SUFFIXES:
            path.write_bytes(redact_bytes(path.read_bytes(), secrets))

    # Defense in depth: fail rather than publish if an exact secret remains.
    for path in args.destination.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue
        data = path.read_bytes()
        if any(secret in data for secret in secrets):
            raise RuntimeError(f"unredacted secret remains in {path}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"capture-session.py: {exc}", file=sys.stderr)
        raise SystemExit(2)
```

```bash
sudo chown root:root /opt/pipeline/capture-session.py
sudo chmod 0755 /opt/pipeline/capture-session.py
sudo python3 -m py_compile /opt/pipeline/capture-session.py
```

### 4f. Sending each summary agent only its unscreened reports

`SummarizeNPI.md`, `SummarizePharma.md`, `SummarizeSpread.md`, and
`SummarizeContext.md` each read `data/raw/` and keep their **own** screening log:

| Agent | Screening log | Summary file |
| --- | --- | --- |
| npi | `data/npi-summaries/screened_reports.json` | `npi_summary.json` |
| pharma | `data/pharma-summaries/screened_reports.json` | `pharma_summary.json` |
| spread | `data/spread-summaries/screened_reports.json` | `spread_summary.json` |
| context | `data/context-summaries/screened_reports.json` | `context_summary.json` |

Every log record carries a `file_name`, and each prompt says to skip any report
whose name is already logged. **The host can therefore compute the pending set
itself** — a set difference on bare file names — and expose only those reports.
The orchestrator does this per task, because the four logs diverge: one agent may
have screened a report that another has not.

Consequences:

- The selected-report view holds only a handful of PDFs and is mounted read-only. The full corpus is neither mounted nor copied into the task workspace.
- A task whose pending set is empty is **skipped entirely** — no container, no
  model call. This matters because the phase triggers on any change under
  `data/`, including a numerical CSV that no summary agent reads.
- Semantics are unchanged. The agents still run their own screening check, still
  read their full summary file, and still apply the cross-report duplicate rules
  against accumulated state. The check simply becomes a safety net rather than the
  primary filter.
- The prompt contract states how many reports were mounted and lists them, so the
  agent does not read a short listing as evidence that older reports went missing.
  Its "number of report files discovered" count now means *mounted for this run*,
  not *present in the complete corpus*.

The screening logs key on the **bare file name**, not the path. Two reports with
the same name in different subdirectories are indistinguishable to the agents;
the orchestrator exposes both and warns. Keep collector filenames unique.

**Going further: one report per invocation.** Because the duplicate-handling rules
work against the summary file on disk, running one report per container is
semantically equivalent to one container processing several — provided the
invocations are **sequential and chronologically ordered**, since several rules
depend on which report is "newer". It buys per-report isolation and retry
granularity at the cost of one container start, one token broker call, and one
model call per report. Prefer the batched form above unless a single poisoned
report is genuinely worth isolating.

### 4g. Selective read-only inputs and remaining copies

The runner no longer duplicates `data/processed`, the report corpus, summary
input trees, web-research inputs, mobility data, or prior reasoning into every
workspace. Those inputs are mounted read-only from the frozen checkout and may
be shared safely by concurrent containers at the normal Docker mount layer.

The task-specific mount sets are:

| Task | Read-only inputs | Small writable copy |
| --- | --- | --- |
| NPI summary | only reports absent from its own screening log | `data/npi-summaries` |
| Pharma summary | only reports absent from its own screening log | `data/pharma-summaries` |
| Spread summary | only reports absent from its own screening log | `data/spread-summaries` |
| Context summary | only reports absent from its own screening log | `data/context-summaries` |
| News | none | four shared News/Social JSON files |
| Social | none | the four shared files after News |
| Flexible | processed data, report summaries, and four shared News/Social files | `flexible_summary.json` and `flexible_screened_sources.json` |
| Forecast, counts-only | processed numerical data and the matching prior reasoning file | empty forecast/reasoning outputs |
| Forecast, counts-report-summaries | above plus NPI, Pharma, Spread, and Context summaries | empty forecast/reasoning outputs |
| Mobility summary | `data/raw/bdbv2026_mobility_data` | `data/processed/README_bdbv2026_mobility_data.md` |
| Forecast, all-data | processed numerical data, NPI, Pharma, Spread, and Context summaries, web research, `data/processed/README_bdbv2026_mobility_data.md`, and `data/raw/bdbv2026_mobility_data` | empty forecast/reasoning outputs |

For report agents, the host creates a temporary view containing only pending
reports. It normally uses hardlinks, so the view costs metadata rather than a
second byte copy. If the checkout and temporary directory are on different
filesystems, only the selected pending reports are copied.

Prior reasoning remains **filename-dependent**. The orchestrator identifies the
latest prior from the same task, mode, and data setting and mounts that one file
read-only into `reasoning/` under its original filename. The prompt still finds
it using its own filename convention; no `prior_reasoning/current/` abstraction
is introduced.

Prior forecast CSV outputs are query-indexed in `forecasts/index.jsonl`. The
index is generated from the canonical run-rooted trees, so existing historical
forecasts are included without moving their directories. When a matching prior
exists for the same data setting, execution mode, and forecast task, the
orchestrator mounts that prior forecast directory read-only at
`prior_forecasts/`. Agents must treat it as previous solutions for comparison,
not as current output.

A direct bind mount means the selected repository bytes are present in the
container, unlike the earlier physical-copy design. The repository root is not
mounted, and the orchestrator holds the global pipeline lock, records `HEAD`,
requires a clean checkout, and verifies that both remain unchanged before
publication. The deterministic collector continues to work in a separate clone.

The offline container still needs elevated namespace-related Docker settings for
its inner Bubblewrap sandbox. Consequently, read-only mounts should be treated as
a strong operational boundary, not a mathematical guarantee against a kernel,
Docker, Bubblewrap, or Codex vulnerability. Do not mount secrets, the repository
root, writable repository paths, `/var/run/docker.sock`, `/home`, or `/opt`.

## 5. Shared disposable agent image

Both execution profiles use the same immutable image. The mode is selected at
run time:

- `offline`: no Python virtual environment is created; the root-enforced
  permission profile controls filesystem and command-network access;
- `online`: a fresh Python virtual environment is created and Codex runs with
  `danger-full-access` inside the container.

The image installs Bubblewrap in setuid mode because Codex's Linux sandbox must
create its inner namespaces while the container itself runs as UID 10001.

### 5a. Image

The managed-permission-profile enforcement that protects offline tasks runs
**inside** the container, so the image's Codex CLI must also be 0.138.0 or newer.
The host check in Section 1 does not cover the image; the build below asserts the
version itself and fails the build rather than silently producing an image whose
Codex ignores `/etc/codex/requirements.toml`.

Save as `/opt/pipeline/Dockerfile`:

```dockerfile
FROM python:3.12-slim-bookworm

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      curl ca-certificates git tar ripgrep jq poppler-utils build-essential \
      bubblewrap \
 && chmod u+s /usr/bin/bwrap \
 && install -d -m 0755 /usr/local/lib/codex-cli \
 && curl -fsSL https://chatgpt.com/codex/install.sh -o /tmp/install-codex.sh \
 && CODEX_NON_INTERACTIVE=1 \
    CODEX_INSTALL_DIR=/usr/local/bin \
    CODEX_HOME=/usr/local/lib/codex-cli \
    sh /tmp/install-codex.sh \
 && rm -f /tmp/install-codex.sh \
 && ln -sf /usr/local/bin/codex /usr/local/bin/codex-linux-sandbox \
 && chown -R root:root /usr/local/lib/codex-cli \
 && chmod -R u=rwX,go=rX /usr/local/lib/codex-cli \
 && test -u /usr/bin/bwrap \
 && command -v codex-linux-sandbox \
 && codex-linux-sandbox --help >/dev/null \
 && /usr/local/bin/codex --version \
 && dpkg --compare-versions \
      "$(/usr/local/bin/codex --version | awk '{print $NF}')" ge 0.138.0 \
 && rm -rf /var/lib/apt/lists/*

RUN useradd --uid 10001 --create-home --shell /bin/bash appuser \
 && mkdir -p /work /run-output /etc/codex \
      /home/appuser/.codex /home/appuser/.cache/pip \
 && chown -R appuser:appuser \
      /work /run-output /home/appuser/.codex /home/appuser/.cache

ENV CODEX_HOME=/home/appuser/.codex
COPY entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod 0755 /usr/local/bin/entrypoint.sh
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
```

### 5b. Entrypoint

Save as `/opt/pipeline/entrypoint.sh`:

```bash
#!/usr/bin/env bash
set -u

PROFILE="${CODEX_EXECUTION_PROFILE:-}"
case "$PROFILE" in
  offline|online) ;;
  *) echo "CODEX_EXECUTION_PROFILE must be offline or online" >&2; exit 2 ;;
esac

mkdir -p /work/tmp /run-output
export TMPDIR=/work/tmp
cd /work

if [ "$PROFILE" = "offline" ]; then
  [ -r /etc/codex/requirements.toml ] || {
    echo "offline requirements file is not mounted" >&2
    exit 2
  }
  [ -u /usr/bin/bwrap ] || {
    echo "setuid Bubblewrap is unavailable" >&2
    exit 2
  }
else
  # Fail loudly. Without this check a broken venv silently downgrades the online
  # task to the system interpreter, because set -e is not active yet here.
  python -m venv /work/tmp/venv || {
    echo "could not create the online virtual environment" >&2
    exit 2
  }
  [ -x /work/tmp/venv/bin/python ] || {
    echo "online virtual environment is incomplete" >&2
    exit 2
  }
  export PATH="/work/tmp/venv/bin:$PATH"
  export PIP_CACHE_DIR=/home/appuser/.cache/pip
fi

args=(
  exec
  --skip-git-repo-check
  --json
  --output-last-message /run-output/final-message.md
)
if [ "$PROFILE" = "online" ]; then
  args+=(--sandbox danger-full-access)
fi

set +e
/usr/local/bin/codex "${args[@]}" - < /prompt.md \
  > /run-output/events.jsonl \
  2> /run-output/stderr.log
status=$?
set -e

if [ "$PROFILE" = "online" ]; then
  /work/tmp/venv/bin/pip freeze > /run-output/requirements.txt 2>/dev/null || true
fi
python --version > /run-output/python-version.txt 2>&1 || true
command -v python > /run-output/python-path.txt 2>&1 || true
exit "$status"
```

```bash
sudo chown root:root /opt/pipeline/Dockerfile /opt/pipeline/entrypoint.sh
sudo chmod 0644 /opt/pipeline/Dockerfile
sudo chmod 0755 /opt/pipeline/entrypoint.sh
sudo bash -n /opt/pipeline/entrypoint.sh
cd /opt/pipeline
sudo docker build -t codex-agent:latest .
```

The offline container deliberately keeps Docker networking enabled because the
Codex client must reach OpenAI. Network isolation applies inside the Codex
sandbox to commands launched by the model, not to the Codex client process.

---

## 6. Profile runners and credential brokers

### 6a. Offline short-lived token broker

The persistent `/opt/codex-home/auth.json` stays on the host. The broker locks
that credential stream, exercises Codex's built-in refresh path using a trivial
host-side request with no project data, and writes only a current access token
and account identifier to a root-only temporary bundle. The refresh token never
enters the task container.

This host-side request requires a working Bubblewrap sandbox. On Ubuntu 24.04,
complete Section 1a and the host check in Section 8b before invoking the broker.

Save as `/opt/pipeline/make-offline-token.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

[ "$#" -eq 1 ] || { echo "usage: $0 OUTPUT_JSON" >&2; exit 2; }
OUTPUT="$1"
CODEX_HOME=/opt/codex-home
AUTH="$CODEX_HOME/auth.json"

[ -f "$AUTH" ] && [ ! -L "$AUTH" ] || {
  echo "missing or invalid $AUTH" >&2
  exit 2
}

umask 077
exec 9>/run/lock/codex-auth.lock
flock -x 9

REFRESH_DIR="$(mktemp -d /var/tmp/codex-offline-token.XXXXXX)"
trap 'rm -rf -- "$REFRESH_DIR"' EXIT
chmod 0755 "$REFRESH_DIR"
install -d -m 0700 -o codexagent -g codexagent "$REFRESH_DIR/tmp"

sudo -u codexagent env -i \
  CODEX_HOME="$CODEX_HOME" \
  HOME=/home/codexagent \
  USER=codexagent \
  LOGNAME=codexagent \
  PATH=/usr/local/bin:/usr/bin:/bin \
  LANG=C.UTF-8 \
  LC_ALL=C.UTF-8 \
  TZ=UTC \
  TMPDIR="$REFRESH_DIR/tmp" \
  bash -c 'cd "$1" && exec /usr/local/bin/codex exec \
      --ephemeral --skip-git-repo-check --json \
      "Reply with the single word OK."' \
  bash "$REFRESH_DIR" >/dev/null

ACCESS_TOKEN="$(jq -er '.tokens.access_token' "$AUTH")"
ID_TOKEN="$(jq -er '.tokens.id_token' "$AUTH")"
ACCOUNT_ID="$(jq -er '.tokens.account_id' "$AUTH")"
TEMP="${OUTPUT}.tmp.$$"
OUTPUT_DIR="$(dirname "$OUTPUT")"
case "$OUTPUT_DIR" in
  /tmp|/var/tmp)
    [ -d "$OUTPUT_DIR" ] && [ ! -L "$OUTPUT_DIR" ] || {
      echo "invalid output directory: $OUTPUT_DIR" >&2
      exit 2
    }
    ;;
  *)
    install -d -m 0700 "$OUTPUT_DIR"
    ;;
esac
jq -n \
  --arg access_token "$ACCESS_TOKEN" \
  --arg id_token "$ID_TOKEN" \
  --arg account_id "$ACCOUNT_ID" \
  --arg auth_slot "offline" \
  --arg created_at "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  '{access_token:$access_token,id_token:$id_token,account_id:$account_id,auth_slot:$auth_slot,created_at:$created_at}' \
  > "$TEMP"
chmod 0600 "$TEMP"
mv -f -- "$TEMP" "$OUTPUT"
```

```bash
sudo chown root:root /opt/pipeline/make-offline-token.sh
sudo chmod 0755 /opt/pipeline/make-offline-token.sh
sudo bash -n /opt/pipeline/make-offline-token.sh
```

### 6b. Offline Docker runner with complete audit artifacts

The runner receives a small repository-shaped seed plus an optional sibling
`<bundle>.mounts.json`. It creates a fresh container-specific `CODEX_HOME`,
writes a task-local refresh-tokenless `auth.json`, stages the small mutable
state, and overlays only the manifest's selected repository inputs read-only.
The repository root, `/opt/pipeline`, personal home directories, Git credentials,
Docker socket, and every persistent refresh-token-bearing `auth.json` remain
absent from the container.

Interface:

```text
run-offline.sh AGENT_MD BUNDLE_DIR RESULT_DIR OUTPUT_PATHS_CSV
```

`BUNDLE_DIR` contains only small mutable state and metadata. Optional immutable
inputs are declared in the sibling file `${BUNDLE_DIR}.mounts.json`.

The orchestrator may set `CODEX_MODEL` and
`CODEX_MODEL_REASONING_EFFORT` for retry attempts. The runner rewrites only
those fields in the task-local config before launch, so the installed template
stays the primary default.

Save as `/opt/pipeline/run-offline.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

[ "$#" -eq 4 ] || {
  echo "usage: $0 AGENT_MD BUNDLE_DIR RESULT_DIR OUTPUT_PATHS_CSV" >&2
  exit 2
}

AGENT_MD="$1"
BUNDLE_DIR="$2"
RESULT_DIR="$3"
OUTPUT_PATHS_CSV="$4"
STAGE=/opt/pipeline/stage.py
MOUNTS=/opt/pipeline/mount-manifest.py
CAPTURE=/opt/pipeline/capture-session.py
BROKER=/opt/pipeline/make-offline-token.sh
OFFLINE_CONFIG="${CODEX_OFFLINE_CONFIG:-/opt/pipeline/offline-config.toml}"
REQUIREMENTS=/opt/pipeline/codex-requirements/offline.toml
FAILED_ROOT=/opt/pipeline/failed-runs
MOUNT_MANIFEST="${BUNDLE_DIR}.mounts.json"
MODEL_NAME="${CODEX_MODEL:-gpt-6-astra}"
MODEL_REASONING_EFFORT="${CODEX_MODEL_REASONING_EFFORT:-high}"
REPO_READ_GID="$(getent group codexrepo | cut -d: -f3)"
[ -n "$REPO_READ_GID" ] || { echo "missing codexrepo group" >&2; exit 2; }

[ -f "$AGENT_MD" ] && [ ! -L "$AGENT_MD" ] || {
  echo "invalid agent prompt: $AGENT_MD" >&2; exit 2;
}
[ -d "$BUNDLE_DIR" ] && [ ! -L "$BUNDLE_DIR" ] || {
  echo "invalid bundle: $BUNDLE_DIR" >&2; exit 2;
}
[ -r "$OFFLINE_CONFIG" ] && [ -r "$REQUIREMENTS" ] || {
  echo "offline configuration is incomplete" >&2; exit 2;
}
[ -n "$OUTPUT_PATHS_CSV" ] || {
  echo "at least one output path is required" >&2; exit 2;
}

IFS=',' read -r -a OUTPUT_PATHS <<< "$OUTPUT_PATHS_CSV"
STAGE_ARGS=()
EXPORT_ARGS=()
for path in "${OUTPUT_PATHS[@]}"; do
  [ -n "$path" ] || { echo "empty output path" >&2; exit 2; }
  STAGE_ARGS+=(--writable "$path")
  EXPORT_ARGS+=(--path "$path")
done
STAGE_ARGS+=(--scratch tmp)

# Enforce one serialized offline browser-authenticated workflow stream even if
# somebody invokes the runner manually outside the normal orchestrator.
exec 8>/run/lock/codex-offline-stream.lock
flock -x 8

umask 077
SCRATCH="$(mktemp -d /tmp/codex-offline.XXXXXX)"
trap 'rm -rf -- "$SCRATCH"' EXIT
chmod 0755 "$SCRATCH"
install -m 0444 -o root -g root "$AGENT_MD" "$SCRATCH/prompt.md"
install -d -m 0700 -o 10001 -g 10001 \
  "$SCRATCH/control" "$SCRATCH/codex-home"
install -m 0600 -o 10001 -g 10001 \
  "$OFFLINE_CONFIG" "$SCRATCH/codex-home/config.toml"
python3 - "$SCRATCH/codex-home/config.toml" "$MODEL_NAME" "$MODEL_REASONING_EFFORT" <<'PY'
from pathlib import Path
import re
import sys

path = Path(sys.argv[1])
model = sys.argv[2]
reasoning_effort = sys.argv[3]
text = path.read_text(encoding="utf-8")

if re.search(r"(?m)^model\s*=", text):
    text = re.sub(r'(?m)^model\s*=.*$', f'model = "{model}"', text, count=1)
else:
    if text and not text.endswith("\n"):
        text += "\n"
    text += f'model = "{model}"\n'

if re.search(r"(?m)^model_reasoning_effort\s*=", text):
    text = re.sub(
        r'(?m)^model_reasoning_effort\s*=.*$',
        f'model_reasoning_effort = "{reasoning_effort}"',
        text,
        count=1,
    )
else:
    text += f'model_reasoning_effort = "{reasoning_effort}"\n'

path.write_text(text, encoding="utf-8")
PY

# The seed contains only small mutable state and metadata. Large immutable
# inputs are supplied through a validated sibling read-only-mount manifest.
if [ ! -e "$MOUNT_MANIFEST" ]; then
  MOUNT_MANIFEST="$SCRATCH/empty-mounts.json"
  printf '%s\n' '{"manifest_version":1,"readonly":[]}' > "$MOUNT_MANIFEST"
  chmod 0600 "$MOUNT_MANIFEST"
fi
[ -f "$MOUNT_MANIFEST" ] && [ ! -L "$MOUNT_MANIFEST" ] || {
  echo "invalid read-only mount manifest: $MOUNT_MANIFEST" >&2; exit 2;
}
TASK_INPUT_ROOT="$(dirname "$BUNDLE_DIR")"
"$MOUNTS" prepare-seed "$MOUNT_MANIFEST" "$BUNDLE_DIR" \
  --allow-root /opt/Ebola_data_Codex \
  --allow-root "$TASK_INPUT_ROOT"

TOKEN_BUNDLE="$SCRATCH/token.json"
"$BROKER" "$TOKEN_BUNDLE"
ACCESS_TOKEN="$(jq -er '.access_token' "$TOKEN_BUNDLE")"
ID_TOKEN="$(jq -er '.id_token' "$TOKEN_BUNDLE")"
ACCOUNT_ID="$(jq -er '.account_id' "$TOKEN_BUNDLE")"
LAST_REFRESH="$(jq -er '.created_at' "$TOKEN_BUNDLE")"

cat > "$SCRATCH/container.env" <<EOF_ENV
CODEX_EXECUTION_PROFILE=offline
EOF_ENV
chmod 0600 "$SCRATCH/container.env"

jq -n \
  --arg access_token "$ACCESS_TOKEN" \
  --arg id_token "$ID_TOKEN" \
  --arg account_id "$ACCOUNT_ID" \
  --arg last_refresh "$LAST_REFRESH" \
  '{
    auth_mode: "chatgpt",
    tokens: {
      id_token: $id_token,
      access_token: $access_token,
      refresh_token: "",
      account_id: $account_id
    },
    last_refresh: $last_refresh
  }' > "$SCRATCH/codex-home/auth.json"
chown 10001:10001 "$SCRATCH/codex-home/auth.json"
chmod 0600 "$SCRATCH/codex-home/auth.json"

"$STAGE" stage-workspace \
  "$BUNDLE_DIR" \
  "$SCRATCH/work" \
  "$SCRATCH/input-manifest.json" \
  --uid 10001 \
  --gid 10001 \
  "${STAGE_ARGS[@]}"

MOUNT_ARGS_FILE="$SCRATCH/mount-args.bin"
"$MOUNTS" docker-args "$MOUNT_MANIFEST" "$SCRATCH/work" \
  --allow-root /opt/Ebola_data_Codex \
  --allow-root "$TASK_INPUT_ROOT" > "$MOUNT_ARGS_FILE"
mapfile -d '' -t READONLY_MOUNT_ARGS < "$MOUNT_ARGS_FILE"

# Codex's inner Bubblewrap sandbox needs these explicit Docker relaxations.
# They are confined to this disposable container, which receives no sensitive
# host mounts. The root filesystem remains read-only and the task runs as UID
# 10001. Never add --privileged, the Docker socket, or host namespace sharing.
set +e
docker run --rm --init \
  --user 10001:10001 \
  --group-add "$REPO_READ_GID" \
  --read-only \
  --cap-drop ALL \
  --cap-add SYS_ADMIN \
  --cap-add SYS_CHROOT \
  --cap-add NET_ADMIN \
  --cap-add SETUID \
  --cap-add SETGID \
  --cap-add SYS_PTRACE \
  --security-opt seccomp=unconfined \
  --security-opt apparmor=unconfined \
  --cpus "${CODEX_OFFLINE_CPUS:-1}" \
  --memory "${CODEX_OFFLINE_MEMORY:-3g}" \
  --pids-limit 512 \
  --tmpfs /tmp:rw,nosuid,nodev,size=512m,uid=10001,gid=10001 \
  --tmpfs /run:rw,nosuid,nodev,noexec,size=64m,uid=10001,gid=10001 \
  --env-file "$SCRATCH/container.env" \
  --mount type=bind,src="$SCRATCH/work",dst=/work \
  --mount type=bind,src="$SCRATCH/prompt.md",dst=/prompt.md,readonly \
  --mount type=bind,src="$SCRATCH/control",dst=/run-output \
  --mount type=bind,src="$SCRATCH/codex-home",dst=/home/appuser/.codex \
  --mount type=bind,src="$REQUIREMENTS",dst=/etc/codex/requirements.toml,readonly \
  "${READONLY_MOUNT_ARGS[@]}" \
  codex-agent:latest
CODEX_STATUS=$?
set -e

install -d -m 0755 "$SCRATCH/audit"
printf '%s\n' offline > "$SCRATCH/audit/auth-slot.txt"
chmod 0644 "$SCRATCH/audit/auth-slot.txt"
install -m 0644 "$SCRATCH/input-manifest.json" "$SCRATCH/audit/input-manifest.json"
install -m 0644 "$MOUNT_MANIFEST" "$SCRATCH/audit/readonly-mounts.json"
install -m 0644 "$SCRATCH/prompt.md" "$SCRATCH/audit/effective-prompt.md"
for name in events.jsonl final-message.md stderr.log python-version.txt python-path.txt; do
  if [ -f "$SCRATCH/control/$name" ]; then
    install -m 0644 "$SCRATCH/control/$name" "$SCRATCH/audit/$name"
  fi
done
sha256sum "$AGENT_MD" > "$SCRATCH/audit/prompt.sha256"
chmod 0644 "$SCRATCH/audit/prompt.sha256"

# Defined before the capture step so that a capture or redaction failure can
# still retain forensic material instead of being wiped by the EXIT trap.
archive_failed() {
  local reason="$1"
  local destination
  destination="$FAILED_ROOT/$(date -u +%Y%m%dT%H%M%SZ)-offline-$$"
  install -d -m 0700 -o root -g root "$FAILED_ROOT"
  cp -a -- "$SCRATCH/audit" "$destination"
  printf '%s\n' "$reason" > "$destination/failure-reason.txt"
  chmod 0600 "$destination/failure-reason.txt"
  chmod -R go-rwx "$destination"
  echo "failed-run audit retained at $destination" >&2
}

if ! "$CAPTURE" \
  --codex-home "$SCRATCH/codex-home" \
  --events "$SCRATCH/control/events.jsonl" \
  --destination "$SCRATCH/audit" \
  --secret-file "$TOKEN_BUNDLE"; then
  # The audit tree is NOT redaction-verified in this branch. It stays in the
  # root-only failed-runs directory and is never published to Git.
  printf '%s\n' "redaction was not verified for this directory" \
    > "$SCRATCH/audit/UNREDACTED-WARNING.txt"
  archive_failed "session capture or secret redaction failed"
  exit 2
fi

if [ "$CODEX_STATUS" -ne 0 ]; then
  archive_failed "codex/container exit status $CODEX_STATUS"
  exit "$CODEX_STATUS"
fi
if ! "$STAGE" verify-workspace "$SCRATCH/work" "$SCRATCH/input-manifest.json"; then
  archive_failed "immutable workspace verification failed"
  exit 2
fi
if ! "$STAGE" export-delta \
  "$SCRATCH/work" \
  "$SCRATCH/input-manifest.json" \
  "$SCRATCH/result" \
  "${EXPORT_ARGS[@]}"; then
  archive_failed "delta export failed"
  exit 2
fi

install -d -m 0755 "$SCRATCH/result/_pipeline"
cp -a -- "$SCRATCH/audit/." "$SCRATCH/result/_pipeline/"
"$STAGE" promote-output "$SCRATCH/result" "$RESULT_DIR"
```

```bash
sudo install -d -m 0700 -o root -g root /opt/pipeline/failed-runs
sudo chown root:root /opt/pipeline/run-offline.sh
sudo chmod 0755 /opt/pipeline/run-offline.sh
sudo bash -n /opt/pipeline/run-offline.sh
```

The Docker relaxations above are required for the **inner** Codex/Bubblewrap
sandbox. They weaken Docker's outer sandbox, so selective mounting is critical:
expose only validated task inputs read-only and task-specific scratch paths. Do
not mount the repository root, `/opt`, `/home`, the deploy key, any authentication
directory, or `/var/run/docker.sock`. Offline tasks remain serialized and receive a freshly
brokered short-lived token immediately before container start. A single task
that outlives that token must be split, retried, or migrated to a supported
  long-running automation credential; do not solve this by mounting a persistent
  refresh-token-bearing `auth.json`.

### 6c. Slot-specific online token broker

The online broker reads exactly one `/opt/codex-auth/slot-NN/auth.json`, holds
that slot's lock, lets Codex refresh it on the host when necessary, and writes
only a current access token and account identifier to a root-only temporary
bundle. No refresh token enters an internet-enabled container.

Save as `/opt/pipeline/make-online-token.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

[ "$#" -eq 2 ] || { echo "usage: $0 AUTH_SLOT OUTPUT_JSON" >&2; exit 2; }
SLOT="$1"
OUTPUT="$2"
case "$SLOT" in
  01|02|03|04|05|06|07) ;;
  *) echo "AUTH_SLOT must be 01..07" >&2; exit 2 ;;
esac

CODEX_HOME="/opt/codex-auth/slot-${SLOT}"
AUTH="$CODEX_HOME/auth.json"
[ -f "$AUTH" ] && [ ! -L "$AUTH" ] || {
  echo "missing or invalid $AUTH" >&2
  exit 2
}

umask 077
exec 9>"/run/lock/codex-auth-slot-${SLOT}.lock"
flock -x 9

REFRESH_DIR="$(mktemp -d /var/tmp/codex-token-check.XXXXXX)"
trap 'rm -rf -- "$REFRESH_DIR"' EXIT
chmod 0755 "$REFRESH_DIR"
install -d -m 0700 -o codexagent -g codexagent "$REFRESH_DIR/tmp"

sudo -u codexagent env -i \
  CODEX_HOME="$CODEX_HOME" \
  HOME=/home/codexagent \
  USER=codexagent \
  LOGNAME=codexagent \
  PATH=/usr/local/bin:/usr/bin:/bin \
  LANG=C.UTF-8 \
  LC_ALL=C.UTF-8 \
  TZ=UTC \
  TMPDIR="$REFRESH_DIR/tmp" \
  bash -c 'cd "$1" && exec /usr/local/bin/codex exec \
      --ephemeral --skip-git-repo-check --json \
      "Reply with the single word OK."' \
  bash "$REFRESH_DIR" >/dev/null

ACCESS_TOKEN="$(jq -er '.tokens.access_token' "$AUTH")"
ID_TOKEN="$(jq -er '.tokens.id_token' "$AUTH")"
ACCOUNT_ID="$(jq -er '.tokens.account_id' "$AUTH")"
TEMP="${OUTPUT}.tmp.$$"
OUTPUT_DIR="$(dirname "$OUTPUT")"
case "$OUTPUT_DIR" in
  /tmp|/var/tmp)
    [ -d "$OUTPUT_DIR" ] && [ ! -L "$OUTPUT_DIR" ] || {
      echo "invalid output directory: $OUTPUT_DIR" >&2
      exit 2
    }
    ;;
  *)
    install -d -m 0700 "$OUTPUT_DIR"
    ;;
esac
jq -n \
  --arg access_token "$ACCESS_TOKEN" \
  --arg id_token "$ID_TOKEN" \
  --arg account_id "$ACCOUNT_ID" \
  --arg auth_slot "$SLOT" \
  --arg created_at "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  '{access_token:$access_token,id_token:$id_token,account_id:$account_id,auth_slot:$auth_slot,created_at:$created_at}' \
  > "$TEMP"
chmod 0600 "$TEMP"
mv -f -- "$TEMP" "$OUTPUT"
```

```bash
sudo chown root:root /opt/pipeline/make-online-token.sh
sudo chmod 0755 /opt/pipeline/make-online-token.sh
sudo bash -n /opt/pipeline/make-online-token.sh
```

### 6d. Online Docker runner

News, Social, Flexible, NoLimitsAll, and every `*Full.md` forecast
prompt use internet-enabled agent commands. Each invocation receives a fresh
small-state workspace, Python virtual environment, and refresh-tokenless
`auth.json`, plus only its declared read-only input mounts. The repository root
and all refresh tokens remain on the host.

Interface:

```text
run-online.sh AGENT_MD BUNDLE_DIR RESULT_DIR OUTPUT_PATHS_CSV
```

`BUNDLE_DIR` contains only small mutable state and metadata. Optional immutable
inputs are declared in the sibling file `${BUNDLE_DIR}.mounts.json`.

Normally the orchestrator supplies `CODEX_TOKEN_BUNDLE`, prepared from a unique
authentication slot. For a manual single task, set `CODEX_AUTH_SLOT=01` and the
runner will create its own one-task snapshot.

The orchestrator may also set `CODEX_MODEL` and
`CODEX_MODEL_REASONING_EFFORT` for retry attempts. The online runner writes
those values into the task-local config for that specific launch only.

Save as `/opt/pipeline/run-online.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

[ "$#" -eq 4 ] || {
  echo "usage: $0 AGENT_MD BUNDLE_DIR RESULT_DIR OUTPUT_PATHS_CSV" >&2
  exit 2
}

AGENT_MD="$1"
BUNDLE_DIR="$2"
RESULT_DIR="$3"
OUTPUT_PATHS_CSV="$4"
STAGE=/opt/pipeline/stage.py
MOUNTS=/opt/pipeline/mount-manifest.py
CAPTURE=/opt/pipeline/capture-session.py
BROKER=/opt/pipeline/make-online-token.sh
FAILED_ROOT=/opt/pipeline/failed-runs
MOUNT_MANIFEST="${BUNDLE_DIR}.mounts.json"
MODEL_NAME="${CODEX_MODEL:-gpt-6-astra}"
MODEL_REASONING_EFFORT="${CODEX_MODEL_REASONING_EFFORT:-high}"
REPO_READ_GID="$(getent group codexrepo | cut -d: -f3)"
[ -n "$REPO_READ_GID" ] || { echo "missing codexrepo group" >&2; exit 2; }

[ -f "$AGENT_MD" ] && [ ! -L "$AGENT_MD" ] || {
  echo "invalid agent prompt: $AGENT_MD" >&2; exit 2;
}
[ -d "$BUNDLE_DIR" ] && [ ! -L "$BUNDLE_DIR" ] || {
  echo "invalid bundle: $BUNDLE_DIR" >&2; exit 2;
}
[ -n "$OUTPUT_PATHS_CSV" ] || {
  echo "at least one output path is required" >&2; exit 2;
}

IFS=',' read -r -a OUTPUT_PATHS <<< "$OUTPUT_PATHS_CSV"
STAGE_ARGS=()
EXPORT_ARGS=()
for path in "${OUTPUT_PATHS[@]}"; do
  [ -n "$path" ] || { echo "empty output path" >&2; exit 2; }
  STAGE_ARGS+=(--writable "$path")
  EXPORT_ARGS+=(--path "$path")
done
STAGE_ARGS+=(--scratch tmp)

umask 077
SCRATCH="$(mktemp -d /tmp/codex-online.XXXXXX)"
trap 'rm -rf -- "$SCRATCH"' EXIT
chmod 0755 "$SCRATCH"
install -m 0444 -o root -g root "$AGENT_MD" "$SCRATCH/prompt.md"
install -d -m 0700 -o 10001 -g 10001 \
  "$SCRATCH/control" "$SCRATCH/codex-home"

cat > "$SCRATCH/codex-home/config.toml" <<'EOF_CONFIG'
approval_policy = "never"
model = "__MODEL_NAME__"
model_reasoning_effort = "__MODEL_REASONING_EFFORT__"
web_search = "live"
hide_agent_reasoning = false
show_raw_agent_reasoning = true

[history]
persistence = "save-all"

[features]
memories = false
multi_agent = false
EOF_CONFIG
python3 - "$SCRATCH/codex-home/config.toml" "$MODEL_NAME" "$MODEL_REASONING_EFFORT" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
model = sys.argv[2]
reasoning_effort = sys.argv[3]
text = path.read_text(encoding="utf-8")
text = text.replace("__MODEL_NAME__", model)
text = text.replace("__MODEL_REASONING_EFFORT__", reasoning_effort)
path.write_text(text, encoding="utf-8")
PY
chown 10001:10001 "$SCRATCH/codex-home/config.toml"
chmod 0600 "$SCRATCH/codex-home/config.toml"

# The seed contains only small mutable state and metadata. Large immutable
# inputs are supplied through a validated sibling read-only-mount manifest.
if [ ! -e "$MOUNT_MANIFEST" ]; then
  MOUNT_MANIFEST="$SCRATCH/empty-mounts.json"
  printf '%s\n' '{"manifest_version":1,"readonly":[]}' > "$MOUNT_MANIFEST"
  chmod 0600 "$MOUNT_MANIFEST"
fi
[ -f "$MOUNT_MANIFEST" ] && [ ! -L "$MOUNT_MANIFEST" ] || {
  echo "invalid read-only mount manifest: $MOUNT_MANIFEST" >&2; exit 2;
}
TASK_INPUT_ROOT="$(dirname "$BUNDLE_DIR")"
"$MOUNTS" prepare-seed "$MOUNT_MANIFEST" "$BUNDLE_DIR" \
  --allow-root /opt/Ebola_data_Codex \
  --allow-root "$TASK_INPUT_ROOT"

TOKEN_BUNDLE="${CODEX_TOKEN_BUNDLE:-}"
OWN_TOKEN=0
if [ -z "$TOKEN_BUNDLE" ]; then
  TOKEN_BUNDLE="$SCRATCH/token.json"
  AUTH_SLOT="${CODEX_AUTH_SLOT:-01}"
  "$BROKER" "$AUTH_SLOT" "$TOKEN_BUNDLE"
  OWN_TOKEN=1
fi
[ -f "$TOKEN_BUNDLE" ] && [ ! -L "$TOKEN_BUNDLE" ] || {
  echo "invalid CODEX_TOKEN_BUNDLE: $TOKEN_BUNDLE" >&2; exit 2;
}
ACCESS_TOKEN="$(jq -er '.access_token' "$TOKEN_BUNDLE")"
ID_TOKEN="$(jq -er '.id_token' "$TOKEN_BUNDLE")"
ACCOUNT_ID="$(jq -er '.account_id' "$TOKEN_BUNDLE")"
LAST_REFRESH="$(jq -er '.created_at' "$TOKEN_BUNDLE")"
AUTH_SLOT="$(jq -er '.auth_slot' "$TOKEN_BUNDLE")"
case "$AUTH_SLOT" in
  01|02|03|04|05|06|07) ;;
  *) echo "invalid auth slot in token bundle: $AUTH_SLOT" >&2; exit 2 ;;
esac
PIP_CACHE="/opt/pip-cache/slot-$AUTH_SLOT"
install -d -m 0755 -o 10001 -g 10001 "$PIP_CACHE"

cat > "$SCRATCH/container.env" <<EOF_ENV
CODEX_EXECUTION_PROFILE=online
EOF_ENV
chmod 0600 "$SCRATCH/container.env"

jq -n \
  --arg access_token "$ACCESS_TOKEN" \
  --arg id_token "$ID_TOKEN" \
  --arg account_id "$ACCOUNT_ID" \
  --arg last_refresh "$LAST_REFRESH" \
  '{
    auth_mode: "chatgpt",
    tokens: {
      id_token: $id_token,
      access_token: $access_token,
      refresh_token: "",
      account_id: $account_id
    },
    last_refresh: $last_refresh
  }' > "$SCRATCH/codex-home/auth.json"
chown 10001:10001 "$SCRATCH/codex-home/auth.json"
chmod 0600 "$SCRATCH/codex-home/auth.json"

"$STAGE" stage-workspace \
  "$BUNDLE_DIR" \
  "$SCRATCH/work" \
  "$SCRATCH/input-manifest.json" \
  --uid 10001 \
  --gid 10001 \
  "${STAGE_ARGS[@]}"

MOUNT_ARGS_FILE="$SCRATCH/mount-args.bin"
"$MOUNTS" docker-args "$MOUNT_MANIFEST" "$SCRATCH/work" \
  --allow-root /opt/Ebola_data_Codex \
  --allow-root "$TASK_INPUT_ROOT" > "$MOUNT_ARGS_FILE"
mapfile -d '' -t READONLY_MOUNT_ARGS < "$MOUNT_ARGS_FILE"

set +e
docker run --rm --init \
  --user 10001:10001 \
  --group-add "$REPO_READ_GID" \
  --cap-drop ALL \
  --cpus "${CODEX_ONLINE_CPUS:-1}" \
  --memory "${CODEX_ONLINE_MEMORY:-3g}" \
  --pids-limit 512 \
  --security-opt no-new-privileges \
  --env-file "$SCRATCH/container.env" \
  --mount type=bind,src="$SCRATCH/work",dst=/work \
  --mount type=bind,src="$SCRATCH/prompt.md",dst=/prompt.md,readonly \
  --mount type=bind,src="$SCRATCH/control",dst=/run-output \
  --mount type=bind,src="$SCRATCH/codex-home",dst=/home/appuser/.codex \
  --mount type=bind,src="$PIP_CACHE",dst=/home/appuser/.cache/pip \
  "${READONLY_MOUNT_ARGS[@]}" \
  codex-agent:latest
CODEX_STATUS=$?
set -e

install -d -m 0755 "$SCRATCH/audit"
printf '%s\n' "$AUTH_SLOT" > "$SCRATCH/audit/auth-slot.txt"
chmod 0644 "$SCRATCH/audit/auth-slot.txt"
install -m 0644 "$SCRATCH/input-manifest.json" "$SCRATCH/audit/input-manifest.json"
install -m 0644 "$MOUNT_MANIFEST" "$SCRATCH/audit/readonly-mounts.json"
install -m 0644 "$SCRATCH/prompt.md" "$SCRATCH/audit/effective-prompt.md"
for name in events.jsonl final-message.md stderr.log requirements.txt python-version.txt python-path.txt; do
  if [ -f "$SCRATCH/control/$name" ]; then
    install -m 0644 "$SCRATCH/control/$name" "$SCRATCH/audit/$name"
  fi
done
sha256sum "$AGENT_MD" > "$SCRATCH/audit/prompt.sha256"
chmod 0644 "$SCRATCH/audit/prompt.sha256"

# Defined before the capture step so that a capture or redaction failure can
# still retain forensic material instead of being wiped by the EXIT trap.
archive_failed() {
  local reason="$1"
  local destination
  destination="$FAILED_ROOT/$(date -u +%Y%m%dT%H%M%SZ)-online-$$"
  install -d -m 0700 -o root -g root "$FAILED_ROOT"
  cp -a -- "$SCRATCH/audit" "$destination"
  printf '%s\n' "$reason" > "$destination/failure-reason.txt"
  chmod 0600 "$destination/failure-reason.txt"
  chmod -R go-rwx "$destination"
  echo "failed-run audit retained at $destination" >&2
}

if ! "$CAPTURE" \
  --codex-home "$SCRATCH/codex-home" \
  --events "$SCRATCH/control/events.jsonl" \
  --destination "$SCRATCH/audit" \
  --secret-file "$TOKEN_BUNDLE"; then
  # The audit tree is NOT redaction-verified in this branch. It stays in the
  # root-only failed-runs directory and is never published to Git.
  printf '%s\n' "redaction was not verified for this directory" \
    > "$SCRATCH/audit/UNREDACTED-WARNING.txt"
  archive_failed "session capture or secret redaction failed"
  exit 2
fi

if [ "$CODEX_STATUS" -ne 0 ]; then
  archive_failed "codex/container exit status $CODEX_STATUS"
  exit "$CODEX_STATUS"
fi
if ! "$STAGE" verify-workspace "$SCRATCH/work" "$SCRATCH/input-manifest.json"; then
  archive_failed "immutable workspace verification failed"
  exit 2
fi
if ! "$STAGE" export-delta \
  "$SCRATCH/work" \
  "$SCRATCH/input-manifest.json" \
  "$SCRATCH/result" \
  "${EXPORT_ARGS[@]}"; then
  archive_failed "delta export failed"
  exit 2
fi

install -d -m 0755 "$SCRATCH/result/_pipeline"
cp -a -- "$SCRATCH/audit/." "$SCRATCH/result/_pipeline/"
"$STAGE" promote-output "$SCRATCH/result" "$RESULT_DIR"

[ "$OWN_TOKEN" -eq 0 ] || rm -f -- "$TOKEN_BUNDLE"
```

```bash
sudo chown root:root /opt/pipeline/run-online.sh
sudo chmod 0755 /opt/pipeline/run-online.sh
sudo bash -n /opt/pipeline/run-online.sh
```

### 6e. What the container profiles solve—and what they do not

For offline tasks, host files that are not mounted do not exist in the container.
The agent can still read generic operating-system and tool files baked into the
image, plus the minimal runtime paths permitted by Codex. The permission profile
further restricts the task workspace and removes network access from
model-launched commands. For Full forecast waves, the
orchestrator creates four token bundles from four independently logged-in
`auth.json` files, starts four online containers behind a common barrier, and
lets every container create a separate virtual environment.

This layered design does not provide a mathematical guarantee against Linux
kernel, Docker, Bubblewrap, or Codex vulnerabilities. It also does not guarantee
that one ChatGPT account may execute four requests concurrently. Plan limits,
workspace policy, rate limiting, laptop RAM/CPU, and short-lived access-token
lifetime still apply.

## 7. Install agents and local orchestration

### 7a. Install the current prompt files

The prompt files are stored in the cloned repository's
`/opt/Ebola_data_Codex/agents/` directory. A fresh repository with no prior agent
calls will not yet have summary trees, forecast run trees, reasoning run trees,
or `data/agent-runs/`; that is expected. The orchestrator creates those paths
when the corresponding phases first run.

Use the revised News, Social, and Flexible prompts supplied with this setup. News
and Social write to the same screening and content files, so they must run in
sequence. Flexible keeps its own two files and runs in a **separate later phase**,
after News, Social, and the report-summary agents, so it evaluates the completed
weekly web-research state *and* the current report summaries when looking for
remaining gaps.

The forecast prompts are setting-specific: 3 repository-backed data settings × 6
forecast tasks × 2 modes = 36 prompt files. The Step 1 evidence section of each
forecast prompt lists only the inputs mounted for that data setting.

The scheduled matrix selects only Numbers, Underreporting, LateReporting, and
All: 3 settings × 4 tasks × 2 modes = 24 calls, plus NoLimitsAll = 25. The
standalone TurningPoints and Spillover prompts remain installed but are not
scheduled. The six setting-specific All calls and the NoLimitsAll call still
produce all five forecast outputs. `FORECAST_TASKS` in the orchestrator controls
execution, recovery, and publication requirements together.

```bash
sudo find /opt/pipeline/agents -maxdepth 1 -type f -name 'Forecast*.md' -delete

sudo install -o root -g root -m 0644 \
  /opt/Ebola_data_Codex/agents/*.md \
  /opt/pipeline/agents/

FORECAST_PROMPT_COUNT="$(
  sudo find /opt/pipeline/agents -maxdepth 1 -type f \
    -name 'Forecast*.md' | wc -l
)"
[ "$FORECAST_PROMPT_COUNT" -eq 36 ] || {
  echo "expected 36 setting-specific forecast prompts, found $FORECAST_PROMPT_COUNT" >&2
  exit 1
}

for old in \
  ForecastNumbers.md ForecastNumbersFull.md \
  ForecastTurningPoints.md ForecastTurningPointsFull.md \
  ForecastSpillover.md ForecastSpilloverFull.md \
  ForecastUnderreporting.md ForecastUnderreportingFull.md \
  ForecastLateReporting.md ForecastLateReportingFull.md \
  ForecastAll.md ForecastAllFull.md
do
  sudo test ! -e "/opt/pipeline/agents/$old" || {
    echo "stale generic forecast prompt still installed: $old" >&2
    exit 1
  }
done

if sudo find /opt/pipeline/agents -maxdepth 1 -type f \
    -name 'ForecastCountsNpiPharma*.md' | grep -q .; then
  echo "stale counts-npi-pharma forecast prompts are still installed" >&2
  exit 1
fi
```

The forecast prompt set is now 36 files: 3 data settings × 6 forecast tasks × 2
modes. Each prompt's Step 1 evidence section lists only the data mounted for that
setting. Offline prompts retain non-Full prior filenames, and Full prompts look
for `-full.md` priors. During a forecast run, the orchestrator exposes only one
matching prior file from the same setting, mode, and task, mounted read-only
inside `reasoning/` under that original filename.

### 7b. Web-research files once

News and Social share these files:

```text
screened_sources.json
acceptance_summary.json
effectiveness_summary.json
other_findings_summary.json
```

Flexible remains separate and writes:

```text
flexible_screened_sources.json
flexible_summary.json
```


### 7c. Git publication credential

Create a write-enabled deploy key used by the local collector and agent
publisher:

```bash
sudo ssh-keygen -t ed25519 -N "" -f /opt/pipeline/deploy_key
sudo chmod 0600 /opt/pipeline/deploy_key
sudo cat /opt/pipeline/deploy_key.pub
```

Add the public key under the `Ebola_data_Codex` repository's **Deploy keys** and
enable write access.

### 7d. Deterministic collector on the laptop

The local collector executes the six collector scripts under `scripts/`. It
works in a temporary clone, so collection can run while the Tuesday research wave
reads an independent frozen checkout.

```bash
sudo python3 -m venv /opt/pipeline/collector-venv
sudo /opt/pipeline/collector-venv/bin/python -m pip install --upgrade pip
if [ -f /opt/Ebola_data_Codex/requirements.txt ]; then
  sudo /opt/pipeline/collector-venv/bin/python -m pip install \
    -r /opt/Ebola_data_Codex/requirements.txt
fi
```

Save as `/opt/pipeline/collect-data.sh`:

The deterministic collector treats source-specific jobs as independent. If one
data source is temporarily unavailable, that collector is recorded in
`collect-status.json` and the wrapper continues with the next source. Repository
setup, dependency installation, commit, rebase, and push failures are still
fatal because they affect the whole collection workspace.

```bash
#!/usr/bin/env bash
set -euo pipefail

[ "$#" -eq 2 ] || { echo "usage: $0 RUN_ID STATUS_JSON" >&2; exit 2; }
RUN_ID="$1"
STATUS_JSON="$2"
case "$RUN_ID" in
  *[!A-Za-z0-9._-]*|'') echo "invalid RUN_ID" >&2; exit 2 ;;
esac

REPO=/opt/Ebola_data_Codex
BRANCH=main
DEPLOY_KEY=/opt/pipeline/deploy_key
VENV=/opt/pipeline/collector-venv
STATE=/var/lib/ebola-codex
COLLECTOR_TOTAL=6

[ -d "$REPO/.git" ] || { echo "not a Git checkout: $REPO" >&2; exit 2; }
[ -x "$VENV/bin/python" ] || { echo "missing collector venv: $VENV" >&2; exit 2; }
[ -f "$DEPLOY_KEY" ] || { echo "missing deploy key: $DEPLOY_KEY" >&2; exit 2; }

umask 077
WORK="$(mktemp -d /tmp/ebola-collect.XXXXXX)"
trap 'rm -rf -- "$WORK"' EXIT
mkdir -p "$(dirname "$STATUS_JSON")" "$STATE"

export GIT_SSH_COMMAND="ssh -i $DEPLOY_KEY -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
export GIT_AUTHOR_NAME="agent-bot"
export GIT_AUTHOR_EMAIL="agent-bot@users.noreply.github.com"
export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME"
export GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
REMOTE="$(git -C "$REPO" remote get-url origin)"
git clone -q --branch "$BRANCH" --single-branch "$REMOTE" "$WORK/repo"
cd "$WORK/repo"
COLLECTION_FAILURES_JSONL="$WORK/collection-failures.jsonl"
COLLECTION_FAILURES_JSON="$WORK/collection-failures.json"
: > "$COLLECTION_FAILURES_JSONL"

run_collector() {
  local name="$1"
  shift
  echo "collector starting: $name"
  if "$VENV/bin/python" "$@"; then
    echo "collector succeeded: $name"
    return 0
  fi

  local rc=$?
  echo "collector failed: $name (exit=$rc); continuing" >&2
  jq -n \
    --arg name "$name" \
    --argjson exit_code "$rc" \
    '{name:$name,exit_code:$exit_code}' \
    >> "$COLLECTION_FAILURES_JSONL"
  return 0
}

# Keep the collector environment synchronized with the repository's declared
# dependencies, but only reinstall when requirements.txt changes.
if [ -f requirements.txt ]; then
  REQUIREMENTS_HASH="$(sha256sum requirements.txt | awk '{print $1}')"
  HASH_FILE="$STATE/collector-requirements.sha256"
  exec 8>/run/lock/ebola-collector-venv.lock
  flock -x 8
  CURRENT_HASH="$(cat "$HASH_FILE" 2>/dev/null || true)"
  if [ "$CURRENT_HASH" != "$REQUIREMENTS_HASH" ]; then
    "$VENV/bin/python" -m pip install --upgrade pip
    "$VENV/bin/python" -m pip install -r requirements.txt
    printf '%s\n' "$REQUIREMENTS_HASH" > "$HASH_FILE"
  fi
fi

run_collector "AfricaCDC reports" scripts/collect_AfricaCDC_reports.py
run_collector "African WHO reports" scripts/collect_AfricanWHO_reports.py
run_collector "INSP reports" scripts/collect_INSP_reports.py
run_collector "DRC numerical data" \
  scripts/collect_numerical_data_DRC.py --allow-local-cache-on-github-error
run_collector "Uganda numerical data" scripts/collect_numerical_data_uganda.py
run_collector "Mobility data check" scripts/collect_mobility_data.py check
jq -s '.' "$COLLECTION_FAILURES_JSONL" > "$COLLECTION_FAILURES_JSON"

# Only deterministic data paths are eligible for this commit.
git add -A -- data
if git diff --cached --quiet; then
  jq -n \
    --arg run_id "$RUN_ID" \
    --arg completed_at "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
    --argjson collector_total "$COLLECTOR_TOTAL" \
    --slurpfile collection_failures "$COLLECTION_FAILURES_JSON" \
    '{
      run_id:$run_id,
      data_changed:false,
      commit:null,
      completed_at_utc:$completed_at,
      collector_total:$collector_total,
      collector_failed:($collection_failures[0] | length),
      collection_partial:(($collection_failures[0] | length) > 0),
      collection_failures:$collection_failures[0]
    }' \
    > "${STATUS_JSON}.tmp"
  chmod 0600 "${STATUS_JSON}.tmp"
  mv -f -- "${STATUS_JSON}.tmp" "$STATUS_JSON"
  exit 0
fi

CHANGED_PATHS="$WORK/changed-data-paths.txt"
git diff --cached --name-only -- data > "$CHANGED_PATHS"
git -c user.name="agent-bot" \
    -c user.email="agent-bot@users.noreply.github.com" \
    commit -q -m "update deterministic Ebola data: $(date -u +%Y-%m-%d)"

for attempt in 1 2 3; do
  git fetch -q origin "$BRANCH"
  if ! git rebase "origin/$BRANCH"; then
    git rebase --abort || true
    echo "collector rebase failed" >&2
    exit 1
  fi
  if git push -q origin "HEAD:$BRANCH"; then
    COMMIT="$(git rev-parse HEAD)"
    jq -n \
      --arg run_id "$RUN_ID" \
      --arg commit "$COMMIT" \
      --arg completed_at "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
      --argjson collector_total "$COLLECTOR_TOTAL" \
      --rawfile changed_paths "$CHANGED_PATHS" \
      --slurpfile collection_failures "$COLLECTION_FAILURES_JSON" \
      '{
        run_id:$run_id,
        data_changed:true,
        commit:$commit,
        completed_at_utc:$completed_at,
        changed_paths:($changed_paths|split("\n")|map(select(length>0))),
        collector_total:$collector_total,
        collector_failed:($collection_failures[0] | length),
        collection_partial:(($collection_failures[0] | length) > 0),
        collection_failures:$collection_failures[0]
      }' \
      > "${STATUS_JSON}.tmp"
    chmod 0600 "${STATUS_JSON}.tmp"
    mv -f -- "${STATUS_JSON}.tmp" "$STATUS_JSON"
    exit 0
  fi
  sleep $((attempt * 2))
done

echo "unable to push deterministic data after three attempts" >&2
exit 1
```

```bash
sudo chown root:root /opt/pipeline/collect-data.sh
sudo chmod 0755 /opt/pipeline/collect-data.sh
sudo bash -n /opt/pipeline/collect-data.sh
```

### 7e. Phase orchestrator

The phase orchestrator implements:

- News → Social in that order, both updating the same shared JSON files;
- four serialized offline-container report-summary agents after deterministic data
  changes, each receiving **only the reports missing from its own screening log**
  through a read-only selected-report view and skipped entirely when that set is
  empty;
- Flexible in its own later phase, after the report summaries, so its bundle
  carries the completed shared web-research state together with the summaries
  generated from tonight's data;
- four simultaneous Full forecast containers per data setting, using slots
  `01`–`04` and sharing selected read-only input mounts;
- all repository-only forecast agents sequentially after the Full waves;
- NoLimitsAll as an official online forecast subtask with its own `no-limits`
  data setting and slot `07`;
- automatic per-task model fallback with
  `gpt-6-astra:high -> gpt-5.6-sol:high -> gpt-5.6-terra:high ->
  gpt-5.6-luna:high`, with the task marked failed only if all four attempts fail;
- task audit metadata and nightly workflow-log entries whenever a completed task
  had to switch away from the primary model;
- one filename-matched prior reasoning file per forecast task and mode;
- transcript, reasoning, and forecast publication under new per-run trees.

Save as `/opt/pipeline/orchestrate.py`:

```python
#!/usr/bin/env python3
"""Phase-oriented orchestrator for the Ebola_data_Codex agent workflow."""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import fcntl
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from typing import Iterable, NoReturn

REPO = Path(os.environ.get("REPO", "/opt/Ebola_data_Codex"))
BRANCH = os.environ.get("BRANCH", "main")
AGENTS = Path(os.environ.get("AGENTS", "/opt/pipeline/agents"))
OFFLINE = Path(os.environ.get("OFFLINE", "/opt/pipeline/run-offline.sh"))
ONLINE = Path(os.environ.get("ONLINE", "/opt/pipeline/run-online.sh"))
TOKEN_BROKER = Path(os.environ.get("TOKEN_BROKER", "/opt/pipeline/make-online-token.sh"))
OFFLINE_FORECAST_CONFIG = Path(
    os.environ.get("OFFLINE_FORECAST_CONFIG", "/opt/pipeline/offline-forecast-config.toml")
)
OFFLINE_MOBILITY_CONFIG = Path(
    os.environ.get("OFFLINE_MOBILITY_CONFIG", "/opt/pipeline/offline-mobility-config.toml")
)
DEPLOY_KEY = Path(os.environ.get("DEPLOY_KEY", "/opt/pipeline/deploy_key"))
FAILED_ROOT = Path(os.environ.get("FAILED_ROOT", "/opt/pipeline/failed-runs"))
LOG_ROOT = Path(os.environ.get("LOG_ROOT", "/var/log/ebola-codex"))
RUN_STATE_ROOT = Path(os.environ.get("RUN_STATE_ROOT", "/var/lib/ebola-codex/runs"))
WORKFLOW_LOG = Path(
    os.environ.get(
        "AGENT_WORKFLOW_LOG",
        "/home/iru-mls/Desktop/agent_workflow_log.txt",
    )
)
WORKFLOW_LOG_OWNER = os.environ.get("AGENT_WORKFLOW_LOG_OWNER", "iru-mls")
ONLINE_AUTH_SLOTS = ("01", "02", "03", "04", "05", "06")
NO_LIMITS_AUTH_SLOT = "07"
# Reject "." and ".." explicitly: run ids become path components.
RUN_ID_RE = re.compile(r"^(?!\.{1,2}$)[A-Za-z0-9._-]+$")
FAILURE_HINT_RE = re.compile(
    r"(error|failed|timeout|service unavailable|websocket|model|capacity|flagged|risk)",
    re.IGNORECASE,
)
AUDIT_RE = re.compile(
    r"(?:failed-run|validation-failure) audit retained at (?P<path>\S+)"
)
FORECAST_FAILURE_RE = re.compile(
    r"orchestrate\.py: forecast subtask failed: (?P<label>[^:]+): (?P<reason>.*)$"
)

# Seeded into the report-summaries workspace. data/web_research is deliberately
# absent: it belongs to the weekly-research phases, and no report agent reads or
# writes it.
SUMMARY_PATHS = (
    "data/npi-summaries",
    "data/pharma-summaries",
    "data/spread-summaries",
    "data/context-summaries",
)
REPORT_TASKS = (
    ("npi", "SummarizeNPI.md", "data/npi-summaries"),
    ("pharma", "SummarizePharma.md", "data/pharma-summaries"),
    ("spread", "SummarizeSpread.md", "data/spread-summaries"),
    ("context", "SummarizeContext.md", "data/context-summaries"),
)
REPORT_SUMMARY_FILES = {
    "npi": "npi_summary.json",
    "pharma": "pharma_summary.json",
    "spread": "spread_summary.json",
    "context": "context_summary.json",
}
SHARED_WEB_RESEARCH_FILES = frozenset(
    {
        "screened_sources.json",
        "acceptance_summary.json",
        "effectiveness_summary.json",
        "other_findings_summary.json",
    }
)
FLEXIBLE_WEB_RESEARCH_FILES = frozenset(
    {"flexible_screened_sources.json", "flexible_summary.json"}
)
# Flexible judges remaining gaps against the completed shared web research plus
# the current report summaries, so its bundle carries these repository paths.
FLEXIBLE_CONTEXT_PATHS = (
    "data/processed",
    "data/npi-summaries",
    "data/pharma-summaries",
    "data/spread-summaries",
    "data/context-summaries",
)
FLEXIBLE_AUTH_SLOT = "03"
RAW_REPORT_SUFFIXES = {
    suffix.strip().lower()
    for suffix in os.environ.get(
        "RAW_REPORT_SUFFIXES",
        ".pdf",
    ).split(",")
    if suffix.strip()
}
RAW_REPORT_SOURCE_DIRS = {
    name.strip().lower()
    for name in os.environ.get(
        "RAW_REPORT_SOURCE_DIRS",
        "africacdc_reports,who_reports,insp_reports",
    ).split(",")
    if name.strip()
}
RAW_REPORT_HELPER_NAMES = {
    "readme.md",
    "manifest.json",
    "metadata.json",
    "metadata.yaml",
    "metadata.yml",
    "process.py",
}
SETTINGS = ("counts-only", "counts-report-summaries", "all-data")
# Scheduled standalone tasks plus the combined forecast. Turning points and
# spillover remain outputs of "all" and NoLimitsAll, without separate calls.
FORECAST_TASKS = (
    "numbers",
    "underreporting",
    "late-reporting",
    "all",
)
NO_LIMITS_SETTING = "no-limits"
NO_LIMITS_TASK = "all"
NO_LIMITS_MODE = "online"
NO_LIMITS_AGENT = "NoLimitsAll.md"
FORECAST_RECOVERY_ROOT = Path(
    os.environ.get("FORECAST_RECOVERY_ROOT", "/var/lib/ebola-codex/forecast-recovery")
)
FORECAST_AGENT_PREFIXES = {
    "counts-only": "ForecastCountsOnly",
    "counts-report-summaries": "ForecastCountsReportSummaries",
    "all-data": "ForecastAllData",
}
FORECAST_TASK_AGENT_SUFFIXES = {
    "numbers": "Numbers",
    "turning-points": "TurningPoints",
    "spillover": "Spillover",
    "underreporting": "Underreporting",
    "late-reporting": "LateReporting",
    "all": "All",
}
FORECAST_AGENTS = {
    (setting, task, mode): (
        f"{prefix}{FORECAST_TASK_AGENT_SUFFIXES[task]}"
        f"{'Full' if mode == 'online' else ''}.md"
    )
    for setting, prefix in FORECAST_AGENT_PREFIXES.items()
    for task in FORECAST_TASKS
    for mode in ("offline", "online")
}
FORECAST_PRIOR_STEMS = {
    "numbers": "numbers-forecast",
    "turning-points": "turning-point-forecast",
    "spillover": "spread-forecast",
    "underreporting": "underreporting",
    "late-reporting": "future-underreporting",
    "all": "all-forecast",
}
FORECAST_INDEX_REL = "forecasts/index.jsonl"
FORECAST_INDEX_SCHEMA = "forecast-index-v1"
PERSISTENT_CODE_SUFFIXES = (".awk", ".ipynb", ".jl", ".py", ".r", ".sh", ".sql")
TMP_CODE_REFERENCE_RE = re.compile(
    r"(?<![A-Za-z0-9_.-])(?:/work/)?tmp/[A-Za-z0-9._/-]+"
    r"\.(?:awk|ipynb|jl|py|r|sh|sql)\b",
    re.IGNORECASE,
)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace(
        "+00:00", "Z"
    )


def fail(message: str) -> NoReturn:
    raise RuntimeError(message)


def parse_model_chain(raw: str) -> tuple[tuple[str, str], ...]:
    chain: list[tuple[str, str]] = []
    for index, chunk in enumerate(raw.split(","), start=1):
        item = chunk.strip()
        if not item:
            continue
        if ":" in item:
            model, reasoning_effort = item.split(":", 1)
        else:
            model, reasoning_effort = item, "high"
        model = model.strip()
        reasoning_effort = reasoning_effort.strip() or "high"
        if not model:
            fail(f"invalid CODEX_MODEL_FALLBACK_CHAIN entry #{index}: {chunk!r}")
        chain.append((model, reasoning_effort))
    if not chain:
        fail("CODEX_MODEL_FALLBACK_CHAIN must contain at least one model")
    return tuple(chain)


MODEL_FALLBACK_CHAIN = parse_model_chain(
    os.environ.get(
        "CODEX_MODEL_FALLBACK_CHAIN",
        "gpt-6-astra:high,gpt-5.6-sol:high,gpt-5.6-terra:high,gpt-5.6-luna:high",
    )
)
NO_LIMITS_MODEL_CHAIN = parse_model_chain(
    os.environ.get(
        "CODEX_NO_LIMITS_MODEL_CHAIN",
        "gpt-5.6-sol:high,gpt-5.6-terra:high,gpt-5.6-luna:high",
    )
)


def run(
    args: list[str],
    *,
    cwd: Path | None = None,
    env: dict[str, str] | None = None,
    check: bool = True,
    capture: bool = False,
) -> subprocess.CompletedProcess[str]:
    completed = subprocess.run(
        args,
        cwd=cwd,
        env=env,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
        check=False,
    )
    if check and completed.returncode != 0:
        detail = (completed.stderr or completed.stdout or "").strip()
        raise RuntimeError(f"command failed ({completed.returncode}): {' '.join(args)}\n{detail}")
    return completed


def git_env() -> dict[str, str]:
    env = os.environ.copy()
    env["GIT_SSH_COMMAND"] = (
        f"ssh -i {DEPLOY_KEY} -o IdentitiesOnly=yes "
        "-o StrictHostKeyChecking=accept-new"
    )
    return env


def acquire_global_lock() -> object:
    lock_path = Path("/run/lock/ebola-codex-pipeline.lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    handle = lock_path.open("a+")
    fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
    return handle


def validate_installation(required_agents: Iterable[str]) -> None:
    if not (REPO / ".git").is_dir():
        fail(f"not a Git checkout: {REPO}")
    for executable in (OFFLINE, ONLINE, TOKEN_BROKER):
        if not executable.is_file() or not os.access(executable, os.X_OK):
            fail(f"missing executable: {executable}")
    for name in required_agents:
        path = AGENTS / name
        if not path.is_file() or path.is_symlink():
            fail(f"missing agent prompt: {path}")


def sync_repo() -> None:
    env = git_env()
    # Clear any interrupted rebase from an earlier crash before touching HEAD.
    run(["git", "rebase", "--abort"], cwd=REPO, env=env, check=False, capture=True)
    run(["git", "fetch", "-q", "origin", BRANCH], cwd=REPO, env=env)
    run(["git", "checkout", "-q", BRANCH], cwd=REPO, env=env)
    run(["git", "reset", "--hard", "-q", f"origin/{BRANCH}"], cwd=REPO, env=env)
    run(["git", "clean", "-ffdq"], cwd=REPO, env=env)


def git_value(*args: str) -> str:
    return run(["git", *args], cwd=REPO, env=git_env(), capture=True).stdout.strip()


def assert_checkout_frozen(source_commit: str) -> None:
    current = git_value("rev-parse", "HEAD")
    if current != source_commit:
        fail(f"checkout moved during agent execution: {source_commit} -> {current}")
    dirty = git_value("status", "--porcelain")
    if dirty:
        fail(f"checkout changed during read-only agent execution:\n{dirty}")


def commit_and_push(paths: list[str], message: str) -> bool:
    env = git_env()
    run(["git", "add", "-A", "--", *paths], cwd=REPO, env=env)
    changed = run(
        ["git", "diff", "--cached", "--quiet"], cwd=REPO, env=env, check=False
    ).returncode != 0
    if not changed:
        return False
    run(
        [
            "git",
            "-c",
            "user.name=agent-bot",
            "-c",
            "user.email=agent-bot@users.noreply.github.com",
            "commit",
            "-q",
            "-m",
            message,
        ],
        cwd=REPO,
        env=env,
    )
    for attempt in range(1, 4):
        run(["git", "fetch", "-q", "origin", BRANCH], cwd=REPO, env=env)
        rebased = run(
            ["git", "rebase", f"origin/{BRANCH}"], cwd=REPO, env=env, check=False
        )
        if rebased.returncode != 0:
            # Leave no rebase-merge directory behind. A half-applied rebase would
            # make every later sync_repo and commit_and_push fail until somebody
            # aborts it by hand.
            run(["git", "rebase", "--abort"], cwd=REPO, env=env, check=False, capture=True)
            fail(f"git rebase onto origin/{BRANCH} failed; nothing was published")
        pushed = run(
            ["git", "push", "-q", "origin", BRANCH], cwd=REPO, env=env, check=False
        )
        if pushed.returncode == 0:
            return True
        time.sleep(2 * attempt)
    fail("git push failed after three attempts")


def copy_rel(source_root: Path, rel: str, destination_root: Path) -> None:
    source = source_root / rel
    destination = destination_root / rel
    if source.is_symlink():
        fail(f"refusing symlink source: {source}")
    if source.is_dir():
        destination.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, destination, dirs_exist_ok=True, symlinks=False)
    elif source.is_file():
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    elif source.exists():
        fail(f"refusing special source: {source}")


def link_or_copy(source: Path, destination: Path) -> None:
    try:
        os.link(source, destination)
    except OSError:
        # A pending-report view normally costs only metadata. If /tmp and the
        # checkout are on different filesystems, copy only the selected report
        # and grant the repository-read group access to that temporary inode.
        shutil.copy2(source, destination)
        os.chown(destination, 0, REPO.stat().st_gid, follow_symlinks=False)
        os.chmod(destination, 0o440, follow_symlinks=False)


def link_files(source_root: Path, rels: list[str], destination_root: Path) -> None:
    """Create a temporary view containing only explicitly selected files."""
    for raw in rels:
        rel = Path(raw)
        source = source_root / rel
        if source.is_symlink() or not source.is_file():
            fail(f"refusing non-regular selected input: {source}")
        destination = destination_root / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        link_or_copy(source, destination)


def copy_named_files(source: Path, destination: Path, names: Iterable[str]) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    for name in sorted(names):
        item = source / name
        if item.is_symlink():
            fail(f"refusing symlink source: {item}")
        if item.is_file():
            shutil.copy2(item, destination / name)
        elif item.exists():
            fail(f"refusing non-file state item: {item}")


def write_mount_manifest(
    bundle: Path,
    readonly: list[tuple[Path, str]],
    *,
    selection: dict[str, object] | None = None,
) -> Path:
    """Write the sibling manifest consumed by the container runner.

    The bundle itself contains only small mutable state and metadata. Each tuple
    exposes one selected host file or directory read-only at its repo-relative
    target inside /work.
    """
    bundle.mkdir(parents=True, exist_ok=True)
    manifest = Path(f"{bundle}.mounts.json")
    document: dict[str, object] = {
        "manifest_version": 1,
        "readonly": [
            {"source": str(source), "target": target}
            for source, target in readonly
        ],
    }
    if selection is not None:
        document["selection"] = selection
    manifest.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
    return manifest


def screened_file_names(summary_dir: Path) -> set[str]:
    """File names already recorded in a summary agent's own screening log."""
    path = summary_dir / "screened_reports.json"
    if not path.is_file():
        return set()
    try:
        records = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"cannot read screening log {path}: {exc}") from exc
    if not isinstance(records, list):
        fail(f"screening log must contain a JSON array: {path}")
    names: set[str] = set()
    for record in records:
        if isinstance(record, dict) and isinstance(record.get("file_name"), str):
            names.add(record["file_name"])
    return names


def is_raw_report_file(raw_root: Path, path: Path) -> bool:
    name = path.name.lower()
    if name in RAW_REPORT_HELPER_NAMES:
        return False
    if path.suffix.lower() not in RAW_REPORT_SUFFIXES:
        return False
    if RAW_REPORT_SOURCE_DIRS:
        try:
            rel = path.relative_to(raw_root)
        except ValueError:
            return False
        source_parts = {part.lower() for part in rel.parts[:-1]}
        if not (source_parts & RAW_REPORT_SOURCE_DIRS):
            return False
    return True


def pending_report_paths(raw_root: Path, screened: set[str]) -> list[str]:
    """Repository-relative paths of reports this agent has not screened yet.

    The agents key their screening logs on the bare file name, so the pending set
    is computed on bare names too. A name appearing twice under different
    subdirectories is ambiguous for the agent as well; both copies are included
    and the collision is reported.
    """
    if not raw_root.is_dir():
        return []
    by_name: dict[str, list[str]] = {}
    for dirpath, dirnames, filenames in os.walk(raw_root, followlinks=False):
        base = Path(dirpath)
        dirnames[:] = [d for d in dirnames if not (base / d).is_symlink()]
        for name in filenames:
            entry = base / name
            if (
                entry.is_symlink()
                or not entry.is_file()
                or not is_raw_report_file(raw_root, entry)
            ):
                continue
            by_name.setdefault(name, []).append(
                entry.relative_to(raw_root.parent.parent).as_posix()
            )
    pending: list[str] = []
    for name in sorted(by_name):
        if name in screened:
            continue
        if len(by_name[name]) > 1:
            print(
                f"orchestrate.py: warning: report name {name!r} occurs "
                f"{len(by_name[name])} times under data/raw; the agents' screening "
                "logs cannot distinguish them",
                file=sys.stderr,
            )
        pending.extend(sorted(by_name[name]))
    return pending


def require_json_array(path: Path) -> list[object]:
    if not path.is_file():
        fail(f"agent did not create required file: {path}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"invalid JSON output {path}: {exc}") from exc
    if not isinstance(value, list):
        fail(f"agent output must be a JSON array: {path}")
    return value


def validate_report_state(
    task: str,
    state_dir: Path,
    screened_before: set[str],
    pending: list[str],
) -> None:
    require_json_array(state_dir / "screened_reports.json")
    require_json_array(state_dir / REPORT_SUMMARY_FILES[task])
    screened_after = screened_file_names(state_dir)
    newly_screened = screened_after - screened_before
    pending_names = {Path(path).name for path in pending}
    if not (newly_screened & pending_names):
        fail(f"{task} report-summary agent did not mark any pending reports screened")


def apply_overlay(source: Path, destination: Path) -> None:
    if not source.exists():
        return
    if not source.is_dir() or source.is_symlink():
        fail(f"invalid overlay: {source}")
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination, dirs_exist_ok=True, symlinks=False)


def harden_repository_path(path: Path) -> None:
    """Keep published checkout paths root-owned, group-readable, and private."""
    gid = REPO.stat().st_gid
    paths = [path]
    if path.is_dir() and not path.is_symlink():
        paths.extend(path.rglob("*"))
    for item in paths:
        if item.is_symlink():
            fail(f"refusing symlink in published repository tree: {item}")
        st = item.stat()
        os.chown(item, 0, gid, follow_symlinks=False)
        mode = st.st_mode & 0o7777
        if item.is_dir():
            os.chmod(item, (mode | 0o2750) & ~0o007, follow_symlinks=False)
        elif item.is_file():
            os.chmod(item, (mode | 0o640) & ~0o007, follow_symlinks=False)
        else:
            fail(f"refusing special published path: {item}")


def replace_tree(source: Path, destination: Path, run_id: str) -> None:
    if not source.is_dir() or source.is_symlink():
        fail(f"invalid replacement source: {source}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.parent / f".{destination.name}.{run_id}.new"
    shutil.rmtree(temporary, ignore_errors=True)
    shutil.copytree(source, temporary, symlinks=False)
    if destination.exists() or destination.is_symlink():
        if destination.is_dir() and not destination.is_symlink():
            shutil.rmtree(destination)
        else:
            destination.unlink()
    temporary.rename(destination)
    harden_repository_path(destination)


def copy_fresh_tree(source: Path, destination: Path) -> None:
    if not source.is_dir() or source.is_symlink():
        fail(f"invalid publish source: {source}")
    if destination.exists() or destination.is_symlink():
        fail(f"publish destination already exists: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination, symlinks=False)
    harden_repository_path(destination)


def write_bundle_metadata(bundle: Path, available_at: str, setting: str) -> None:
    bundle.mkdir(parents=True, exist_ok=True)
    (bundle / "bundle-metadata.json").write_text(
        json.dumps(
            {
                "available_at": available_at,
                "schema_version": "ebola-codex-bundle-v2",
                "data_setting": setting,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def make_prompt(
    source: Path,
    destination: Path,
    *,
    mode: str,
    setting: str,
    output_paths: str,
    run_date: str,
    issue_time: str,
    extra_contract: str = "",
) -> None:
    forecast_task = setting in SETTINGS or setting == NO_LIMITS_SETTING
    if forecast_task:
        written = " and ".join(f"`{path}/`" for path in output_paths.split(","))
        # A same-date rerun would otherwise collide with the read-only prior.
        prior_note = (
            " If it has the same filename as the reasoning file you must write (a rerun on "
            "the same date), save yours with the next free `_vN` suffix."
        )
    else:
        written = f"**{output_paths}**"
        prior_note = ""
    prior_rule = (
        "- A prior reasoning file for this exact setting, mode, and task, when available, "
        "is mounted read-only in `reasoning/` under its original filename. Discover it "
        f"using the filename convention in this prompt.{prior_note}\n"
        if forecast_task else ""
    )
    if setting in ("weekly-web-research", "weekly-web-research-flexible"):
        allowed = (
            FLEXIBLE_WEB_RESEARCH_FILES
            if setting == "weekly-web-research-flexible"
            else SHARED_WEB_RESEARCH_FILES
        )
        filenames = ", ".join(f"`data/web_research/{name}`" for name in sorted(allowed))
        write_rule = (
            f"The only persistent output files you may create or modify are: {filenames}. "
            "Each must remain a valid UTF-8 JSON array. Do not create any other file or "
            "subdirectory under `data/web_research/`, including dated run reports, "
            "logs, backups, or scripts. Put completion counts and skipped-source "
            "explanations in your final response, not in a new file. Put all scratch "
            "work, scripts, and temporary files under `tmp/`."
        )
    elif not forecast_task:
        write_rule = (
            f"Write persistent results only to the output files specified by this prompt "
            f"within {written}. Put completion notes in your final response. Put all "
            "scratch work, scripts, caches, and temporary files under `tmp/`."
        )
    elif mode == "offline":
        # Offline forecast prompts forbid code; the validator rejects cited tmp/ paths.
        write_rule = (
            f"Write persistent results only below {written}. Put any scratch notes below "
            "`tmp/`, and do not cite `tmp/` paths in the reasoning."
        )
    else:
        write_rule = (
            f"Write persistent results only below: {written}. Put reproducibility scripts, "
            "validation scripts, or other generated code cited by the reasoning below "
            "`reasoning/code/`, and cite that persistent path in the Markdown. Put caches and "
            "throwaway intermediate calculations below `tmp/`."
        )
    contract = f"""

---

## Pipeline runtime contract

- Current UTC date for this run: **{run_date}**.
- Shared issue time for the frozen data: **{issue_time}**.
{prior_rule}- The current directory is a repository-shaped isolated workspace. Use the paths specified by this prompt exactly for current inputs and outputs.
- {write_rule}
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host handles validated output after the task succeeds.
{extra_contract}"""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(source.read_text(encoding="utf-8") + contract, encoding="utf-8")
    destination.chmod(0o444)


def run_agent(
    *,
    runner: Path,
    agent_name: str,
    task: str,
    mode: str,
    setting: str,
    bundle: Path,
    output_paths: str,
    run_date: str,
    issue_time: str,
    prompts: Path,
    results: Path,
    result_key: str,
    token_bundle: Path | None = None,
    start_barrier: threading.Barrier | None = None,
    extra_env: dict[str, str] | None = None,
    extra_contract: str = "",
    model_chain: tuple[tuple[str, str], ...] | None = None,
) -> Path:
    prompt = prompts / f"{result_key}.md"
    make_prompt(
        AGENTS / agent_name,
        prompt,
        mode=mode,
        setting=setting,
        output_paths=output_paths,
        run_date=run_date,
        issue_time=issue_time,
        extra_contract=extra_contract,
    )
    attempt_records: list[dict[str, object]] = []
    selected_model_chain = model_chain or MODEL_FALLBACK_CHAIN
    total_attempts = len(selected_model_chain)

    def write_model_selection(result: Path) -> None:
        completed = next(
            (
                record
                for record in attempt_records
                if record.get("status") == "completed"
            ),
            None,
        )
        if not isinstance(completed, dict) or not attempt_records:
            return
        first = attempt_records[0] if isinstance(attempt_records[0], dict) else {}
        payload = {
            "selected_model": str(completed.get("model") or ""),
            "selected_reasoning_effort": str(
                completed.get("reasoning_effort") or ""
            ),
            "selected_attempt": int(completed.get("attempt") or len(attempt_records)),
            "attempt_count": len(attempt_records),
            "fallback_used": (
                str(completed.get("model") or "") != str(first.get("model") or "")
                or str(completed.get("reasoning_effort") or "")
                != str(first.get("reasoning_effort") or "")
            ),
            "attempts": attempt_records,
        }
        audit_dir = result / "_pipeline"
        if not audit_dir.is_dir():
            fail(f"task result has no _pipeline audit directory: {result}")
        (audit_dir / "model-selection.json").write_text(
            json.dumps(payload, indent=2) + "\n",
            encoding="utf-8",
        )

    def capacity_retry_config() -> tuple[int, int]:
        try:
            retry_count = int(os.environ.get("CODEX_MODEL_CAPACITY_RETRIES", "5"))
            delay_seconds = int(
                os.environ.get("CODEX_MODEL_CAPACITY_RETRY_DELAY_SECONDS", "60")
            )
        except ValueError:
            fail(
                "CODEX_MODEL_CAPACITY_RETRIES and "
                "CODEX_MODEL_CAPACITY_RETRY_DELAY_SECONDS must be integers"
            )
        return max(0, retry_count), max(0, delay_seconds)

    def fresh_attempt_bundle(attempt_number: int, run_number: int) -> Path:
        retry_suffix = "" if run_number == 1 else f"-capacity-retry-{run_number - 1:02d}"
        attempt_bundle = (
            bundle.parent / f"{bundle.name}.attempt-{attempt_number:02d}{retry_suffix}"
        )
        if attempt_bundle.exists() or attempt_bundle.is_symlink():
            if attempt_bundle.is_dir() and not attempt_bundle.is_symlink():
                shutil.rmtree(attempt_bundle)
            else:
                attempt_bundle.unlink()
        shutil.copytree(bundle, attempt_bundle, symlinks=False)
        manifest = Path(f"{bundle}.mounts.json")
        if manifest.exists():
            if manifest.is_symlink() or not manifest.is_file():
                fail(f"invalid read-only mount manifest: {manifest}")
            shutil.copy2(manifest, Path(f"{attempt_bundle}.mounts.json"))
        return attempt_bundle

    def run_runner(args: list[str], env: dict[str, str]) -> subprocess.CompletedProcess[str]:
        completed = subprocess.run(
            args,
            env=env,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if completed.stdout:
            print(completed.stdout, end="", file=sys.stdout)
        if completed.stderr:
            print(completed.stderr, end="", file=sys.stderr)
        return completed

    def audit_dirs_from_completed(
        completed: subprocess.CompletedProcess[str],
    ) -> list[Path]:
        text = "\n".join(part for part in (completed.stdout, completed.stderr) if part)
        return [Path(match.group("path")) for match in AUDIT_RE.finditer(text)]

    def runner_failure_messages(
        completed: subprocess.CompletedProcess[str],
    ) -> list[str]:
        messages: list[str] = []
        for audit_dir in audit_dirs_from_completed(completed):
            for message in failure_messages_from_audit(audit_dir, limit=5):
                append_unique(messages, message)
        return messages

    def is_capacity_failure(completed: subprocess.CompletedProcess[str]) -> bool:
        text = "\n".join(
            part
            for part in (
                completed.stdout,
                completed.stderr,
                *runner_failure_messages(completed),
            )
            if part
        ).lower()
        return "selected model is at capacity" in text or "server_overloaded" in text

    def runner_error_message(
        args: list[str],
        completed: subprocess.CompletedProcess[str],
    ) -> str:
        details: list[str] = []
        detail = (completed.stderr or completed.stdout or "").strip()
        if detail:
            details.append(detail)
        details.extend(runner_failure_messages(completed))
        message = f"command failed ({completed.returncode}): {' '.join(args)}"
        if details:
            message += "\n" + "\n".join(details)
        return message

    capacity_retry_count, capacity_retry_delay = capacity_retry_config()

    for attempt_number, (model, reasoning_effort) in enumerate(
        selected_model_chain,
        start=1,
    ):
        env = os.environ.copy()
        if extra_env:
            env.update(extra_env)
        if token_bundle is not None:
            env["CODEX_TOKEN_BUNDLE"] = str(token_bundle)
        env["CODEX_MODEL"] = model
        env["CODEX_MODEL_REASONING_EFFORT"] = reasoning_effort
        env["CODEX_MODEL_ATTEMPT"] = str(attempt_number)
        env["CODEX_MODEL_ATTEMPT_COUNT"] = str(total_attempts)

        result = results / result_key / f"attempt-{attempt_number:02d}"
        result.parent.mkdir(parents=True, exist_ok=True)
        run_number = 1
        while True:
            attempt_bundle = fresh_attempt_bundle(attempt_number, run_number)
            args = [str(runner), str(prompt), str(attempt_bundle), str(result), output_paths]
            if start_barrier is not None and attempt_number == 1 and run_number == 1:
                start_barrier.wait(timeout=120)
            completed = run_runner(args, env)
            if completed.returncode == 0:
                break

            message = " ".join(runner_error_message(args, completed).split())
            if len(message) > 1200:
                message = message[:1197] + "..."
            capacity_retry = (
                is_capacity_failure(completed)
                and run_number <= capacity_retry_count
            )
            if capacity_retry:
                print(
                    f"orchestrate.py: {setting}/{mode}/{task}: model attempt "
                    f"{attempt_number}/{total_attempts} hit model capacity on "
                    f"{model}/{reasoning_effort}; retrying in "
                    f"{capacity_retry_delay}s "
                    f"({run_number}/{capacity_retry_count})",
                    file=sys.stderr,
                    flush=True,
                )
                if capacity_retry_delay:
                    time.sleep(capacity_retry_delay)
                run_number += 1
                continue

            attempt_records.append(
                {
                    "attempt": attempt_number,
                    "model": model,
                    "reasoning_effort": reasoning_effort,
                    "status": "failed",
                    "capacity_retries_used": run_number - 1,
                    "reason": message,
                }
            )
            print(
                f"orchestrate.py: {setting}/{mode}/{task}: model attempt "
                f"{attempt_number}/{total_attempts} failed on "
                f"{model}/{reasoning_effort}: {message}",
                file=sys.stderr,
            )
            break
        if completed.returncode != 0:
            continue

        attempt_records.append(
            {
                "attempt": attempt_number,
                "model": model,
                "reasoning_effort": reasoning_effort,
                "status": "completed",
                "capacity_retries_used": run_number - 1,
            }
        )
        write_model_selection(result)
        if attempt_number > 1:
            print(
                f"orchestrate.py: {setting}/{mode}/{task}: completed with "
                f"fallback model {model}/{reasoning_effort} on attempt "
                f"{attempt_number}/{total_attempts}",
                file=sys.stderr,
            )
        return result

    details = "; ".join(
        f"{record.get('model')}/{record.get('reasoning_effort')}: "
        f"{record.get('reason', record.get('status', 'unknown'))}"
        for record in attempt_records
    )
    raise RuntimeError(
        f"all model attempts failed for {setting}/{mode}/{task}: "
        f"{details or 'unknown error'}"
    )


def archive_log(result: Path, destination: Path) -> None:
    source = result / "_pipeline"
    if not source.is_dir():
        fail(f"task result has no _pipeline audit directory: {result}")
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination, dirs_exist_ok=True, symlinks=False)


def archive_validation_failure(
    *,
    result: Path,
    phase: str,
    run_id: str,
    label: str,
    reason: str,
) -> None:
    destination = (
        FAILED_ROOT
        / f"{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{phase}-{label}-{os.getpid()}"
    )
    destination.mkdir(mode=0o700, parents=True, exist_ok=False)
    files: list[str] = []
    if result.exists():
        # Preserve rejected links as links; never follow them while archiving.
        shutil.copytree(result, destination / "result", symlinks=True)
        files = sorted(
            path.relative_to(result).as_posix()
            for path in result.rglob("*")
            if path.is_file() and not path.is_symlink()
        )
    (destination / "run-id.txt").write_text(run_id + "\n", encoding="utf-8")
    (destination / "result-files.txt").write_text(
        "\n".join(files) + ("\n" if files else ""),
        encoding="utf-8",
    )
    (destination / "failure-reason.txt").write_text(reason + "\n", encoding="utf-8")
    for item in [destination, *destination.rglob("*")]:
        if item.is_symlink():
            continue
        mode = item.stat().st_mode & 0o7777
        os.chmod(item, mode & ~0o077)
    print(f"validation-failure audit retained at {destination}", file=sys.stderr)


def read_json_file(path: Path) -> dict[str, object] | None:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return payload if isinstance(payload, dict) else None


def collect_status_for_run(run_id: str) -> dict[str, object] | None:
    candidates: list[Path] = []
    match = re.search(r"(\d{4}-\d{2}-\d{2})$", run_id)
    if match:
        candidates.append(RUN_STATE_ROOT / match.group(1) / "collect-status.json")
    try:
        for marker in RUN_STATE_ROOT.glob("*/run-id"):
            try:
                if marker.read_text(encoding="utf-8").strip() == run_id:
                    candidates.append(marker.parent / "collect-status.json")
            except OSError:
                continue
    except OSError:
        pass

    seen: set[Path] = set()
    for candidate in candidates:
        if candidate in seen:
            continue
        seen.add(candidate)
        payload = read_json_file(candidate)
        if payload is not None:
            return payload
    return None


def int_field(payload: dict[str, object], key: str, default: int = 0) -> int:
    try:
        return int(payload.get(key, default))
    except (TypeError, ValueError):
        return default


def brief_message(value: object, limit: int = 700) -> str:
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        text = json.dumps(value, sort_keys=True)
    else:
        text = str(value)
    text = " ".join(text.split())
    if len(text) > limit:
        return text[: limit - 3] + "..."
    return text


def append_unique(messages: list[str], value: object) -> None:
    message = brief_message(value)
    if message and message not in messages:
        messages.append(message)


def collect_event_failure_messages(
    payload: dict[str, object],
    messages: list[str],
) -> None:
    event_type = str(payload.get("type") or "")
    if event_type == "turn.failed":
        error = payload.get("error")
        if isinstance(error, dict):
            append_unique(messages, error.get("message") or error)
        else:
            append_unique(messages, payload.get("message") or error)
    elif event_type == "item.completed":
        item = payload.get("item")
        if isinstance(item, dict) and item.get("type") == "error":
            append_unique(messages, item.get("message") or item)
    elif event_type == "error":
        append_unique(messages, payload.get("message") or payload.get("error") or payload)

    nested = payload.get("payload")
    if isinstance(nested, dict):
        collect_event_failure_messages(nested, messages)


def failure_messages_from_audit(audit_dir: Path, limit: int = 3) -> list[str]:
    messages: list[str] = []
    events = audit_dir / "events.jsonl"
    if events.is_file():
        try:
            with events.open(encoding="utf-8") as handle:
                for line in handle:
                    try:
                        payload = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if isinstance(payload, dict):
                        collect_event_failure_messages(payload, messages)
                    if len(messages) >= limit:
                        break
        except OSError:
            pass

    stderr = audit_dir / "stderr.log"
    if not messages and stderr.is_file():
        try:
            with stderr.open(encoding="utf-8", errors="replace") as handle:
                for line in handle:
                    if FAILURE_HINT_RE.search(line):
                        append_unique(messages, line)
                    if len(messages) >= limit:
                        break
        except OSError:
            pass

    reason = audit_dir / "failure-reason.txt"
    if reason.is_file():
        try:
            text = reason.read_text(encoding="utf-8", errors="replace")
        except OSError:
            text = ""
        if not messages:
            append_unique(messages, text)
        elif "codex/container exit status 1" not in text:
            append_unique(messages, text)

    return messages[:limit]


def phase_from_log_name(run_id: str, log_path: Path) -> str:
    prefix = f"{run_id}-"
    name = log_path.name
    if name.startswith(prefix) and name.endswith(".log"):
        phase = name[len(prefix) : -4]
    else:
        phase = log_path.stem
    return {
        "research": "weekly-research",
        "research-flexible": "weekly-research-flexible",
    }.get(phase, phase)


def collect_model_fallbacks(agent_root: Path) -> list[str]:
    if not agent_root.is_dir():
        return []
    fallbacks: list[str] = []
    for selection in sorted(agent_root.rglob("model-selection.json")):
        payload = read_json_file(selection)
        if payload is None or not payload.get("fallback_used"):
            continue
        attempts = payload.get("attempts")
        if isinstance(attempts, list) and attempts and isinstance(attempts[0], dict):
            first = attempts[0]
            initial_model = str(first.get("model") or "unknown")
            initial_effort = str(first.get("reasoning_effort") or "unknown")
            attempt_count = len(attempts)
        else:
            initial_model = "unknown"
            initial_effort = "unknown"
            attempt_count = 0
        selected_model = str(payload.get("selected_model") or "unknown")
        selected_effort = str(
            payload.get("selected_reasoning_effort") or "unknown"
        )
        selected_attempt = int_field(payload, "selected_attempt", attempt_count or 1)
        total_attempts = int_field(payload, "attempt_count", attempt_count or selected_attempt)
        label = "/".join(selection.relative_to(agent_root).parts[:-1]) or selection.parent.name
        fallbacks.append(
            f"{label}: {initial_model}/{initial_effort} -> "
            f"{selected_model}/{selected_effort} "
            f"(attempt {selected_attempt} of {total_attempts})"
        )
    return fallbacks


def collect_failure_audits(run_id: str) -> tuple[dict[str, list[Path]], dict[str, list[Path]]]:
    by_forecast_label: dict[str, list[Path]] = {}
    by_phase: dict[str, list[Path]] = {}
    for log_path in sorted(LOG_ROOT.glob(f"{run_id}-*.log")):
        phase = phase_from_log_name(run_id, log_path)
        try:
            lines = log_path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for index, line in enumerate(lines):
            audit_match = AUDIT_RE.search(line)
            if not audit_match:
                continue
            audit_path = Path(audit_match.group("path"))
            forecast_label = None
            if phase == "forecasts":
                for nearby in lines[index + 1 : index + 9]:
                    forecast_match = FORECAST_FAILURE_RE.search(nearby)
                    if forecast_match:
                        forecast_label = forecast_match.group("label")
                        break
            if forecast_label:
                paths = by_forecast_label.setdefault(forecast_label, [])
            else:
                paths = by_phase.setdefault(phase, [])
            if audit_path not in paths:
                paths.append(audit_path)
    return by_forecast_label, by_phase


def record_phase_status(run_id: str, phase: str, status: str, reason: str = "") -> None:
    """Persist host-side failures even when no container or task audit exists."""
    LOG_ROOT.mkdir(parents=True, exist_ok=True)
    destination = LOG_ROOT / f"{run_id}-{phase}.status.json"
    payload = {
        "run_id": run_id, "phase": phase, "status": status,
        "updated_at_utc": utc_now(), "reason": reason,
    }
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=LOG_ROOT,
                                     prefix=".phase-status-", delete=False) as handle:
        temporary = Path(handle.name)
        try:
            json.dump(payload, handle, indent=2)
            handle.write("\n")
            handle.flush()
            os.replace(temporary, destination)
        finally:
            temporary.unlink(missing_ok=True)


def collect_phase_statuses(run_id: str) -> dict[str, dict[str, object]]:
    records: dict[str, dict[str, object]] = {}
    for path in LOG_ROOT.glob(f"{run_id}-*.status.json"):
        record = read_json_file(path)
        if record and record.get("run_id") == run_id and isinstance(record.get("phase"), str):
            records[str(record["phase"])] = record
    return records


def forecast_label(item: object) -> str:
    if not isinstance(item, dict):
        return "unknown"
    return "/".join(
        str(item.get(part) or "unknown")
        for part in ("setting", "mode", "task")
    )


def append_workflow_log(summary: str, log_path: Path | None) -> None:
    if log_path is None:
        return
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(summary.rstrip() + "\n\n")
    os.chmod(log_path, 0o644)
    if os.geteuid() == 0 and WORKFLOW_LOG_OWNER:
        try:
            shutil.chown(log_path, user=WORKFLOW_LOG_OWNER)
        except (LookupError, PermissionError, OSError):
            pass


def summarize_workflow(
    run_id: str,
    *,
    exit_code: int,
    log_path: Path | None,
) -> str:
    audit_by_label, audit_by_phase = collect_failure_audits(run_id)
    collect_status = collect_status_for_run(run_id)
    agent_root = REPO / "data/agent-runs" / run_id
    model_fallbacks = collect_model_fallbacks(agent_root)
    phase_statuses = collect_phase_statuses(run_id)
    completed_phases: set[str] = set()
    phase_failures: dict[str, str] = {}
    rows: list[dict[str, str]] = []

    def add_task(
        phase: str,
        task: str,
        status: str,
        message: object = "",
    ) -> None:
        rows.append(
            {
                "phase": phase,
                "task": task,
                "status": status,
                "message": brief_message(message),
            }
        )

    report = read_json_file(agent_root / "report-summaries" / "phase-manifest.json")
    if report is not None:
        completed_phases.add("report-summaries")
        pending = report.get("pending_reports_per_task")
        skipped = {
            str(task)
            for task in report.get("tasks_skipped_no_pending_reports", [])
            if isinstance(task, str)
        }
        completed_budget = int_field(report, "tasks_completed")
        if isinstance(pending, dict):
            for task, _, _ in REPORT_TASKS:
                try:
                    pending_count = int(pending.get(task, 0))
                except (TypeError, ValueError):
                    pending_count = 0
                if task in skipped or pending_count == 0:
                    add_task("report-summaries", task, "skipped")
                elif completed_budget > 0:
                    add_task("report-summaries", task, "completed")
                    completed_budget -= 1
                else:
                    add_task(
                        "report-summaries",
                        task,
                        "failed",
                        "phase manifest did not record this task as completed",
                    )

    weekly = read_json_file(agent_root / "weekly-research" / "phase-manifest.json")
    if weekly is not None:
        completed_phases.add("weekly-research")
        order = weekly.get("repository_agent_order")
        tasks = order if isinstance(order, list) and order else ["news", "social"]
        for task in tasks:
            add_task("weekly-research", str(task), "completed")

    flexible = read_json_file(
        agent_root / "weekly-research-flexible" / "phase-manifest.json"
    )
    if flexible is not None:
        completed_phases.add("weekly-research-flexible")
        add_task("weekly-research-flexible", "flexible", "completed")

    mobility = read_json_file(agent_root / "mobility-summary" / "phase-manifest.json")
    if mobility is not None:
        completed_phases.add("mobility-summary")
        add_task("mobility-summary", "mobility-summary", "completed")

    forecasts = read_json_file(agent_root / "forecasts" / "phase-manifest.json")
    recovery_root = FORECAST_RECOVERY_ROOT / run_id
    forecasts_retained = False
    if forecasts is None:
        forecasts = read_json_file(recovery_root / "phase-manifest.json")
        forecasts_retained = forecasts is not None
        if forecasts_retained:
            model_fallbacks.extend(collect_model_fallbacks(recovery_root / "tasks"))
    if forecasts is not None:
        completed_phases.add("forecasts")
        completed = forecasts.get("completed_subtasks")
        if isinstance(completed, list):
            for item in completed:
                add_task(
                    "forecasts", forecast_label(item), "completed",
                    "retained locally; awaiting manual publication" if forecasts_retained else "",
                )
        missing = forecasts.get("missing_subtasks")
        if isinstance(missing, list):
            for item in missing:
                label = forecast_label(item)
                messages: list[str] = []
                for audit_path in audit_by_label.get(label, []):
                    for message in failure_messages_from_audit(audit_path):
                        append_unique(messages, message)
                if not messages and isinstance(item, dict):
                    append_unique(messages, item.get("reason"))
                add_task("forecasts", label, "failed", "; ".join(messages))
    elif audit_by_label:
        for label, audit_paths in audit_by_label.items():
            messages: list[str] = []
            for audit_path in audit_paths:
                for message in failure_messages_from_audit(audit_path):
                    append_unique(messages, message)
            add_task("forecasts", label, "failed", "; ".join(messages))

    # Attempt audits are diagnostic evidence, not terminal task outcomes. A
    # successful fallback may leave several of them, including repeated log refs.
    for phase, record in phase_statuses.items():
        status = record.get("status")
        if status == "completed":
            completed_phases.add(phase)
        elif status in ("failed", "running"):
            phase_failures[phase] = str(record.get("reason") or
                                       "phase started but no completion was recorded")
    for phase, audit_paths in sorted(audit_by_phase.items()):
        if phase not in completed_phases and phase not in phase_failures and audit_paths:
            messages = failure_messages_from_audit(audit_paths[-1])
            phase_failures[phase] = "; ".join(messages) or "phase has unpublished failure audits"

    # Compatibility with runs made before phase status records were installed,
    # including the September 29 rejection that left no retained task audit.
    for path in sorted(LOG_ROOT.glob(f"{run_id}-*.log")):
        phase = phase_from_log_name(run_id, path)
        if phase in completed_phases or phase in phase_statuses:
            continue
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for line in lines:
            if line.startswith("orchestrate.py: ") and " changed files outside its contract:" in line:
                phase_failures[phase] = line.removeprefix("orchestrate.py: ")

    if exit_code and not phase_failures and not any(row["status"] == "failed" for row in rows):
        phase_failures["controller"] = (
            f"nightly exited with code {exit_code}; inspect collection and phase logs in {LOG_ROOT}"
        )

    phase_order: list[str] = []
    phase_counts: dict[str, dict[str, int]] = {}
    for row in rows:
        phase = row["phase"]
        if phase not in phase_counts:
            phase_order.append(phase)
            phase_counts[phase] = {"completed": 0, "failed": 0, "skipped": 0}
        phase_counts[phase][row["status"]] = phase_counts[phase].get(row["status"], 0) + 1

    completed_total = sum(1 for row in rows if row["status"] == "completed")
    failed_total = sum(1 for row in rows if row["status"] == "failed")
    skipped_total = sum(1 for row in rows if row["status"] == "skipped")
    total = len(rows)

    lines = [
        "=" * 72,
        f"Agent workflow summary: {run_id}",
        f"Finished at UTC: {utc_now()}",
        f"Nightly exit code: {exit_code}",
        (
            "Agent tasks: "
            f"{completed_total} succeeded, {failed_total} failed, "
            f"{skipped_total} skipped, {total} total"
            if total else "Agent tasks: no published task records"
        ),
    ]
    if collect_status is not None:
        collector_total = int_field(collect_status, "collector_total")
        collector_failed = int_field(collect_status, "collector_failed")
        data_changed = str(collect_status.get("data_changed", "unknown")).lower()
        lines.append(
            "Data collection: "
            f"{collector_total - collector_failed} succeeded, "
            f"{collector_failed} failed, {collector_total} total, "
            f"data_changed={data_changed}"
        )
        failures = collect_status.get("collection_failures")
        if isinstance(failures, list) and failures:
            lines.append("Data collection failures:")
            for failure in failures:
                if isinstance(failure, dict):
                    name = failure.get("name", "unknown")
                    collector_exit = failure.get("exit_code", "unknown")
                    lines.append(f"  - {name}: exit={collector_exit}")
                else:
                    lines.append(f"  - {brief_message(failure)}")
    if phase_order:
        lines.append("Phases:")
        for phase in phase_order:
            counts = phase_counts[phase]
            phase_total = sum(counts.values())
            lines.append(
                "  - "
                f"{phase}: {counts.get('completed', 0)} succeeded, "
                f"{counts.get('failed', 0)} failed, "
                f"{counts.get('skipped', 0)} skipped, {phase_total} total"
            )
    if model_fallbacks:
        lines.append("Model fallbacks used:")
        for record in model_fallbacks:
            lines.append(f"  - {record}")
    if phase_failures:
        lines.append("Failed or interrupted phases:")
        for phase, reason in sorted(phase_failures.items()):
            lines.append(f"  - {phase}: {brief_message(reason)}")
    if failed_total:
        lines.append("Failed tasks:")
        for row in rows:
            if row["status"] != "failed":
                continue
            message = row["message"] or "(no explicit failure message found)"
            lines.append(f"  - {row['phase']}/{row['task']}: {message}")
    elif phase_failures:
        lines.append("Failed tasks: individual outcomes unavailable; see phase failures above")
    else:
        lines.append("Failed tasks: none")
    if log_path is not None:
        lines.append(f"Summary log: {log_path}")
    if forecasts_retained:
        lines.append(f"Forecast results retained locally (not published): {recovery_root}")
    lines.append("=" * 72)

    summary = "\n".join(lines)
    append_workflow_log(summary, log_path)
    return summary


def new_workspace(prefix: str) -> tuple[Path, tempfile.TemporaryDirectory[str]]:
    holder = tempfile.TemporaryDirectory(prefix=prefix, dir="/tmp")
    root = Path(holder.name)
    for name in ("state", "bundles", "results", "prompts", "publish"):
        (root / name).mkdir()
    return root, holder


def create_token_bundles(root: Path, slots: Iterable[str]) -> dict[str, Path]:
    """Create one fresh short-lived token bundle per independent auth stream."""
    token_root = root / "tokens"
    token_root.mkdir(parents=True, exist_ok=True)
    selected = tuple(slots)
    result = {slot: token_root / f"slot-{slot}.json" for slot in selected}

    def create(slot: str) -> None:
        run([str(TOKEN_BROKER), slot, str(result[slot])])

    with cf.ThreadPoolExecutor(max_workers=max(1, len(selected))) as executor:
        futures = [executor.submit(create, slot) for slot in selected]
        for future in futures:
            future.result()
    return result


def manual_report_checkpoint(
    *,
    task: str,
    root: Path,
    state_rel: str,
    run_id: str,
    skipped: bool,
) -> None:
    if not sys.stdin.isatty():
        fail("--pause-after-report-task requires an interactive terminal")
    status = "skipped, no pending reports" if skipped else "completed"
    state_path = root / "state" / state_rel
    audit_path = (
        root
        / "publish"
        / "data/agent-runs"
        / run_id
        / "report-summaries"
        / task
    )
    print(
        "\n"
        f"orchestrate.py: checkpoint after {task} ({status}).\n"
        "orchestrate.py: nothing has been published yet.\n"
        f"orchestrate.py: draft state: {state_path}\n"
        f"orchestrate.py: draft audit: {audit_path if audit_path.exists() else 'none'}\n"
        "orchestrate.py: inspect from another terminal if needed; "
        "press Enter to continue or Ctrl-C to abort before publication.",
        file=sys.stderr,
        flush=True,
    )
    input()


def phase_report_summaries(
    run_id: str,
    *,
    pause_after_report_task: bool = False,
) -> None:
    validate_installation(agent for _, agent, _ in REPORT_TASKS)
    sync_repo()
    if not (REPO / "data/raw").is_dir():
        fail("missing data/raw")
    source_commit = git_value("rev-parse", "HEAD")
    run_start = utc_now()
    run_date = run_start.split("T", 1)[0]
    root, holder = new_workspace("ebola-report-summaries.")
    try:
        state, bundles, results, prompts, publish = (
            root / "state",
            root / "bundles",
            root / "results",
            root / "prompts",
            root / "publish",
        )
        for rel in SUMMARY_PATHS:
            (state / rel).mkdir(parents=True, exist_ok=True)
            copy_rel(REPO, rel, state)

        completed = 0
        pending_counts: dict[str, int] = {}
        for task, agent, state_rel in REPORT_TASKS:
            # Each agent keeps its own screening log, so the pending set differs
            # per task. Sending only unscreened reports keeps the bundle small
            # and skips the task entirely when there is nothing new to read.
            screened = screened_file_names(state / state_rel)
            pending = pending_report_paths(REPO / "data/raw", screened)
            pending_counts[task] = len(pending)
            if not pending:
                print(
                    f"orchestrate.py: {task}: no unscreened reports, skipping",
                    file=sys.stderr,
                )
                if pause_after_report_task:
                    manual_report_checkpoint(
                        task=task,
                        root=root,
                        state_rel=state_rel,
                        run_id=run_id,
                        skipped=True,
                    )
                continue

            bundle = bundles / task
            view = bundles / f"{task}-selected-inputs"
            # The container sees only this agent's unscreened reports. The view
            # normally uses hardlinks and is mounted read-only; stage.py never
            # copies the PDF corpus into the task workspace.
            link_files(REPO, pending, view)
            # Only the small mutable summary tree is copied into the seed.
            copy_rel(state, state_rel, bundle)
            write_bundle_metadata(bundle, run_start, "report-summaries")
            write_mount_manifest(
                bundle,
                [(view / "data/raw", "data/raw")],
                selection={"pending_reports": pending},
            )
            listing = "\n".join(f"  - `{path}`" for path in pending)
            extra = (
                f"- `data/raw/` in this workspace contains only the "
                f"{len(pending)} report(s) that are absent from "
                f"`{state_rel}/screened_reports.json`. Process all of them. "
                "Do not treat the reduced listing as evidence that earlier "
                "reports are missing or unscreened.\n"
                f"- Reports mounted for this run:\n{listing}\n"
            )
            result = run_agent(
                runner=OFFLINE,
                agent_name=agent,
                task=task,
                mode="offline",
                setting="report-summaries",
                bundle=bundle,
                output_paths=state_rel,
                run_date=run_date,
                issue_time=run_start,
                prompts=prompts,
                results=results,
                result_key=task,
                extra_contract=extra,
            )
            apply_overlay(result / state_rel, state / state_rel)
            validate_report_state(task, state / state_rel, screened, pending)
            archive_log(result, publish / "data/agent-runs" / run_id / "report-summaries" / task)
            completed += 1
            if pause_after_report_task:
                manual_report_checkpoint(
                    task=task,
                    root=root,
                    state_rel=state_rel,
                    run_id=run_id,
                    skipped=False,
                )

        manifest_dir = publish / "data/agent-runs" / run_id / "report-summaries"
        manifest_dir.mkdir(parents=True, exist_ok=True)
        (manifest_dir / "phase-manifest.json").write_text(
            json.dumps(
                {
                    "phase": "report-summaries",
                    "run_id": run_id,
                    "started_at_utc": run_start,
                    "source_commit": source_commit,
                    "tasks_completed": completed,
                    "tasks_skipped_no_pending_reports": [
                        task for task, count in pending_counts.items() if count == 0
                    ],
                    "pending_reports_per_task": pending_counts,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(
            "orchestrate.py: report-summaries pending counts: "
            + ", ".join(
                f"{task}={count}" for task, count in pending_counts.items()
            ),
            file=sys.stderr,
        )
        if completed == 0:
            print(
                "orchestrate.py: no report-summary agents ran; no eligible "
                "unscreened report files were found",
                file=sys.stderr,
            )

        # The selected read-only mounts must still refer to the recorded commit.
        assert_checkout_frozen(source_commit)
        # Rebase publication onto the latest branch, then replace all four
        # independent report-summary trees and add this phase's audit logs.
        sync_repo()
        for _, _, state_rel in REPORT_TASKS:
            replace_tree(state / state_rel, REPO / state_rel, run_id)
        copy_fresh_tree(
            publish / "data/agent-runs" / run_id / "report-summaries",
            REPO / "data/agent-runs" / run_id / "report-summaries",
        )
        paths = [state_rel for _, _, state_rel in REPORT_TASKS]
        paths.append(f"data/agent-runs/{run_id}/report-summaries")
        published = commit_and_push(paths, f"agent report summaries: {run_id}")
        print(
            "orchestrate.py: report-summaries "
            f"{'published' if published else 'had no publishable changes'}; "
            f"manifest: data/agent-runs/{run_id}/report-summaries/phase-manifest.json",
            file=sys.stderr,
        )
    finally:
        holder.cleanup()


def apply_research_result(
    task: str,
    result: Path,
    allowed: frozenset[str],
    state: Path,
    audit_destination: Path,
    *,
    phase: str,
    run_id: str,
) -> None:
    """Accept only the web-research files an agent is contracted to own."""
    delta = result / "data/web_research"
    final_web = state / "data/web_research"
    try:
        if delta.is_symlink() or (delta.exists() and not delta.is_dir()):
            fail(f"{task} returned an invalid web-research directory")
        # Exact relative names: a directory named like an allowed JSON file is
        # not an allowed output, nor is anything nested inside it.
        unexpected = sorted(
            path.relative_to(delta).as_posix()
            for path in delta.rglob("*")
            if path.is_symlink()
            or not path.is_file()
            or path.relative_to(delta).as_posix() not in allowed
        ) if delta.is_dir() else []
        if unexpected:
            fail(f"{task} changed files outside its contract: {unexpected}")
        # Results are deltas: unchanged valid state need not be exported again.
        # Validate every resulting file before copying any of the changes.
        for name in sorted(allowed):
            source = delta / name
            require_json_array(source if source.is_file() else final_web / name)
    except Exception as exc:
        archive_validation_failure(
            result=result, phase=phase, run_id=run_id, label=task, reason=str(exc),
        )
        raise
    final_web.mkdir(parents=True, exist_ok=True)
    for name in sorted(allowed):
        source = delta / name
        if source.is_file():
            shutil.copy2(source, final_web / name)
    archive_log(result, audit_destination)


def phase_weekly_research(run_id: str) -> None:
    """News then Social. Flexible runs later, in phase_weekly_flexible."""
    required = ("SummarizeNews.md", "SummarizeSocial.md")
    validate_installation(required)

    sync_repo()
    source_commit = git_value("rev-parse", "HEAD")
    run_start = utc_now()
    run_date = run_start.split("T", 1)[0]
    root, holder = new_workspace("ebola-weekly-research.")
    try:
        state, bundles, results, prompts, publish = (
            root / "state",
            root / "bundles",
            root / "results",
            root / "prompts",
            root / "publish",
        )
        (state / "data/web_research").mkdir(parents=True, exist_ok=True)
        copy_rel(REPO, "data/web_research", state)

        specs = (
            ("news", "SummarizeNews.md", "01"),
            ("social", "SummarizeSocial.md", "02"),
        )

        # Create each short-lived token immediately before its task starts.
        # Social may begin much later than News and therefore gets a fresh
        # snapshot later.
        token_bundles = create_token_bundles(root, ["01"])

        def prepare_bundle(task: str) -> Path:
            bundle = bundles / task
            copy_named_files(
                state / "data/web_research",
                bundle / "data/web_research",
                SHARED_WEB_RESEARCH_FILES,
            )
            write_bundle_metadata(bundle, run_start, "weekly-web-research")
            write_mount_manifest(bundle, [])
            return bundle

        def run_research(
            spec: tuple[str, str, str],
            start_barrier: threading.Barrier | None = None,
        ) -> tuple[str, Path]:
            task, agent, slot = spec
            result = run_agent(
                runner=ONLINE,
                agent_name=agent,
                task=task,
                mode="online",
                setting="weekly-web-research",
                bundle=prepare_bundle(task),
                output_paths="data/web_research",
                run_date=run_date,
                issue_time=run_start,
                prompts=prompts,
                results=results,
                result_key=task,
                token_bundle=token_bundles[slot],
                start_barrier=start_barrier,
            )
            return task, result

        def accept(task: str, result: Path) -> None:
            apply_research_result(
                task,
                result,
                SHARED_WEB_RESEARCH_FILES,
                state,
                publish / "data/agent-runs" / run_id / "weekly-research" / task,
                phase="weekly-research",
                run_id=run_id,
            )

        # Social consumes News' updated shared files.
        news_spec, social_spec = specs
        task, result = run_research(news_spec)
        accept(task, result)

        token_bundles.update(create_token_bundles(root, ["02"]))
        task, result = run_research(social_spec)
        accept(task, result)

        manifest_dir = publish / "data/agent-runs" / run_id / "weekly-research"
        manifest_dir.mkdir(parents=True, exist_ok=True)
        (manifest_dir / "phase-manifest.json").write_text(
            json.dumps(
                {
                    "phase": "weekly-research",
                    "run_id": run_id,
                    "started_at_utc": run_start,
                    "source_commit": source_commit,
                    "repository_agent_order": ["news", "social"],
                    "shared_output_files": sorted(SHARED_WEB_RESEARCH_FILES),
                    "auth_slots": {"news": "01", "social": "02"},
                    "flexible_phase": "weekly-research-flexible",
                    "flexible_runs_after_report_summaries": True,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

        assert_checkout_frozen(source_commit)
        sync_repo()
        replace_tree(state / "data/web_research", REPO / "data/web_research", run_id)
        copy_fresh_tree(
            publish / "data/agent-runs" / run_id / "weekly-research",
            REPO / "data/agent-runs" / run_id / "weekly-research",
        )
        commit_and_push(
            ["data/web_research", f"data/agent-runs/{run_id}/weekly-research"],
            f"weekly web research summaries: {run_id}",
        )
    finally:
        holder.cleanup()


def phase_weekly_flexible(run_id: str) -> None:
    """Flexible gap-filling research, after News, Social, and report summaries.

    This phase deliberately runs later than phase_weekly_research so its
    selective read-only mounts expose the report summaries produced from
    tonight's deterministic data, not the previous run's summaries.
    """
    validate_installation(("SummarizeFlexible.md",))

    sync_repo()
    source_commit = git_value("rev-parse", "HEAD")
    run_start = utc_now()
    run_date = run_start.split("T", 1)[0]
    root, holder = new_workspace("ebola-weekly-flexible.")
    try:
        state, bundles, results, prompts, publish = (
            root / "state",
            root / "bundles",
            root / "results",
            root / "prompts",
            root / "publish",
        )
        (state / "data/web_research").mkdir(parents=True, exist_ok=True)
        copy_rel(REPO, "data/web_research", state)

        # Copy only Flexible's two mutable files. The completed News/Social
        # shared files and report/count context are exposed directly from the
        # frozen checkout as selective read-only mounts.
        bundle = bundles / "flexible"
        copy_named_files(
            state / "data/web_research",
            bundle / "data/web_research",
            FLEXIBLE_WEB_RESEARCH_FILES,
        )
        readonly: list[tuple[Path, str]] = []
        for name in sorted(SHARED_WEB_RESEARCH_FILES):
            source = REPO / "data/web_research" / name
            if source.is_file():
                readonly.append((source, f"data/web_research/{name}"))
        for rel in FLEXIBLE_CONTEXT_PATHS:
            source = REPO / rel
            if source.exists():
                readonly.append((source, rel))
        write_bundle_metadata(bundle, run_start, "weekly-web-research-flexible")
        write_mount_manifest(
            bundle,
            readonly,
            selection={
                "shared_web_research_files": sorted(SHARED_WEB_RESEARCH_FILES),
                "context_paths": list(FLEXIBLE_CONTEXT_PATHS),
            },
        )

        token_bundles = create_token_bundles(root, [FLEXIBLE_AUTH_SLOT])
        result = run_agent(
            runner=ONLINE,
            agent_name="SummarizeFlexible.md",
            task="flexible",
            mode="online",
            setting="weekly-web-research-flexible",
            bundle=bundle,
            output_paths="data/web_research",
            run_date=run_date,
            issue_time=run_start,
            prompts=prompts,
            results=results,
            result_key="flexible",
            token_bundle=token_bundles[FLEXIBLE_AUTH_SLOT],
        )
        apply_research_result(
            "flexible",
            result,
            FLEXIBLE_WEB_RESEARCH_FILES,
            state,
            publish / "data/agent-runs" / run_id / "weekly-research-flexible" / "flexible",
            phase="weekly-research-flexible",
            run_id=run_id,
        )

        manifest_dir = publish / "data/agent-runs" / run_id / "weekly-research-flexible"
        manifest_dir.mkdir(parents=True, exist_ok=True)
        (manifest_dir / "phase-manifest.json").write_text(
            json.dumps(
                {
                    "phase": "weekly-research-flexible",
                    "run_id": run_id,
                    "started_at_utc": run_start,
                    "source_commit": source_commit,
                    "runs_after": ["weekly-research", "report-summaries"],
                    "flexible_output_files": sorted(FLEXIBLE_WEB_RESEARCH_FILES),
                    "context_paths": list(FLEXIBLE_CONTEXT_PATHS),
                    "auth_slots": {"flexible": FLEXIBLE_AUTH_SLOT},
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

        # Publish only the two Flexible-owned files onto the freshly synced
        # branch. Replacing the whole data/web_research tree here would risk
        # reverting the shared files that the earlier phase pushed.
        assert_checkout_frozen(source_commit)
        sync_repo()
        destination = REPO / "data/web_research"
        destination.mkdir(parents=True, exist_ok=True)
        for name in sorted(FLEXIBLE_WEB_RESEARCH_FILES):
            source = state / "data/web_research" / name
            if source.is_file():
                target = destination / name
                shutil.copy2(source, target)
                harden_repository_path(target)
        copy_fresh_tree(
            publish / "data/agent-runs" / run_id / "weekly-research-flexible",
            REPO / "data/agent-runs" / run_id / "weekly-research-flexible",
        )
        commit_and_push(
            [
                "data/web_research",
                f"data/agent-runs/{run_id}/weekly-research-flexible",
            ],
            f"flexible web research summary: {run_id}",
        )
    finally:
        holder.cleanup()



def latest_prior_forecast_run() -> tuple[str, str] | None:
    candidates: list[tuple[str, str]] = []
    root = REPO / "data/agent-runs"
    if not root.is_dir():
        return None
    for manifest in root.glob("*/forecasts/phase-manifest.json"):
        try:
            payload = json.loads(manifest.read_text(encoding="utf-8"))
            issue_time = str(payload["forecast_issue_time_utc"])
            prior_run_id = str(payload.get("run_id") or manifest.parents[1].name)
        except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError):
            continue
        if RUN_ID_RE.fullmatch(prior_run_id):
            candidates.append((issue_time, prior_run_id))
    return max(candidates) if candidates else None


def prior_reasoning_file(setting: str, mode: str, task: str) -> Path | None:
    """Return the newest prior whose filename matches this task and mode.

    Filename-dependent discovery is preserved: the selected file is mounted at
    reasoning/<original-name>, exactly where the prompt's Glob/Grep instruction
    expects it. Offline patterns deliberately exclude '-full'.
    """
    prior = latest_prior_forecast_run()
    if prior is None:
        return None
    _, prior_run_id = prior
    directory = REPO / "reasoning/runs" / prior_run_id / setting / mode / task
    if not directory.is_dir() or directory.is_symlink():
        return None
    stem = re.escape(FORECAST_PRIOR_STEMS[task])
    full = "-full" if mode == "online" else ""
    pattern = re.compile(
        rf"^\d{{4}}-\d{{2}}-\d{{2}}_{stem}{re.escape(full)}(?:_v\d+)?\.md$"
    )
    matches = [
        path
        for path in directory.iterdir()
        if path.is_file() and not path.is_symlink() and pattern.fullmatch(path.name)
    ]
    return max(matches, key=lambda path: (path.name, path.stat().st_mtime_ns)) if matches else None


def safe_index_component(value: object) -> str | None:
    text = str(value or "")
    if not text or "/" in text or text in {".", ".."}:
        return None
    return text


def relative_files(directory: Path, suffix: str) -> list[str]:
    if not directory.is_dir() or directory.is_symlink():
        return []
    return sorted(
        path.relative_to(REPO).as_posix()
        for path in directory.rglob(f"*{suffix}")
        if path.is_file() and not path.is_symlink()
    )


def relative_files_with_suffixes(directory: Path, suffixes: tuple[str, ...]) -> list[str]:
    if not directory.is_dir() or directory.is_symlink():
        return []
    normalized = tuple(suffix.lower() for suffix in suffixes)
    return sorted(
        path.relative_to(REPO).as_posix()
        for path in directory.rglob("*")
        if path.is_file()
        and not path.is_symlink()
        and path.suffix.lower() in normalized
    )


def collect_forecast_index_entries() -> list[dict[str, object]]:
    """Build a query-friendly index from canonical run-rooted forecast output.

    The scan includes historical forecast directories even when the index file
    did not exist when those runs were produced.
    """
    manifests: dict[str, dict[str, object]] = {}
    agent_runs = REPO / "data/agent-runs"
    if agent_runs.is_dir():
        for manifest in sorted(agent_runs.glob("*/forecasts/phase-manifest.json")):
            try:
                payload = json.loads(manifest.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            run_id = safe_index_component(payload.get("run_id") or manifest.parents[1].name)
            if run_id is None or not RUN_ID_RE.fullmatch(run_id):
                continue
            manifests[run_id] = payload

    entries: dict[tuple[str, str, str, str], dict[str, object]] = {}

    def add_entry(
        run_id_raw: object,
        setting_raw: object,
        mode_raw: object,
        task_raw: object,
        payload: dict[str, object],
    ) -> None:
        run_id = safe_index_component(run_id_raw)
        setting = safe_index_component(setting_raw)
        mode = safe_index_component(mode_raw)
        task = safe_index_component(task_raw)
        if run_id is None or setting is None or mode is None or task is None:
            return
        if not RUN_ID_RE.fullmatch(run_id):
            return
        forecast_rel = f"forecasts/runs/{run_id}/{setting}/{mode}/{task}"
        reasoning_rel = f"reasoning/runs/{run_id}/{setting}/{mode}/{task}"
        audit_rel = f"data/agent-runs/{run_id}/forecasts/{setting}/{mode}/{task}"
        forecast_dir = REPO / forecast_rel
        reasoning_dir = REPO / reasoning_rel
        if not forecast_dir.is_dir() or forecast_dir.is_symlink():
            return
        entries[(run_id, setting, mode, task)] = {
            "schema_version": FORECAST_INDEX_SCHEMA,
            "run_id": run_id,
            "forecast_issue_time_utc": str(payload.get("forecast_issue_time_utc") or ""),
            "forecast_date": str(payload.get("forecast_date") or ""),
            "source_commit": str(payload.get("source_commit") or ""),
            "setting": setting,
            "mode": mode,
            "task": task,
            "forecast_dir": forecast_rel,
            "reasoning_dir": reasoning_rel,
            "audit_dir": audit_rel,
            "forecast_files": relative_files(forecast_dir, ".csv"),
            "reasoning_files": relative_files(reasoning_dir, ".md"),
            "reasoning_code_files": relative_files_with_suffixes(
                reasoning_dir, PERSISTENT_CODE_SUFFIXES
            ),
        }

    for run_id, payload in manifests.items():
        completed = payload.get("completed_subtasks")
        if isinstance(completed, list):
            for item in completed:
                if isinstance(item, dict):
                    add_entry(
                        run_id,
                        item.get("setting"),
                        item.get("mode"),
                        item.get("task"),
                        payload,
                    )

    forecast_runs = REPO / "forecasts/runs"
    if forecast_runs.is_dir() and not forecast_runs.is_symlink():
        for task_dir in sorted(forecast_runs.glob("*/*/*/*")):
            if not task_dir.is_dir() or task_dir.is_symlink():
                continue
            run_id, setting, mode, task = task_dir.parts[-4:]
            add_entry(run_id, setting, mode, task, manifests.get(run_id, {}))

    return sorted(
        entries.values(),
        key=lambda item: (
            str(item.get("forecast_issue_time_utc") or ""),
            str(item.get("run_id") or ""),
            str(item.get("setting") or ""),
            str(item.get("mode") or ""),
            str(item.get("task") or ""),
        ),
    )


def read_forecast_index_entries() -> list[dict[str, object]]:
    path = REPO / FORECAST_INDEX_REL
    if not path.is_file() or path.is_symlink():
        return []
    entries: list[dict[str, object]] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    for line in lines:
        if not line.strip():
            continue
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(payload, dict):
            entries.append(payload)
    return entries


def forecast_index_entries() -> list[dict[str, object]]:
    entries = read_forecast_index_entries()
    return entries if entries else collect_forecast_index_entries()


def latest_prior_forecast_entry(setting: str, mode: str, task: str) -> dict[str, object] | None:
    def usable(entry: dict[str, object]) -> bool:
        if (
            entry.get("setting") != setting
            or entry.get("mode") != mode
            or entry.get("task") != task
        ):
            return False
        forecast_rel = str(entry.get("forecast_dir") or "")
        if not forecast_rel or forecast_rel.startswith("/") or ".." in Path(forecast_rel).parts:
            return False
        forecast_dir = REPO / forecast_rel
        return forecast_dir.is_dir() and not forecast_dir.is_symlink()

    matches = [entry for entry in forecast_index_entries() if usable(entry)]
    if not matches:
        fallback = collect_forecast_index_entries()
        matches = [entry for entry in fallback if usable(entry)]
    return max(
        matches,
        key=lambda item: (
            str(item.get("forecast_issue_time_utc") or ""),
            str(item.get("run_id") or ""),
        ),
    ) if matches else None


def prior_forecast_dir(setting: str, mode: str, task: str) -> Path | None:
    entry = latest_prior_forecast_entry(setting, mode, task)
    if entry is None:
        return None
    forecast_rel = str(entry.get("forecast_dir") or "")
    directory = REPO / forecast_rel
    return directory if directory.is_dir() and not directory.is_symlink() else None


def write_forecast_index() -> int:
    entries = collect_forecast_index_entries()
    target = REPO / FORECAST_INDEX_REL
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.parent / f".{target.name}.tmp"
    temporary.write_text(
        "".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries),
        encoding="utf-8",
    )
    os.replace(temporary, target)
    harden_repository_path(target)
    return len(entries)


MOBILITY_README_REL = "data/processed/README_bdbv2026_mobility_data.md"
MOBILITY_RAW_REL = "data/raw/bdbv2026_mobility_data"


def processed_forecast_mounts() -> list[tuple[Path, str]]:
    processed = REPO / "data/processed"
    if not processed.is_dir() or processed.is_symlink():
        return []
    result: list[tuple[Path, str]] = []
    for child in sorted(processed.iterdir(), key=lambda path: path.name):
        rel = f"data/processed/{child.name}"
        if rel == MOBILITY_README_REL:
            continue
        if child.exists() and not child.is_symlink():
            result.append((child, rel))
    return result


def forecast_data_mounts(setting: str) -> list[tuple[Path, str]]:
    if setting == NO_LIMITS_SETTING:
        return []
    result = processed_forecast_mounts()
    rels: list[str] = []
    if setting in {"counts-report-summaries", "all-data"}:
        rels.extend(
            (
                "data/npi-summaries",
                "data/pharma-summaries",
                "data/spread-summaries",
                "data/context-summaries",
            )
        )
    if setting == "all-data":
        rels.extend(
            (
                "data/web_research",
                MOBILITY_README_REL,
                MOBILITY_RAW_REL,
            )
        )
    for rel in rels:
        source = REPO / rel
        if source.exists() and not source.is_symlink():
            result.append((source, rel))
    return result


def build_forecast_seed(
    setting: str,
    mode: str,
    task: str,
    destination: Path,
    *,
    issue_time: str,
    run_id: str,
    source_commit: str,
) -> None:
    write_bundle_metadata(destination, issue_time, setting)
    (destination / "run-context.json").write_text(
        json.dumps(
            {
                "run_id": run_id,
                "forecast_date": issue_time.split("T", 1)[0],
                "issue_time_utc": issue_time,
                "source_commit": source_commit,
                "data_setting": setting,
                "execution_mode": mode,
                "forecast_task": task,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    readonly = forecast_data_mounts(setting)
    prior = prior_reasoning_file(setting, mode, task)
    if prior is not None:
        readonly.append((prior, f"reasoning/{prior.name}"))
    prior_forecasts = prior_forecast_dir(setting, mode, task)
    if prior_forecasts is not None:
        readonly.append((prior_forecasts, "prior_forecasts"))
    write_mount_manifest(
        destination,
        readonly,
        selection={
            "data_setting": setting,
            "mode": mode,
            "task": task,
            "prior_reasoning_filename": prior.name if prior else None,
            "prior_reasoning_source": str(prior) if prior else None,
            "prior_forecast_source": str(prior_forecasts) if prior_forecasts else None,
        },
    )


def validate_forecast_result(
    result: Path,
    *,
    setting: str,
    mode: str,
    task: str,
    run_id: str,
) -> None:
    label = f"{setting}-{mode}-{task}"
    # Retained outputs may have been inspected or edited since export. Reject
    # links and special files before reading or copying any of their contents.
    if result.is_symlink() or not result.is_dir():
        fail(f"invalid forecast result directory: {result}")
    for item in result.rglob("*"):
        if item.is_symlink() or not (item.is_dir() or item.is_file()):
            fail(f"forecast result contains a link or special file: {item}")
    if not (result / "_pipeline").is_dir():
        fail(f"forecast result has no _pipeline audit directory: {result}")
    if (result / "_pipeline/UNREDACTED-WARNING.txt").exists():
        fail(f"forecast result has not passed secret redaction: {result}")

    def validation_fail(reason: str) -> None:
        archive_validation_failure(
            result=result,
            phase="forecast-validation",
            run_id=run_id,
            label=label,
            reason=reason,
        )
        fail(reason)

    forecast_dir = result / "forecasts"
    reasoning_dir = result / "reasoning"
    if not forecast_dir.is_dir() or not reasoning_dir.is_dir():
        validation_fail(
            f"{setting}/{mode}/{task} did not produce both forecasts/ and reasoning/"
        )
    csv_count = sum(1 for path in forecast_dir.rglob("*.csv") if path.is_file())
    reasoning_count = sum(1 for path in reasoning_dir.rglob("*.md") if path.is_file())
    minimum_csv = 5 if task == "all" else 1
    if csv_count < minimum_csv or reasoning_count < 1:
        validation_fail(
            f"{setting}/{mode}/{task} produced {csv_count} CSV(s) "
            f"and {reasoning_count} reasoning file(s)"
        )

    tmp_code_references: list[str] = []
    for path in sorted(reasoning_dir.rglob("*.md")):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="utf-8", errors="replace")
        matches = sorted(set(TMP_CODE_REFERENCE_RE.findall(text)))
        if matches:
            display = ", ".join(matches[:5])
            if len(matches) > 5:
                display += ", ..."
            tmp_code_references.append(
                f"{path.relative_to(reasoning_dir).as_posix()}: {display}"
            )
    if tmp_code_references:
        validation_fail(
            f"{setting}/{mode}/{task} reasoning cites generated code in disposable "
            f"tmp/: {'; '.join(tmp_code_references)}. Move cited reproducibility "
            "scripts under reasoning/code/ and update the Markdown reference."
        )


def forecast_recovery_task_root(
    recovery_root: Path, setting: str, mode: str, task: str
) -> Path:
    return recovery_root / "tasks" / setting / mode / task


def initialize_forecast_recovery(run_id: str, source_commit: str) -> tuple[Path, str]:
    """Create a recovery root or resume it without changing frozen provenance."""
    recovery_root = FORECAST_RECOVERY_ROOT / run_id
    if recovery_root.is_symlink():
        fail(f"invalid forecast recovery directory: {recovery_root}")
    recovery_root.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(recovery_root, 0o700)
    manifest = recovery_root / "phase-manifest.json"
    if not manifest.exists():
        tasks = recovery_root / "tasks"
        if tasks.exists() or tasks.is_symlink():
            fail(f"forecast recovery tasks exist without a manifest: {tasks}")
        return recovery_root, utc_now()
    if not manifest.is_file() or manifest.is_symlink():
        fail(f"invalid forecast recovery manifest: {manifest}")
    metadata = read_json_file(manifest)
    if metadata is None or metadata.get("run_id") != run_id:
        fail(f"invalid forecast recovery manifest: {manifest}")
    if metadata.get("publication") in ("manually published", "automatically published"):
        fail(f"forecast recovery run has already been published: {run_id}")
    retained_commit = str(metadata.get("source_commit") or "")
    if retained_commit != source_commit:
        fail(
            f"retained forecast source commit differs from current checkout: "
            f"{retained_commit or 'missing'} != {source_commit}"
        )
    issue_time = str(metadata.get("forecast_issue_time_utc") or "")
    if not issue_time:
        fail(f"forecast recovery manifest has no issue time: {manifest}")
    return recovery_root, issue_time


def load_forecast_recovery_status(
    recovery_root: Path,
) -> dict[tuple[str, str, str], dict[str, object]]:
    manifest = recovery_root / "phase-manifest.json"
    metadata = read_json_file(manifest) if manifest.is_file() else None
    if metadata is None:
        return {}
    expected = {
        (setting, mode, task)
        for setting in SETTINGS
        for mode in ("offline", "online")
        for task in FORECAST_TASKS
    } | {(NO_LIMITS_SETTING, NO_LIMITS_MODE, NO_LIMITS_TASK)}
    statuses: dict[tuple[str, str, str], dict[str, object]] = {}
    # The directory rename is the task checkpoint. Reconcile disk contents in
    # case the previous process exited before its next manifest update.
    for key in sorted(expected):
        result = forecast_recovery_task_root(recovery_root, *key)
        if result.exists() or result.is_symlink():
            validate_forecast_result(
                result, setting=key[0], mode=key[1], task=key[2],
                run_id=str(metadata["run_id"]),
            )
            statuses[key] = {
                "status": "completed",
                "setting": key[0],
                "mode": key[1],
                "task": key[2],
                "recovered": True,
            }
    missing = metadata.get("missing_subtasks")
    if isinstance(missing, list):
        for item in missing:
            if not isinstance(item, dict):
                continue
            key = (
                str(item.get("setting") or ""),
                str(item.get("mode") or ""),
                str(item.get("task") or ""),
            )
            if key in expected and key not in statuses:
                statuses[key] = {
                    "status": "failed",
                    "setting": key[0],
                    "mode": key[1],
                    "task": key[2],
                    "reason": str(item.get("reason") or "not run"),
                }
    return statuses


def retain_forecast_result(result: Path, destination: Path) -> Path:
    """Atomically retain a validated task result outside the disposable workspace."""
    if destination.exists() or destination.is_symlink():
        fail(f"forecast recovery destination already exists: {destination}")
    destination.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temporary = destination.parent / f".{destination.name}.tmp-{os.getpid()}"
    if temporary.exists() or temporary.is_symlink():
        fail(f"forecast recovery temporary path already exists: {temporary}")
    try:
        shutil.copytree(result, temporary, symlinks=False)
        for item in [temporary, *temporary.rglob("*")]:
            if not item.is_symlink():
                os.chmod(item, (item.stat().st_mode & 0o7777) & ~0o077)
        temporary.rename(destination)
    except Exception:
        if temporary.exists() and not temporary.is_symlink():
            shutil.rmtree(temporary)
        raise
    return destination


def write_forecast_recovery_manifest(
    recovery_root: Path,
    *,
    run_id: str,
    issue_time: str,
    source_commit: str,
    task_status: dict[tuple[str, str, str], dict[str, object]],
) -> None:
    expected_tasks = [
        (setting, mode, task)
        for setting in SETTINGS
        for mode in ("offline", "online")
        for task in FORECAST_TASKS
    ] + [(NO_LIMITS_SETTING, NO_LIMITS_MODE, NO_LIMITS_TASK)]
    completed = [
        {"setting": setting, "mode": mode, "task": task}
        for setting, mode, task in expected_tasks
        if task_status.get((setting, mode, task), {}).get("status") == "completed"
    ]
    missing = [
        {
            "setting": setting,
            "mode": mode,
            "task": task,
            "reason": str(task_status.get((setting, mode, task), {}).get("reason", "not run")),
        }
        for setting, mode, task in expected_tasks
        if task_status.get((setting, mode, task), {}).get("status") != "completed"
    ]
    payload = {
        "phase": "forecasts",
        "run_id": run_id,
        "forecast_issue_time_utc": issue_time,
        "forecast_date": issue_time.split("T", 1)[0],
        "source_commit": source_commit,
        "forecast_tasks": len(expected_tasks),
        "tasks_completed": len(completed),
        "tasks_missing": len(missing),
        "partial": bool(missing),
        "completed_subtasks": completed,
        "missing_subtasks": missing,
        "full_forecast_concurrency": len(ONLINE_AUTH_SLOTS[:len(FORECAST_TASKS)]),
        "full_forecast_auth_slots": list(ONLINE_AUTH_SLOTS[:len(FORECAST_TASKS)]),
        "no_limits_auth_slot": NO_LIMITS_AUTH_SLOT,
        "no_limits_model_chain": [
            f"{model}:{effort}" for model, effort in NO_LIMITS_MODEL_CHAIN
        ],
        "settings": list(SETTINGS) + [NO_LIMITS_SETTING],
        "forecast_index": FORECAST_INDEX_REL,
        "publication": "pending; automatic when complete, manual when partial",
    }
    temporary = recovery_root / f".phase-manifest.tmp-{os.getpid()}"
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    os.chmod(temporary, 0o600)
    temporary.replace(recovery_root / "phase-manifest.json")


def phase_forecasts(run_id: str) -> None:
    validate_installation(tuple(FORECAST_AGENTS.values()) + (NO_LIMITS_AGENT,))
    sync_repo()
    if not (REPO / "data/processed").is_dir():
        fail("missing data/processed")
    source_commit = git_value("rev-parse", "HEAD")
    recovery_root, issue_time = initialize_forecast_recovery(run_id, source_commit)
    forecast_date = issue_time.split("T", 1)[0]
    root, holder = new_workspace("ebola-forecasts.")
    try:
        bundles, results, prompts = (
            root / "bundles",
            root / "results",
            root / "prompts",
        )
        task_bundles: dict[tuple[str, str, str], Path] = {}
        for setting in SETTINGS:
            for mode in ("offline", "online"):
                for task in FORECAST_TASKS:
                    bundle = bundles / setting / mode / task
                    build_forecast_seed(
                        setting,
                        mode,
                        task,
                        bundle,
                        issue_time=issue_time,
                        run_id=run_id,
                        source_commit=source_commit,
                    )
                    task_bundles[(setting, mode, task)] = bundle
        no_limits_key = (NO_LIMITS_SETTING, NO_LIMITS_MODE, NO_LIMITS_TASK)
        no_limits_bundle = bundles / NO_LIMITS_SETTING / NO_LIMITS_MODE / NO_LIMITS_TASK
        build_forecast_seed(
            NO_LIMITS_SETTING,
            NO_LIMITS_MODE,
            NO_LIMITS_TASK,
            no_limits_bundle,
            issue_time=issue_time,
            run_id=run_id,
            source_commit=source_commit,
        )
        task_bundles[no_limits_key] = no_limits_bundle

        task_status = load_forecast_recovery_status(recovery_root)
        result_lock = threading.Lock()
        write_forecast_recovery_manifest(
            recovery_root,
            run_id=run_id,
            issue_time=issue_time,
            source_commit=source_commit,
            task_status=task_status,
        )

        def run_one(
            setting: str,
            task: str,
            mode: str,
            barrier: threading.Barrier | None = None,
            token_bundle: Path | None = None,
        ) -> Path | None:
            key = (setting, mode, task)
            retained = forecast_recovery_task_root(recovery_root, setting, mode, task)
            if retained.exists() or retained.is_symlink():
                if retained.is_symlink():
                    fail(f"invalid retained forecast result: {retained}")
                try:
                    validate_forecast_result(
                        retained,
                        setting=setting,
                        mode=mode,
                        task=task,
                        run_id=run_id,
                    )
                except Exception as exc:
                    fail(f"invalid retained forecast result {retained}: {exc}")
                with result_lock:
                    task_status[key] = {
                        "status": "completed",
                        "setting": setting,
                        "mode": mode,
                        "task": task,
                        "recovered": True,
                    }
                    write_forecast_recovery_manifest(
                        recovery_root,
                        run_id=run_id,
                        issue_time=issue_time,
                        source_commit=source_commit,
                        task_status=task_status,
                    )
                print(
                    f"orchestrate.py: reusing retained forecast result: "
                    f"{setting}/{mode}/{task}",
                    file=sys.stderr,
                )
                return retained
            try:
                agent_name = (
                    NO_LIMITS_AGENT
                    if setting == NO_LIMITS_SETTING
                    else FORECAST_AGENTS[(setting, task, mode)]
                )
                result = run_agent(
                    runner=ONLINE if mode == "online" else OFFLINE,
                    agent_name=agent_name,
                    task=task,
                    mode=mode,
                    setting=setting,
                    bundle=task_bundles[key],
                    output_paths="forecasts,reasoning",
                    run_date=forecast_date,
                    issue_time=issue_time,
                    prompts=prompts,
                    results=results,
                    result_key=f"{setting}/{mode}/{task}",
                    token_bundle=token_bundle if mode == "online" else None,
                    start_barrier=barrier,
                    extra_env=(
                        {"CODEX_OFFLINE_CONFIG": str(OFFLINE_FORECAST_CONFIG)}
                        if mode == "offline"
                        else None
                    ),
                    model_chain=(
                        NO_LIMITS_MODEL_CHAIN
                        if setting == NO_LIMITS_SETTING
                        else None
                    ),
                )
                validate_forecast_result(
                    result,
                    setting=setting,
                    mode=mode,
                    task=task,
                    run_id=run_id,
                )
            except Exception as exc:
                reason = str(exc)
                with result_lock:
                    task_status[key] = {
                        "status": "failed",
                        "setting": setting,
                        "mode": mode,
                        "task": task,
                        "reason": reason,
                    }
                    write_forecast_recovery_manifest(
                        recovery_root,
                        run_id=run_id,
                        issue_time=issue_time,
                        source_commit=source_commit,
                        task_status=task_status,
                    )
                print(
                    f"orchestrate.py: forecast subtask failed: "
                    f"{setting}/{mode}/{task}: {reason}",
                    file=sys.stderr,
                )
                return None
            with result_lock:
                retained = retain_forecast_result(result, retained)
                task_status[key] = {
                    "status": "completed",
                    "setting": setting,
                    "mode": mode,
                    "task": task,
                }
                write_forecast_recovery_manifest(
                    recovery_root,
                    run_id=run_id,
                    issue_time=issue_time,
                    source_commit=source_commit,
                    task_status=task_status,
                )
            return result

        def prepare_tokens(
            token_root: Path,
            setting: str,
            pending: list[tuple[str, str]],
        ) -> dict[str, Path]:
            try:
                return create_token_bundles(token_root, [slot for _, slot in pending])
            except Exception as exc:
                # Token preparation happens before task runners start, so the
                # task-level exception handler cannot record this failure.
                for task, slot in pending:
                    task_status[(setting, "online", task)] = {
                        "status": "failed",
                        "reason": f"not started: token preparation for batch failed "
                                  f"(task slot {slot}): {exc}",
                    }
                write_forecast_recovery_manifest(
                    recovery_root, run_id=run_id, issue_time=issue_time,
                    source_commit=source_commit, task_status=task_status,
                )
                raise

        def run_full_forecasts() -> None:
            for setting in SETTINGS:
                # One independent browser-auth stream per pending Full task.
                # Retained tasks need no token refresh; pending jobs start as
                # one concurrent wave for this data setting.
                pending: list[tuple[str, str]] = []
                for index, task in enumerate(FORECAST_TASKS):
                    retained = forecast_recovery_task_root(
                        recovery_root, setting, "online", task
                    )
                    if retained.exists() or retained.is_symlink():
                        run_one(setting, task, "online")
                    else:
                        pending.append((task, ONLINE_AUTH_SLOTS[index]))
                if not pending:
                    continue
                token_bundles = prepare_tokens(
                    root / f"tokens-{setting}", setting, pending
                )
                barrier = threading.Barrier(len(pending))
                with cf.ThreadPoolExecutor(max_workers=len(pending)) as executor:
                    futures = [
                        executor.submit(
                            run_one,
                            setting,
                            task,
                            "online",
                            barrier,
                            token_bundles[slot],
                        )
                        for task, slot in pending
                    ]
                    for future in futures:
                        future.result()

        def run_no_limits_forecast() -> None:
            retained = forecast_recovery_task_root(
                recovery_root, NO_LIMITS_SETTING, NO_LIMITS_MODE, NO_LIMITS_TASK
            )
            if retained.exists() or retained.is_symlink():
                run_one(NO_LIMITS_SETTING, NO_LIMITS_TASK, NO_LIMITS_MODE)
                return
            token_bundles = prepare_tokens(
                root / "tokens-no-limits", NO_LIMITS_SETTING,
                [(NO_LIMITS_TASK, NO_LIMITS_AUTH_SLOT)],
            )
            run_one(
                NO_LIMITS_SETTING,
                NO_LIMITS_TASK,
                NO_LIMITS_MODE,
                token_bundle=token_bundles[NO_LIMITS_AUTH_SLOT],
            )

        # Full forecasts start first. Wait for the entire Full batch before
        # starting repository-only jobs so the browser-auth stream is not mixed
        # with an external-token batch. Repository-only jobs then run serially.
        # NoLimitsAll is an official online forecast setting and runs last with
        # its own slot; its success gates the forecast phase.
        run_full_forecasts()
        for setting in SETTINGS:
            for task in FORECAST_TASKS:
                run_one(setting, task, "offline")
        run_no_limits_forecast()
        assert_checkout_frozen(source_commit)

        write_forecast_recovery_manifest(
            recovery_root,
            run_id=run_id,
            issue_time=issue_time,
            source_commit=source_commit,
            task_status=task_status,
        )

        expected_tasks = [
            (setting, mode, task)
            for setting in SETTINGS
            for mode in ("offline", "online")
            for task in FORECAST_TASKS
        ] + [no_limits_key]

        completed_subtasks = [
            {"setting": setting, "mode": mode, "task": task}
            for setting, mode, task in expected_tasks
            if task_status.get((setting, mode, task), {}).get("status") == "completed"
        ]
        missing_subtasks = [
            {
                "setting": setting,
                "mode": mode,
                "task": task,
                "reason": str(
                    task_status.get((setting, mode, task), {}).get(
                        "reason", "not run"
                    )
                ),
            }
            for setting, mode, task in expected_tasks
            if task_status.get((setting, mode, task), {}).get("status") != "completed"
        ]

        print(
            "orchestrate.py: forecasts retained locally; "
            f"completed={len(completed_subtasks)} missing={len(missing_subtasks)}; "
            f"manual recovery path: {recovery_root}",
            file=sys.stderr,
        )
        if missing_subtasks:
            fail(
                f"partial forecast run retained locally with "
                f"{len(missing_subtasks)} missing subtask(s)"
            )
        phase_publish_forecast_recovery(run_id, automatic=True)
    finally:
        holder.cleanup()


def phase_publish_forecast_recovery(run_id: str, *, automatic: bool = False) -> None:
    """Publish retained outputs; automatic publication requires every task."""
    recovery_root = FORECAST_RECOVERY_ROOT / run_id
    if recovery_root.is_symlink():
        fail(f"invalid forecast recovery directory: {recovery_root}")
    manifest = recovery_root / "phase-manifest.json"
    if not manifest.is_file() or manifest.is_symlink():
        fail(f"missing forecast recovery manifest: {manifest}")
    metadata = read_json_file(manifest)
    if metadata is None or metadata.get("run_id") != run_id:
        fail(f"invalid forecast recovery manifest: {manifest}")
    if metadata.get("publication") in ("manually published", "automatically published"):
        fail(f"forecast recovery run has already been published: {run_id}")

    root, holder = new_workspace("ebola-forecast-publish.")
    try:
        publish = root / "publish"
        completed: list[dict[str, str]] = []
        expected_tasks = [
            (setting, mode, task)
            for setting in SETTINGS
            for mode in ("offline", "online")
            for task in FORECAST_TASKS
        ] + [(NO_LIMITS_SETTING, NO_LIMITS_MODE, NO_LIMITS_TASK)]
        for setting, mode, task in expected_tasks:
            result = forecast_recovery_task_root(recovery_root, setting, mode, task)
            if not result.exists():
                continue
            if result.is_symlink():
                fail(f"invalid retained forecast result: {result}")
            validate_forecast_result(
                result,
                setting=setting,
                mode=mode,
                task=task,
                run_id=run_id,
            )
            forecast_destination = publish / "forecasts/runs" / run_id / setting / mode / task
            reasoning_destination = publish / "reasoning/runs" / run_id / setting / mode / task
            shutil.copytree(result / "forecasts", forecast_destination, symlinks=False)
            shutil.copytree(result / "reasoning", reasoning_destination, symlinks=False)
            archive_log(
                result,
                publish / "data/agent-runs" / run_id / "forecasts" / setting / mode / task,
            )
            completed.append({"setting": setting, "mode": mode, "task": task})
        if not completed:
            fail(f"no retained forecast results to publish for {run_id}")

        completed_keys = {
            (item["setting"], item["mode"], item["task"]) for item in completed
        }
        retained_reasons: dict[tuple[str, str, str], str] = {}
        recorded_missing = metadata.get("missing_subtasks")
        if isinstance(recorded_missing, list):
            for item in recorded_missing:
                if not isinstance(item, dict):
                    continue
                key = (
                    str(item.get("setting") or ""),
                    str(item.get("mode") or ""),
                    str(item.get("task") or ""),
                )
                retained_reasons[key] = str(item.get("reason") or "not retained")
        missing_subtasks = [
            {
                "setting": setting,
                "mode": mode,
                "task": task,
                "reason": retained_reasons.get(
                    (setting, mode, task), "not retained"
                ),
            }
            for setting, mode, task in expected_tasks
            if (setting, mode, task) not in completed_keys
        ]
        if automatic and missing_subtasks:
            fail("automatic forecast publication requires all tasks; results retained locally")
        published_manifest = dict(metadata)
        published_manifest.update(
            {
                "tasks_completed": len(completed),
                "tasks_missing": len(missing_subtasks),
                "partial": bool(missing_subtasks),
                "completed_subtasks": completed,
                "missing_subtasks": missing_subtasks,
                "publication": "automatically published" if automatic else "manually published",
                "published_at_utc": utc_now(),
            }
        )
        manifest_dir = publish / "data/agent-runs" / run_id / "forecasts"
        manifest_dir.mkdir(parents=True, exist_ok=True)
        (manifest_dir / "phase-manifest.json").write_text(
            json.dumps(published_manifest, indent=2) + "\n", encoding="utf-8"
        )
        sync_repo()
        copy_fresh_tree(
            publish / "data/agent-runs" / run_id / "forecasts",
            REPO / "data/agent-runs" / run_id / "forecasts",
        )
        copy_fresh_tree(publish / "forecasts/runs" / run_id, REPO / "forecasts/runs" / run_id)
        copy_fresh_tree(publish / "reasoning/runs" / run_id, REPO / "reasoning/runs" / run_id)
        forecast_index_count = write_forecast_index()
        missing = len(missing_subtasks)
        published = commit_and_push(
            [
                f"data/agent-runs/{run_id}/forecasts",
                f"forecasts/runs/{run_id}",
                f"reasoning/runs/{run_id}",
                FORECAST_INDEX_REL,
            ],
            (
                f"weekly Ebola forecasts partial: {run_id}"
                if missing
                else f"weekly Ebola forecasts: {run_id}"
            ),
        )
        if published:
            recovery_manifest_temp = (
                recovery_root / f".phase-manifest.published-{os.getpid()}"
            )
            recovery_manifest_temp.write_text(
                json.dumps(published_manifest, indent=2) + "\n", encoding="utf-8"
            )
            os.chmod(recovery_manifest_temp, 0o600)
            recovery_manifest_temp.replace(manifest)
        print(
            "orchestrate.py: retained forecasts "
            f"{'published' if published else 'had no publishable changes'}; "
            f"completed={len(completed)} missing={missing} index_entries={forecast_index_count}",
            file=sys.stderr,
        )
    finally:
        holder.cleanup()


def phase_forecast_index(run_id: str) -> None:
    """Rebuild the query index from existing canonical forecast outputs."""
    sync_repo()
    count = write_forecast_index()
    published = commit_and_push(
        [FORECAST_INDEX_REL],
        f"rebuild Ebola forecast index: {run_id}",
    )
    print(
        "orchestrate.py: forecast-index "
        f"{'published' if published else 'had no changes'}; "
        f"entries={count}",
        file=sys.stderr,
    )


def phase_mobility_summary(run_id: str) -> None:
    validate_installation(("SummarizeMobilityData.md",))

    sync_repo()
    source_commit = git_value("rev-parse", "HEAD")
    run_start = utc_now()
    run_date = run_start.split("T", 1)[0]
    root, holder = new_workspace("ebola-mobility-summary.")
    try:
        bundles, results, prompts, publish = (
            root / "bundles",
            root / "results",
            root / "prompts",
            root / "publish",
        )

        output_rel = "data/processed"
        bundle = bundles / "mobility-summary"
        readme_source = REPO / MOBILITY_README_REL
        if readme_source.is_file() and not readme_source.is_symlink():
            copy_rel(REPO, MOBILITY_README_REL, bundle)
        elif readme_source.exists():
            fail(f"invalid mobility README source: {readme_source}")
        else:
            (bundle / Path(MOBILITY_README_REL).parent).mkdir(parents=True, exist_ok=True)

        readonly: list[tuple[Path, str]] = []
        mobility_source = REPO / MOBILITY_RAW_REL
        if mobility_source.exists() and not mobility_source.is_symlink():
            readonly.append((mobility_source, MOBILITY_RAW_REL))

        write_bundle_metadata(bundle, run_start, "mobility-summary")
        write_mount_manifest(
            bundle,
            readonly,
            selection={
                "mobility_raw_rel": MOBILITY_RAW_REL,
                "output_file": MOBILITY_README_REL,
            },
        )

        result = run_agent(
            runner=OFFLINE,
            agent_name="SummarizeMobilityData.md",
            task="mobility-summary",
            mode="offline",
            setting="mobility-summary",
            bundle=bundle,
            output_paths=output_rel,
            run_date=run_date,
            issue_time=run_start,
            prompts=prompts,
            results=results,
            result_key="mobility-summary",
            extra_env={"CODEX_OFFLINE_CONFIG": str(OFFLINE_MOBILITY_CONFIG)},
        )

        archive_log(result, publish / "data/agent-runs" / run_id / "mobility-summary" / "mobility-summary")
        output_file = result / MOBILITY_README_REL
        if not output_file.is_file() or output_file.is_symlink():
            fail(f"mobility-summary agent did not update {MOBILITY_README_REL}")
        manifest_dir = publish / "data/agent-runs" / run_id / "mobility-summary"
        manifest_dir.mkdir(parents=True, exist_ok=True)
        (manifest_dir / "phase-manifest.json").write_text(
            json.dumps(
                {
                    "phase": "mobility-summary",
                    "run_id": run_id,
                    "started_at_utc": run_start,
                    "source_commit": source_commit,
                    "output_files": [MOBILITY_README_REL],
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

        assert_checkout_frozen(source_commit)
        sync_repo()
        target = REPO / MOBILITY_README_REL
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(output_file, target)
        harden_repository_path(target)
        copy_fresh_tree(
            manifest_dir,
            REPO / "data/agent-runs" / run_id / "mobility-summary",
        )
        published = commit_and_push(
            [MOBILITY_README_REL, f"data/agent-runs/{run_id}/mobility-summary"],
            f"mobility data summary: {run_id}",
        )
        print(
            "orchestrate.py: mobility-summary "
            f"{'published' if published else 'had no publishable changes'}; "
            f"manifest: data/agent-runs/{run_id}/mobility-summary/phase-manifest.json",
            file=sys.stderr,
        )
    finally:
        holder.cleanup()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "phase",
        choices=(
            "report-summaries",
            "mobility-summary",
            "weekly-research",
            "weekly-research-flexible",
            "forecasts",
            "publish-forecast-recovery",
            "forecast-index",
            "summarize-run",
        ),
    )
    parser.add_argument("run_id")
    parser.add_argument(
        "--exit-code",
        type=int,
        default=0,
        help="nightly controller exit code to include in summarize-run output",
    )
    parser.add_argument(
        "--workflow-log",
        type=Path,
        default=WORKFLOW_LOG,
        help="local file that receives a copy of summarize-run output",
    )
    parser.add_argument(
        "--pause-after-report-task",
        action="store_true",
        help=(
            "pause after each report-summary agent before the single final publish"
        ),
    )
    args = parser.parse_args()
    if not RUN_ID_RE.fullmatch(args.run_id):
        fail("run_id may contain only letters, digits, dot, underscore, and hyphen")
    if args.phase == "summarize-run":
        print(
            summarize_workflow(
                args.run_id,
                exit_code=args.exit_code,
                log_path=args.workflow_log,
            )
        )
        return 0
    if args.phase != "report-summaries" and args.pause_after_report_task:
        fail("--pause-after-report-task may be used only with report-summaries")

    lock_handle = acquire_global_lock()
    try:
        record_phase_status(args.run_id, args.phase, "running")
        if args.phase == "report-summaries":
            phase_report_summaries(
                args.run_id,
                pause_after_report_task=args.pause_after_report_task,
            )
        elif args.phase == "mobility-summary":
            phase_mobility_summary(args.run_id)
        elif args.phase == "weekly-research":
            phase_weekly_research(args.run_id)
        elif args.phase == "weekly-research-flexible":
            phase_weekly_flexible(args.run_id)
        elif args.phase == "forecasts":
            phase_forecasts(args.run_id)
        elif args.phase == "publish-forecast-recovery":
            phase_publish_forecast_recovery(args.run_id)
        else:
            phase_forecast_index(args.run_id)
        record_phase_status(args.run_id, args.phase, "completed")
    except Exception as exc:
        record_phase_status(args.run_id, args.phase, "failed", str(exc))
        raise
    finally:
        fcntl.flock(lock_handle.fileno(), fcntl.LOCK_UN)  # type: ignore[attr-defined]
        lock_handle.close()  # type: ignore[attr-defined]
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"orchestrate.py: {exc}", file=sys.stderr)
        raise SystemExit(2)
```

For an existing installation, use the checked, backed-up update in Section
10d.2. For a first installation, extract and compile the Python block before
replacing the installed file:

```bash
cd /home/iru-mls/Documents/repositories/gather_Ebola_reports
(
set -euo pipefail
ORCHESTRATOR_STAGE="$(mktemp)"
trap 'rm -f "$ORCHESTRATOR_STAGE"' EXIT
awk '
  /^Save as `\/opt\/pipeline\/orchestrate.py`:/ {seen=1; next}
  seen && /^```python$/ {inside=1; next}
  inside && /^```$/ {exit}
  inside {print}
' SETUP_AgentOrchestration.md > "$ORCHESTRATOR_STAGE"
python3 - "$ORCHESTRATOR_STAGE" <<'PY'
from pathlib import Path
import sys
source = Path(sys.argv[1]).read_text()
assert source.startswith("#!/usr/bin/env python3\n"), "orchestrator extraction failed"
compile(source, "/opt/pipeline/orchestrate.py", "exec")
PY
sudo install -o root -g root -m 0755 "$ORCHESTRATOR_STAGE" /opt/pipeline/orchestrate.py
)
```

```bash
sudo chown root:root /opt/pipeline/orchestrate.py
sudo chmod 0755 /opt/pipeline/orchestrate.py
sudo python3 -m py_compile /opt/pipeline/orchestrate.py
```

### 7f. Official NoLimitsAll forecast setting

`NoLimitsAll.md` is an official online forecast subtask inside the `forecasts`
phase, with data setting `no-limits`, mode `online`, and task `all`.

The task receives no raw, processed, report-summary, mobility, or web-research
data mounts, but it does receive the same pipeline runtime contract as the other
forecast agents, including the shared forecast issue time. When available, the
orchestrator mounts the previous NoLimitsAll reasoning file from
`reasoning/runs/<prior_run_id>/no-limits/online/all/` read-only into
`reasoning/`, and the previous NoLimitsAll forecast output directory read-only
into `prior_forecasts/`.

The task must produce the five forecast CSVs under `forecasts/` and one
reasoning file under `reasoning/`. Each validated forecast task is retained
immediately, with root-only permissions, under:

```text
/var/lib/ebola-codex/forecast-recovery/<run_id>/tasks/no-limits/online/all/
```

Slot `07` is reserved for this official forecast task. A NoLimitsAll failure is
recorded in the forecast phase manifest and causes the forecast phase to fail,
just like any other required forecast subtask.

NoLimitsAll skips Astra and begins its fallback chain with `gpt-5.6-sol:high`,
then tries `gpt-5.6-terra:high` and `gpt-5.6-luna:high`. Set
`CODEX_NO_LIMITS_MODEL_CHAIN` only if that explicit policy should change.

After all 25 forecast tasks succeed, the phase revalidates the retained results,
commits them, and pushes automatically. Incomplete runs remain local and require
explicit manual publication. To publish an older completed run or an inspected
partial run without making any new model requests, use:

```bash
RUN_ID='replace-with-the-run-id'
sudo /opt/pipeline/orchestrate.py publish-forecast-recovery "$RUN_ID"
```

Retries reuse retained results only while the source commit is unchanged. If
the data checkout advances, use a new run ID; the older results remain available
for manual publication. Publishing closes that run, including a partial run;
finish any desired retries before publishing. New `forecasts.ok` markers require
successful publication. Markers from the previous local-only version do not
prove publication; use the command above for those runs. Recovery directories
are not automatically pruned and remain available after publication or a failed push.

### 7g. Nightly controller

The controller is the dependency gate. Every day it starts deterministic
collection. On Tuesday, collection and the News → Social research phase are
launched back-to-back as independent processes. It always waits for both
branches; then, when deterministic data changed, it runs the four report-summary
agents. When mobility data changed, it runs the mobility-summary agent
immediately after to update `data/processed/README_bdbv2026_mobility_data.md`.
Only afterwards
does it run the Flexible phase, so Flexible sees both the completed shared
web-research state and the summaries built from tonight's data. Tuesday forecasts
start only after collection, any required report summaries, any required mobility
summary, and the required News -> Social web-research chain have succeeded and
pushed. The separate Flexible enrichment pass runs before forecasts when
available; if it is blocked, forecasts continue with the most recent committed
Flexible files. NoLimitsAll then runs inside the forecast phase as the official
`no-limits/online/all` task, and its success is required for the forecast phase
to complete.

A failed run can be restarted manually from its per-phase markers (`collect.ok`,
`research.ok`, `report-summaries.ok`, `mobility-summary.ok`,
`research-flexible.ok`, `research-flexible.failed`, `forecasts.ok`), so a
Flexible failure never reruns News, Social, or the report agents.

At exit, the controller prints a local agent workflow summary and appends the
same text to `/home/iru-mls/Desktop/agent_workflow_log.txt`. This file lives
outside the repository and is never pushed. Override the destination with
`AGENT_WORKFLOW_LOG` if the desktop path changes. The summary includes any task
that completed on a fallback model together with the primary-to-selected model
switch.
Host-side phase status is recorded under
`/var/log/ebola-codex/<RUN_ID>-<phase>.status.json`, including errors before a
container starts and errors during output validation or publication. Successful
fallback attempts are not counted as failed tasks. A phase that failed before
publishing task records is listed under `Failed or interrupted phases`.

Save as `/usr/local/sbin/ebola-codex-nightly`:

```bash
#!/usr/bin/env bash
set -euo pipefail

CONFIG=/etc/default/ebola-codex
if [ -f "$CONFIG" ]; then
  set -a
  . "$CONFIG"
  set +a
fi

export TZ="${PIPELINE_TIMEZONE:-UTC}"
LOCAL_DATE="$(date +%F)"
LOCAL_DOW="$(date +%u)"  # 1=Monday, 2=Tuesday
STATE_ROOT=/var/lib/ebola-codex/runs
RUN_STATE="$STATE_ROOT/$LOCAL_DATE"
LOG_ROOT=/var/log/ebola-codex

install -d -m 0700 -o root -g root "$RUN_STATE"
install -d -m 0750 -o root -g adm "$LOG_ROOT"

# The cron file invokes this script at 00:12 UTC. This lock and the
# completion marker prevent duplicate work if the controller is started manually
# while a scheduled run is still active.
exec 9>/run/lock/ebola-codex-nightly.lock
flock -n 9 || exit 0
[ ! -f "$RUN_STATE/complete" ] || exit 0

if [ -f "$RUN_STATE/run-id" ]; then
  RUN_ID="$(cat "$RUN_STATE/run-id")"
else
  RUN_ID="$(date -u +%Y%m%dT%H%M%SZ)-${LOCAL_DATE}"
  printf '%s\n' "$RUN_ID" > "$RUN_STATE/run-id"
  chmod 0600 "$RUN_STATE/run-id"
fi

WORKFLOW_LOG="${AGENT_WORKFLOW_LOG:-/home/iru-mls/Desktop/agent_workflow_log.txt}"

summarize_agent_workflow() {
  local rc=$?
  trap - EXIT
  /opt/pipeline/orchestrate.py summarize-run "$RUN_ID" \
    --exit-code "$rc" \
    --workflow-log "$WORKFLOW_LOG" || true
  exit "$rc"
}
trap summarize_agent_workflow EXIT

COLLECT_STATUS="$RUN_STATE/collect-status.json"
COLLECT_PID=""
RESEARCH_PID=""

# Preserve the previous attempt before the shell truncates a phase log. Archive
# names intentionally do not end in .log, so summaries read only current logs.
preserve_phase_log() {
  local phase="$1"
  local path="$LOG_ROOT/${RUN_ID}-${phase}.log"
  if [ -f "$path" ]; then
    cp -p -- "$path" "${path}.previous-$(date -u +%Y%m%dT%H%M%SZ)-$$"
  fi
}

start_collection() {
  if [ -f "$RUN_STATE/collect.ok" ]; then
    return
  fi
  preserve_phase_log collect
  /opt/pipeline/collect-data.sh "$RUN_ID" "$COLLECT_STATUS" \
    >"$LOG_ROOT/${RUN_ID}-collect.log" 2>&1 &
  COLLECT_PID=$!
}

start_tuesday_research() {
  if [ "$LOCAL_DOW" != "2" ] || [ -f "$RUN_STATE/research.ok" ]; then
    return
  fi
  preserve_phase_log research
  /opt/pipeline/orchestrate.py weekly-research "$RUN_ID" \
    >"$LOG_ROOT/${RUN_ID}-research.log" 2>&1 &
  RESEARCH_PID=$!
}

wait_collection() {
  if [ -z "$COLLECT_PID" ]; then
    return
  fi
  if wait "$COLLECT_PID"; then
    touch "$RUN_STATE/collect.ok"
  else
    echo "deterministic collection failed; see $LOG_ROOT/${RUN_ID}-collect.log" >&2
    return 1
  fi
}

wait_research() {
  if [ -z "$RESEARCH_PID" ]; then
    return
  fi
  if wait "$RESEARCH_PID"; then
    touch "$RUN_STATE/research.ok"
  else
    echo "weekly research failed; see $LOG_ROOT/${RUN_ID}-research.log" >&2
    return 1
  fi
}

# On Tuesday these two branches are launched back-to-back. The weekly-research
# phase runs News and then Social. Flexible is a separate later phase, launched
# after the report summaries so that it can see them.
start_collection
start_tuesday_research

# Always reap both concurrent branches before deciding whether the run may
# continue. This prevents a collection failure from abandoning a still-running
# Tuesday research process and then launching duplicate research during a manual
# retry.
COLLECT_RC=0
RESEARCH_RC=0
wait_collection || COLLECT_RC=$?
wait_research || RESEARCH_RC=$?

if [ "$COLLECT_RC" -ne 0 ] || [ "$RESEARCH_RC" -ne 0 ]; then
  echo "nightly prerequisites failed (collection=$COLLECT_RC, research=$RESEARCH_RC)" >&2
  exit 1
fi

DATA_CHANGED="$(jq -r '.data_changed // false' "$COLLECT_STATUS")"
if [ "$DATA_CHANGED" = "true" ] && [ ! -f "$RUN_STATE/report-summaries.ok" ]; then
  preserve_phase_log report-summaries
  if /opt/pipeline/orchestrate.py report-summaries "$RUN_ID" \
      >"$LOG_ROOT/${RUN_ID}-report-summaries.log" 2>&1; then
    touch "$RUN_STATE/report-summaries.ok"
  else
    echo "report summaries failed; see $LOG_ROOT/${RUN_ID}-report-summaries.log" >&2
    exit 1
  fi
fi

MOBILITY_CHANGED="$(jq -r '[(.changed_paths // [])[] | select(startswith("data/raw/bdbv2026_mobility_data/"))] | length > 0' "$COLLECT_STATUS")"
if [ "$MOBILITY_CHANGED" = "true" ] \
    && [ ! -f "$RUN_STATE/mobility-summary.ok" ]; then
  preserve_phase_log mobility-summary
  if /opt/pipeline/orchestrate.py mobility-summary "$RUN_ID" \
      >"$LOG_ROOT/${RUN_ID}-mobility-summary.log" 2>&1; then
    touch "$RUN_STATE/mobility-summary.ok"
  else
    echo "mobility summary failed; see $LOG_ROOT/${RUN_ID}-mobility-summary.log" >&2
    exit 1
  fi
fi

if [ "$LOCAL_DOW" = "2" ] \
    && [ ! -f "$RUN_STATE/research-flexible.ok" ] \
    && [ ! -f "$RUN_STATE/research-flexible.failed" ]; then
  # Flexible runs after the report summaries on purpose: its bundle must contain
  # the summaries generated from tonight's deterministic data, not the previous
  # run's summaries. It publishes only its two dedicated files. Flexible is
  # useful enrichment, but forecasts can safely continue with the most recent
  # committed flexible files when this optional web-research pass is blocked.
  preserve_phase_log research-flexible
  if /opt/pipeline/orchestrate.py weekly-research-flexible "$RUN_ID" \
      >"$LOG_ROOT/${RUN_ID}-research-flexible.log" 2>&1; then
    touch "$RUN_STATE/research-flexible.ok"
  else
    echo "flexible web research failed; continuing to forecasts with existing flexible files; see $LOG_ROOT/${RUN_ID}-research-flexible.log" >&2
    touch "$RUN_STATE/research-flexible.failed"
  fi
fi

if [ "$LOCAL_DOW" = "2" ] && [ ! -f "$RUN_STATE/forecasts.ok" ]; then
  # Forecasts begin only after deterministic collection, the News -> Social
  # research chain, any required report summaries, and the Flexible phase have
  # completed and pushed. NoLimitsAll runs inside this required forecast phase
  # as the no-limits/online/all task.
  preserve_phase_log forecasts
  if /opt/pipeline/orchestrate.py forecasts "$RUN_ID" \
      >"$LOG_ROOT/${RUN_ID}-forecasts.log" 2>&1; then
    touch "$RUN_STATE/forecasts.ok"
  else
    echo "forecasts failed; see $LOG_ROOT/${RUN_ID}-forecasts.log" >&2
    exit 1
  fi
fi

touch "$RUN_STATE/complete"

# Local retention. Only run state was pruned before; phase logs and failed-run
# audit trees grow without limit otherwise, and both can contain transcript
# material.
find "$STATE_ROOT" -mindepth 1 -maxdepth 1 -type d -mtime +45 -exec rm -rf -- {} +
find "$LOG_ROOT" -mindepth 1 -maxdepth 1 -type f \
  \( -name '*.log' -o -name '*.log.previous-*' -o -name '*.status.json' \) \
  -mtime +45 -delete
find /opt/pipeline/failed-runs -mindepth 1 -maxdepth 1 -type d -mtime +90 \
  -exec rm -rf -- {} + 2>/dev/null || true
```

```bash
sudo chown root:root /usr/local/sbin/ebola-codex-nightly
sudo chmod 0755 /usr/local/sbin/ebola-codex-nightly
sudo bash -n /usr/local/sbin/ebola-codex-nightly
```

### 7h. Effective Tuesday sequence

At 00:12 UTC:

1. The deterministic collector starts in a temporary clone.
2. The weekly-research phase runs News, then Social against the shared files
   updated by News. The phase then pushes the four shared files and ends;
   Flexible is not part of it.
3. When deterministic data changed, the four report agents run and push their
   summaries. Because the normal phase orchestrator is serialized, they wait for
   the News/Social phase to finish; they still consume the newly pushed data.
4. The `weekly-research-flexible` phase runs next. It re-syncs `main`, then
   selectively mounts the completed shared web-research files from step 2 and
   the report summaries pushed in step 3. It publishes only
   `flexible_screened_sources.json` and `flexible_summary.json`, copied onto the
   freshly synced branch rather than replacing the whole `data/web_research`
   tree.
5. After all normal summary sources are present on `main`, the forecast phase
   freezes one source commit and one issue time.
6. For each data setting, all four Full agents start together in four containers.
   They share the same read-only data mounts but have separate outputs, Codex
   homes, virtual environments, and authentication slots. The next setting
   starts after that four-agent wave finishes.
7. Repository-only forecast agents run sequentially in offline containers. Each
   sees only its setting's selected data, its own non-Full prior reasoning file
   when available, and matching prior forecast outputs when available, and should
   finish before the next night's collection for the preferred operating
   envelope.
8. NoLimitsAll runs as the official `no-limits/online/all` forecast subtask
   using slot `07`. It receives no raw, processed, report-summary, mobility, or
   web-research data mounts, can read its own previous NoLimitsAll reasoning
   file and prior forecast outputs when they exist, and starts with
   `gpt-5.6-sol:high`, followed by Terra and Luna when fallback is needed.
9. Each validated forecast result is copied immediately to
   `/var/lib/ebola-codex/forecast-recovery/<run_id>/`. All 25 tasks must succeed
   before automatic publication. Incomplete runs remain local; inspect them and
   use `publish-forecast-recovery` explicitly to publish a partial run.

## 8. Test before enabling cron

### 8a. Static checks

```bash
sudo python3 -m py_compile \
  /opt/pipeline/stage.py \
  /opt/pipeline/mount-manifest.py \
  /opt/pipeline/capture-session.py \
  /opt/pipeline/orchestrate.py

sudo bash -n \
  /opt/pipeline/run-offline.sh \
  /opt/pipeline/run-online.sh \
  /opt/pipeline/make-offline-token.sh \
  /opt/pipeline/make-online-token.sh \
  /opt/pipeline/collect-data.sh \
  /usr/local/sbin/ebola-codex-nightly
```

### 8b. Authentication checks

First exercise host sandbox creation as the same unprivileged account used by
the brokers. This makes no model request and does not read a credential file.
Run it after installing the Section 1a AppArmor profile and after future Codex,
Bubblewrap, AppArmor, or kernel upgrades:

```bash
sudo -u codexagent env -i \
  HOME=/home/codexagent PATH=/usr/bin:/bin \
  /usr/bin/bwrap \
    --unshare-user --unshare-pid --unshare-net --die-with-parent \
    --ro-bind / / --proc /proc --dev /dev --chdir /tmp \
    -- /bin/echo "Host Bubblewrap OK"
```

Expected: `Host Bubblewrap OK` and exit status 0. A `loopback`/`RTM_NEWADDR`
error means the host sandbox still cannot start; inspect the AppArmor denial
before proceeding. This checks namespace creation; the existing offline
container boundary test in Section 8c checks the task's file/network isolation.

Then test actual token refresh for the offline stream and all seven online
slots. These make trivial model requests through the installed brokers. Token
bundles stay in a private temporary directory and are removed on exit; output
contains only slot names, timestamps, and presence checks:

```bash
sudo bash <<'EOF_BROKER_CHECK'
set -euo pipefail
token_check_dir=$(mktemp -d /tmp/ebola-token-check.XXXXXX)
trap 'rm -rf -- "$token_check_dir"' EXIT

/opt/pipeline/make-offline-token.sh "$token_check_dir/offline.json"
jq -e '{auth_slot,created_at,has_access_token:(.access_token|length>0),has_id_token:(.id_token|length>0)} | select(.has_access_token and .has_id_token)' \
  "$token_check_dir/offline.json"
for slot in 01 02 03 04 05 06 07; do
  /opt/pipeline/make-online-token.sh "$slot" "$token_check_dir/$slot.json"
  jq -e '{auth_slot,created_at,has_access_token:(.access_token|length>0),has_id_token:(.id_token|length>0)} | select(.has_access_token and .has_id_token)' \
    "$token_check_dir/$slot.json"
done
EOF_BROKER_CHECK
```

`codex login status` alone does not exercise sandbox creation or a server-side
request, so it cannot replace these checks. A broker error before Docker starts
appears in the nightly phase log even if no failed-run audit directory exists.

### 8b.1. Forecast index bootstrap

After installing the revised orchestrator, build `forecasts/index.jsonl` from
already existing forecast runs. This does not call any model or start any
container; it only scans `forecasts/runs/` and forecast phase manifests, then
commits the generated index if it changed.

```bash
RUN_ID="manual-index-$(date -u +%Y%m%dT%H%M%SZ)"
sudo /opt/pipeline/orchestrate.py forecast-index "$RUN_ID"
sudo test -f /opt/Ebola_data_Codex/forecasts/index.jsonl
sudo head -5 /opt/Ebola_data_Codex/forecasts/index.jsonl
```

### 8c. Offline container boundary test

This test does not call the model. It uses the mount helper and the same hardened
container shape as production to prove that a selected file is readable but not
writable, unselected host paths are absent, the injected token is not inherited
by the command, and command-level networking is unavailable.

Run these blocks in order in the same terminal. They share the `SMOKE`,
`REPO_READ_GID`, and `READONLY_MOUNT_ARGS` shell variables.

Create the temporary smoke-test tree and selected read-only input:

```bash
sudo -v
SMOKE="$(mktemp -d)"
trap 'sudo rm -rf -- "$SMOKE"' EXIT
REPO_READ_GID="$(getent group codexrepo | cut -d: -f3)"
[ -n "$REPO_READ_GID" ] || { echo "missing codexrepo group" >&2; exit 2; }

sudo install -d -m 0755 "$SMOKE/seed" "$SMOKE/selected"
sudo install -d -m 0700 -o 10001 -g 10001 \
  "$SMOKE/codex-home" "$SMOKE/control"
printf 'ALLOWED_DATA\n' | sudo tee "$SMOKE/selected/allowed.txt" >/dev/null
sudo chown root:codexrepo "$SMOKE/selected/allowed.txt"
sudo chmod 0440 "$SMOKE/selected/allowed.txt"
sudo install -m 0600 -o 10001 -g 10001 \
  /opt/pipeline/offline-config.toml "$SMOKE/codex-home/config.toml"
```

Write the selective-mount manifest:

```bash
cat | sudo tee "$SMOKE/seed.mounts.json" >/dev/null <<EOF_MOUNTS
{
  "manifest_version": 1,
  "readonly": [
    {
      "source": "$SMOKE/selected/allowed.txt",
      "target": "input/allowed.txt"
    }
  ]
}
EOF_MOUNTS
```

Prepare the seed workspace and Docker bind-mount arguments:

```bash
sudo /opt/pipeline/mount-manifest.py prepare-seed \
  "$SMOKE/seed.mounts.json" "$SMOKE/seed" \
  --allow-root "$SMOKE/selected"
sudo /opt/pipeline/stage.py stage-workspace \
  "$SMOKE/seed" "$SMOKE/work" "$SMOKE/input-manifest.json" \
  --writable output --scratch tmp --uid 10001 --gid 10001

sudo /opt/pipeline/mount-manifest.py docker-args \
  "$SMOKE/seed.mounts.json" "$SMOKE/work" \
  --allow-root "$SMOKE/selected" > "$SMOKE/mount-args.bin"
mapfile -d '' -t READONLY_MOUNT_ARGS < "$SMOKE/mount-args.bin"
```

Install the command that will run inside the offline Codex sandbox:

```bash
sudo tee "$SMOKE/work/tmp/test-command.sh" >/dev/null <<'EOF_TEST'
#!/usr/bin/env bash
set -euo pipefail

test "$(cat input/allowed.txt)" = "ALLOWED_DATA"
if (printf 'MUTATION\n' > input/allowed.txt) 2>/dev/null; then
  echo "read-only input was writable" >&2
  exit 1
fi
test ! -e /opt/Ebola_data_Codex
test ! -e /opt/pipeline
test ! -e /opt/codex-auth
# No host home directory other than the container's own appuser may be visible.
test "$(ls -A /home)" = "appuser"
test -z "${CODEX_ACCESS_TOKEN:-}"
test -z "${CODEX_ACCOUNT_ID:-}"
! grep -a -E -l 'OFFLINE_TOKEN_CANARY_|smoke-test' /proc/[0-9]*/environ \
  >/dev/null 2>&1

python - <<'PY_NET'
import socket

try:
    socket.create_connection(("1.1.1.1", 53), timeout=2)
except OSError:
    pass
else:
    raise SystemExit("command network unexpectedly available")
PY_NET
EOF_TEST
sudo chown 10001:10001 "$SMOKE/work/tmp/test-command.sh"
sudo chmod 0555 "$SMOKE/work/tmp/test-command.sh"
```

Run the hardened container boundary test:

```bash
TOKEN_CANARY="OFFLINE_TOKEN_CANARY_$(date +%s)_$$"
sudo docker run --rm --init \
  --user 10001:10001 \
  --group-add "$REPO_READ_GID" \
  --read-only \
  --cap-drop ALL \
  --cap-add SYS_ADMIN \
  --cap-add SYS_CHROOT \
  --cap-add NET_ADMIN \
  --cap-add SETUID \
  --cap-add SETGID \
  --cap-add SYS_PTRACE \
  --security-opt seccomp=unconfined \
  --security-opt apparmor=unconfined \
  --pids-limit 128 \
  --tmpfs /tmp:rw,nosuid,nodev,size=128m,uid=10001,gid=10001 \
  --tmpfs /run:rw,nosuid,nodev,noexec,size=32m,uid=10001,gid=10001 \
  -e CODEX_HOME=/home/appuser/.codex \
  -e CODEX_ACCESS_TOKEN="$TOKEN_CANARY" \
  -e CODEX_ACCOUNT_ID=smoke-test \
  --mount type=bind,src="$SMOKE/work",dst=/work \
  --mount type=bind,src="$SMOKE/control",dst=/run-output \
  --mount type=bind,src="$SMOKE/codex-home",dst=/home/appuser/.codex \
  --mount type=bind,src=/opt/pipeline/codex-requirements/offline.toml,dst=/etc/codex/requirements.toml,readonly \
  "${READONLY_MOUNT_ARGS[@]}" \
  --entrypoint /bin/bash \
  codex-agent:latest -lc '
    cd /work
    exec /usr/local/bin/codex sandbox \
      --include-managed-config \
      --permission-profile pipeline_offline -- \
      /work/tmp/test-command.sh
  '
```

Verify that the staged workspace still matches the input manifest:

```bash
sudo /opt/pipeline/stage.py verify-workspace \
  "$SMOKE/work" "$SMOKE/input-manifest.json"
```

The Docker command and final workspace verification must both exit with status
`0`. A Bubblewrap namespace error means the Docker security options, image build,
or host user-namespace support do not match this setup; do not continue to
production until the smoke test passes.

### 8d. Deterministic collection

This is a real collection test and may push new data:

```bash
RUN_ID="manual-$(date -u +%Y%m%dT%H%M%SZ)"
sudo /opt/pipeline/collect-data.sh "$RUN_ID" /tmp/collect-status.json
sudo jq . /tmp/collect-status.json
```

### 8e. Sequential weekly research

Test the two research phases in the order the controller uses them. The Flexible
phase is separate because production runs it after the report summaries:

```bash
RUN_ID="manual-research-$(date -u +%Y%m%dT%H%M%SZ)"
sudo /opt/pipeline/orchestrate.py weekly-research "$RUN_ID"
```

### 8e.1. Report summaries before Flexible

If deterministic data changed, create the report summaries before the Flexible
research phase. The orchestrator runs NPI, Pharma, Spread, and Context
sequentially and publishes them in one commit at the end.

If `/opt/pipeline/orchestrate.py` was installed before this subsection was
added, reinstall the orchestrator from section 7e first so the
latest report-selection and output-validation logic is available. Use the same
`RUN_ID` from the weekly-research command so the phase audit directories belong
to one run.

```bash
sudo /opt/pipeline/orchestrate.py report-summaries "$RUN_ID"
sudo jq . \
  "/opt/Ebola_data_Codex/data/agent-runs/$RUN_ID/report-summaries/phase-manifest.json"
```

For manual inspection, add `--pause-after-report-task`. At each checkpoint, the
command prints the temporary draft summary path and draft audit path. Nothing
has been copied into `/opt/Ebola_data_Codex` or pushed yet. Inspect those paths
from another terminal with `sudo`, then press Enter to continue. Press Ctrl-C at
a checkpoint to abort before publication.

By default, the report selector mounts only `.pdf` files under the allowed raw
source directories `africacdc_reports`, `who_reports`, and `insp_reports`.
Override with `RAW_REPORT_SUFFIXES` or `RAW_REPORT_SOURCE_DIRS` only if the
source tree intentionally uses different names.

After the command exits with status `0`, confirm that each summary tree exists:

```bash
for path in \
  data/npi-summaries \
  data/pharma-summaries \
  data/spread-summaries \
  data/context-summaries
do
  sudo test -d "/opt/Ebola_data_Codex/$path" \
    && echo "present: $path" \
    || echo "missing: $path"
done
```

The manifest should list all four tasks under `pending_reports_per_task`.
`tasks_completed` records how many agents actually processed reports. If a task
reports no pending reports, it is skipped and no new summary content is expected
for that task. All generated summary changes and the report-summary audit tree
are committed and pushed together after the final checkpoint.

Only run the Flexible phase after `weekly-research` and, when deterministic data
changed, `report-summaries` both exit with status `0`:

```bash
sudo /opt/pipeline/orchestrate.py weekly-research-flexible "$RUN_ID"
```

Confirm that the two `weekly-research` audit directories contain auth slots `01`
and `02`, and that the `weekly-research-flexible` audit directory contains `03`.
Check the `weekly-research` phase manifest for `repository_agent_order` equal to
`["news", "social"]`, and the `weekly-research-flexible` manifest for
`runs_after` equal to `["weekly-research", "report-summaries"]`. News and Social
may change only the four shared files; Flexible may change only
`flexible_summary.json` and `flexible_screened_sources.json`.

Also confirm that the Flexible read-only mount audit lists the report-summary
paths and shared web-research files:

```bash
sudo jq -r '.readonly[].target' \
  "/opt/Ebola_data_Codex/data/agent-runs/$RUN_ID/weekly-research-flexible/flexible/readonly-mounts.json" \
  | sort -u
```

### 8f. Four-way Full forecast integration test

This test is required before relying on simultaneous production execution:

```bash
RUN_ID="manual-forecast-$(date -u +%Y%m%dT%H%M%SZ)"
sudo /opt/pipeline/orchestrate.py forecasts "$RUN_ID"
```

While it runs, inspect resource use:

```bash
docker stats
```

If the four containers are killed for memory pressure or the account returns
concurrency/rate errors, reduce per-container resources or temporarily restore
serialized Full execution. Separate auth files prevent refresh-file races; they
cannot override server-side limits.

### 8g. Nightly controller dry integration

Run the full pipeline once manually after the phase tests:

```bash
sudo /usr/local/sbin/ebola-codex-nightly
```

## 9. Verify isolation, provenance, and transcripts

Check the following before production:

```bash
# The host credential account cannot read the real checkout. The root-run
# orchestrator alone selects exact read-only subpaths for containers. Expected
# result: Permission denied.
sudo -u codexagent head -c 1 /opt/Ebola_data_Codex/README.md

# Re-run the Section 8c boundary test after every Codex, Docker, kernel, or image
# upgrade. The test is the operational proof that the inner sandbox is engaged.

# Small mutable seeds retain hash manifests; large immutable inputs are recorded
# separately as exact read-only mount targets under a frozen source commit.
sudo find data/agent-runs -name input-manifest.json | head
sudo find data/agent-runs -name readonly-mounts.json | head

# The shared News/Social files and Flexible-owned files exist and are valid arrays.
for file in \
  screened_sources.json acceptance_summary.json effectiveness_summary.json \
  other_findings_summary.json flexible_screened_sources.json flexible_summary.json; do
  sudo jq -e 'type == "array"' "/opt/Ebola_data_Codex/data/web_research/$file" >/dev/null
done

# No authentication cache is committed.
cd /opt/Ebola_data_Codex
! git ls-files | grep -E '(^|/)auth\.json$|(^|/)token\.json$'

# Transcript artifacts are present for a completed task.
find data/agent-runs -path '*/_pipeline/events.jsonl' -o -name events.jsonl | head
find data/agent-runs -name thread-id.txt | head
```

For each audit directory, `auth-slot.txt` records `offline` or the online slot
number. `events.jsonl`, the final response, the effective prompt,
`readonly-mounts.json`, and matching session files are retained. No persistent
refresh-token-bearing `auth.json` is mounted or copied into any agent container;
task-local refresh-tokenless auth files are excluded from capture, and exact
access-token, ID-token, and account-id strings are redacted before publication.

Review repository growth periodically. Session transcripts and event streams can
be large; establish a retention policy before the repository becomes unwieldy.

## 10. Replace GitHub Actions with local cron

`ubuntu-latest` was a GitHub-hosted, ephemeral Ubuntu virtual machine selected by
`runs-on: ubuntu-latest`. It was not your laptop. This setup removes that runner
entirely: deterministic scripts, agents, Docker containers, Git operations, and
the scheduler all execute on the self-hosted Ubuntu laptop.

### 10a. Disable the repository workflow

Delete the scheduled GitHub workflow so it cannot duplicate the local run:

```bash
sudo git -C /opt/Ebola_data_Codex rm .github/workflows/python-app.yml
sudo git -C /opt/Ebola_data_Codex \
  -c user.name="agent-bot" \
  -c user.email="agent-bot@users.noreply.github.com" \
  commit -m "move Ebola pipeline scheduling to local cron"
sudo env \
  GIT_SSH_COMMAND="ssh -i /opt/pipeline/deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new" \
  git -C /opt/Ebola_data_Codex push origin main
```

If a GitHub self-hosted runner was previously registered solely for this
pipeline, unregister and remove it after confirming no other workflow uses it.
The `/opt/actions-runner` directory is no longer part of this design.

### 10b. Set the UTC timezone and runtime configuration

```bash
sudo timedatectl set-timezone UTC
timedatectl

sudo tee /etc/default/ebola-codex >/dev/null <<'EOF'
PIPELINE_TIMEZONE=UTC
CODEX_OFFLINE_CPUS=1
CODEX_OFFLINE_MEMORY=3g
CODEX_ONLINE_CPUS=1
CODEX_ONLINE_MEMORY=3g
CODEX_MODEL_FALLBACK_CHAIN=gpt-6-astra:high,gpt-5.6-sol:high,gpt-5.6-terra:high,gpt-5.6-luna:high
CODEX_NO_LIMITS_MODEL_CHAIN=gpt-5.6-sol:high,gpt-5.6-terra:high,gpt-5.6-luna:high
CODEX_MODEL_CAPACITY_RETRIES=5
CODEX_MODEL_CAPACITY_RETRY_DELAY_SECONDS=120
EOF
sudo chown root:root /etc/default/ebola-codex
sudo chmod 0644 /etc/default/ebola-codex
```

To update an existing installation so Astra is the primary model for scheduled
runs, direct orchestrator runs, and direct runner invocations, run this guarded
migration. It first backs up every file it changes under `/var/backups/`:

```bash
sudo bash <<'EOF'
set -euo pipefail

CHAIN='gpt-6-astra:high,gpt-5.6-sol:high,gpt-5.6-terra:high,gpt-5.6-luna:high'
BACKUP_DIR="$(mktemp -d /var/backups/ebola-codex-models.XXXXXXXX)"
chmod 0700 "$BACKUP_DIR"

FILES=(
  /etc/default/ebola-codex
  /opt/pipeline/orchestrate.py
  /opt/pipeline/offline-config.toml
  /opt/pipeline/offline-forecast-config.toml
  /opt/pipeline/offline-mobility-config.toml
  /opt/pipeline/run-offline.sh
  /opt/pipeline/run-online.sh
)

for path in "${FILES[@]}"; do
  [ -f "$path" ] && [ ! -L "$path" ] || {
    echo "missing, non-regular, or symbolic-link file: $path" >&2
    exit 2
  }
done

grep -q '^CODEX_MODEL_FALLBACK_CHAIN=' /etc/default/ebola-codex
grep -q '"CODEX_MODEL_FALLBACK_CHAIN",' /opt/pipeline/orchestrate.py
for path in \
  /opt/pipeline/offline-config.toml \
  /opt/pipeline/offline-forecast-config.toml \
  /opt/pipeline/offline-mobility-config.toml; do
  grep -q '^model = ' "$path"
done
for path in /opt/pipeline/run-offline.sh /opt/pipeline/run-online.sh; do
  grep -q '^MODEL_NAME=' "$path"
done

for path in "${FILES[@]}"; do
  cp -a -- "$path" "$BACKUP_DIR/"
done

sed -i -E \
  "s|^CODEX_MODEL_FALLBACK_CHAIN=.*$|CODEX_MODEL_FALLBACK_CHAIN=$CHAIN|" \
  /etc/default/ebola-codex

sed -i -E \
  '/"CODEX_MODEL_FALLBACK_CHAIN",/{n;s|^[[:space:]]*".*",[[:space:]]*$|        "gpt-6-astra:high,gpt-5.6-sol:high,gpt-5.6-terra:high,gpt-5.6-luna:high",|;}' \
  /opt/pipeline/orchestrate.py

for path in \
  /opt/pipeline/offline-config.toml \
  /opt/pipeline/offline-forecast-config.toml \
  /opt/pipeline/offline-mobility-config.toml; do
  sed -i -E 's|^model = .*$|model = "gpt-6-astra"|' "$path"
done

for path in /opt/pipeline/run-offline.sh /opt/pipeline/run-online.sh; do
  sed -i -E 's|^MODEL_NAME=.*$|MODEL_NAME="${CODEX_MODEL:-gpt-6-astra}"|' "$path"
done

chown root:root "${FILES[@]}"
chmod 0644 \
  /etc/default/ebola-codex \
  /opt/pipeline/offline-config.toml \
  /opt/pipeline/offline-forecast-config.toml \
  /opt/pipeline/offline-mobility-config.toml
chmod 0755 \
  /opt/pipeline/orchestrate.py \
  /opt/pipeline/run-offline.sh \
  /opt/pipeline/run-online.sh

bash -n /opt/pipeline/run-offline.sh
bash -n /opt/pipeline/run-online.sh
python3 -m py_compile /opt/pipeline/orchestrate.py

grep -qxF "CODEX_MODEL_FALLBACK_CHAIN=$CHAIN" /etc/default/ebola-codex
grep -qF "        \"$CHAIN\"," /opt/pipeline/orchestrate.py
for path in \
  /opt/pipeline/offline-config.toml \
  /opt/pipeline/offline-forecast-config.toml \
  /opt/pipeline/offline-mobility-config.toml; do
  grep -qxF 'model = "gpt-6-astra"' "$path"
done
for path in /opt/pipeline/run-offline.sh /opt/pipeline/run-online.sh; do
  grep -qxF 'MODEL_NAME="${CODEX_MODEL:-gpt-6-astra}"' "$path"
done

grep -HnE '^(model =|MODEL_NAME=|CODEX_MODEL_FALLBACK_CHAIN=)' \
  /etc/default/ebola-codex \
  /opt/pipeline/offline-config.toml \
  /opt/pipeline/offline-forecast-config.toml \
  /opt/pipeline/offline-mobility-config.toml \
  /opt/pipeline/run-offline.sh \
  /opt/pipeline/run-online.sh
grep -A3 'CODEX_MODEL_FALLBACK_CHAIN' /opt/pipeline/orchestrate.py
echo "Backups: $BACKUP_DIR"
EOF
```

Every reported `model` and `MODEL_NAME` value must be `gpt-6-astra`, and the
general fallback chain (configuration and Python default) must begin with
`gpt-6-astra:high`. NoLimits has its separate Sol → Terra → Luna chain.
No service restart is
required; the nightly controller reads `/etc/default/ebola-codex` at the start
of every run.

`CODEX_MODEL_FALLBACK_CHAIN` is tried left-to-right after the configured
capacity retries for each model. Use only models and reasoning-effort levels that
are enabled for the same authenticated Codex slots. If capacity remains a
recurring issue, prefer adding known-good lower-effort or alternate-model entries
over repeatedly retrying one saturated high-effort model.

The nightly controller sources `/etc/default/ebola-codex` automatically. Direct
manual invocations of `/opt/pipeline/orchestrate.py` do not, so prefix them with
`sudo env CODEX_MODEL_CAPACITY_RETRIES=5 CODEX_MODEL_CAPACITY_RETRY_DELAY_SECONDS=120`
or source the config before running one-off phases.

### 10c. Install the cron entry

Save as `/etc/cron.d/ebola-codex`:

```
# /etc/cron.d/ebola-codex
# The host timezone is UTC.
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

# 16:00 UTC auth check — cron mails root on failure. Forward root's mail or change
# MAILTO to your address so you receive the alert before the 00:12 UTC nightly run.
MAILTO=root
0 16 * * * root /opt/pipeline/check-auth.sh

# Nightly pipeline — failures are logged to /var/log/ebola-codex, not mailed.
MAILTO=""
12 0 * * * root /usr/local/sbin/ebola-codex-nightly
```

```bash
sudo chown root:root /etc/cron.d/ebola-codex
sudo chmod 0644 /etc/cron.d/ebola-codex
sudo systemctl restart cron
sudo systemctl status cron --no-pager
```

The trigger is 00:12 UTC year-round. Because the host timezone is UTC there is
no DST ambiguity.

### 10d. Observe the local scheduler

```bash
sudo tail -f /var/log/syslog | grep CRON
sudo find /var/lib/ebola-codex/runs -maxdepth 2 -type f -print
sudo ls -lt /var/log/ebola-codex
```

A failed run can be restarted manually from its phase markers. A completed date
is not rerun. NoLimitsAll is part of the Tuesday `forecasts` phase, so it is
retried or skipped with that phase marker.

The controller prunes its own local artifacts at the end of a successful run: run
state after 45 days, phase logs after 45 days, and failed-run trees after 90
days. Adjust those windows to your own retention policy; all can contain
transcript and source material. Note that pruning only happens on a successful
run, so a laptop that fails every night keeps accumulating logs until a run
completes.

Because `MAILTO=""` silences cron mail, a failure is visible only in
`/var/log/ebola-codex` and in the missing `complete` marker. A cheap daily check:

```bash
sudo test -f "/var/lib/ebola-codex/runs/$(date +%F)/complete" \
  || echo "Ebola pipeline did not complete for $(date +%F)"
```

### 10d.1. Resume after repairing host sandbox startup

After Sections 1a and 8b pass, rerun the controller on the host:

```bash
sudo /usr/local/sbin/ebola-codex-nightly
sudo test -f "/var/lib/ebola-codex/runs/$(date -u +%F)/complete" \
  && echo "Today's Ebola pipeline is complete"
```

With this guide's UTC configuration, a same-day retry reuses that day's run ID
and successful phase markers. For the September 26, 2026 failure, collection
already succeeded, so the retry resumes report summaries. The updated controller
preserves previous phase logs as `*.log.previous-<timestamp>-<pid>` before
opening a new log. Check the new workflow summary for `Nightly exit code: 0` and the completion
marker above. If another controller is already running, the new invocation exits
without doing work; wait for the active run before checking completion.

On a later date the controller starts that date's run. Summary agents select all
unscreened reports, so they also pick up the backlog from the failed dates.
Previous dates' incomplete run markers remain historical; do not delete phase
markers or change the system clock to replay them.

### 10d.2. Install the research-contract fix and resume September 29

Run these commands from the development checkout containing the changes. The
installer extracts and validates the orchestrator and controller from this
guide, then installs them with the News, Social, and Flexible prompts. It takes
both pipeline locks, refuses to update a running pipeline, and backs up the five
installed files under `/var/backups/ebola-orchestration-*`. Credentials, runtime
configuration, Docker images, collected data, and completion markers are not
part of this update. The helper defaults to checking only; `--install` applies it.

```bash
cd /home/iru-mls/Documents/repositories/gather_Ebola_reports
python3 -m unittest discover -s tests -v
python3 scripts/install_pipeline_update.py
sudo python3 scripts/install_pipeline_update.py --install
```

Install directly from this checkout. A `git pull` of `/opt/Ebola_data_Codex`
alone will not install changes to `/opt/pipeline/` or the controller, and cannot
retrieve these edits until they have been committed and pushed.

The following guarded command resumes the failed September 29 run **on the
same UTC date**. It verifies the original run ID and completed collection before
starting the controller. Do not delete `collect.ok`, the run ID, or other phase
markers. The controller skips collection, retries News → Social, then runs the
required report summaries, optional Flexible pass, and forecasts. Any required
mobility summary also runs if the collection status lists changed mobility data.

```bash
sudo bash <<'EOF_RESUME'
set -euo pipefail
[ "$(date -u +%F)" = 2026-09-29 ] || {
  echo "This command resumes the September 29 run only on September 29 UTC." >&2
  exit 1
}
RUN_STATE=/var/lib/ebola-codex/runs/2026-09-29
[ "$(cat "$RUN_STATE/run-id")" = 20260929T001201Z-2026-09-29 ]
[ -f "$RUN_STATE/collect.ok" ]
[ -s "$RUN_STATE/collect-status.json" ]
exec /usr/local/sbin/ebola-codex-nightly
EOF_RESUME
```

In another terminal, watch the research log and final summary:

```bash
sudo tail -F /var/log/ebola-codex/20260929T001201Z-2026-09-29-research.log
# After the controller exits:
sudo test -f /var/lib/ebola-codex/runs/2026-09-29/complete \
  && echo "September 29 pipeline completed"
tail -45 /home/iru-mls/Desktop/agent_workflow_log.txt
```

On a later UTC date, follow Section 10d.1 instead: the controller starts that
date's schedule, which does not include weekly research/forecasts unless it is
Tuesday. This update does not backdate forecasts or replay an old Tuesday run
under a later date. No reboot or Docker rebuild is required for these changes.

### 10e. Daily authentication health check

A cron job at 16:00 UTC checks whether every credential slot can still
authenticate before the 00:12 UTC nightly run. It uses `codex login status`,
which reads the local `auth.json` without making a model API call. This catches
missing or clearly invalid credentials, but does not check sandbox startup or
server-side token validity. Run Section 8b after host sandbox changes. Failures
during the nightly broker request are recorded in the phase log under
`/var/log/ebola-codex/`; failures before container startup do not create a
`/opt/pipeline/failed-runs/` audit directory.

Save as `/opt/pipeline/check-auth.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

LOG_DIR=/var/log/ebola-codex
install -d -m 0750 -o root -g adm "$LOG_DIR"

TIMESTAMP="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
FAILED=0

log() {
  printf '[%s] %s\n' "$TIMESTAMP" "$*" | tee -a "$LOG_DIR/auth-check.log"
}

check_slot() {
  local label="$1"
  local codex_home="$2"
  if sudo -u codexagent env -i \
      HOME=/home/codexagent \
      CODEX_HOME="$codex_home" \
      PATH=/usr/local/bin:/usr/bin:/bin \
      /usr/local/bin/codex login status >/dev/null 2>&1; then
    log "OK     $label"
  else
    log "FAILED $label"
    FAILED=1
  fi
}

log "=== auth check begin ==="
check_slot "offline" /opt/codex-home
for slot in 01 02 03 04 05 06 07; do
  check_slot "slot-${slot}" "/opt/codex-auth/slot-${slot}"
done

if [ "$FAILED" -ne 0 ]; then
  log "=== RESULT: one or more slots failed — fix before 00:12 UTC ==="
  log "    offline: CODEX_HOME=/opt/codex-home /usr/local/bin/codex login"
  log "    online:  /opt/pipeline/login-auth-slot.sh NN"
  exit 1
fi
log "=== RESULT: all slots OK ==="
```

```bash
sudo chown root:root /opt/pipeline/check-auth.sh
sudo chmod 0755 /opt/pipeline/check-auth.sh
sudo bash -n /opt/pipeline/check-auth.sh
sudo systemctl restart cron
```

The cron entry added in Section 10c sets `MAILTO=root` for the 16:00 UTC job, so a
failed check generates a cron mail to root. To receive that mail at your own
address, add a forwarding alias:

```bash
# Replace with your address, then reload the alias database.
echo "root: you@example.com" | sudo tee -a /etc/aliases
sudo newaliases
```

To inspect the most recent check result manually:

```bash
sudo tail -20 /var/log/ebola-codex/auth-check.log
```

## 11. What to check first if something breaks

- **`bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted` while loading
  `AGENTS.md`** — check the host kernel log with
  `sudo journalctl -k --since "10 minutes ago" | grep -E 'apparmor=|bwrap'`.
  `profile="unprivileged_userns"`, `comm="bwrap"`, and
  `capname="net_admin"` identify the host AppArmor failure seen on September 25
  and 26, 2026. Install/load Ubuntu's `bwrap-userns-restrict` profile in Section
  1a, run Section 8b, then resume via Section 10d.1. The failure occurs inside
  the token broker before Docker starts; model fallbacks encounter the same
  host error.
- **Nightly exits with code 1 but an older summary says `0 total` / `Failed tasks:
  none`** — install Section 10d.2. The updated summary reports host-side failures
  from phase status records, even without task manifests or retained audits. It
  also recognizes the historical unexpected-file rejection in research logs.
  Inspect `/var/log/ebola-codex/<RUN_ID>-*.log` for the full error.
- **Only one or two Full jobs start** — inspect the four active slot status checks,
  `auth-slot.txt`, Codex errors, and workspace rate limits. Distinct auth caches
  prevent file-level collisions but do not guarantee four server-side slots.
- **You see `failed-run audit retained` during model fallback** — that line is
  emitted for every failed attempt, even when the next retry or fallback model
  succeeds. Check the final workflow summary for `Failed tasks: none` and
  `Model fallbacks used` before treating it as a failed pipeline.
- **A model reports capacity even though interactive chats work** — the pipeline
  uses disposable Docker runs, fixed auth slots, long prompts, web-enabled tasks,
  and sometimes several concurrent agents. That traffic pattern can hit
  server-side capacity independently of normal chat usage. Increase
  `CODEX_MODEL_CAPACITY_RETRIES`, lengthen
  `CODEX_MODEL_CAPACITY_RETRY_DELAY_SECONDS`, or add a known-good fallback model
  or lower reasoning effort to `CODEX_MODEL_FALLBACK_CHAIN`.
- **A slot returns 401** — rerun `/opt/pipeline/login-auth-slot.sh NN` for that
  slot. Do not replace it with a copy from another slot.
- **A weekly research agent changes an unexpected file** — install the revised
  orchestrator and research prompts using Section 10d.2. News and Social
  may update the same four shared files because they execute sequentially within
  the `weekly-research` phase; Flexible runs in the later
  `weekly-research-flexible` phase and may update only its two dedicated files.
  The runtime contract lists those exact files; completion notes belong in the
  final response, and scripts and scratch files belong under `tmp/`. The
  orchestrator rejects other paths and invalid JSON arrays and retains the
  rejected results under `/opt/pipeline/failed-runs/` before cleanup.
- **Flexible summarized stale report summaries** — confirm the controller reached
  `weekly-research-flexible` *after* `report-summaries`. Check that
  `$RUN_STATE/report-summaries.ok` predates
  `$RUN_STATE/research-flexible.ok`, and that the run's
  `weekly-research-flexible/flexible/input-manifest.json` lists files under
  `data/npi-summaries` and the other summary trees. If the phase ran too early,
  the run-state markers will show the flexible marker created first.
- **NoLimitsAll forecast subtask fails** — confirm
  `/opt/pipeline/agents/NoLimitsAll.md` exists and slot `07` is authenticated.
  Inspect `/var/log/ebola-codex/<RUN_ID>-forecasts.log`,
  `data/agent-runs/<RUN_ID>/forecasts/phase-manifest.json`, and
  `data/agent-runs/<RUN_ID>/forecasts/no-limits/online/all/auth-slot.txt`.
- **The cron job did not run at 00:12 UTC** — check `timedatectl`, cron status,
  and `/var/log/syslog`. The intended timezone is UTC.
- **Collection works manually but not under cron** — verify the deploy key,
  `/opt/pipeline/collector-venv`, absolute paths, and `/var/log/ebola-codex`.
- **An offline task reports a Bubblewrap or namespace error** — rebuild
  `codex-agent:latest`, confirm `/usr/bin/bwrap` is setuid inside the image and
  `codex-linux-sandbox` resolves on the container `PATH`, then rerun the Section
  8c boundary test. The offline `docker run` must retain the documented
  capability, seccomp, and AppArmor options; do not silently fall back to
  `danger-full-access`.
- **An offline task says `codex-linux-sandbox: Permission denied` inside the
  agent's final message** — check the host source
  `/opt/pipeline/codex-requirements/offline.toml` (mounted as
  `/etc/codex/requirements.toml` inside the container). It must not deny the
  entire `/home/appuser/.codex` tree, because Codex creates helper dispatch
  paths below `CODEX_HOME` while launching sandboxed shell commands. Deny
  `/home/appuser/.codex/auth.json`, `config.toml`, and transcript/log paths
  instead, as shown in Section 4a.
- **The laptop runs out of disk during forecasts** — forecast input trees should
  not be copied per task. Inspect the task audit's `readonly-mounts.json` and
  compare it with `input-manifest.json`: large `data/processed`, summary, web, or
  mobility files belong only in the read-only mount audit. Peak scratch should be
  dominated by outputs, transcripts, virtual environments, and pip caches. The
  report-summary selected-input view may copy only pending reports when `/tmp`
  and the checkout are on different filesystems.
- **Docker jobs are killed** — four concurrent Full containers can require
  substantial memory. Reduce `CODEX_ONLINE_MEMORY` or `CODEX_OFFLINE_MEMORY`,
  install fewer libraries, or serialize the Full wave until the laptop is
  upgraded.
- **An online job exceeds its token lifetime** — short-lived token injection
  deliberately excludes refresh tokens. Retry with a fresh slot snapshot. A very
  long-running online forecast may require a resumable design.
- **Transcripts contain no raw hidden reasoning** — the pipeline stores all
  reasoning and session material Codex exposes, but models do not necessarily
  expose private hidden chain-of-thought.
