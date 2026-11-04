---
name: game-ideas-doc
description: Where the three game ideas come from, who wrote them, and which reference images the doc attaches
metadata:
  type: reference
---

The "Game Ideas" Google Doc (id 17lwL1aCtSkHIld7nx8xGkyqEHQAsI1i1FX5hSGEp13Y, shared with Derek 2026-10-25) is owned by a friend, Gavin, so he is the friend whose vision the concept sketches are checked against. The plan doc's "Game Ideas.docx" is this same document.

Its text is short (three concepts, pros and cons only for the merchant). The four images it embeds are game posters, not original art: The Trail: Frontier Challenge (merchant), Cookie Run: Kingdom and AFK Arena (auto battler), and the Pick Me Up manhwa cover, which stands for the Infinite Gacha reference. Reading the doc through Drive's `read_file_content` drops the images; `download_file_content` as a zip export includes them.

Layout as of 2026-10-27 20:30 UTC: the Cat Cafe tab is the first tab and ends with the HEADING_2 "Set 4 questions" (Derek 20:09: no explanation paragraph, just the set heading and new questions for him or Gavin). It holds Q1 to Q10, each a paragraph with a bold title, then an empty bullet for the answer and a blank line. Round 4 (old round 3 Q7 to Q22) was answered, saved (feedback/answers-2026-10-27-round4.md) and deleted. Questions with a picture have an italic "Picture:" line; Derek pastes the image under it because the Docs connector cannot upload images (insertInlineImage needs a public URL). Picture files are in /mnt/project-files/Design-Agent/round3-pictures/ under their old round 3 numbers. A whole-paragraph replaceAllText turns the paragraph bold (style of the first character), so unbold after the title. Rounds 1 (2026-10-26), 2 (2026-10-27) and round 3 Q1 to Q6 (gavin-2026-10-27-round3.md) were answered, saved word for word in the repo at docs/design/cat-cafe/feedback/gavin-<date>.md, then cleared from the doc; the repo copy of the open set is questions-for-gavin.md (now Set 4). In "Tab 1" the Cat Cafe concept sits at the top, then "Later projects" over the merchant and auto battler ideas. Editing needs the Google Docs connector; read_doc output is too big for context, so parse the saved JSON with python. Check this tab for answers before asking Gavin again, and save them to the repo feedback folder before clearing.

Related: [[concept-visuals-draft]]
