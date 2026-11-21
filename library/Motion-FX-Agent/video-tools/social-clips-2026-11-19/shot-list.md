# Social clips, batch 1 (Nov 19 to 25): shot list and cut steps

Issue #5295. Brief: Growth-Agent/social-2026-11-18/social-media-plan.md sections 5 and 7. Motion-FX writes this; Sync-Agent records on Derek's PC; the cut script below makes the three files per clip. Target: the first files in Derek's `short-video\ready\` by Thu Nov 19 noon ET (17:00 UTC).

## Rules for every clip
- 1080x1920 portrait, 60 fps, 10 to 20 s after the cut. The first frame is already mid action (start recording 2 s early and trim it off).
- Game UI on. No player names: use the test account with the Studio display name off, and hide the player list and chat (Esc menu, or `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false)` and Chat in the playtest command bar).
- Secret cats appear only as the dark shape with "???".
- Record in the dev place (Studio playtest). Use the live client only where real servers are needed (none in this batch).
- Save the raw files as `raw\<day>-<slug>.mp4`.

## How to record (Sync, Derek's PC)
1. In Studio, open the Device Emulator and add a custom device: 1080 x 1920, scale 1. Play Solo.
2. Record the Studio viewport with ffmpeg: `ffmpeg -f gdigrab -framerate 60 -i title="<Studio window title>" -c:v libx264 -preset veryfast -crf 16 raw\<name>.mp4`. You can also use OBS window capture at 60 fps; crop it to the 1080x1920 viewport.
3. For the camera moves below, paste the camera snippet into the playtest command bar (client side) right before you record.

Camera snippet (a slow orbit or push on a target; change TARGET, FROM and SECONDS):
```lua
local cam = workspace.CurrentCamera
local target = workspace:FindFirstChild("TARGET", true)
local p = target:GetPivot().Position
cam.CameraType = Enum.CameraType.Scriptable
local t0, SECONDS = os.clock(), 6
local c
c = game:GetService("RunService").RenderStepped:Connect(function()
	local k = math.min((os.clock() - t0) / SECONDS, 1)
	local a = math.rad(-30 + 60 * k)
	local d = 14 - 4 * k
	cam.CFrame = CFrame.lookAt(p + Vector3.new(math.sin(a) * d, 5, math.cos(a) * d), p + Vector3.new(0, 1.5, 0))
	if k >= 1 then c:Disconnect() cam.CameraType = Enum.CameraType.Custom end
end)
```

