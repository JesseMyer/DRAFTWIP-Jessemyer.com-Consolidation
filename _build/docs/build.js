const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType, BorderStyle, ShadingType, LevelFormat, HeadingLevel, TabStopType, ExternalHyperlink, Footer, PageNumber, ImageRun, VerticalAlign, CharacterSet } = require('docx');
const { C } = require('./content.js');
const INK = '14201C', TEAL = '0F6B5C', MUTE = '4A5A55', LIME = 'A8C93A', PAPER = 'F3F6F1', DARK = '0C1512';
const SERIF = 'Fraunces Light', SANS = 'IBM Plex Sans', BOLD = 'IBM Plex Sans SemiBold', MONO = 'IBM Plex Mono';
const T = '/home/claude/ttf/';
const fonts = [[SERIF, 'Fraunces-Light.ttf'], [SANS, 'IBMPlexSans-Regular.ttf'], [BOLD, 'IBMPlexSans-SemiBold.ttf'], [MONO, 'IBMPlexMono-Regular.ttf']].map(([name, f]) => ({ name, data: fs.readFileSync(T + f), characterSet: CharacterSet.ANSI }));
const W = 12240, H = 15840, M = 1080, CW = W - 2 * M;
const numbering = { config: [{ reference: 'b', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 220 } } } }] }] };
const styles = { default: { document: { run: { font: SANS, size: 21, color: INK } },
  heading1: { run: { font: SERIF, size: 36, color: INK }, paragraph: { spacing: { before: 60, after: 120 }, keepNext: true } },
  heading2: { run: { font: BOLD, size: 23, color: INK }, paragraph: { spacing: { before: 200, after: 30 }, keepNext: true } },
  heading3: { run: { font: BOLD, size: 20, color: TEAL }, paragraph: { spacing: { before: 150, after: 40 }, keepNext: true } } } };
const t = (text, o = {}) => new TextRun({ text, ...o });
const b = (text, o = {}) => new TextRun({ text, font: BOLD, ...o });
const p = (text, o = {}) => new Paragraph({ spacing: { after: 110, line: 288 }, ...o.p, children: Array.isArray(text) ? text : [t(text, o.r)] });
const img = (f, w, h) => new ImageRun({ type: 'png', data: fs.readFileSync('art/' + f + '.png'), transformation: { width: w, height: h } });
let secN = 0;
const h1 = (text, icon) => [new Paragraph({ spacing: { before: 320, after: 0 }, keepNext: true, border: { top: { style: BorderStyle.SINGLE, size: 10, color: TEAL, space: 8 } }, children: [...(icon ? [img('i_' + icon, 13, 13), t('  ')] : []), t(String(++secN).padStart(2, '0') + '  /  ' + text.toUpperCase(), { font: MONO, size: 15, color: TEAL, characterSpacing: 40 })] }),
  new Paragraph({ heading: HeadingLevel.HEADING_1, children: [t(text)] })];
const bullet = text => new Paragraph({ numbering: { reference: 'b', level: 0 }, spacing: { after: 70, line: 276 }, children: [t(text)] });
const link = (text, url) => new ExternalHyperlink({ link: url, children: [t(text, { color: TEAL, size: 19 })] });
const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, noB = { top: none, bottom: none, left: none, right: none };
const LBL = 1500;
const hrow = (label, kids, last) => new Paragraph({ spacing: { before: 0, after: last ? 110 : 36, line: 264 }, indent: { left: LBL, hanging: LBL }, tabStops: [{ type: TabStopType.LEFT, position: LBL }],
  border: last ? { bottom: { style: BorderStyle.SINGLE, size: 6, color: 'C9D3CD', space: 7 } } : undefined,
  children: [t(label.toUpperCase(), { font: MONO, size: 14, color: TEAL, characterSpacing: 36 }), t('\t'), ...kids] });
