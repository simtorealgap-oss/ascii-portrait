# ASCII Portrait

**AI reads you, then draws your portrait.**

A skill for Claude Code and Codex. It analyzes your conversation (how you talk, what you work on, your habits and humor) and draws you as an **animated ASCII portrait** that blinks and breathes. It also makes a second take, *"What if I were an AI?"*, with a three-line joke about one of your habits.

**🌐 Homepage & gallery:** https://simtorealgap-oss.github.io/ascii-portrait/ — shown in Korean or English automatically, based on your browser language

<p align="center">
  <img src="gallery/full/ex1-color-en.gif" width="280" alt="Color portrait example">
  &nbsp;
  <img src="gallery/full/ex1-ai-en.gif" width="280" alt="What if I were an AI? example">
</p>

## Gallery

Everyone below is fictional.

| Color | | | |
|:-:|:-:|:-:|:-:|
| <img src="gallery/thumb/p4-color-en.gif" width="180"> | <img src="gallery/thumb/p5-color-en.gif" width="180"> | <img src="gallery/thumb/p6-color-en.gif" width="180"> | <img src="gallery/thumb/p7-color-en.gif" width="180"> |

| What if I were an AI? | | | |
|:-:|:-:|:-:|:-:|
| <img src="gallery/thumb/p4-ai-en.gif" width="180"> | <img src="gallery/thumb/p5-ai-en.gif" width="180"> | <img src="gallery/thumb/p6-ai-en.gif" width="180"> | <img src="gallery/thumb/p8-ai-en.gif" width="180"> |

## How it works

1. **It reads you.** It looks at your recent conversation: your work, tone, recurring questions and humor. No raw messages, identifiers or secrets go into the file.
2. **The AI draws.** No image model. The AI draws the face, hair, eyes and mouth itself as SVG vector paths.
3. **It turns to ASCII.** `render.py` packs the drawing into a single offline HTML player that renders it as moving ASCII art in color, mono and AI modes.
4. **Share it.** Open the HTML in a browser to save it as a GIF or as text.

## Install

**Claude Code**

```bash
git clone --depth 1 https://github.com/simtorealgap-oss/ascii-portrait.git /tmp/ascii-portrait
mkdir -p ~/.claude/skills && cp -r /tmp/ascii-portrait/skills/ascii-portrait ~/.claude/skills/
```

**Codex CLI**

```bash
git clone --depth 1 https://github.com/simtorealgap-oss/ascii-portrait.git /tmp/ascii-portrait
mkdir -p ~/.codex/skills && cp -r /tmp/ascii-portrait/skills/ascii-portrait ~/.codex/skills/
```

Then ask: *"Draw my ASCII portrait from our conversation"*, or in Korean: *"대화로 내 ASCII 초상화 그려줘"*.

No install? Use the **Try in Claude** / **Try in Codex** buttons on the [homepage](https://simtorealgap-oss.github.io/ascii-portrait/).

## Repository layout

| Path | What it is |
|---|---|
| `skills/ascii-portrait/` | The skill: `SKILL.md`, `scripts/render.py` (no dependencies, Python 3), `assets/player.html` |
| `index.html` | Homepage (GitHub Pages), Korean and English |
| `gallery/` | Example GIFs: `thumb/` small, `full/` large, `-en` for English captions |
| `examples/` | Drawing data (JSON) and live players (HTML) for each example |
