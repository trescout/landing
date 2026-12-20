import assert from 'node:assert/strict';
import { readdir, readFile } from 'node:fs/promises';
import { join, relative } from 'node:path';
import test from 'node:test';

const root = new URL('..', import.meta.url);
const reportSources = [
  '/_vercel/insights/script.js',
  '/_vercel/speed-insights/script.js',
  '/assets/provider-consent.js',
  '/assets/telemetry.js',
];

async function walk(directory) {
  const entries = await readdir(directory, { withFileTypes: true });
  const files = [];
  for (const entry of entries) {
    if (entry.name === '.git' || entry.name === 'node_modules') continue;
    const path = join(directory, entry.name);
    if (entry.isDirectory()) files.push(...await walk(path));
    else if (entry.isFile() && entry.name === 'index.html') files.push(path);
  }
  return files;
}

test('report detail pages have one canonical analytics/runtime block', async () => {
  const rootPath = decodeURIComponent(root.pathname);
  const files = await walk(rootPath);
  const reportFiles = [];

  for (const path of files) {
    const text = await readFile(path, 'utf8');
    if (!path.includes('/reports/') ||
        (!text.includes('class="signup-cta"') && !text.includes('data-page-type="report"'))) {
      continue;
    }
    reportFiles.push([path, text]);
  }

  // Rapor üretimi private app arşivine taşındığında public landing'de detail
  // sayfası bulunmaması beklenen ve güvenli durumdur.
  if (reportFiles.length === 0) return;
  for (const [path, text] of reportFiles) {
    const relativePath = relative(rootPath, path);
    for (const source of reportSources) {
      assert.equal(text.split(source).length - 1, 1, `${relativePath}: expected exactly one ${source}`);
    }
    assert.doesNotMatch(
      text,
      /<script\b(?=[^>]*\bsrc=["']\/_vercel\/(?:insights|speed-insights)\/script\.js["'])(?![^>]*\bdata-consent-src=)/i,
      `${relativePath}: provider script must not execute before consent`,
    );
    assert.match(text, /data-consent-src="\/_vercel\/insights\/script\.js"/);
    assert.match(text, /data-consent-src="\/_vercel\/speed-insights\/script\.js"/);
    const positions = reportSources.map(source => text.indexOf(source));
    assert.deepEqual(
      positions,
      [...positions].sort((a, b) => a - b),
      `${relativePath}: expected Insights, Speed Insights, telemetry order`,
    );
    assert.doesNotMatch(text, /KVKK uyumlu|GDPR compliant|GDPR uyumludur|SOC 2 uyumlu/i);
    // Tek soru kutusu (TR: app publish-report.ts, diğer diller: build-reports-en.js) iki üreticide
    // aynı yapıda kalsın; davranışı report.js taşır.
    if (text.includes('class="rep-feedback"')) {
      assert.equal(text.split('/assets/report.js').length - 1, 1, `${relativePath}: soru kutusu var ama report.js yok ya da birden çok`);
      assert.equal((text.match(/class="rep-feedback-btn" data-cevap="(evet|hayir)"/g) || []).length, 2, `${relativePath}: evet/hayir düğmeleri eksik`);
      assert.match(text, /class="rep-feedback-tesekkur" hidden>/, `${relativePath}: teşekkür satırı gizli başlamalı`);
    }
  }
});
