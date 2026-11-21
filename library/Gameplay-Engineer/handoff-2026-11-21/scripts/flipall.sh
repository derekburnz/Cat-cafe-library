#!/bin/bash
R=repos/derekburnz/Cat-Cafe/actions/workflows/flags.yml
for k in "$@"; do
  before=$(gh api "$R/runs?per_page=1" --jq '.workflow_runs[0].id')
  gh api -X POST $R/dispatches -f ref=main -f 'inputs[action]=set' -f "inputs[key]=$k" -f 'inputs[value]=true' || { echo "$k dispatch failed"; continue; }
  id=$before
  for i in $(seq 1 30); do sleep 4; id=$(gh api "$R/runs?per_page=1" --jq '.workflow_runs[0].id'); [ "$id" != "$before" ] && break; done
  for i in $(seq 1 60); do sleep 5; st=$(gh api repos/derekburnz/Cat-Cafe/actions/runs/$id --jq '"\(.status) \(.conclusion)"'); case "$st" in completed*) break;; esac; done
  echo "$k run $id $st $(date -u +%H:%M:%S)"
done
