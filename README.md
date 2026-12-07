<p align="center">
  <a href="demo/trillioniar-launch-film-v3.mp4">
    <img src="assets/hero.gif" width="380" alt="The Trillioniar Academy launch film — animated preview">
  </a>
</p>

<h1 align="center">The Trillioniar Academy — Launch Film</h1>

<p align="center">
  <strong>A deterministic 31-second vertical launch film, built from scratch with HTML5 Canvas, Playwright, and FFmpeg.</strong><br>
  No timeline editor. No stock footage. No render farm. Just code you can read, change, and render again.
</p>

<p align="center">
  <a href="demo/trillioniar-launch-film-v3.mp4">
    <img src="https://img.shields.io/badge/%E2%96%B6_WATCH_THE_FILM-31_SECONDS-B7FF35?style=for-the-badge&labelColor=050505" alt="Watch the 31-second film">
  </a>
  <a href="https://github.com/Abdulhadi446/trillioniar-launch-film/releases/latest">
    <img src="https://img.shields.io/badge/%E2%AC%87_DOWNLOAD_.SKILL-v1.0.0-B7FF35?style=for-the-badge&labelColor=050505" alt="Download the packaged skill">
  </a>
  <a href="#quickstart">
    <img src="https://img.shields.io/badge/%E2%8C%98_RENDER_IT-QUICKSTART-050505?style=for-the-badge" alt="Jump to the quickstart">
  </a>
</p>

<p align="center">
  <img alt="H.264 + AAC" src="https://img.shields.io/badge/output-H.264%20%2B%20AAC-B7FF35?style=flat-square&labelColor=050505">
  <img alt="1080x1920" src="https://img.shields.io/badge/frame-1080%C3%971920?style=flat-square&color=050505">
  <img alt="30 fps" src="https://img.shields.io/badge/fps-30-B7FF35?style=flat-square&labelColor=050505">
  <img alt="GitHub stars" src="https://img.shields.io/github/stars/Abdulhadi446/trillioniar-launch-film?style=flat-square&label=stars&labelColor=050505&color=B7FF35">
  <img alt="Latest release" src="https://img.shields.io/github/v/release/Abdulhadi446/trillioniar-launch-film?style=flat-square&label=release&labelColor=050505&color=B7FF35">
  <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-B7FF35?style=flat-square&labelColor=050505">
</p>

