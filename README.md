# ASCII 초상화 스킬

AI와 나눈 대화를 바탕으로 **움직이는 ASCII 초상화**를 그려 주는 Claude Code / Codex 스킬입니다.

**홈페이지·갤러리:** https://simtorealgap-oss.github.io/ascii-portrait/

## 설치

Claude Code

```bash
git clone --depth 1 https://github.com/simtorealgap-oss/ascii-portrait.git /tmp/ascii-portrait
mkdir -p ~/.claude/skills && cp -r /tmp/ascii-portrait/skills/ascii-portrait ~/.claude/skills/
```

Codex CLI

```bash
git clone --depth 1 https://github.com/simtorealgap-oss/ascii-portrait.git /tmp/ascii-portrait
mkdir -p ~/.codex/skills && cp -r /tmp/ascii-portrait/skills/ascii-portrait ~/.codex/skills/
```

그다음 "대화로 내 ASCII 초상화 그려줘"라고 말하면 됩니다.

## 구성

- `skills/ascii-portrait/`: 스킬 본체 (`SKILL.md`, `scripts/render.py`, `assets/player.html`)
- `index.html`: 홈페이지 (GitHub Pages)
- `gallery/`: 예시 GIF (`thumb`는 작은 크기, `full`은 큰 크기)
- `examples/`: 예시 초상화의 그림 데이터(JSON)와 움직이는 플레이어(HTML)

갤러리 속 인물은 모두 가상의 인물입니다.
