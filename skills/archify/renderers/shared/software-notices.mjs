import fs from 'node:fs';

const files = ['NOTICE', 'LICENSE', 'LICENSE-MIT', 'THIRD_PARTY_NOTICES.md'];
const parts = [];
for (const name of files) {
  try {
    const text = fs.readFileSync(new URL(`../../${name}`, import.meta.url), 'utf8').trimEnd();
    if (text) parts.push(`${name}\n${text}`);
  } catch (error) {
    if (error?.code !== 'ENOENT') throw error;
  }
}
export const softwareNotices = parts.join('\n\n');
export const softwareNoticesHtml = `<script type="application/json" id="archify-software-notices">${JSON.stringify(softwareNotices).replace(/</g, '\\u003c')}</script>`;
