#!/usr/bin/env bash
# Copy the project to the team's public repository on github.com (decision 0016), so anyone can read
# the code; github.sfu.ca stays the course repository, where we work and commit.
#
# The copy is every committed file except Yahoo's prices: clean/prices.parquet and clean/master.parquet
# are left out, as on every public copy (decisions 0011 and 0015), and PUBLIC_COPY.md says how to
# rebuild them. The history is not copied either: each sync is one new commit by a neutral team name,
# so nobody's email address from github.sfu.ca appears there.
#
# Runs after each commit or pull on main (scripts/install_git_hooks.sh), like the docs, dashboard and
# live-stream syncs. Nobody edits the public repository itself: the next sync would overwrite it.
# The address comes from: git config calendar-effects.publicRemote (the installer sets it).
# Without it, it does nothing. An https address signs in with the GitHub CLI (gh auth login).
#   scripts/sync_public_repo.sh              copy and push (main only)
#   scripts/sync_public_repo.sh --into DIR   only write the files into DIR (the tests use this)
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
LEFT_OUT=(clean/prices.parquet clean/master.parquet)
AUTHOR_NAME="Calendar Effects team"
AUTHOR_EMAIL="team@calendar-effects.invalid"     # .invalid can never be a real address

notice() {
  cat <<'EOF'
# About this repository

This is a read-only copy of the Calendar Effects project (CMPT 732, Simon Fraser University, Fall 2026).
We develop and commit in the course's repository on github.sfu.ca; every change there is copied here
automatically (`scripts/sync_public_repo.sh`), so please don't open pull requests here.

**Prices are not included.** `clean/prices.parquet` and `clean/master.parquet` hold daily prices from
Yahoo Finance, which we don't republish. To rebuild them:

```bash
python3 etl/prices_download.py && python3 etl/prices_clean.py && python3 etl/join_master.py
```

Everything else, including the code, the configuration, the Wikipedia page views, the docs site and the
results, is here. Start with `README.md`, or the guided tour at https://calendar-effects.mintlify.app.
EOF
}

bundle() {  # write the public copy into $1: the committed files, minus the prices, plus the notice
  local dest="$1"
  find "$dest" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
  if git -C "$root" rev-parse --verify -q HEAD >/dev/null 2>&1; then
    git -C "$root" archive HEAD | tar -x -C "$dest"          # exactly what is committed
  else                                                       # no git (the commit hook's test copy): the files on disk
    tar -C "$root" --exclude=.git --exclude=__pycache__ --exclude=.venv --exclude=data --exclude=raw \
      --exclude=checkpoints -cf - . | tar -x -C "$dest"
  fi
  for f in "${LEFT_OUT[@]}"; do rm -f "$dest/$f"; done
  notice > "$dest/PUBLIC_COPY.md"
}

if [ "${1:-}" = "--into" ]; then
  bundle "$2"
  exit 0
fi

branch=$(git -C "$root" rev-parse --abbrev-ref HEAD)
if [ "$branch" != "main" ]; then          # only main is copied; branches wait for their merge
  echo "public copy: on branch $branch, not main; nothing copied."
  exit 0
fi
remote=$(git -C "$root" config --get calendar-effects.publicRemote || true)
if [ -z "$remote" ]; then
  echo "public copy: no calendar-effects.publicRemote set, nothing to push (scripts/install_git_hooks.sh sets it)."
  exit 0
fi

g() {  # git, signing in to https remotes with the GitHub CLI when it is available
  if command -v gh >/dev/null 2>&1 && [[ "$remote" == https://* ]]; then
    git -c credential.helper= -c 'credential.helper=!gh auth git-credential' "$@"
  else
    git "$@"
  fi
}

cache="$(git -C "$root" rev-parse --git-common-dir)/public-repo-sync"
case "$cache" in /*) ;; *) cache="$root/$cache" ;; esac
if [ ! -d "$cache/.git" ]; then
  rm -rf "$cache"
  git init -q -b main "$cache"
  git -C "$cache" remote add origin "$remote"
fi
if g -C "$cache" fetch -q origin main 2>/dev/null; then
  git -C "$cache" checkout -q -B main FETCH_HEAD
fi

bundle "$cache"
git -C "$cache" add -A
if git -C "$cache" diff --cached --quiet; then
  echo "public copy: already up to date."
  exit 0
fi
git -C "$cache" -c user.name="$AUTHOR_NAME" -c user.email="$AUTHOR_EMAIL" \
  commit -q -m "Sync from $(git -C "$root" rev-parse --short HEAD)"
g -C "$cache" push -q origin HEAD:main
echo "public copy: pushed to $remote"
