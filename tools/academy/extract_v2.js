(async () => {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const clean = (s) => (s || '').replace(/ /g, ' ').replace(/[ \t]+/g, ' ').trim();

  // Inline markdown for a node (bold, italics, code, links).
  const inline = (node) => {
    let out = '';
    for (const c of node.childNodes) {
      if (c.nodeType === 3) { out += c.textContent; continue; }
      if (c.nodeType !== 1) continue;
      const tag = c.tagName;
      if (c.getAttribute('aria-hidden') === 'true' || tag === 'SVG' || tag === 'BUTTON') continue;
      if (/^_r_|^base-ui/.test(c.id || '') && /opens in new tab/.test(c.textContent)) continue;
      const inner = inline(c);
      if (tag === 'STRONG' || tag === 'B') out += inner.trim() ? `**${inner.trim()}** ` : '';
      else if (tag === 'EM' || tag === 'I') out += inner.trim() ? `*${inner.trim()}* ` : '';
      else if (tag === 'CODE') out += '`' + c.textContent + '`';
      else if (tag === 'A') {
        const href = c.getAttribute('href') || '';
        const abs = href.startsWith('/') ? 'https://academy.claude.com' + href : href;
        out += abs ? `[${clean(inner)}](${abs})` : inner;
      } else if (tag === 'IMG') {
        const src = (c.getAttribute('src') || '').split('?')[0];
        const abs = src.startsWith('/') ? 'https://academy.claude.com' + src : src;
        if (abs) out += `\n\n![${clean(c.getAttribute('alt') || '')}](${abs})\n\n`;
      } else if (tag === 'BR') out += '\n';
      else out += inner;
    }
    return out.replace(/\(opens in new tab\)/g, '');
  };

  const list = (ul, depth = 0) => {
    const ordered = ul.tagName === 'OL';
    let i = 1, out = '';
    for (const li of ul.children) {
      if (li.tagName !== 'LI') continue;
      const nested = [...li.children].filter((c) => c.tagName === 'UL' || c.tagName === 'OL');
      const clone = li.cloneNode(true);
      clone.querySelectorAll('ul,ol').forEach((n) => n.remove());
      out += '  '.repeat(depth) + (ordered ? `${i++}. ` : '- ') + clean(inline(clone)) + '\n';
      nested.forEach((n) => (out += list(n, depth + 1)));
    }
    return out;
  };

  const table = (t) => {
    // v2: a cell with several paragraphs / list items / line breaks stays ONE cell, parts joined with <br/>
    const cell = (c) => {
      const blocks = [...c.querySelectorAll('p, li')].filter((n) => !(n.tagName === 'P' && n.closest('li')));
      const parts = blocks.length ? blocks.map((n) => (n.tagName === 'LI' ? '- ' : '') + clean(inline(n))) : [/\n/.test((c.innerText || '').trim()) && !/\n/.test(inline(c).trim()) ? c.innerText : inline(c)];
      return parts.join('\n').split(/\s*\n+\s*/).map(clean).filter(Boolean).join('<br/>').replace(/\|/g, '\\|');
    };
    const rows = [...t.querySelectorAll('tr')].map((tr) => [...tr.children].map(cell));
    if (!rows.length) return '';
    const head = rows[0];
    return [`| ${head.join(' | ')} |`, `| ${head.map(() => '---').join(' | ')} |`, ...rows.slice(1).map((r) => `| ${r.join(' | ')} |`)].join('\n') + '\n';
  };

  // A video block: a container holding a YouTube iframe plus Summary/Transcript control.
  const video = async (block) => {
    for (let k = 0; k < 40 && !block.querySelector('iframe[src*="youtube"]'); k++) await sleep(150);
    const iframe = block.querySelector('iframe[src*="youtube"]');
    const yt = block.parentElement?.querySelector('a[href*="youtu"]');
    const src = (iframe ? iframe.src : '') + ' ' + (yt ? yt.href : '');
    const id = (src.match(/(?:embed\/|v=|youtu\.be\/)([A-Za-z0-9_-]{11})/) || [])[1] || '';
    const title = clean([...block.querySelectorAll('p')].find((p) => !/overflow-y-auto/.test(p.parentElement?.parentElement?.className || ''))?.textContent);
    const read = () => {
      const box = [...block.querySelectorAll('div')].find((d) => /overflow-y-auto/.test(d.className));
      if (!box) return '';
      // paragraphs, list items and headings, in document order (v2: lists were dropped before)
      return [...box.querySelectorAll('p, li, h1, h2, h3, h4, h5, h6')]
        .filter((n) => !(n.tagName === 'P' && n.closest('li')))
        .map((n) => { const t = clean(n.textContent); return t ? (n.tagName === 'LI' ? '- ' + t : t) : ''; })
        .filter(Boolean).join('\n\n');
    };
    const summary = read();
    let transcript = '';
    const tSpan = [...block.querySelectorAll('span')].find((s) => clean(s.textContent) === 'Transcript');
    if (tSpan) {
      tSpan.click();
      for (let k = 0; k < 20 && !transcript; k++) { await sleep(150); const t = read(); if (t && t !== summary) transcript = t; }
    }
    return { id, title, summary, transcript };
  };

  const article = document.querySelector('main article');
  const header = document.querySelector('main header');
  const meta = {
    url: location.href,
    title: clean(document.querySelector('main h1')?.textContent),
    course: clean(header?.querySelector('nav a:last-of-type')?.textContent || header?.querySelector('nav li:last-child')?.textContent).replace(/^\/\s*/, ''),
    lessonInfo: clean((document.querySelector('main button span span span span') || {}).textContent),
    duration: (clean(header?.innerText).match(/(\d+\s*min)/) || [])[1] || '',
    objectives: (() => { const sp = [...document.querySelectorAll('main span')].find((x) => clean(x.textContent) === 'In this lesson'); const ul = sp?.parentElement?.parentElement?.querySelector('ul'); return ul ? [...ul.querySelectorAll('li')].map((li) => clean(li.textContent)) : []; })(),
  };

  const videos = [];
  let md = '';
  const walk = async (el) => {
    for (const c of el.children) {
      const tag = c.tagName;
      if (/^H[1-6]$/.test(tag)) { md += '#'.repeat(+tag[1] + 1) + ' ' + clean(c.textContent) + '\n\n'; continue; }
      if (tag === 'P') { const t = clean(inline(c)); if (t) md += t + '\n\n'; continue; }
      if (tag === 'UL' || tag === 'OL') { md += list(c) + '\n'; continue; }
      if (tag === 'TABLE') { md += table(c) + '\n'; continue; }
      if (tag === 'PRE') { md += '```\n' + c.textContent.replace(/\n$/, '') + '\n```\n\n'; continue; }
      if (tag === 'BLOCKQUOTE') { md += clean(inline(c)).split('\n').map((l) => '> ' + l).join('\n') + '\n\n'; continue; }
      if (tag === 'IMG') { md += `![${c.alt || ''}](${c.src})\n\n`; continue; }
      if (tag === 'FIGURE' && c.querySelector('img')) { const i = c.querySelector('img'); md += `![${i.alt || clean(c.textContent)}](${i.src})\n\n`; const fc = c.querySelector('figcaption'); if (fc && i.alt && clean(fc.textContent)) md += clean(inline(fc)) + '\n\n'; continue; }
      if (c.querySelector('[data-cds="SegmentedControl"]') && [...c.querySelectorAll('span')].some((s) => clean(s.textContent) === 'Transcript')) {
        const v = await video(c); videos.push(v); md += `{{VIDEO:${videos.length - 1}}}\n\n`; continue;
      }
      if (c.matches('[data-living-video]')) {
        for (let k = 0; k < 40 && c.querySelector('[data-cds="Skeleton"]'); k++) await sleep(150);
        const media = c.querySelector('iframe, video, source');
        const src = media ? (media.currentSrc || media.src || '') : '';
        const id = (src.match(/(?:embed\/|v=|youtu\.be\/)([A-Za-z0-9_-]{11})/) || [])[1] || '';
        const ps = [...c.querySelectorAll('p')].map((p) => clean(p.textContent)).filter(Boolean);
        const title = c.getAttribute('data-title') || ps[0] || '';
        const transcript = (ps[0] === title ? ps.slice(1) : ps).join('\n\n');
        videos.push({ id, src, title, summary: '', transcript });
        md += `{{VIDEO:${videos.length - 1}}}\n\n`;
        continue;
      }
      if (tag === 'IFRAME' && /youtu/.test(c.src || '')) {
        // bare embed (late-loading: an aria-busy aspect-video Skeleton until the player resolves)
        const id = (c.src.match(/(?:embed\/|v=|youtu\.be\/)([A-Za-z0-9_-]{11})/) || [])[1] || '';
        videos.push({ id, src: c.src, title: clean(c.getAttribute('title')), summary: '', transcript: '' });
        md += `{{VIDEO:${videos.length - 1}}}\n\n`;
        continue;
      }
      if (c.getAttribute('aria-busy') === 'true' && /aspect-video/.test(c.className)) {
        videos.push({ id: '', src: '', title: '', summary: '', transcript: '', unresolved: true });   // loader never resolved
        md += `{{VIDEO:${videos.length - 1}}}\n\n`;
        continue;
      }
      if (tag === 'A' && /Watch on YouTube/.test(c.textContent)) continue;
      if (c.children.length) await walk(c); else { const t = clean(c.textContent); if (t) md += t + '\n\n'; }
    }
  };
  // Late-loading video embeds: wait until every aria-busy aspect-video loader has resolved.
  for (let k = 0; k < 100 && article && article.querySelector('[aria-busy="true"].aspect-video'); k++) {
    if (k % 10 === 0) article.querySelectorAll('[aria-busy="true"].aspect-video').forEach((b) => b.scrollIntoView({ block: 'center' }));
    await sleep(200);
  }
  if (article) await walk(article);
  return JSON.stringify({ meta, videos, md });
})()
