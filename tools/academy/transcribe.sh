#!/bin/bash
# Transcribe the videos listed in yt/need.json with whisper.cpp (large-v3-turbo, Metal).
# Output: yt/whisper/<id>.json (segments with timestamps) and transcripts/<id>.txt (plain text, one
# paragraph per ~4 segments). Skips ids already done.
set -euo pipefail
cd "$(dirname "$0")"
M=$(hf download ggerganov/whisper.cpp ggml-large-v3-turbo.bin 2>/dev/null | tail -1 | sed 's/^path=//')
PROMPT="Claude, Anthropic, Claude Code, Claude Platform, Claude API, Claude Console, CLAUDE.md, SKILL.md, MCP, Model Context Protocol, Opus, Sonnet, Haiku, subagents, hooks, plugins, managed agents, tool use, extended thinking, GitHub Actions, JSON, SDK, Cowork."
mkdir -p yt/wav yt/whisper transcripts
for id in $(python3 -c "import json;print(' '.join(x['id'] for x in json.load(open('yt/need.json'))))"); do
  [ -s "yt/whisper/$id.json" ] && continue
  ffmpeg -hide_banner -loglevel error -y -i "yt/video/$id.mp4" -ar 16000 -ac 1 -c:a pcm_s16le "yt/wav/$id.wav"
  whisper-cli -m "$M" -f "yt/wav/$id.wav" -l en --prompt "$PROMPT" -oj -of "yt/whisper/$id" -np >/dev/null 2>&1
  python3 - "$id" <<'EOF'
import json, sys
i = sys.argv[1]
seg = [s["text"].strip() for s in json.load(open(f"yt/whisper/{i}.json"))["transcription"] if s["text"].strip()]
paras, cur = [], []
for s in seg:
    cur.append(s)
    if len(cur) >= 4 and s.endswith((".", "?", "!")):
        paras.append(" ".join(cur)); cur = []
if cur: paras.append(" ".join(cur))
open(f"transcripts/{i}.txt", "w").write("\n\n".join(paras) + "\n")
print(i, sum(len(p.split()) for p in paras), "words")
EOF
done
