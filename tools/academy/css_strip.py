"""Remove stylesheet at-rule blocks (@keyframes/@media/@supports …{…}) that the page extractor picked up from
<style> tags inside widgets. Text inside fenced code blocks is left alone."""
import re

AT = re.compile(r"`?[ \t]*@(?:keyframes|media|supports|font-face)\b[^{}\n`]*\{")
FENCE = re.compile(r"(?ms)^[ \t]*```.*?^[ \t]*```[ \t]*$")


def _strip(t):
    out, i = [], 0
    while True:
        m = AT.search(t, i)
        if not m:
            out.append(t[i:]); break
        out.append(t[i:m.start()])
        d, j = 1, m.end()
        while j < len(t) and d:
            d += (t[j] == "{") - (t[j] == "}"); j += 1
        if d:                      # unbalanced: leave the rest untouched
            out.append(t[m.start():]); break
        if j < len(t) and t[j] == "`": j += 1
        i = j
    t = re.sub(r"(?m)^`?[ \t]*\.uc-[\w.-]+\{[^{}\n]*\}`?[ \t]*$", "", "".join(out))   # widget stylesheet rule lines
    return re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", t)


def strip_css(text):
    parts, pos = [], 0
    for f in FENCE.finditer(text):
        parts.append(_strip(text[pos:f.start()])); parts.append(f.group(0)); pos = f.end()
    parts.append(_strip(text[pos:]))
    return "".join(parts)


if __name__ == "__main__":
    import sys
    from pathlib import Path
    for a in sys.argv[1:]:
        p = Path(a); s = p.read_text(); n = strip_css(s)
        if n != s:
            p.write_text(n); print("stripped", a)