const dot = () => t('   \u00B7   ', { color: 'A9B5AF', size: 19 });
const contactLines = (rule) => [
  ...(rule ? [new Paragraph({ spacing: { before: 0, after: 70 }, border: { top: { style: BorderStyle.SINGLE, size: 6, color: 'C9D3CD', space: 1 } }, children: [] })] : []),
  hrow('Open to', [t(C.open, { font: BOLD, size: 19, color: INK })]),
  hrow('Contact', [t(C.contact[1], { size: 19, color: INK }), dot(), link('jessemyer.com', 'https://jessemyer.com'), dot(), link('linkedin.com/in/jessemyer', 'https://www.linkedin.com/in/jessemyer')]),
  hrow('Location', [t(C.contact[0], { size: 19, color: INK })]),
  hrow('Credentials', [t(C.creds.replace(' ITIL v3,', ''), { size: 19, color: INK })], true)];
function resumeHeader() {
  return [new Paragraph({ spacing: { after: 0 }, children: [t(C.name, { font: SERIF, size: 60, color: INK })] }),
    new Paragraph({ spacing: { after: 110 }, children: [t(C.tagline, { font: SERIF, size: 27, color: TEAL })] }), ...contactLines(true)];
}
function statTable(rows) {
  const n = rows.length, cw = Math.floor(CW / n), widths = rows.map((_, i) => i === n - 1 ? CW - cw * (n - 1) : cw);
  return new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: widths, rows: [new TableRow({ children: rows.map(([v, l], i) => new TableCell({ width: { size: widths[i], type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: PAPER }, margins: { top: 130, bottom: 130, left: 130, right: 80 }, borders: { top: { style: BorderStyle.SINGLE, size: 14, color: TEAL }, bottom: none, left: none, right: none },
    children: [new Paragraph({ spacing: { after: 20 }, children: [t(v, { font: SERIF, size: 42, color: TEAL })] }), new Paragraph({ spacing: { after: 0 }, children: [t(l, { size: 15, color: MUTE })] })] })) })] });
}
function miniStats(rows, fill) {
  const cw = Math.floor(CW / 4), widths = [cw, cw, cw, CW - 3 * cw];
  return new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: widths, rows: [new TableRow({ cantSplit: true, children: rows.map((s, i) => { const [v, l] = s.split('|'); return new TableCell({ width: { size: widths[i], type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill }, margins: { top: 70, bottom: 70, left: 110, right: 60 }, borders: { ...noB, left: { style: BorderStyle.SINGLE, size: 10, color: LIME } },
    children: [new Paragraph({ spacing: { after: 0 }, children: [t(v, { font: SERIF, size: 26, color: TEAL })] }), new Paragraph({ spacing: { after: 0 }, children: [t(l, { size: 15, color: MUTE })] })] }); }) })] });
}
const ICON = { 'Wittij Consulting': 'compass', 'Aetna': 'health', 'Waste Management': 'truck', 'Travelers': 'shield', 'UnitedHealth Group': 'stethoscope', 'Nationwide': 'bank', 'Consulting engagements': 'code', 'AOL': 'phone' };
function role(r, cv) {
  const out = [new Paragraph({ heading: HeadingLevel.HEADING_2, tabStops: [{ type: TabStopType.RIGHT, position: CW }], children: [...(cv && ICON[r.org] ? [img('i_' + ICON[r.org], 14, 14), t('  ')] : []), t(r.org), t('\t' + r.dates, { font: MONO, size: 16, color: MUTE })] }),
    new Paragraph({ spacing: { after: 70 }, keepNext: true, children: [t(r.title, { color: TEAL }), t('   |   ' + r.place, { color: MUTE, size: 19 })] })];
  if (r.intro) out.push(p(r.intro));
  if (r.groups) for (const g of r.groups) { out.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: [t(g.h)] })); g.b.forEach(x => out.push(bullet(x))); }
  if (r.b) r.b.forEach(x => out.push(bullet(x)));
  return out;
}
const footer = label => new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [t(`JESSE MYER   ·   ${label.toUpperCase()}   ·   JESSEMYER.COM   ·   `, { font: MONO, size: 13, color: MUTE, characterSpacing: 20 }), new TextRun({ children: [PageNumber.CURRENT], font: MONO, size: 13, color: MUTE })] })] });
const sect = (children, label) => ({ properties: { page: { size: { width: W, height: H }, margin: { top: M, bottom: M, left: M, right: M } } }, footers: { default: footer(label) }, children });
const skillsP = () => C.skills.map(([k, v]) => p([b(k + ': '), t(v)]));
// ---------- resume (ATS: single column, text only)
secN = 0;
const h1r = text => [new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { before: 260, after: 100 }, border: { top: { style: BorderStyle.SINGLE, size: 10, color: TEAL, space: 6 } }, children: [t(text, { size: 30 })] })];
const resume = [...resumeHeader(), ...h1r('Professional Summary'), p(C.summary[0]), p(C.summary[1]),
  ...h1r('Professional Experience'), ...C.roles.flatMap(r => role(r, false)),
  ...h1r('Core Skills'), ...skillsP(),
  ...h1r('Certifications, Education and Additional'), p(C.certs.map(c => c.replace(/ \(.*\)$/, '')).join('  ·  ')), p(C.edu),
  p('Writing: eighteen essays and twelve program write-ups at jessemyer.com/perspectives. Savanna and I operate MyersMiles (motorsports and travel media); COMSCC and SCDA competitor; student pilot. Volunteer: Survivorship Advocate, Yale Smilow Cancer Hospital (2025 to present).')];
