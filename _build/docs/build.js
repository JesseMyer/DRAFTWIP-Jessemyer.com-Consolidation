const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType, BorderStyle, ShadingType, LevelFormat, HeadingLevel, TabStopType, ExternalHyperlink, Footer, PageNumber } = require('docx');
const { C } = require('./content.js');
const INK = '14201C', TEAL = '0F6B5C', MUTE = '4A5A55', LIME = 'A8C93A', PAPER = 'F3F6F1';
const SERIF = 'Georgia', SANS = 'Arial';
const W = 12240, H = 15840, M = 1080, CW = W - 2 * M;
const numbering = { config: [{ reference: 'b', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 220 } } } }] }] };
const styles = { default: { document: { run: { font: SANS, size: 22, color: INK } },
  heading1: { run: { font: SERIF, size: 30, color: TEAL }, paragraph: { spacing: { before: 300, after: 100 }, keepNext: true } },
  heading2: { run: { font: SANS, size: 23, bold: true, color: INK }, paragraph: { spacing: { before: 200, after: 30 }, keepNext: true } },
  heading3: { run: { font: SANS, size: 21, bold: true, color: TEAL }, paragraph: { spacing: { before: 140, after: 40 }, keepNext: true } } } };
const t = (text, o = {}) => new TextRun({ text, ...o });
const p = (text, o = {}) => new Paragraph({ spacing: { after: 110, line: 276 }, ...o.p, children: Array.isArray(text) ? text : [t(text, o.r)] });
const h1 = text => new Paragraph({ heading: HeadingLevel.HEADING_1, border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: LIME, space: 3 } }, children: [t(text)] });
const bullet = text => new Paragraph({ numbering: { reference: 'b', level: 0 }, spacing: { after: 70, line: 268 }, children: [t(text)] });
const link = (text, url) => new ExternalHyperlink({ link: url, children: [t(text, { color: TEAL })] });
function header(cv) {
  const out = [
    new Paragraph({ spacing: { after: 0 }, children: [t(C.name, { font: SERIF, size: cv ? 64 : 56, color: INK })] }),
    new Paragraph({ spacing: { after: 60 }, children: [t(C.tagline, { font: SERIF, size: 26, italics: true, color: TEAL })] }),
    new Paragraph({ spacing: { after: 60 }, children: [t(C.headline, { bold: true, size: 21 })] }),
    new Paragraph({ spacing: { after: 40 }, children: [t(C.contact[0] + '  |  ' + C.contact[1], { size: 20, color: MUTE })] }),
    new Paragraph({ spacing: { after: 60 }, children: [link('jessemyer.com', 'https://jessemyer.com'), t('  |  ', { color: MUTE }), link('linkedin.com/in/jessemyer', 'https://www.linkedin.com/in/jessemyer')] }),
    new Paragraph({ spacing: { after: 60 }, children: [t(C.creds, { size: 19, color: MUTE })] }),
    new Paragraph({ spacing: { after: 80 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: TEAL, space: 6 } }, children: [t(C.open, { size: 20, bold: true, color: TEAL })] }) ];
  return out;
}
function statTable(rows) {
  const n = rows.length, cw = Math.floor(CW / n), widths = rows.map((_, i) => i === n - 1 ? CW - cw * (n - 1) : cw);
  const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
  return new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: widths, rows: [new TableRow({ children: rows.map(([v, l], i) => new TableCell({ width: { size: widths[i], type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: PAPER }, margins: { top: 120, bottom: 120, left: 120, right: 80 }, borders: { top: { style: BorderStyle.SINGLE, size: 12, color: TEAL }, bottom: none, left: none, right: none },
    children: [new Paragraph({ spacing: { after: 20 }, children: [t(v, { font: SERIF, size: 40, color: TEAL })] }), new Paragraph({ spacing: { after: 0 }, children: [t(l, { size: 16, color: MUTE })] })] })) })] });
}
function role(r, cv) {
  const out = [new Paragraph({ heading: HeadingLevel.HEADING_2, tabStops: [{ type: TabStopType.RIGHT, position: CW }], children: [t(r.org), t('\t' + r.dates, { bold: false, size: 20, color: MUTE })] }),
    new Paragraph({ spacing: { after: 70 }, keepNext: true, children: [t(r.title, { italics: true, color: TEAL }), t('  |  ' + r.place, { color: MUTE, size: 20 })] })];
  if (r.intro) out.push(p(r.intro));
  if (r.groups) for (const g of r.groups) { out.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: [t(g.h)] })); g.b.forEach(b => out.push(bullet(b))); }
  if (r.b) r.b.forEach(b => out.push(bullet(b)));
  return out;
}
const footer = label => new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [t(`Jesse Myer  ·  ${label}  ·  jessemyer.com  ·  page `, { size: 16, color: MUTE }), new TextRun({ children: [PageNumber.CURRENT], size: 16, color: MUTE })] })] });
const sect = (children, label) => ({ properties: { page: { size: { width: W, height: H }, margin: { top: M, bottom: M, left: M, right: M } } }, footers: { default: footer(label) }, children });
// ---------- resume (ATS: single column, no tables, standard headings)
const resume = [...header(false), h1('Professional Summary'), p(C.summary[0]), p(C.summary[1]),
  h1('Professional Experience'), ...C.roles.flatMap(r => role(r, false)),
  h1('Core Skills'), ...C.skills.map(([k, v]) => p([t(k + ': ', { bold: true }), t(v)])),
  h1('Certifications, Education and Additional'), p(C.certs.map(c => c.replace(/ \(.*\)$/, '')).join('  ·  ')), p(C.edu),
  p('Writing: eighteen essays and twelve program write-ups at jessemyer.com/perspectives. Also co-owner of MyersMiles (motorsports and travel media), COMSCC and SCDA competitor, student pilot.')];