> [!TIP]
> **First time here?** Watch the [31-second film](demo/trillioniar-launch-film-v3.mp4) with sound, then jump to the [Quickstart](#quickstart) to render it locally.

## Pick your path

| I want to… | Start here |
|:---|:---|
| 🎬 **Watch the finished film** | [31 seconds · sound on](demo/trillioniar-launch-film-v3.mp4) |
| ⚡ **Install the packaged agent skill** | [v1.0.0 · 1.1 MB](https://github.com/Abdulhadi446/trillioniar-launch-film/releases/latest) |
| 🛠️ **Render the film myself** | [Quickstart](#quickstart) |
| 🎨 **Swap the brand color** | [Brand-swap example](examples/02-brand-swap.md) |
| 🎙️ **Fit a new voiceover** | [Voiceover example](examples/03-new-voiceover.md) |
| 🧩 **Use it inside an agent** | [Agent-skill example](examples/04-agent-skill.md) |

<details>
<summary><strong>Contents</strong></summary>

- [What this is](#what-this-is)
- [Story beats](#story-beats)
- [Quickstart](#quickstart)
- [Examples](#examples)
- [Project structure](#project-structure)
- [How the render works](#how-the-render-works)
- [Customization map](#customization-map)
- [Verification](#verification)
- [Known constraints](#known-constraints)
- [Credits](#credits)

</details>

---

## What this is

This repository is the complete reproduction kit and installable agent skill for **The Trillioniar Academy** launch film: a 1080 × 1920, 30 fps, 31-second vertical video built entirely with a handwritten HTML5 Canvas 2D scene graph.

The film is a pure function of time. `render(t)` draws any frame for any moment, so the same input always produces the same frame. A headless browser exports 930 JPEGs; FFmpeg muxes them with a separately synthesized soundtrack. The result is a reproducible video that can be versioned in Git.

> **Not** HyperFrames, Remotion, After Effects, or a stock-video template. The animation is hand-authored canvas drawing code with a glass UI, kinetic type, a 3D network morph, and a timed voiceover.

### The finished film

| | |
|---|---|
| **Format** | 1080 × 1920 (9:16) |
| **Duration** | 31.0 seconds |
| **Video** | H.264, `yuv420p`, CRF 16, 30 fps |
| **Audio** | AAC 192 kbps, stereo 44.1 kHz |
| **Frames** | 930 deterministic frames |
| **Source** | One HTML file + one voiceover + one logo |
| **Runtime** | ~90 seconds for the full render on a normal laptop |

### The film, in six frames

| **01 · Hook** | **02 · Shift** | **03 · Loop** |
|:---:|:---:|:---:|
| [<img src="assets/still-hook.jpg" width="220" alt="Hook scene">](demo/trillioniar-launch-film-v3.mp4) | [<img src="assets/still-network.jpg" width="220" alt="Chat to agent network morph">](demo/trillioniar-launch-film-v3.mp4) | [<img src="assets/still-loop.jpg" width="220" alt="Reason, plan, use tools, execute">](demo/trillioniar-launch-film-v3.mp4) |
| <sub><code>0.0–4.5 s</code><br>“Stop using AI like it’s just a chatbot.”</sub> | <sub><code>4.2–7.7 s</code><br>Chat dissolves into a live agent network.</sub> | <sub><code>7.4–12.7 s</code><br>Reason → Plan → Use Tools → Execute.</sub> |

| **04 · Audience** | **05 · Academy** | **06 · CTA** |
|:---:|:---:|:---:|
| [<img src="assets/still-audience.jpg" width="220" alt="Students, developers, entrepreneurs, professionals">](demo/trillioniar-launch-film-v3.mp4) | [<img src="assets/still-academy.jpg" width="220" alt="The Trillioniar Academy brand scene">](demo/trillioniar-launch-film-v3.mp4) | [<img src="assets/still-cta.jpg" width="220" alt="Comment AI call to action">](demo/trillioniar-launch-film-v3.mp4) |
| <sub><code>12.4–18.6 s</code><br>Four audience tiles. “Understand. Build. Apply.”</sub> | <sub><code>18.3–26.6 s</code><br>Logo, session offer, and launch date.</sub> | <sub><code>26.3–31.0 s</code><br>Comment “AI” for the registration link.</sub> |

### What’s in the box

| 🎬 **The film** | 🧰 **The kit** | 🤖 **The skill** |
|:---:|:---:|:---:|
| A finished 1080×1920 MP4, an animated preview, and six storyboard stills. | One HTML canvas source, the Playwright renderer, the FFmpeg encode pipeline, and the synthesized soundtrack. | `SKILL.md`, a long-form reproduction guide, and three worked example walkthroughs for agents. |
| [Watch the film →](demo/trillioniar-launch-film-v3.mp4) | [Read the source →](src/film.template.html) | [Download the .skill →](https://github.com/Abdulhadi446/trillioniar-launch-film/releases/latest) |

---

## Story beats

| # | Scene | Time | What happens |
|---|---|---|---|
| 1 | **Hook** | 0.0–4.5 s | “Stop using AI like it’s just a chatbot.” A lime strike retires the chatbot frame. |
| 2 | **Shift** | 4.2–7.7 s | Chat bubbles dissolve into a rotating 26-node agent network. “BEYOND ANSWERS.” |
| 3 | **Loop** | 7.4–12.7 s | Reason → Plan → Use Tools → Execute. “THE POWER OF AGENTIC AI.” |
| 4 | **Audience** | 12.4–18.6 s | Students, developers, entrepreneurs, professionals. “UNDERSTAND. BUILD. APPLY.” |
| 5 | **Academy** | 18.3–26.6 s | Logo, glass panel, free introductory session, 01 January 2027. |
| 6 | **CTA** | 26.3–31.0 s | Notification bubble: COMMENT “AI” to receive the registration link. |

The source timeline is retimed with `WK`, a piecewise-linear mapping from real time to scene time. That means a new voiceover does **not** require rebuilding the scenes: you edit the cue table, not the animation.

```mermaid
flowchart LR
    A["voiceover.mp3"] --> B["build/make_audio.py"]
    C["assets/logo.png"] --> D["build/inject.py"]
    B --> E["out/audio.wav"]
    E --> D
    F["src/film.template.html"] --> D
    D --> G["out/film_built.html"]
    G --> H["build/render_frames.py<br/>Playwright + Chromium"]
    H --> I["out/frames/0000.jpg … 0929.jpg"]
    E --> J["build/encode.sh<br/>FFmpeg"]
    I --> J
    J --> K["out/film.mp4"]
```

---

## Quickstart

### 1. Clone

```bash
git clone https://github.com/Abdulhadi446/trillioniar-launch-film.git
cd trillioniar-launch-film
```

### 2. Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

> [!IMPORTANT]
> **System requirements:** **FFmpeg 6+** on `PATH`, and **Inter** installed system-wide for the exact reference look. **Space Grotesk** is optional and used for the headline font when available.

### 3. Render the whole film

```bash
./run_all.sh
```

That runs the full pipeline:

```text
make_audio.py  →  audio.wav + audio.m4a
inject.py      →  film_built.html with logo + audio embedded
render_frames  →  930 JPEG frames
encode.sh      →  out/film.mp4
```

Open `out/film.mp4`. The kit also leaves `out/film_built.html`, which is a self-contained browser preview player.

### 4. Check the result

```bash
ffprobe -v error \
  -show_entries stream=codec_name,width,height,r_frame_rate \
  -show_entries format=duration \
  -of default=noprint_wrappers=1 out/film.mp4

ffmpeg -v error -i out/film.mp4 -f null -
```

Expected: H.264, 1080 × 1920, 30 fps, 31 seconds, no decode errors.

---

## Examples

### Example 1 — Re-render only one section

`build/render_frames.py` accepts a frame range, so you can iterate on a scene without exporting all 930 frames.

```bash
# Render frames 300–360 (10–12 seconds) into out/frames/
python3 build/render_frames.py 300 360

# Then rebuild the MP4 from the existing frames and audio
sh build/encode.sh
```

This is useful while tuning the agent-loop cards or the audience grid.

### Example 2 — Swap the brand accent

The lime accent lives in three places in `src/film.template.html`: the CSS token `--ac`, the canvas constant `AC`, and the RGB values inside `rgba(183,255,53,…)`.

```diff
- :root{color-scheme:dark;--bg:#050505;--ac:#B7FF35;...}
+ :root{color-scheme:dark;--bg:#050505;--ac:#6EE7FF;...}

- const c=document.getElementById('c'),x=c.getContext('2d'),W=1080,H=1920,AC='#B7FF35';
+ const c=document.getElementById('c'),x=c.getContext('2d'),W=1080,H=1920,AC='#6EE7FF';
```

Then replace every `rgba(183,255,53,` with `rgba(110,231,255,` for glows and gradients, swap `assets/logo.png`, and re-run `./run_all.sh`. The glass panels are neutral, so they work with any dark brand color.

More: [`examples/02-brand-swap.md`](examples/02-brand-swap.md)

### Example 3 — Fit a new voiceover

Find the speech segments with FFmpeg:

```bash
ffmpeg -i audio_in/voiceover.mp3 \
  -af silencedetect=noise=-32dB:d=0.15 -f null -
```

Then update the cue table in `src/film.template.html`:

```js
// [real cue time, scene event time]
const WK=[
  [0,0],
  [.35,.35], [.95,1.15], [1.4,2.1], [2,3.3], [2.6,4],
  // ...
  [31,32.7]
];
```

Retiming an existing scene is safer than rebuilding it. Keep both columns strictly increasing, update `DUR`, update `build/encode.sh -t`, and update the audio tick/riser times in `build/make_audio.py` to the new real-time cues.

More: [`examples/03-new-voiceover.md`](examples/03-new-voiceover.md)

### Example 4 — Use it as an agent skill

The repository root is a valid skill directory because `SKILL.md` sits beside the assets and scripts.

```bash
# OpenCode global skills
mkdir -p ~/.config/opencode/skills/trillioniar-launch-film
cp -R . ~/.config/opencode/skills/trillioniar-launch-film

# Or install the packaged skill artifact
unzip dist/trillioniar-launch-film.skill -d /tmp/trillioniar-skill
cp -R /tmp/trillioniar-skill/trillioniar-launch-film ~/.config/opencode/skills/
```

Then ask your agent:

> “Use the `trillioniar-launch-film` skill to rebuild this film with a blue accent and a new 28-second voiceover.”

More: [`examples/04-agent-skill.md`](examples/04-agent-skill.md)

### Example 5 — Render a poster frame

```bash
python3 build/render_frames.py 645 646
# out/frames/0645.jpg is the 21.5-second academy frame
```

Change the range to grab any frame from the finished HTML, or use `out/film_built.html` in a browser and call `render(t)` from the console.

---

## Project structure

```text
trillioniar-launch-film/
├── SKILL.md                  agent instructions + reproduction guide
├── GUIDE.md                  the long-form build notes
├── README.md                 this page
├── run_all.sh                one-command end-to-end render
├── src/
│   └── film.template.html    canvas renderer, six scenes, subtitles, player
├── build/
│   ├── make_audio.py         voiceover placement + synthesized music/SFX
│   ├── inject.py             embed logo + AAC as base64
│   ├── render_frames.py      Playwright frame exporter
│   └── encode.sh             FFmpeg H.264/AAC mux
├── assets/
│   ├── logo.png              the supplied academy logo
│   ├── hero.gif              README preview
│   └── still-*.jpg           scene stills
├── audio_in/
│   └── voiceover.mp3         27.6-second narration
├── demo/
│   └── trillioniar-launch-film-v3.mp4
├── examples/
│   ├── 02-brand-swap.md
│   ├── 03-new-voiceover.md
│   └── 04-agent-skill.md
└── dist/
    └── trillioniar-launch-film.skill
```

---

## How the render works

```mermaid
sequenceDiagram
    participant VO as Voiceover
    participant PY as Python audio
    participant HTML as film.template.html
    participant PW as Playwright
    participant FF as FFmpeg

    VO->>PY: loudnorm + place at 0.35 s
    PY->>PY: synthesize pad, pluck, kick, hits, ticks
    PY->>HTML: embed audio + logo as base64
    HTML->>PW: load self-contained film_built.html
    loop 930 frames
        PW->>HTML: render(frame / 30)
        HTML-->>PW: canvas.toDataURL('image/jpeg', .93)
    end
    PW->>FF: JPEG sequence
    PY->>FF: WAV soundtrack
    FF->>FF: H.264 CRF 16 + AAC 192k + faststart
    FF-->>VO: out/film.mp4
```

### Design system

| Token | Value | Use |
|---|---|---|
| Background | `#050505` | Canvas and page |
| Neon lime | `#B7FF35` | Accent, active state, key words |
| White | `#FFFFFF` | Headlines and body |
| Glass fill | `rgba(14,15,14,.6)` | Frosted panels |
| Glass border | `rgba(255,255,255,.2)` | Hairline edge |
| Active border | `rgba(183,255,53,.9)` | Selected card / tile |
| Headline | Space Grotesk → Inter Display → Inter | Bold geometric grotesque |
| UI copy | Inter / Manrope | Labels and subtitles |

The glass recipe is not a flat translucent rectangle. Each panel copies its own backdrop, blurs it with `ctx.filter='blur(16px)'`, tints it, adds a diagonal sheen, a top specular, and a hairline lime edge. The result reads as glass because it refracts the animated background behind it.

### Why the timeline uses `WK`

The scenes were authored against an internal scene clock. `WK` maps the real voiceover clock to that scene clock:

```text
real time  ──warp(t)──▶  scene time  ──renderScene(u)──▶  drawing
```

This keeps the animation stable when narration changes: you update cue times, not scene code. `SUBS` uses real time directly. The background and subtitles also run on real time.

---

## Customization map

| Want to change | Edit |
|---|---|
| Headline copy | `S1`, `S2`, `S3`, `S4`, `S5`, `S6` in `src/film.template.html` |
| Subtitles | `SUBS` near the bottom of `src/film.template.html` |
| Voiceover | `audio_in/voiceover.mp3` |
| Logo | `assets/logo.png` |
| Brand accent | `--ac`, `AC`, and `rgba(183,255,53,…)` |
| Total duration | `DUR` in `src/film.template.html`, `-t` in `build/encode.sh`, `DUR` in `build/make_audio.py` |
| Music / SFX | `build/make_audio.py` |
| Render quality | `-crf` in `build/encode.sh` |
| Frame rate | `FPS` in `build/render_frames.py`, `-r` in `build/encode.sh` |

---

## Verification

```bash
# Streams and duration
ffprobe -v error \
  -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate \
  -show_entries format=duration,size \
  -of json out/film.mp4

# Full decode
ffmpeg -v error -i out/film.mp4 -f null -

# Black-frame check
ffmpeg -i out/film.mp4 -vf blackdetect=d=0.05:pic_th=0.99 -an -f null -

# Loudness
ffmpeg -i out/film.mp4 -af ebur128 -f null -
```

The reference film was checked for 1080 × 1920, 30 fps, 31 seconds, no black frames, and no decode errors. A full real-time playback with sound is still the best final check.

---

## Known constraints

- The six-scene narrative is fixed. A different story needs new scene functions, not just copy changes.
- `WK` must be strictly increasing in both columns.
- The first render can be slow on a cold Chromium start.
- Safari ignores `ctx.filter`, so the browser preview can show unblurred glass. The MP4 is unaffected.
- Space Grotesk is requested from Google Fonts. Offline renders fall back to Inter.
- The voiceover is the supplied ElevenLabs narration. Its generation settings are not part of this repository.

---

## Credits

- **Concept, copy, and brand:** The Trillioniar Academy
- **Original film:** `trillioniar-launch-film-v3.mp4`
- **Motion system:** handwritten HTML5 Canvas 2D
- **Fonts:** Inter, Space Grotesk
- **Rendering:** Playwright + Chromium
- **Audio synthesis:** NumPy + SciPy
- **Encoding:** FFmpeg

The included logo belongs to The Trillioniar Academy. The code and documentation are released under the MIT License. Replace the logo and copy before using this kit for a different brand.

---

<p align="center">
  <a href="https://github.com/Abdulhadi446/trillioniar-launch-film/stargazers">⭐ Star the repo</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/Abdulhadi446/trillioniar-launch-film/issues">Report an issue</a>
  &nbsp;·&nbsp;
  <a href="demo/trillioniar-launch-film-v3.mp4">Watch the film</a>
</p>
