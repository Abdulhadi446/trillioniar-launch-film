# Example 2 — Swap the brand accent

The film ships with the Trillioniar lime accent:

```text
#B7FF35   →   rgb(183, 255, 53)
```

This example changes it to ice blue `#6EE7FF` while keeping the same glass, motion, and timing.

## 1. Change the CSS token

Open `src/film.template.html` and edit the `:root` block near the top:

```diff
- :root{color-scheme:dark;--bg:#050505;--ac:#B7FF35;...}
+ :root{color-scheme:dark;--bg:#050505;--ac:#6EE7FF;...}
```

## 2. Change the canvas constant

The canvas renderer does not read the CSS token; it uses its own `AC` constant.

```diff
- const c=document.getElementById('c'),x=c.getContext('2d'),W=1080,H=1920,AC='#B7FF35';
+ const c=document.getElementById('c'),x=c.getContext('2d'),W=1080,H=1920,AC='#6EE7FF';
```

## 3. Change the RGB glows

Every lime glow uses the same decimal RGB triplet:

```diff
- g.addColorStop(0,'rgba(183,255,53,.15)');
+ g.addColorStop(0,'rgba(110,231,255,.15)');

- x.strokeStyle=o.hl?'rgba(183,255,53,.9)':'rgba(255,255,255,.2)';
+ x.strokeStyle=o.hl?'rgba(110,231,255,.9)':'rgba(255,255,255,.2)';
```

A single search-and-replace is safe because all occurrences are the accent:

```bash
python3 - <<'PY'
from pathlib import Path
p = Path("src/film.template.html")
s = p.read_text()
s = s.replace("#B7FF35", "#6EE7FF")
s = s.replace("rgba(183,255,53,", "rgba(110,231,255,")
p.write_text(s)
PY
```

## 4. Replace the logo

Put your logo at `assets/logo.png`. The film embeds it byte-for-byte and composites it with `globalCompositeOperation='lighter'`, so a black background disappears into `#050505`.

Use a square PNG with transparent or black padding. The reference logo is 1254 × 1254.

## 5. Re-render

```bash
./run_all.sh
```

## Optional: a different background

The background is not a CSS gradient. It is drawn by `bgfx(t)`:

```js
function bgfx(t){
  x.fillStyle='#050505';x.fillRect(0,0,W,H);
  // three moving lime radial gradients
  // one drifting dot lattice
}
```

Change the fill to your brand background, then adjust the `rgba(183,255,53,…)` stops to your accent. Keep the background dark enough for the white glass borders to read.

## Result checklist

- [ ] CSS `--ac` changed
- [ ] Canvas `AC` changed
- [ ] All `rgba(183,255,53,` accents changed
- [ ] Logo replaced
- [ ] `./run_all.sh` completed
- [ ] `out/film.mp4` plays with the new accent
