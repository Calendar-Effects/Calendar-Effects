#!/usr/bin/env bash
# Install this repository's git hooks on your machine (decision 0011). Optional, per person.
#
#   pre-commit   rebuilds docs-site/ (scripts/build_docs.py) and stages it, so a commit you make
#                by hand never leaves the docs behind. (Claude Code commits are also checked by
#                .claude/hooks/pre-commit-tests.sh, which runs tests/test_docs_site.py.)
#   post-commit  in the background, on main: pushes docs-site/ to the docs repository Mintlify deploys,
#                the dashboard to the repository Streamlit Community Cloud deploys, the project copy
#                the cloud streamer runs, and the public copy of the code (scripts/sync_docs_site.sh,
#                scripts/sync_dashboard_app.sh, scripts/sync_live_stream.sh, scripts/sync_public_repo.sh;
#                decisions 0011, 0013, 0015, 0016).
#   post-merge   the same four pushes after a `git pull` that brings in new commits, so a pull request
#                merged on the github.sfu.ca website reaches the copies at the next pull, not only at
#                the next commit. (A `git pull --rebase` runs no post-merge hook; commit to catch up.)
#
# It also points those four at the team's github.com repositories (git config calendar-effects.*;
# an address already set is kept). Pushing needs the GitHub CLI signed in (gh auth login) with write
# access to the Calendar-Effects organisation; without it the pushes fail quietly and commits still work.
#
# Each hook's lines sit between markers, so running this again replaces them, and other hooks
# already in the file (for example graphify's) are kept.
# Remove:   scripts/install_git_hooks.sh --remove
set -euo pipefail

root=$(git rev-parse --show-toplevel)
hooks=$(git -C "$root" rev-parse --git-path hooks)
case "$hooks" in /*) ;; *) hooks="$root/$hooks" ;; esac
mkdir -p "$hooks"
begin="# >>> calendar-effects docs (scripts/install_git_hooks.sh)"
end="# <<< calendar-effects docs"

strip() {  # remove our block from a hook file
  [ -f "$1" ] || return 0
  awk -v b="$begin" -v e="$end" '$0==b{skip=1;next} $0==e{skip=0;next} !skip' "$1" > "$1.tmp" && mv "$1.tmp" "$1"
}

add() {  # put our block right after the hook's first line, so it runs before any `exec` below it
  local file="$hooks/$1" body="$2"
  strip "$file"
  [ -s "$file" ] || printf '#!/bin/sh\n' > "$file"
  { head -n 1 "$file"; printf '%s\n%s\n%s\n' "$begin" "$body" "$end"; tail -n +2 "$file"; } > "$file.tmp"
  mv "$file.tmp" "$file"
  chmod +x "$file"
}

if [ "${1:-}" = "--remove" ]; then
  strip "$hooks/pre-commit"
  strip "$hooks/post-commit"
  strip "$hooks/post-merge"
  echo "Removed the docs hooks."
  exit 0
fi

python='python3'
[ -x "$root/.venv/bin/python" ] && python="$root/.venv/bin/python"

# The team's github.com repositories, from common.settings (an address already set is kept).
org=$(cd "$root/src" && "$python" -c "from common.settings import GITHUB_ORG; print(GITHUB_ORG)")
public=$(cd "$root/src" && "$python" -c "from common.settings import PUBLIC_REPO; print(PUBLIC_REPO)")
for pair in docsRemote:docs dashboardRemote:dashboard streamerRemote:live-stream; do
  key="calendar-effects.${pair%%:*}"
  git -C "$root" config --get "$key" >/dev/null || git -C "$root" config "$key" "https://github.com/$org/${pair#*:}.git"
done
git -C "$root" config --get calendar-effects.publicRemote >/dev/null || git -C "$root" config calendar-effects.publicRemote "https://github.com/$public.git"

add pre-commit "cd \"\$(git rev-parse --show-toplevel)\" && \"$python\" scripts/build_docs.py && git add docs-site"
# In the background, so a commit or a pull returns at once; each script does nothing off main.
syncs="( cd \"\$(git rev-parse --show-toplevel)\" && { scripts/sync_docs_site.sh; scripts/sync_dashboard_app.sh; scripts/sync_live_stream.sh; scripts/sync_public_repo.sh; } >/dev/null 2>&1 & )"
add post-commit "$syncs"
add post-merge "$syncs"
echo "Installed: pre-commit rebuilds and stages docs-site/; post-commit and post-merge (after a git pull) push"
echo "the docs site, the hosted dashboard, the cloud streamer's project copy and the public copy of the code"
echo "to github.com/$org (needs: gh auth login)."