// ---------- CV
secN = 0;
const lede = new Paragraph({ spacing: { after: 140, line: 320 }, children: [t(C.summary[0], { font: SERIF, size: 28, color: INK })] });
const half = Math.floor(CW * 0.56);
const sumTable = new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: [half, CW - half], rows: [new TableRow({ children: [
  new TableCell({ width: { size: half, type: WidthType.DXA }, borders: noB, margins: { right: 200 }, children: [p(C.summary[1]), p(C.summary[2])] }),
  new TableCell({ width: { size: CW - half, type: WidthType.DXA }, borders: noB, verticalAlign: VerticalAlign.TOP, shading: { type: ShadingType.CLEAR, fill: 'FFFFFF' }, children: [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 40 }, children: [img('radar', 280, 249)] }), new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 0 }, children: [t('YEARS ACTIVE BY ARCHITECTURE DOMAIN', { font: MONO, size: 13, color: MUTE, characterSpacing: 20 })] })] })] })] });
const softCw = Math.floor(CW / 2);
const grid = L => { const softRows = []; for (let i = 0; i < L.length; i += 2) softRows.push(new TableRow({ cantSplit: true, children: [0, 1].map(k => { const s = L[i + k]; return new TableCell({ width: { size: k ? CW - softCw : softCw, type: WidthType.DXA }, borders: { ...noB, top: { style: BorderStyle.SINGLE, size: 6, color: 'D5DDD8' } }, margins: { top: 110, bottom: 110, left: 60, right: 180 }, children: s ? [new Paragraph({ spacing: { after: 40 }, children: [t(String(i + k + 1).padStart(2, '0') + '  ', { font: MONO, size: 15, color: LIME }), b(s[0], { color: TEAL })] }), new Paragraph({ spacing: { after: 0, line: 268 }, children: [t(s[1], { size: 19 })] })] : [new Paragraph({ children: [] })] }); }) }));
return new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: [softCw, CW - softCw], rows: softRows }); };
const softTable = grid(C.soft), howTable = grid(C.how);
const pull = (q, a) => new Paragraph({ spacing: { before: 160, after: 160, line: 320 }, indent: { left: 300, right: 300 }, border: { left: { style: BorderStyle.SINGLE, size: 18, color: LIME, space: 14 } }, children: [t('"' + q + '"', { font: SERIF, size: 26, color: INK }), t('   ' + a.toUpperCase(), { font: MONO, size: 13, color: MUTE, characterSpacing: 20 })] });
const progBlocks = C.programs.flatMap(([n, o, line], i) => { const [how, stats, trade] = C.detail[n]; const pr = C.programs[i][3]; return [
  new Paragraph({ spacing: { before: 240, after: 20 }, keepNext: true, children: [t(String(i + 1).padStart(2, '0') + '   ', { font: MONO, size: 15, color: LIME }), t(n, { font: SERIF, size: 28, color: INK }), t('   ' + o.toUpperCase(), { font: MONO, size: 13, color: MUTE, characterSpacing: 20 })] }),
  new Paragraph({ spacing: { after: 60, line: 276 }, keepNext: true, children: [b(line + ' '), t(how)] }),
  miniStats(stats, PAPER),
  new Paragraph({ spacing: { before: 70, after: 20, line: 268 }, keepNext: true, children: [b('Principle  ', { color: TEAL, size: 19 }), t(pr, { size: 19 })] }),
  new Paragraph({ spacing: { after: 60, line: 268 }, children: [b('Tradeoff  ', { color: TEAL, size: 19 }), t(trade, { size: 19 })] })]; });
