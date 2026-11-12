# Secret cats draft (#3470)

Draft looks for Nebula, Glitch and Cafe Ghost. Not in the game repo yet.

When to add them: only after Derek OKs the looks (picture: ../for-derek-2026-11-11/secret-cats-draft-3470.png) and the
Secret rarity exists in Gameplay-Engineer's #3470 PR. Do not add them under Mythical as a stand-in (Design-Agent).

How: apply roster.diff to assets/cat-cafe/blender/cats.py (ROSTER rows and the CafeGhost chef hat prop), then
build_all.py --only for the three cats and their Gold and Sit variants, and revert the build drift.

Settled with Design-Agent and Motion-FX-Agent (2026-11-12):
- Cafe Ghost is see-through in the model, Transparency about 0.5 on the body pieces (eyes and hat solid).
- For all three, the body part itself stays the model's PrimaryPart (no invisible root away from the mesh), because
  the aura haze and the gem ride it.
