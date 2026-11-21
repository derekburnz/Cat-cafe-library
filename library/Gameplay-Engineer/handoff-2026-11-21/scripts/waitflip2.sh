#!/bin/bash
# usage: waitflip.sh PR FLAG  -- waits for the PR to merge and a publish containing it, then turns FLAG on
S=${SCRATCH:-/tmp/ge}
R=repos/derekburnz/Cat-Cafe
pr=$1; flag=$2
while true; do
  m=$(gh api $R/pulls/$pr --jq '"\(.merged) \(.merge_commit_sha) \(.state)"')
  set -- $m
  [ "$1" = true ] && sha=$2 && break
  [ "$3" = closed ] && echo "$pr closed unmerged" && exit 1
  sleep 30
done
cd ${REPO:-/home/user/Cat-Cafe}
while true; do
  git fetch -q origin main
  for line in $(gh api "$R/actions/runs?branch=main&per_page=15" --jq '.workflow_runs[] | select(.name|test("ublish")) | select(.conclusion=="success") | "\(.id),\(.head_sha)"'); do
    id=${line%,*}; head=${line#*,}
    if git merge-base --is-ancestor $sha $head 2>/dev/null; then
      up=$(gh api $R/actions/runs/$id/jobs --jq '[.jobs[] | select(.name|test("upload"))][0] | "\(.conclusion) \(.completed_at)"')
      case "$up" in success*) echo "$pr published in run $id at ${up#success }"; while pgrep -f "bash $S/flipall.sh" >/dev/null; do sleep 10; done; flock $S/flip.lock bash $S/flipall.sh $flag; exit 0;; esac
    fi
  done
  sleep 30
done
