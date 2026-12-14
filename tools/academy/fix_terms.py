"""Fix Whisper mishearings of product names in transcripts/*.txt; log every change to corrections.tsv.

Rules are ordered and context-specific. Kept on purpose (correct as transcribed):
  - "Cloud, local, networking config" / "Cloud, networking, unrestricted" (managed-agent environment type)
  - "in the cloud" (lowercase, generic), "Cloud Compute" (cost line in a demo report)
"""
import re, glob
from pathlib import Path

HERE = Path(__file__).parent
KEEP = re.compile(r"Cloud, (local|networking)|in the cloud|Cloud Compute")
RULES = [
    (r"Anthropics slash Cloud Code action at V1", "anthropics/claude-code-action@v1"),
    (r"\.Cloud plugin slash plugin\.json", ".claude-plugin/plugin.json"),
    (r"slash cloud plugins", "/claude-plugins"),
    (r"slash Cloud\.yaml", "/claude.yaml"),
    (r"\.Cloud\b", ".claude"),
    (r"\b(?:Cloud|Claude|claude)\.(?:md|MD)\b", "CLAUDE.md"),
    (r"\bat Cloud\b", "@claude"),
    (r"\bCloud (args|arguments)\b", r"claude_args"),
    (r"\bAnthropics\b(?= (infrastructure|Infrastructure|automated))", "Anthropic's"),
    (r"\bThe action itself is Anthropics\.", "The action itself is anthropics."),
    (r"\badanthropic\b", "at Anthropic"),
    (r"\bproduct pool requests\b", "product pull requests"),
    (r"\bCloud\b", "Claude"),
    (r"\n\nyou\n?$", "\n"),  # Whisper end-of-audio artifact
]


def main():
    log = ["id\tbefore\tafter\tcontext"]
    for f in sorted(glob.glob(str(HERE / "transcripts" / "*.txt"))):
        s = open(f).read()
        protected = {}
        def stash(m):
            k = f"\x00{len(protected)}\x00"; protected[k] = m.group(0); return k
        s2 = KEEP.sub(stash, s)
        for pat, rep in RULES:
            def sub(m, pat=pat, rep=rep):
                new = m.expand(rep)
                ctx = s2[max(0, m.start() - 35):m.end() + 35].replace("\n", " ")
                log.append(f"{Path(f).stem}\t{m.group(0)!r}\t{new!r}\t{ctx}")
                return new
            s2 = re.sub(pat, sub, s2)
        for k, v in protected.items():
            s2 = s2.replace(k, v)
        if s2 != s:
            open(f, "w").write(s2)
    (HERE / "corrections.tsv").write_text("\n".join(log) + "\n")
    print(len(log) - 1, "corrections logged")


if __name__ == "__main__":
    main()
