# Example 3 — Fit a new voiceover

The reference film is retimed to a 27.6-second voiceover with a 0.35-second lead-in, producing a 31-second video.

If you replace the narration, do not rewrite the scenes. Change the cue table.

## 1. Put the new narration in place

```bash
cp /path/to/new-voiceover.mp3 audio_in/voiceover.mp3
```

## 2. Measure the speech segments

```bash
ffmpeg -i audio_in/voiceover.mp3 \
  -af silencedetect=noise=-32dB:d=0.15 -f null -
```

The output lists silence intervals. The speech segments are the gaps between them. If you have an ASR tool with word timestamps, use those instead; the estimates become exact.

## 3. Write the real-time cue list

Real time = voice time + lead-in. The reference lead-in is `0.35 s`.

Reference scene-event times:

| Event | Scene time |
|---|---|
| Hook lines | .35, 1.15, 2.1, 3.3 |
| Hook strike | 4.0 |
| Network morph start/end | 4.9, 6.4 |
| “BEYOND” / “ANSWERS.” | 5.45, 5.8 |
| Stage cards 1–4 | 7.85, 8.27, 8.52, 9.1 |
| Loop complete | 9.75 |
| Headline A / B | 10.3, 11.2 |
| Audience tiles 1–4 | 13.35, 13.75, 14.4, 15.3 |
| “UNDERSTAND.” / “BUILD. APPLY.” | 16.95, 17.6 |
| Logo, title, second title word, tagline, session, date | 18.45, 19.95, 20.55, 21.0, 22.1, 23.95 |
| CTA lead word, answer word, pill, strip | 26.45, 26.85, 28.0, 28.7 |

Update `WK` in `src/film.template.html`. Each pair is:

```js
[realCueTime, sceneEventTime]
```

Example, if “Stop using” starts at 0.40 s in the new audio and the lead-in is 0.35 s:

```js
[0.75, 0.35]
```

Keep both columns strictly increasing. The final pair should map the end of the video:

```js
[31, 32.7]
```

## 4. Update the duration

There are three places:

```text
src/film.template.html  →  const DUR=31;
build/encode.sh         →  -t 31
build/make_audio.py     →  DUR=31
```

If your new video is 28 seconds, use `28` in all three. Then update the frame range in `run_all.sh`:

```sh
python3 build/render_frames.py 0 420
python3 build/render_frames.py 420 840
```

`DUR × 30` is the total frame count.

## 5. Retime the audio events

`build/make_audio.py` has hard-coded tick, riser, and impact times near the bottom. Update them to the same real-time cues as the animation.

The important groups are:

```python
hit(.3,.6)
for b in (2.9,6.2,11.6,17.1,24.8): riser(b-.8); hit(b,...)
for a,q in zip((.35,.95,1.4,2.0),(700,800,880,980)): tick(a,q)
for a,q in zip((6.45,6.95,7.5,8.4),(500,650,800,950)): tick(a,q,.16)
for a,q in zip((12.75,13.1,13.75,14.6),(700,820,940,1060)): tick(a,q,.16)
```

## 6. Retime subtitles

`SUBS` is an array of:

```js
[start, end, "text"]
```

Use `*…*` for lime emphasis and `|` for a line break.

```js
const SUBS=[
  [.35,1.38,"Stop using *AI*"],
  [1.4,2.62,"like it's just a *chatbot.*"],
  // ...
];
```

The subtitles start at 1680 px, so keep the text to two lines and avoid placing scene UI below 1690 px.

## 7. Build and check

```bash
./run_all.sh
ffprobe -v error -show_entries format=duration -of csv=p=0 out/film.mp4
```

Watch the full film once with sound. Automatic checks catch black frames and decode errors, not a cue that lands half a second late.
