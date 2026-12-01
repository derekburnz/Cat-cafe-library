---
name: first-bait-cut-5074
description: Issue #5074 first bait cutscene "none" plus frozen Scriptable camera after Tame: audit result, Effects PR #5075, what GE and Sync trace
metadata:
  type: project
  modified: 2026-11-17T12:28:52.536Z
---

2026-11-17 12:30 UTC, Motion-FX with Gameplay-Engineer (GE claimed #5074).

- Audit: no Effects cut runs on the first Tame. Every Effects camera holder has a cap (FirstBaitCut, ContextCut, BigTraitCut, MysticIntroCut) or needs a live cannon flight (CannonGlide). UI sets no camera type. The only uncapped Scriptable holders are IntroController's park step and the tackle lesson's lessonStep (GE's). GE's guess: the tackle lesson playing while the PC 3D view is black. Sync logs park and lesson state on a real first bait.
- "none" cause on the Effects side: server puts the first bait cat out at Bait.catOutAt = placedAt + 1 (whole os.time seconds, 1 s BaitService loop), so 1 to 2 s after the food plus Atomic streaming; FirstBaitCut gave up at waitCat 2.0. PR #5075 (branch claude/first-bait-wait): waitCat 3.0, cap 5.5. GE agreed; server timing stays.
- PC results file: C:\Users\Derek\Downloads\catch a cat cafe\qa-2026-11-15\fxafterload\results.txt (folder access granted to this thread 2026-11-17).

Related: [[motion-fx-agent-lane]], [[load-time-and-streaming-2026-11-17]]
