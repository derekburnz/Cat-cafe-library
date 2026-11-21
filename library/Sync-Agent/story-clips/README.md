# Story clip cut (Growth's story-template-v1.md)

`python3 story.py stories/s1-last-coins.json [out.mp4]` produces a 1080x1920, 30 fps H.264 and AAC clip.

The layout follows Derek's reel:
- a dark cocoa page
- a headline with one white part and one leaning gold word
- real gameplay in a rounded card with a warm gold glow
- the story line in a cream pill under the card, which changes on each beat
- Model-Agent's narrator Tabby at the bottom
- 2 s of Model-Agent's PLAY NOW end card

The narrator's mouth opens and shuts on the voice's loudness and the eyes blink about every 3.4 s.

The voice is Kokoro af_bella at speed 0.95, the same as Sync's voice D. Music sits under it at 0.22, and the hit sound plays on the beat marked `"hit": true`.

## Story file
Each beat sets:
- `line`: the pill text
- `say`: the words to speak, or "" for none
- `clip` and `start`: the gameplay file, and how many seconds into it to start
- `hold`: extra seconds after the voice, 0.35 by default
- `min`: the shortest the beat runs, 1.6 s by default

The beat length comes from the voice, so the cut always fits what is said.

## Needs
- ffmpeg, and Python with pillow, numpy, soundfile and kokoro-onnx.
- The Kokoro model files `kokoro-v1.0.onnx` and `voices-v1.0.bin` in `KOKORO_DIR` (default /tmp/claude-0/kokoro). They come from the kokoro-onnx GitHub release model-files-v1.0.

## Real footage only
S1 needs Sync's real recordings named in the story file: coins, kibble, wait and reveal. If there is no real Mythical from Kibble, use the fallback: a real Rainbow coat, with the last line changed to "a rainbow cat".

`s1-standin-test.mp4` uses test bars in place of gameplay. It only checks the layout, voice and timing, and must not be posted.