## The seven clips
| Day | Hook A (overlay) | Hook B (overlay) | What to record | Length |
|---|---|---|---|---|
| Thu 19 | 0.085% chance... from the cheapest food | I put out Kibble and THIS showed up | Put out a Kibble bowl; hold the Kibble odds card on screen for at least 1 s (it shows the 0.085% Mythical line); then the Mythical bait cat arriving and its reveal. If a Kibble Mythical is too slow to get, use a net catch of a Rainbow coat instead, with Hook A "1.5% chance rainbow cat". Either way: no luck boosts and no Rainbow Day unless the card on screen shows the boosted number (no clickbait rule; Growth confirmed Nov 18 17:23 UTC). | 14 s |
| Fri 20 | My cat follows me and makes me richer | This cat pays me to walk | The Tier 2 rank up, the Cat Companion scene (#5289 and #5290 live), then a walk with the companion trotting beside you and coins ticking up. If #5290 is not live by Fri, swap this clip with Sat's. | 18 s |
| Sat 21 | The commute is a cannon | Why walk when you can fly | Press Cannon in the Town Square: the launch, the glide over the town with the camera behind, and the landing in the Park. | 12 s |
| Sun 22 | My cats run this cafe while I do nothing | Cafe on autopilot | A Tier 4 or higher cafe at day: the camera slowly pushes through, with cats at stations, customers served, money bags dropping and coins rising. Hands off the keys. | 16 s |
| Mon 23 | Something snowy is coming Dec 1... | Snow is coming | The Snowy Mountain at night with snowfall, a slow push toward the Town Square portal spot, then black with the overlay "Dec 1". Show no Christmas art that is not built yet. | 10 s |
| Tue 24 | Net 1 vs Net 5 | Upgrade or nah? | A split: the same stray caught with Net 1 (small rings, plain pop), then Net 5 (its trail and burst). Record the two catches separately; the cut stacks them top and bottom. | 16 s |
| Wed 25 | POV: the Secret cat was behind you the whole time | Turn around | Walking forward in an area at night, then the camera turns 180 degrees to the Secret's dark shape with "???" behind you. Stop before the catch. | 11 s |

Every clip needs a Moments version with no voice and no lyric music: the same cut, the game's own sound only, and the overlay kept.

## Cut (one command per clip, ffmpeg)
Make A, B and Moments from one raw file. Set START (seconds to skip, so the clip opens mid action), LEN, and the hook texts:
```
set IN=raw\thu19-rare.mp4
set START=2
set LEN=14
set FONT=C\:/Windows/Fonts/FredokaOne-Regular.ttf
ffmpeg -ss %START% -t %LEN% -i %IN% -vf "scale=1080:1920,drawtext=fontfile=%FONT%:text='0.085\%% chance... from the cheapest food':fontsize=72:fontcolor=white:borderw=8:bordercolor=0x4A2E1E:x=(w-text_w)/2:y=h*0.12" -r 60 -c:v libx264 -crf 18 -c:a aac ready\thu19-rare-A.mp4
ffmpeg -ss %START% -t %LEN% -i %IN% -vf "scale=1080:1920,drawtext=fontfile=%FONT%:text='I put out Kibble and THIS showed up':fontsize=72:fontcolor=white:borderw=8:bordercolor=0x4A2E1E:x=(w-text_w)/2:y=h*0.12" -r 60 -c:v libx264 -crf 18 -c:a aac ready\thu19-rare-B.mp4
copy ready\thu19-rare-A.mp4 ready\thu19-rare-Moments.mp4
```
In a .bat file the percent sign is written `\%%` inside drawtext (as above); typed straight in the console it is `\%`. If the Fredoka font is not installed, use `C\:/Windows/Fonts/arialbd.ttf`. For Tue's split, stack the two catches first: `ffmpeg -i net1.mp4 -i net5.mp4 -filter_complex "[0]scale=1080:960[a];[1]scale=1080:960[b];[a][b]vstack" raw\tue24-nets.mp4`.

## Covers and end card (Model-Agent, /mnt/project-files/Model-Agent/social-covers-2026-11-19/)
One 1080x1920 `Cover_<Day>_*.png` per clip and `EndCard_PlayNow_1080x1920.png`. The first frame stays mid action, so the cover goes on the end. For Shorts, add the cover as the last 0.5 s of the cut (after the reveal) and pick that frame as the cover. Add the end card after that only where a call to play fits. One command, after the cut (copy the cover and end card into `covers\` first):
```
ffmpeg -i ready\thu19-rare-A.mp4 -loop 1 -t 0.5 -i covers\Cover_Thu19_RareFind_1080x1920.png -f lavfi -t 0.5 -i anullsrc=r=48000:cl=stereo -filter_complex "[1]scale=1080:1920,fps=60,format=yuv420p[c];[0:v][0:a][c][2:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -c:a aac ready\thu19-rare-A-shorts.mp4
```
For the end card too, add it as a third input the same way (`n=3`). TikTok and Reels pick any cover image on upload, so they use the plain cut.

Captions: one text file per day, `ready\<day>-captions.txt`, from Growth's briefs.

## Voiceover (A or B cuts marked in Growth-Agent/social-2026-11-18/week-2026-11-19.md; Moments versions never)
Derek approved AI voiceover. Keep the voice as its own file so Growth can swap lines after Derek's review.
1. Once: `pip install edge-tts` (if pip is blocked, Derek can paste the lines into CapCut desktop's text to speech instead).
2. Make the voice, one file per marked cut. Use en-US-AnaNeural for the cozy and funny clips and en-US-GuyNeural for the "In this world..." story clip (Sun 22):
   `edge-tts --voice en-US-AnaNeural --text "<line from the week file>" --write-media vo\thu19-A.mp3`
3. Mix it over the cut, with the game sound ducked under the voice, into a separate file (the plain cut stays as it is):
   `ffmpeg -i ready\thu19-rare-A.mp4 -i vo\thu19-A.mp3 -filter_complex "[0:a]volume=0.35[g];[g][1:a]amix=inputs=2:duration=first:dropout_transition=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac ready\thu19-rare-A-vo.mp4`
   For a clip with no game sound, use `-map 0:v -map 1:a -shortest` instead of the filter.
4. Check the voice ends before the clip does. If it runs long, add `--rate=+10%` to edge-tts.

## Order
Record Thu 19 first (due first), then Sat 21, Sun 22, Tue 24, Wed 25 and Mon 23. Fri 20 waits on #5290.