const cv = [new Paragraph({ spacing: { after: 120 }, children: [img('cover', 672, 158)] }), ...contactLines(), statTable(C.stats), new Paragraph({ spacing: { after: 60 }, children: [] }), statTable(C.stats2),
  ...h1('Executive Summary', 'compass'), lede, sumTable,
  ...h1('How I Work', 'blueprint'), howTable,
  ...h1('What Colleagues Name', 'handshake'), softTable, pull(C.recs[0][0], C.recs[0][1]),
  ...h1('Professional Experience', 'layers'), new Paragraph({ spacing: { after: 60 }, children: [img('timeline', 672, 186)] }), ...C.roles.flatMap(r => role(r, true)),
  pull(C.recs[1][0], C.recs[1][1]),
  ...h1('Twelve Programs', 'flag'), p('Each program is written up in full at jessemyer.com/perspectives: situation, task, action, result, the tradeoffs and what each one cost.', { r: { color: MUTE, size: 19 } }), ...progBlocks,
  ...h1('Estimated Value Influenced', 'chart'), new Paragraph({ spacing: { after: 40 }, children: [img('impact', 672, 158)] }), p('Benchmark-derived estimates by employer, not audited figures. The Waste Management figure is the revenue of the line of business protected.', { r: { color: MUTE, size: 17 } }),
  ...h1('Core Competencies', 'graph'), ...skillsP(),
  ...h1('Certifications and Education', 'checklist'), ...C.certs.map(bullet), bullet(C.edu),
  ...h1('In Their Words', 'handshake'), ...C.recs.slice(2).map(([q, a]) => pull(q, a)),
  ...h1('Writing', 'book'), p('Eighteen essays and twelve program write-ups at jessemyer.com/perspectives.'), p(C.essays.join('   ·   '), { r: { size: 19, color: MUTE } }),
  ...h1('Beyond Work', 'camera'), p(C.additional), p(C.volunteer), p('Icons by Icons8.', { r: { size: 14, color: MUTE } })];
const mk = (children, label, title) => new Document({ creator: 'Jesse Myer', title, description: title, styles, numbering, fonts, sections: [sect(children, label)] });
Packer.toBuffer(mk(resume, 'Resume', 'Jesse Myer Resume')).then(x => fs.writeFileSync('JesseMyer_Resume_2026.docx', x));
Packer.toBuffer(mk(cv, 'Curriculum Vitae', 'Jesse Myer Curriculum Vitae')).then(x => fs.writeFileSync('JesseMyer_CV_2026.docx', x));
