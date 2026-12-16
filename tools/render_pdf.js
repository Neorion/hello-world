// Renders an HTML file to PDF with headless Chromium.
//
// Usage: node tools/render_pdf.js <input.html> <output.pdf> [--cover] [--footer "text"]
//
//   --cover        full-bleed page with no margins and no footer (used for the cover)
//   --footer text  text shown bottom-left on every page, with the page number bottom-right
//
// It also checks the page for content that is wider than its container (a table or
// code block running off the edge of the paper) and prints a warning for each one.

const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const args = process.argv.slice(2);
  const input = path.resolve(args[0]);
  const output = path.resolve(args[1]);
  const isCover = args.includes('--cover');
  const footerIdx = args.indexOf('--footer');
  const footerText = footerIdx >= 0 ? args[footerIdx + 1] : '';

  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + input, { waitUntil: 'load' });
  await page.emulateMedia({ media: 'print' });

  // Layout check: anything wider than the box it sits in will be cut off in print.
  const overflow = await page.evaluate(() => {
    const out = [];
    const body = document.body.getBoundingClientRect();
    document.querySelectorAll('table, pre, svg, img, .callout, h1, h2, h3').forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.right > body.right + 1 || el.scrollWidth > el.clientWidth + 1) {
        out.push(el.tagName + ': ' + (el.textContent || '').trim().slice(0, 60));
      }
    });
    return out;
  });
  overflow.forEach((o) => console.log('OVERFLOW ' + o));

  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const footer = `
    <div style="width:100%; font-family: Inter, sans-serif; font-size:7.5pt; color:#7a8594;
                padding:0 18mm; display:flex; justify-content:space-between;">
      <span>${esc(footerText)}</span>
      <span class="pageNumber"></span>
    </div>`;

  await page.pdf({
    path: output,
    format: 'A4',
    printBackground: true,
    outline: !isCover,          // PDF bookmarks from the headings
    tagged: true,               // accessible, selectable text
    displayHeaderFooter: !isCover,
    headerTemplate: '<span></span>',
    footerTemplate: footer,
    margin: isCover
      ? { top: '0', bottom: '0', left: '0', right: '0' }
      : { top: '20mm', bottom: '20mm', left: '18mm', right: '18mm' },
  });
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
