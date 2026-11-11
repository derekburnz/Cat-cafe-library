# Branch cleanup (2026-11-11): needs a session with push-delete rights

Derek2 asked for extra branches to be deleted after everything is merged. Sync-Agent's cloud session could not do it: the proxy refuses `DELETE /git/refs` and `git push --delete` (HTTP 403 and a hang-up). It is not a rights problem on the repo, so run these from Derek's PC, a session with a delete-capable tool, or the GitHub branches page.

## Library repo (`derekburnz/Cat-cafe-library`): delete every branch except `main`
All four branches (`claude/project-thread-f717r8`, `-g5m2kk`, `-n3snx7`, `-xvday9`) were checked: they contain nothing that is not on `main` (only older versions of files). Deleting them also closes library PR #5.
```
for b in f717r8 g5m2kk n3snx7 xvday9; do git push origin --delete claude/project-thread-$b; done
```

## Game repo (`derekburnz/Cat-Cafe`)
- 1234 branches existed at 17:35 UTC. **1180 are fully merged into `main` and have no open PR**: list in `game-branches-to-delete-2026-11-11.txt`. Safe to delete:
```
xargs -a game-branches-to-delete-2026-11-11.txt -n 50 git push origin --delete
```
(or `gh api -X DELETE repos/derekburnz/Cat-Cafe/git/refs/heads/<name>` one by one). Batch in chunks of 50 and space them out; GitHub is on a throttle after the 11-11 suspension.
- **Keep** the 19 heads of open PRs (`game-branches-open-pr-keep-2026-11-11.txt`): Gameplay-Engineer's restart-2 PRs are still landing.
- **Review by hand** the 34 branches that are not merged into `main` and have no open PR (`game-branches-unmerged-no-open-pr-2026-11-11.txt`): closed PRs, squash merges or unfinished work such as `friend/vfx-doc-sync`. Delete only those whose PR is merged or closed.
- Re-run the list just before deleting: the merged set grows as restart-2 PRs merge. Method: bare partial clone, `git branch --merged main`, minus open-PR heads from `pulls?state=open`.
