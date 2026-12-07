---
name: trillioniar-launch-film
description: Reproduce The Trillioniar Academy launch film with the included HTML5 Canvas 2D template, voiceover, logo, synthesized audio pipeline, deterministic Playwright frame rendering, FFmpeg encoding, timing, design, and scene specifications. Use when rebuilding, adapting, or packaging the Trillioniar Academy launch video.
license: MIT
---

# The Trillioniar Academy — 30 s Launch Film: Reproduction Guide

This guide documents how the final video (`trillioniar-launch-film-v3.mp4`) was made. All code lives in separate files in this folder; this document explains them and gives every number needed to recreate the style. Where something is unknown or was not verified, it says so.

> **Repository layout:** the skill root contains `src/film.template.html`, `build/`, `assets/`, `audio_in/`, and `run_all.sh`. Run the pipeline from this folder with `./run_all.sh`. See the [repository README](https://github.com/Abdulhadi446/trillioniar-launch-film#readme) for the visual overview, quickstart, and worked examples.

---

## 1. Tooling

**Not Hyperframes, Remotion or After Effects.** The film is a hand-written **HTML5 Canvas 2D** animation. A deterministic function `render(t)` draws any frame for any time `t`. Headless Chromium (Playwright) calls it 930 times, saves JPEG frames, and FFmpeg encodes them with a separately synthesised audio track.

| Tool | Version used | Role |
|---|---|---|
| Chromium (via Playwright) | 158.0.8127.88 | Runs the canvas page, exports frames |
| Playwright for Python | 1.63.0 | Drives Chromium |
| Python | 3.12.3 | Build scripts, audio synthesis |
| NumPy / SciPy | 2.5.4 / 1.18.1 | Music + SFX synthesis, filters, ducking |
| FFmpeg | 6.1.1 | Loudness-normalise voiceover, AAC encode, H.264 mux, QC |
| Pillow 13.0.0 / Node 22 | – | Only for contact sheets and a JS syntax check; not needed to render |
| Fonts | Inter (installed locally); Space Grotesk requested from Google Fonts | See §3.2 |

**Output spec:** 1080 × 1920 (9:16), 30 fps, 930 frames, **31.0 s**, H.264 (`libx264`, `yuv420p`, CRF 16, preset medium, `+faststart`), AAC 192 kbps stereo 44.1 kHz.

**Setup**
```bash
pip install playwright numpy scipy pillow
playwright install chromium
# ffmpeg 6.x must be on PATH; Inter font installed system-wide
```

**Render (one command)**
```bash
./run_all.sh
```
which expands to:
```bash
python3 build/make_audio.py                                   # -> out/audio.wav
ffmpeg -y -i out/audio.wav -c:a aac -b:a 160k out/audio.m4a   # for the browser preview page
python3 build/inject.py                                       # -> out/film_built.html (logo + audio embedded)
python3 build/render_frames.py 0 465                          # frames 0-464   (~35 s)
python3 build/render_frames.py 465 930                        # frames 465-929 (~37 s)
sh build/encode.sh                                            # -> out/film.mp4
```
The two-way split exists only because the build sandbox killed commands after 300 s; a single `0 930` call works elsewhere. Frame export uses `canvas.toDataURL('image/jpeg', .93)`; the final encode adds one more lossy generation (CRF 16).

---

## 2. Project structure

```
trillioniar-launch-film/
├── SKILL.md                    this document
├── GUIDE.md                    long-form reproduction notes
├── README.md                   visual overview and worked examples
├── run_all.sh                  end-to-end build
├── requirements.txt            pinned Python dependencies
├── src/
│   └── film.template.html      THE source: helpers, all 6 scenes, subtitles, timeline, preview player
├── build/
│   ├── make_audio.py           voiceover placement + synthesised music/SFX + ducking -> WAV
│   ├── inject.py               base64-embeds logo + AAC into the template
│   ├── render_frames.py        Playwright frame exporter
│   └── encode.sh               FFmpeg encode/mux
├── assets/logo.png             the supplied academy logo (unmodified, 1254×1254 PNG)
├── audio_in/voiceover.mp3      supplied ElevenLabs narration (27.6 s)
├── examples/                   brand swap, new voiceover, agent-skill usage
├── demo/                       the finished 31 s reference film
└── out/                        generated (frames, wav, m4a, built html, mp4)
```

### Where each scene lives (`src/film.template.html`)

| Lines | Code | Purpose |
|---|---|---|
| 17–31 | `F1/F2`, `T`, `Tl`, `ct` | Fonts, text helpers, per-character kinetic reveal |
| 32–39 | `glass()` | Frosted-glass panel renderer |
| 40–44 | `bgfx()` | Background (lime light blobs + dot lattice) |
| 46–53 | `S1` | Hook |
| 54–69 | `BC/NP/EG/pj`, `S2` | Chat → 3D network |
| 70–87 | `S3` | Agent loop (Reason/Plan/Use Tools/Execute) |
| 88–107 | `iso`, `viz`, `S4` | Audience tiles |
| 108–118 | `S5` | Logo + academy + session |
| 119–135 | `bubble`, `S6` | Final COMMENT "AI" CTA |
| 136–141 | `SUBS`, `subs()` | Subtitles |
| 142–148 | `SC`, `B`, `renderScene` | Scene gating, transitions |
| 149–151 | `WK`, `warp`, `render` | Timeline retiming (see §4.1) |
| 155+ | player | Browser preview (play button, audio sync) |

---

## 3. Design system

### 3.1 Colour

| Token | Value | Use |
|---|---|---|
| Background | `#050505` | Canvas clear colour |
| Neon lime | `#B7FF35` | Accents, highlighted words, active borders, CTA "AI" |
| White | `#FFFFFF` | Headlines, body |
| Greys | `#c8c8c8`, `#9a9a9a`, `#d0d0d0`, `#8a8a8a` | Inactive titles, sub-labels, tagline, code lines |
| Window dots | `#ff5f57`, `#febc2e`, lime | Terminal chrome in the developer tile |
| Glass shadow | `rgba(0,0,0,.65)` | Panel drop shadow |

**Glass recipe (`glass()`):**
1. Drop shadow: `rgba(0,0,0,.65)`, blur 56, offsetY 26 (small chips: blur 18, offsetY 8).
2. Fill `rgba(14,15,14,.6)`.
3. Clip to the rounded rect, copy the already-drawn canvas region into it with `ctx.filter = 'blur(16px)'` (the real backdrop blur), then tint `rgba(12,13,12,.5)`. Chips (`{nb:1}`) skip the blur.
4. Diagonal sheen gradient: white `.14` → `.03` (at 45 %) → `.07`.
5. Top specular: white `.12` → 0 over the top 160 px.
6. Border 1.5 px `rgba(255,255,255,.2)`; active/highlight: 2.5 px `rgba(183,255,53,.9)` with 18 px lime glow.
7. Lime hairline along the top edge: `rgba(183,255,53,.4)`.

**Background (`bgfx`):** `#050505`; three radial gradients (radius 560, `rgba(183,255,53,.15)` → 0) at `x = 540 + cos(t·.25 + k·2.1)·340`, `y = 380 + k·560 + sin(t·.3 + k)·120`; a 14 × 24 lattice of 2 px white dots at alpha .07 drifting right 8 px/s. The blobs give the glass something to refract.

### 3.2 Typography

| Role | Font | Weight | Tracking |
|---|---|---|---|
| Headlines (`F1`) | Space Grotesk → Inter Display → Inter | 700 | −0.03 em (animated text), −0.02 em (static) |
| Labels, subtitles, taglines (`F2`) | Inter (Manrope fallback listed) | 500–600 | +0.18 em, uppercase for labels (`Tl`) |

**Known deviation:** Space Grotesk was not installed in the build environment and there was no network, so the **MP4 was rendered with Inter**. The preview page requests Space Grotesk from Google Fonts and will use it online. To get it in the MP4, install `SpaceGrotesk-Bold.ttf` system-wide before rendering.

Sizes (px, at 1080 × 1920): hook lines 140 / **290 ("AI")** / 112 / 200; "BEYOND" 124, "ANSWERS." 128; stage title 56, sub-label 26, index 22; "THE POWER OF" 64, "AGENTIC AI." 120; "UNDERSTAND." 118, "BUILD.  APPLY." 66; academy title 80; tagline 21; session label 26; date 86; CTA "COMMENT" **196**, "“AI”" **420** (auto-shrunk to fit 880 px); pill labels 28; strip date 60; subtitles 44. Long strings are auto-fit: if measured width exceeds `maxWidth`, the font size is scaled down.

### 3.3 Layout grid

Canvas 1080 × 1920. Side margin 80–90 px (hook text is left-aligned at x = 80; everything else centred on x = 540). Key frames:

- Agent cards: x 190–990 (800 w), 200 h, centres y = 620 + i·235; timeline track at x = 120.
- Audience tiles: 480 × 510, x ∈ {50, 550}, y ∈ {300, 840}; headline zone y 1440–1690.
- Academy panel: (90, 820, 900, 700), radius 48; logo 500 px centred at (540, 500).
- CTA panel: (60, 580, 960, 990), radius 56; logo 380 px at (540, 300).
- **Subtitle safe zone:** y ≥ 1680 (text centre 1805, line pitch 58), over a bottom gradient `rgba(5,5,5,0)` → `.75` → `.9`. All UI stays above y ≈ 1690.

### 3.4 Assets and icons

- **Logo:** the user's file `assets/logo.png`, embedded byte-for-byte as a base64 data URI and drawn with `globalCompositeOperation='lighter'` (its black background adds nothing, so it blends into `#050505` without a visible square). Never redrawn or recoloured.
- **Everything else is procedural:** icons are text glyphs (`>_`, `{ }`, `@`, `##`, `✓`) or canvas paths; charts are canvas geometry. No stock footage, no images, no generated art, no external icon sets.

---

## 4. Motion specs

### 4.1 Timeline architecture (important)

Scenes were authored against an "old" timeline, then retimed to the final voiceover **without rewriting them**: `render(t)` maps real time `t` to scene time `u = warp(t)` through the piecewise-linear key table `WK = [[newTime, oldTime], …]` (line 149), then calls `renderScene(u)`. Background motion and subtitles use real `t`. To retime for a new voiceover you only edit `WK` and `SUBS`.

**Easing functions** (`R` = seeded pseudo-random `sin(n·127.1)·43758.5453` fractional part):
- `eo(p) = 1 − (1−p)³` (cubic ease-out) — default for reveals
- `eio(p)` cubic ease-in-out — morphs, travelling pulses
- `eb(p) = 1 + 2.70158(p−1)³ + 1.70158(p−1)²` (ease-out-back) — pops (tiles, bubble, badge)

**Global transitions:** every scene fades in/out over 0.4 s (first scene: out only; last: in only). Scene scale: in 0.96 → 1 over 0.7 s, out 1 → 1.06 over 0.5 s (first scene has no scale-in, last has no scale-out). At each boundary a soft lime light band (gradient `rgba(183,255,53,.22)`, 520 px wide) sweeps left→right in 0.6 s with `sin` alpha, starting 0.1 s before the boundary.

**Kinetic text `ct(...)`:** per character, stagger 0.04 s, duration 0.5 s, `eo`. Mode 0 = characters rise from `0.9 × fontSize` below inside a clip rectangle (mask reveal). Tracking is applied manually per character (so kerning pairs are lost — accepted).

### 4.2 Scenes (scene-time `u`; `SC` gating windows in brackets)

| # | Scene [window] | Events (scene time) |
|---|---|---|
| S1 Hook [0–4.5] | Slow push-in `scale = 1 + 0.012·u`. A tilted (−0.09 rad) glass chat card with four bubble chips sits behind, fading out 3.7–4.3. Lines (mask rise): "STOP USING" .35, "AI" 1.15, "LIKE IT'S JUST A" 2.1, "CHATBOT." 3.3 (lime). A lime strike line grows 4.0–4.45 over a darkened band. |
| S2 Shift [4.2–7.7] | Label "CHATBOT" → "AGENTIC SYSTEM" at morph midpoint. Glass chat window with 4 bubbles appears 4.25–4.8 (bubbles pop 4.3 + i·.15; last shows typing dots). Morph `m = eio(pr(u, 4.9, 6.4))`: bubbles shrink into glass chips in a 26-node 3D graph (each node linked to its 2 nearest neighbours), rotating `ang = (u−4)·.28`, perspective `900/(900+z)`, a radar ring expands during the morph, white data pulses travel edges at `u·.45`. Text "BEYOND" 5.45, "ANSWERS." 5.8 (lime). |
| S3 Loop [7.4–12.7] | Four glass cards slide in from the right (140 px) at 7.85 / 8.27 / 8.52 / 9.1; active card scaled 1.03 with lime border. Each has a micro-visual: neural cluster flicker (Reason), branching tree (Plan), 2×2 tool grid cycling at 4 Hz (Use Tools), progress ring (Execute). A lime progress line + white dot runs down the track. At 9.75 the header chip switches "RUNNING" → "COMPLETE"; after 9.9 the highlight loops (0.7 s per stage). "THE POWER OF" 10.3, "AGENTIC AI." 11.2 (lime). |
| S4 Audience [12.4–18.6] | Four glass tiles pop (`eb`, scale .9→1, 50 px rise, lime border for 1 s) at 13.35 Students, 13.75 Developers, 14.4 Entrepreneurs, 15.3 Professionals. Each hosts a half-scale animated visual (`viz()`): rising learning path; typing code lines; isometric growth bars; inbox → agent → report workflow with travelling pulse. "UNDERSTAND." 16.95, "BUILD.  APPLY." 17.6. |
| S5 Academy [18.3–26.6] | Logo 18.45–19.2 (alpha, scale 1.08→1). Glass panel rises 19.3–20.0 with a 260 px lime dash circling its border (`lineDashOffset = −u·420`). "THE TRILLIONIAR" 19.95, "ACADEMY" (lime) 20.55, tagline 21.0, divider 21.3, "FREE INTRODUCTORY SESSION" 22.1, "01 JANUARY 2027" 23.95. |
| S6 CTA [26.3–end] | Logo (380 px) and panel appear 26.4–27.0; lime glow behind the answer pulses `.14 + .04 sin(2u)`. Notification bubble pops 26.45 (typing dots 0.5 s → "AI"; lime "1" badge pops at +.75 s; two ping rings after +1.1 s). "COMMENT" 26.45, "“AI”" 26.85 (largest element), "GET THE / REGISTRATION LINK" glass pill 28.0, divider 28.6, "FREE INTRODUCTORY SESSION" + "01 JANUARY 2027" 28.7. Border dash orbits at 500 px/s. Holds to the end. |

### 4.3 Final retime table (`WK`, real time → scene time)

The shipped values are in `src/film.template.html` line 149. In words: the voiceover cues below drive the mapping.

| Real time (s) | Narration | Scene event |
|---|---|---|
| 0.35 / 0.95 / 1.4 / 2.0 | "Stop using / AI / like it's just a / chatbot" | hook lines |
| 4.0 / 4.4 | "beyond / answers" | BEYOND / ANSWERS. |
| 6.45 / 6.95 / 7.5 / 8.4 | reason / plan / use tools / get things done | stage cards |
| 9.8 / 10.8 | "That's the power of / Agentic AI" | headline |
| 12.75 / 13.1 / 13.75 / 14.6 | student / developer / entrepreneur / professional | tiles |
| 16.15 | "worth understanding" | UNDERSTAND. |
| 17.4 / 18.8 / 19.55 | "Explore… / The Trillioniar / Academy" | logo / title / ACADEMY |
| 21.1 / 22.85 | "free introductory session / January 1st" | session label / date |
| 25.2 / 25.6 / 26.7 | "Comment / AI / registration link" | COMMENT / "AI" / pill |

All narration cue times are **estimates** derived from pause detection and syllable counts (see §5); they were not checked against a transcript.

---

## 5. Audio

### 5.1 Voiceover
- **Source:** supplied by the client, generated in ElevenLabs (file name: *Hope – upbeat and clear*, 27.61 s MP3). The generation settings (stability, similarity etc.) are not known to me. I did not generate or alter the voice.
- **Processing:** `ffmpeg -af loudnorm=I=-16:TP=-1.5:LRA=7`, mono, 44.1 kHz, placed at **0.35 s** (leaving a short music-only lead-in). No speed change, no cuts.
- **Timing analysis** (no ASR available): `ffmpeg -af silencedetect=noise=-32dB:d=0.15` found 10 speech segments (0–2.23, 2.70–4.46, 4.80–6.34, 6.52–8.81, 9.36–11.24, 11.78–14.99, 15.33–16.45, 17.01–19.96, 20.64–24.33, 24.81–27.30). They were assigned to the seven script sentences by matching syllable counts (~.17–.2 s/syllable); the two ellipsis gaps (≈ 0.34 s) fell where the script has "…". Word positions inside a segment are interpolated by syllable count (±0.3 s). The reason/plan/use-tools cues are the least certain.

### 5.2 Music and SFX (all synthesised in `build/make_audio.py`, no samples or licensed audio)
- **Pad:** five detuned sawtooth oscillators (55, 55.3, 82.4, 110.2, 164.9 Hz) × .04, low-passed with a crossfade from 260 Hz to 1300 Hz over 22 s; 3 s fade-in, 2.5 s fade-out.
- **Pluck arpeggio** from 2.9 s every 0.2725 s: A-minor pattern [220, 261.6, 329.6, 392, 329.6, 261.6] Hz, octave up every other 12 notes; sine + 30 % second harmonic, low-pass 2.5 kHz, decay `e^{−9t}`, gain .05.
- **Kick** every 0.545 s (≈ 110 BPM): sine with pitch drop from 48 Hz, decay `e^{−13t}`, gain .3.
- **Impacts + risers** at every scene boundary (2.9, 6.2, 11.6, 17.1, 24.8 s; the last is the loudest): 38 Hz sine sweep + low noise; a 0.8 s high-passed noise riser before each.
- **UI ticks** (sine blips, 500–1300 Hz) on each text/card/tile cue; two bell tones (1318 + 1975 Hz) for the comment notification (25.3 s, 25.95 s); A-minor sustain chord from 17.1 s.
- **Mix/ducking:** voice envelope `env = lowpass(|vo|, 6 Hz)`, `dk = clip(env/.05, 0, 1)`; music × (1 − .8·dk), SFX × (1 − .65·dk). Bed normalised to peak .30; `mix = vo·.95 + bed`; soft clip `tanh(1.05·x)/1.05`; right channel delayed 10 ms and scaled .97 for width.
- **Sync method:** SFX times are hard-coded to the same real-time cues as the animation (they share `WK`'s timeline). The video track is exported at exactly `f/30` seconds.
- **Level check:** an earlier version (v2) measured −14.3 LUFS integrated; **v3 was not re-measured**.

### 5.3 Subtitles
Burned in by the canvas (`SUBS`, line 136): `[start, end, "text"]`, `*…*` toggles lime, `|` is a line break. 44 px Inter 600, white with lime key terms, 0.12 s fades. Eleven key terms are highlighted (AI, chatbot, reason/plan, use tools, get things done, Agentic AI, student/developer/entrepreneur/professional, worth understanding, Trillioniar Academy, free introductory session, January 1st 2027, Comment AI, registration link).

---

## 6. Content structure

### 6.1 Script (as supplied; the video follows it exactly)
> Stop using AI like it's just a chatbot.
> AI is moving beyond answers… towards systems that can reason, plan, use tools, and get things done.
> That's the power of Agentic AI.
> Whether you're a student, developer, entrepreneur, or working professional… this is worth understanding.
> Explore the future of AI with The Trillioniar Academy.
> Join our free introductory session on January 1st, 2027.
> Comment AI and we'll send you the registration link.

### 6.2 Outline

1. **Hook** — reject the chatbot framing.
2. **Shift** — a chat interface dissolves into a connected system ("beyond answers").
3. **Mechanism** — Reason → Plan → Use Tools → Execute, then the payoff line.
4. **Audience** — four glass tiles, then "Understand. Build. Apply."
5. **Brand + offer** — logo, academy name, free introductory session, 01 January 2027.
6. **Action** — COMMENT "AI" → registration link.

Wording rules: the words *Orientation*, *Register Now/Here* and *Link in Bio* appear nowhere in the source.

### 6.3 Prompts for generated assets
None. No image, video or music generation was used. The only AI-generated asset is the voiceover, produced by the client in ElevenLabs from the script above.

---

## 7. Design notes

### 7.1 Style-defining choices (changelog)
- v1: flat canvas cards, heavy 900-weight type, Web Audio synth, browser speech synthesis. Judged "cheap".
- v2: 3D node graph, wipes, isometric bars; still no glass.
- v3 (design): **glass everywhere** with real backdrop blur, hairline lime/white borders; type changed to bold geometric grotesque with tight tracking and **mask-rise letter reveals** (no distortion, no italics); lime used only for meaning (key words, active state, final answer).
- v3 (audio): offline-synthesised bed instead of live Web Audio; narration moved in as the lead element with sidechain-style ducking.
- v3 (edit): CTA changed to COMMENT "AI"; "orientation/register" wording removed; subtitles added; scenes retimed by `WK` rather than rebuilt; one scene (audience) restructured from a sequential carousel into a 2×2 grid so four categories can appear in ~2 s of speech.
- Motion blur and frame trails were tried and removed (ghosting on fading text). Camera shake was removed in v3.

### 7.2 Issues and fixes
| Issue | Fix |
|---|---|
| No TTS/ASR available in the build environment | Voice supplied by client; timings from silence detection + syllable counts (unverified by transcript) |
| Space Grotesk unavailable offline | Inter fallback in the MP4; Google Fonts link in the preview page |
| `eb(0)` returned ~1e−16 (not 0), so tiles/bubble drew a faint shape before their cue | Guard `if (k <= 0 || p <= 0) continue` |
| Glass blur re-reads the canvas | Only the panel's own rect is copied (`drawImage(c, px,py,w,h, px,py,w,h)`) under a clip; small chips skip it. Safari ignores `ctx.filter`, so previews there show unblurred glass (the MP4 is unaffected) |
| Per-character drawing loses kerning | Manual tracking; accepted |
| Narration pace in the "reason, plan, use tools" phrase is fast | Cards pop 0.5 s apart, then the loop keeps cycling so the diagram stays readable |
| Browsers block autoplay audio | Preview page starts on a click/tap |
| 300 s command limit | Render split into two halves |
| Logo must stay exact | Embedded unmodified; composited with `lighter`; verified the new upload is byte-identical to the earlier one (`cmp`) |

### 7.3 QC performed on v3, and its limits
Done: no black frames (`blackdetect`), 1080×1920 / 30 fps / 31.0 s confirmed with `ffprobe`, a 24-frame contact sheet covering every scene, source search for forbidden wording. **Not done:** a full real-time playback with sound, and an LUFS re-measure of v3.

---

## 8. Reusable template — only topic and script change

1. **Get the voiceover** (any single MP3/WAV) → `audio_in/voiceover.mp3`. Put the logo in `assets/logo.png`.
2. **Find the speech segments:**
   `ffmpeg -i audio_in/voiceover.mp3 -af silencedetect=noise=-32dB:d=0.15 -f null -`
   Match segments to script sentences (syllables ≈ 0.17–0.2 s each). If you have an ASR tool, use word timestamps instead and the cues become exact.
3. **Write the cue list** (real time = voice time + 0.35 s lead-in): hook words, the four process words, headline, four audience words, brand name, offer label/date, CTA words.
4. **Edit copy** in `src/film.template.html`: hook lines (`S1`, line 46), `ST`/`SUB` stage names (line 70), `TL` tile names (line 88), `S5` title/tagline/offer/date strings, `S6` CTA strings, and the `SUBS` array (line 136). Keep strings short — auto-fit shrinks long ones.
5. **Retime** by editing `WK`: each pair is `[real cue time, scene event time]`. Use this scene-event table (scene time):

   | Event | Scene time |
   |---|---|
   | hook lines | .35, 1.15, 2.1, 3.3; strike 4.0 |
   | shift: morph start/end, text A, text B | 4.9, 6.4, 5.45, 5.8 |
   | stage cards 1–4 / complete | 7.85, 8.27, 8.52, 9.1 / 9.75 |
   | headline A / B | 10.3, 11.2 |
   | tiles 1–4 | 13.35, 13.75, 14.4, 15.3 |
   | closing words A / B | 16.95, 17.6 |
   | logo, title, second title word, tagline, label, date | 18.45, 19.95, 20.55, 21.0, 22.1, 23.95 |
   | CTA: lead word, answer word, pill, strip | 26.45, 26.85, 28.0, 28.7 |

   Keys must be strictly increasing in both columns. Add `[sceneBoundaryReal, sceneBoundaryScene]` pairs (scene boundaries: 4.2, 7.4, 12.4, 18.3, 26.3) if a transition lands badly. The last pair maps the end of the video; set `DUR` (line 45) and the `-t` in `build/encode.sh` to your length, and the frame range in `run_all.sh` to `DUR × 30`.
6. **Retime the audio events** in `build/make_audio.py`: update `DUR`, the VO offset, and the lists of tick/riser/hit times to your real-time cues (they are plain Python lists near the bottom).
7. **Brand swap:** change `AC` (lime) at the top of the template, the background fill in `bgfx`, and the logo file. Glass tints are neutral and work on any dark brand colour.
8. **Build and check:** `./run_all.sh`, then
   `ffprobe …`, `ffmpeg -i out/film.mp4 -vf blackdetect=d=0.05:pic_th=0.99 -an -f null -`, `ffmpeg -i out/film.mp4 -af ebur128 -f null -`, and watch it once in full with sound before delivery.
9. **Optional:** the same HTML (`out/film_built.html`) is a self-contained preview player.

**Limits of this template:** the scenes are fixed (hook, chat→network, four-stage loop, four-audience grid, brand panel, CTA). A different narrative needs new scene functions, not just new copy and timings.
