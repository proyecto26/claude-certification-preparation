// Usage: node check.mjs <md files...>  -> parses every ```mermaid block with mermaid.parse; exit 1 on any error
import { JSDOM } from "jsdom";
import fs from "node:fs";
const dom = new JSDOM("<!doctype html><html><body></body></html>");
globalThis.window = dom.window; globalThis.document = dom.window.document;
globalThis.DOMParser = dom.window.DOMParser; globalThis.Element = dom.window.Element;
const { default: mermaid } = await import("mermaid");
mermaid.initialize({ startOnLoad: false });
let bad = 0, n = 0;
for (const f of process.argv.slice(2)) {
  const t = fs.readFileSync(f, "utf8");
  const re = /^( {0,3})```mermaid\n([\s\S]*?)^\1```/gm; let m;
  while ((m = re.exec(t))) {
    n++;
    const line = t.slice(0, m.index).split("\n").length;
    try { await mermaid.parse(m[2].replace(new RegExp("^" + m[1], "gm"), "")); }
    catch (e) { bad++; console.log(`INVALID ${f}:${line}: ${String(e.message || e).split("\n").slice(0, 3).join(" | ")}`); }
  }
}
console.log(`${n - bad}/${n} mermaid blocks parse`);
process.exit(bad ? 1 : 0);
