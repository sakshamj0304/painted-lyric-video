# Painted lyric video renderer

A 16:9 lyric video engine in a warm, painted Indian storybook look. 24 still illustrations are animated in code:
slow camera moves, cut-out parallax, lamp flicker, smoke, dust, water ripples, memories that fade away, and
Devanagari lyrics that appear word by word in time with the song.

The scenes were made for a fan video of "Long Way from Home" (MC SQUARE, Radhika Bhide, Wicked Sunny).
**The song, its lyrics and the finished video are not in this repository.** They belong to their owners. Bring your own audio and lyrics.

## Files

| Path | What it does |
|---|---|
| `web/index.html` | The whole video on one canvas. `renderFrame(t)` draws time `t`; the scene list is `S` |
| `web/img/` | 24 scenes, plus clean backgrounds (`b`) and character cut-outs (`f`) |
| `render.py` | Draws frames in headless Chrome and encodes them with ffmpeg |
| `align.py` | Finds the time of every sung word (torchaudio MMS_FA) |
| `prep.py`, `fix22.py` | How the cut-outs were made from the original PNGs (PNGs not included) |

## Run

Needs Python, ffmpeg and Chrome.

1. `pip install playwright torch torchaudio librosa`
2. Put two fonts from Google Fonts in `web/fonts/`: Mukta Light as `MuktaLight.ttf`, and Cinzel as `Cinzel.ttf`.
3. Copy `web/data.example.js` to `web/data.js`. For your own song, copy `lyrics.example.py` to `lyrics.py`, fill it in, and run `python align.py vocals.wav`, which writes `web/data.js`.
4. Test a few moments: `python render.py stills 3 13 30`
5. Render frames 0 to 3420 (114 s at 30 fps): `python render.py full 0 3420 video.mp4`
6. Add audio: `ffmpeg -i video.mp4 -i song.mp3 -map 0:v -map 1:a -c:v copy -shortest out.mp4`

Scene start times in `S`, the title text and the end time are set for the original song. Change them for yours.

## Images

The illustrations are AI-generated with Google Flow (Nano Banana 3). Flow's visible watermark is left in place.
