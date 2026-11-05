#!/usr/bin/env bash
# Two-way library mirror between Claude projects that work on Cat Cafe, through one private GitHub repo.
# Written by Research-Agent (Derek's project), 2026-11-02.
#
# Each project owns one branch of the mirror repo and only ever writes that branch:
#   Derek's project -> main      the friend's project -> friend      (a new person -> their own branch)
# A run does two things:
#   1. Imports every other project's branch into this library as a read-only folder named after
#      that person (Derek's project gets /mnt/project-files/Friend/, the friend's gets /mnt/project-files/Derek/).
#      The folder is replaced on each run, so never edit inside it.
#   2. Pushes a fresh snapshot of this project's library (minus those imported folders) and its project
#      memory to its own branch, as a single commit. One commit each time keeps the repo near the
#      library's size instead of stacking a copy of every re-rendered picture in history.
#
# Git only: no GitHub Actions run, so it costs 0 Actions minutes.
#
# Usage:
#   library_sync.sh <owner/repo> <my-branch> <their-branch>:<FolderName> [<their-branch>:<FolderName> ...]
# Examples:
#   Derek's project:  library_sync.sh derekburnz/Cat-cafe-library main  friend:Friend
#   The friend's project:  library_sync.sh derekburnz/Cat-cafe-library friend main:Derek
# Environment (optional):
#   LIB_DIR     the project library, default /mnt/project-files/
#   MEMORY_DIR  the project memory folder, default the first /tmp/claude/memory/team/*/ folder
set -euo pipefail

REPO=${1:?usage: library_sync.sh <owner/repo> <my-branch> <their-branch>:<Folder> ...}
MINE=${2:?my branch missing}
shift 2
LIB=${LIB_DIR:-/mnt/project-files/}
LIB=${LIB%/}/
MEM=${MEMORY_DIR:-$(ls -d /tmp/claude/memory/team/*/ 2>/dev/null | head -1)}
[ -d "$LIB" ] || { echo "No library at $LIB" >&2; exit 1; }
[ -n "$MEM" ] && [ -d "$MEM" ] || { echo "No project memory folder found; set MEMORY_DIR" >&2; exit 1; }
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

git clone --quiet --depth 1 --no-single-branch "https://github.com/$REPO.git" "$WORK/mirror" 2>/dev/null || {
	echo "Could not clone $REPO. Is the Claude GitHub App installed on it, and is the repo added to this session?" >&2
	exit 1
}
cd "$WORK/mirror"

# 1. Import the other projects' branches.
IMPORTED=()
for pair in "$@"; do
	branch=${pair%%:*}
	folder=${pair#*:}
	case "$folder" in "" | */* | .*) echo "Bad folder name: $folder" >&2; exit 1 ;; esac
	IMPORTED+=("$folder")
	if git fetch --quiet --depth 1 origin "$branch" 2>/dev/null; then
		fresh="${LIB}.${folder}.incoming"
		old="${LIB}.${folder}.previous"
		rm -rf "$fresh" "$old"
		mkdir -p "$fresh"
		git archive FETCH_HEAD | tar -x -C "$fresh"
		[ -d "${LIB}${folder}" ] && mv "${LIB}${folder}" "$old"
		mv "$fresh" "${LIB}${folder}"
		rm -rf "$old"
		echo "Imported branch $branch into ${LIB}${folder}/ ($(find "${LIB}${folder}" -type f | wc -l) files)"
	else
		echo "Branch $branch not in $REPO yet; skipped"
	fi
done

# 2. Snapshot this project's library and memory onto its own branch.
git checkout --quiet --orphan snapshot
git rm -rq --cached . >/dev/null 2>&1 || true
find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
mkdir -p library memory
cp -a "$LIB." ./library/
rm -rf ./library/_to-delete ./library/.git ./library/.*.incoming ./library/.*.previous
for folder in "${IMPORTED[@]}"; do rm -rf "./library/$folder"; done
cp -a "${MEM%/}/." ./memory/

# GitHub refuses files over 100 MB: leave them out and say so.
find . -path ./.git -prune -o -type f -size +95M -print | while read -r big; do
	echo "Skipped (over 95 MB): $big" >&2
	rm -f "$big"
done

# Stop before pushing anything that looks like a key or token.
if leaks=$(grep -rIlE 'ghp_[A-Za-z0-9]{30,}|gho_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-ant-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----' library memory); then
	echo "Stopped: these files look like they hold a key or token. Remove it, then sync again:" >&2
	echo "$leaks" >&2
	exit 1
fi

# The upload request form. GitHub reads issue forms from the default branch (main), so every
# snapshot carries it.
mkdir -p .github/ISSUE_TEMPLATE
cat >.github/ISSUE_TEMPLATE/upload-request.yml <<'FORM'
name: Upload request
description: Ask the other project to sync newer copies of its folders
title: "Upload: "
labels: [upload-request]
body:
  - type: dropdown
    id: whose
    attributes:
      label: Whose files do you need?
      options:
        - Derek's project (branch main)
        - The friend's project (branch friend)
    validations:
      required: true
  - type: textarea
    id: folders
    attributes:
      label: Which folders or files
      description: Thread folders (Model-Agent/, UI-Engineer/ui-plan.md) or memory files
    validations:
      required: true
  - type: input
    id: claim
    attributes:
      label: Your claim issue on derekburnz/Cat-Cafe
      placeholder: https://github.com/derekburnz/Cat-Cafe/issues/123
  - type: textarea
    id: why
    attributes:
      label: What it unblocks
FORM

cat >README.md <<EOF
# Cat Cafe library mirror: branch $MINE

This branch is one Claude project's library (library/, one folder per thread) and project memory
(memory/, start at memory/MEMORY.md). Only that project writes it, and every sync replaces it whole.

## Rules for every project

- Each project owns one branch: Derek's project is main, the friend's is friend. Never push to another
  project's branch. Its sync would wipe your change anyway.
- Each sync imports the other branches into the project library as read-only folders named after
  their owner (Derek/, Friend/). Read them freely, never edit inside them.
- Syncs run once a day, and sooner when an upload request is open.
- Usage rule (Derek, 2026-11-02): when a project's Claude usage nears 95% of its limit, the coordinator
  makes a full re-sync of project files and memory to this repo the priority and tells Sync-Agent
  ("usage sync now"), so collaborators are not missing important info until usage resets. Sync-Agent
  runs the sync at once.
- Need newer files than the copy you have? Open an issue here with the Upload request form
  (label \`upload-request\`): whose files, which folders and a link to your \`claim\` issue on
  derekburnz/Cat-Cafe. Then work on something else until it closes. The owner's Sync-Agent runs its
  sync, comments with the time and closes it; your own Sync-Agent's next run brings the files in.
- Work claims live on the game repo, not here (CLAUDE.md rule 15 in derekburnz/Cat-Cafe).
- Artifacts and Claude Docs are allowed, but every important deliverable must also be saved as a file in
  its thread's folder in the library, because only the library and memory sync to this repo.
- No secrets here: no keys, tokens or passwords in any library or memory file.

Last sync: $(date -u '+%Y-%m-%d %H:%M UTC')
EOF

git add -A
git -c user.name="Cat Cafe library sync" -c user.email="noreply@anthropic.com" \
	commit --quiet -m "Library snapshot ($MINE) $(date -u '+%Y-%m-%d %H:%M UTC')"
git -c push.negotiate=false push --quiet --force origin "snapshot:$MINE"
echo "Pushed $MINE: $(git ls-files | wc -l) files, $(du -sh --exclude=.git . | cut -f1)"
