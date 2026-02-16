# 技術本テンプレート

概要

## 前提条件

- Dockerがインストールされている
- VSCodeがインストールされている
- Remote-Containers 拡張機能がVSCodeにインストールされている

## セットアップ

1. リポジトリをクローン

```
git clone [your-repository-url]
```

2. VSCodeでプロジェクトを開く

3. 左下の「Reopen in Container」をクリック

## 使用方法

### Vivliostyle の更新と PDF 出力

`book/` で依存関係を更新してからビルドします。

```bash
cd book
npm install
npm run build
```

通常出力（裁ち落としなし）: `book/book.pdf`

印刷用出力（print crop marks あり）:

```bash
cd book
npm run press-ready
```

出力先: `book/print.pdf`

### 新規プロジェクト作成

```bash
npm create book new-book
cd new-book
```

### ビルド
`package.json` を書き換え

```package.json
  "scripts": {
    "build": "vivliostyle build -o book.pdf",
    "preview": "vivliostyle preview",
    "press-ready": "vivliostyle build --press-ready --crop-marks -o print.pdf",
    // 対象のディレクトリは要修正
    "build:sass": "sass themes/theme-techbook:themes/theme-techbook --no-source-map ",
    "watch:sass": "sass themes/theme-techbook:themes/theme-techbook --no-source-map --watch"
  },
```

PDFビルド
```bash
vivliostyle build
```

### ファイルの追加

新たにマークダウンファイルを追加する場合
1. `book/vivliostyle.config.js` を開きます
2. `entry` に

### テーマの作成

```bash
npm create vivliostyle-theme <your-theme-name>
```

テーマのscssをビルド
```bash
npm build:sass
```

テーマのscssを監視
```bash
npm run watch:scss
```

### 目次の自動生成
目次の自動生成

```bash
node scripts/head2toc.js
```

### 表紙をつける
`./scripts/cover.png` を PDF の表紙に設定する。

```bash
node ./scripts/cover.js
```

`book.pdf` 以外に適用する場合:

```bash
node ./scripts/cover.js print.pdf
```

# 一括ビルド

```bash
node ./scripts/head2toc.js && npm run build:sass && vivliostyle build && node ./scripts/cover.js
```

## 文体・語彙の統一チェック（textlint）

`guideline/style_guide.md` に基づく自動校正を textlint で実行できます。

* 前提: Node.js 20 以上（CI も Node 20 を使用）
* 実行ディレクトリ: `book/`

### 推奨コマンド

```bash
cd book
npm run lint:text
```

### 自動修正付きで実行したい場合（推奨）

`manuscripts/**/*.md` に対して textlint の自動修正を適用します。

```bash
cd book
npm run lint:text:fix
```

`package.json` の想定スクリプト定義：

```json
{
  "scripts": {
    "lint:text": "npx --yes -p textlint -p textlint-rule-preset-ja-technical-writing -p textlint-rule-prh textlint -c .textlintrc.json 'manuscripts/**/*.md'",
    "lint:text:fix": "npx --yes -p textlint -p textlint-rule-preset-ja-technical-writing -p textlint-rule-prh textlint --fix -c .textlintrc.json 'manuscripts/**/*.md'"
  }
}
```

### 直接 `npx` を使う場合

```bash
cd book
npx --yes \
  -p textlint \
  -p textlint-rule-preset-ja-technical-writing \
  -p textlint-rule-prh \
  textlint -c .textlintrc.json 'manuscripts/**/*.md'
```

自動修正付き:

```bash
cd book
npx --yes \
  -p textlint \
  -p textlint-rule-preset-ja-technical-writing \
  -p textlint-rule-prh \
  textlint --fix -c .textlintrc.json 'manuscripts/**/*.md'
```

### 設定ファイル

* `book/.textlintrc.json`（ルール定義: です・ます調、句読点、文長 80 文字など）
* `book/prh-rules.yml`（プロジェクト語彙: 「出来る→できる」「ChatGPT」表記、単位前スペース 等）
* `book/.textlintignore`（画像/テーマ/生成物を除外）

### CI 連携

* GitHub Actions `build-book.yml` で textlint を実行します（ビルド継続のため警告は許容）。
* より厳格にする場合は、該当ステップの `continue-on-error: true` を削除してください。

## 記法
[VFM: Vivliostyle Flavored Markdown](https://vivliostyle.github.io/vfm/#/ja/vfm)

## その他

- カスタマイズが必要な場合は、`.devcontainer/devcontainer.json` または `.devcontainer/Dockerfile` を編集してください。
- [Mermaid Live エディター](https://mermaid.live/)
