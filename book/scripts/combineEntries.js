const fs = require('fs');
const path = require('path');

// 設定ファイルのパス
const configPath = path.join(__dirname, '../vivliostyle.config.js');
// 出力ファイル
const outputFile = path.join(__dirname, '../manuscripts/combined.md');

(async () => {
  try {
    // vivliostyle.config.jsを読み込む
    const configContent = fs.readFileSync(configPath, 'utf-8');
    const module = {};
    eval(configContent); // `module.exports` に設定がロードされる
    const config = module.exports;

    // 必要な値を取得
    const entryContext = config.entryContext || './';
    const entries = config.entry || [];

    // ファイルを結合
    let combinedContent = '';
    for (const entry of entries) {
      const filePath = path.join(__dirname, '../', entryContext, entry);
      if (fs.existsSync(filePath)) {
        const content = fs.readFileSync(filePath, 'utf-8');
        combinedContent += `\n\n<!-- ${entry} -->\n\n`; // ファイル名をコメントとして挿入
        combinedContent += content;
      } else {
        console.warn(`Warning: File not found - ${entry}`);
      }
    }

    // 結合結果を出力
    fs.writeFileSync(outputFile, combinedContent, 'utf-8');
    console.log(`All entries have been combined into ${outputFile}`);
  } catch (error) {
    console.error('Error:', error);
  }
})();
