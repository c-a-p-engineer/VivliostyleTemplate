const fs = require('fs').promises;
const path = require('path');

// Vivliostyle 設定からエントリ情報を取得
const configPath = path.join(__dirname, '../vivliostyle.config.js');
const { entryContext, entry } = require(configPath);

// 除外するファイル名
const skipFiles = new Set(['cover.md', 'toc.md', 'colophon.md']);

// タイトル生成用: 文字列を正規化し、記号を削除
// 濁音・半濁音を保持しつつ、文字はNFC正規化（合成文字）
const punctuationRegex = /[^\p{L}\p{N}\s-]/gu;
function transformTitleForURL(title) {
  return title
    .normalize('NFC')               // 文字を合成後の正規化で統一
    .replace(punctuationRegex, '')  // 記号・特殊文字を削除
    .trim()                         // 前後の空白除去
    .toLowerCase()                  // 小文字化
    .replace(/\s+/g, '-');         // 空白をハイフンに置換
}

// Markdown ファイルから h1/h2 見出しを抽出して TOC アイテムを生成
async function extractHeadingsFromFile(filePath) {
  try {
    const data = await fs.readFile(filePath, 'utf-8');
    // コードブロックを除去
    const text = data.replace(/```[\s\S]*?```/gm, '');
    const lines = text.split(/\r?\n/);
    const fileName = path.basename(filePath, '.md');
    const tocItems = [];

    for (const line of lines) {
      const match = /^(#{1,2})\s+(.*)/.exec(line);
      if (!match) continue;
      const level = match[1].length;
      const title = match[2].trim();

      const link = level === 1
        ? `${fileName}.html`
        : `${fileName}.html#${transformTitleForURL(title)}`;

      const indent = '    '.repeat(level - 1);
      tocItems.push(`${indent}1.  [${title}](${link})`);
    }

    return tocItems;
  } catch (err) {
    console.error(`Error reading ${filePath}:`, err);
    return [];
  }
}

// TOC を生成して toc.md に書き出す
async function buildTOC() {
  const nav = [
    '<nav id="toc" role="doc-toc">',
    '',
    '## 目次',
    ''
  ];

  for (const file of entry) {
    if (skipFiles.has(file)) continue;
    const fullPath = path.join(__dirname, '..', entryContext, file);
    const items = await extractHeadingsFromFile(fullPath);
    nav.push(...items);
  }

  nav.push('', '</nav>');
  const tocPath = path.join(__dirname, '..', entryContext, 'toc.md');
  await fs.writeFile(tocPath, nav.join('\n'));
}

// メイン実行
(async () => {
  try {
    await buildTOC();
    console.log('toc.md has been updated.');
  } catch (err) {
    console.error('Failed to build TOC:', err);
    process.exit(1);
  }
})();