// ---------- CV
const cv = [...header(true), new Paragraph({ spacing: { after: 120 }, children: [] }), statTable(C.stats), new Paragraph({ spacing: { after: 60 }, children: [] }), statTable(C.stats2),
  h1('Executive Summary'), ...C.summary.map(s => p(s)),
  h1('How I Work'), ...C.how.map(([k, v]) => p([t(k + '. ', { bold: true, color: TEAL }), t(v)])),
  h1('Professional Experience'), ...C.roles.flatMap(r => role(r, true)),
  h1('Twelve Programs'), p('Each program is written up in full at jessemyer.com/perspectives: situation, task, action, result, the tradeoffs and what each one cost.', { r: { color: MUTE, size: 20 } }),
  ...C.programs.flatMap(([n, o, line, pr]) => [new Paragraph({ heading: HeadingLevel.HEADING_3, children: [t(n), t('  ·  ' + o, { bold: false, color: MUTE })] }), new Paragraph({ spacing: { after: 90, line: 268 }, children: [t(line + ' '), t('Principle: ', { bold: true, size: 20 }), t(pr, { italics: true, size: 20 })] })]),
  h1('Core Competencies'), ...C.skills.map(([k, v]) => p([t(k + ': ', { bold: true }), t(v)])),
  h1('Certifications and Education'), ...C.certs.map(bullet), bullet('Associate of Science, Microcomputing Technology, Columbus State (2000 to 2003)'),
  h1('In Their Words'), ...C.recs.map(([q, a]) => new Paragraph({ spacing: { after: 130, line: 276 }, indent: { left: 240 }, border: { left: { style: BorderStyle.SINGLE, size: 14, color: LIME, space: 10 } }, children: [t('"' + q + '"', { italics: true }), t('  ' + a, { color: MUTE, size: 19 })] })),
  h1('Writing and Beyond Work'), p('Eighteen essays and twelve program write-ups at jessemyer.com/perspectives. ' + C.additional), p(C.resilience)];
const mk = (children, label, title) => new Document({ creator: 'Jesse Myer', title, description: title, styles, numbering, sections: [sect(children, label)] });
Packer.toBuffer(mk(resume, 'Resume', 'Jesse Myer Resume')).then(b => fs.writeFileSync('JesseMyer_Resume_2026.docx', b));
Packer.toBuffer(mk(cv, 'Curriculum Vitae', 'Jesse Myer Curriculum Vitae')).then(b => fs.writeFileSync('JesseMyer_CV_2026.docx', b));
