# Example 4 — Use the film kit as an agent skill

The repository root is a skill directory: `SKILL.md`, assets, and scripts live together. That means an agent can read the build notes, change the template, render frames, and verify the output without guessing at a hidden pipeline.

## Install in OpenCode

Clone the repository somewhere stable, then link or copy it into the global skills directory.

```bash
git clone https://github.com/Abdulhadi446/trillioniar-launch-film.git
mkdir -p ~/.config/opencode/skills
cp -R trillioniar-launch-film ~/.config/opencode/skills/trillioniar-launch-film
```

Remove the copied `.git` directory if you do not want a nested repository:

```bash
rm -rf ~/.config/opencode/skills/trillioniar-launch-film/.git
```

OpenCode reloads skills from disk without a restart.

## Install from the packaged `.skill`

```bash
mkdir -p /tmp/trillioniar-skill
unzip dist/trillioniar-launch-film.skill -d /tmp/trillioniar-skill
cp -R /tmp/trillioniar-skill/trillioniar-launch-film \
      ~/.config/opencode/skills/trillioniar-launch-film
```

The archive contains the same `SKILL.md` and reproduction kit as the repository.

## Example requests

Once installed, ask the agent for an outcome, not a sequence of commands:

> Use the `trillioniar-launch-film` skill to rebuild the film with a cobalt blue accent and the same voiceover.

> Use the `trillioniar-launch-film` skill to replace the narration and retime the six scenes. Keep the 1080 × 1920 / 30 fps output.

> Use the `trillioniar-launch-film` skill to change the CTA from “COMMENT AI” to “REGISTER TODAY” and render a new poster frame at 27 seconds.

> Read the `trillioniar-launch-film` skill and explain how `WK` retiming works before changing anything.

## What the agent should do

A good run follows this order:

1. Read `SKILL.md` and `GUIDE.md`.
2. Check `ffmpeg -version`, Python dependencies, and `playwright install chromium`.
3. Keep a copy of the original `src/film.template.html`.
4. Make copy/timing changes in the template, not in exported frames.
5. Run `./run_all.sh`.
6. Verify with `ffprobe`, a full decode, and a black-frame check.
7. Watch the result before delivery.

## Skill boundaries

This skill is for **this six-scene launch-film system**. It is not a generic “HTML to video” converter.

- New copy, timing, accent, logo, and voiceover are straightforward.
- A different narrative structure needs new scene functions.
- The included logo belongs to The Trillioniar Academy; replace it before using the kit for another brand.
- The voiceover is the supplied narration. The repository does not generate a new voice.

If the requested change is outside those boundaries, ask the agent to propose new scene code rather than forcing the existing scenes to carry a different story.
