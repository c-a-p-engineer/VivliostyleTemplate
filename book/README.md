# 技術書テンプレート

> created by [create-book](https://github.com/vivliostyle/create-book).

この原稿は「AIと遊びながら本気で開発する」ことをテーマに、VSCode＋DevContainerを舞台にCodexとClineを自在に操るための実践ガイドです。ローカルでもクラウドでも安全にAIを暴れさせる環境づくりから、プロンプト設計、タスク自動化、リスク対策までをストーリー仕立てで紹介します。

## Build

```bash
npm install
npm run build
```

通常の PDF は `book.pdf` に出力されます。

印刷用（crop marks あり）は次で出力できます。

```bash
npm run press-ready
```

出力先: `print.pdf`

## References

- VFM <https://vivliostyle.github.io/vfm/#/vfm>
- Vivliostyle CLI <https://github.com/vivliostyle/vivliostyle-cli#readme>
- Vivliostyle Themes <https://github.com/vivliostyle/themes#readme>
- Awesome Vivliostyle <https://github.com/vivliostyle/awesome-vivliostyle#readme>
- Vivliostyle (GitHub) <https://github.com/vivliostyle>
- Vivliostyle <https://vivliostyle.org>

## ライセンス

<a rel="license" href="http://creativecommons.org/licenses/by-sa/4.0/"><img alt="クリエイティブ・コモンズ・ライセンス" style="border-width:0" src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" /></a><br />この 作品 は <a rel="license" href="http://creativecommons.org/licenses/by-sa/4.0/">クリエイティブ・コモンズ 表示 - 継承 4.0 国際 ライセンス</a>の下に提供されています。

## 編集ガイド（簡易）

本リポジトリの原稿・画像・目次を編集する際の簡易ガイドです。迷ったらここに揃える方針でお願いします。

- 文体・トーン
  - 全体を「です・ます調」に統一。
  - フレンドリーだが断定を避け、検証・根拠を重視。
  - 誇張語（誰でも／必ず／100%）は根拠なしで用いない。

- 見出し・構成
  - 1ファイル=1章。`#` は章タイトル、`##` は節、`###` は小節。
  - 1セクション1メッセージ（要点が1つになるように整理）。
  - 箇条書きは4〜6項目を目安。長い場合は小見出しに分割。

- 表記・記号
  - 英数字は半角、全角と半角の混在を避ける。
  - 固有名詞・製品名は公式表記に合わせる（例: ChatGPT, Gemini）。
  - コマンド・ファイル・コード識別子はバッククォートで囲む（例: `book/manuscripts/01.md`）。

- 画像の扱い
  - 画像は `book/manuscripts/images/` 配下に配置し、章ごとにサブフォルダを用意。
  - 原稿には一旦「TODO：画像の意図／構図」を本文中に残し、入稿時に差し替え。
  - 表記例：`![タイトル](./images/04/eyecatch.png){width=40%}`（代替テキスト必須）。

- 出典・引用
  - 本文中に（出典: 著者, 年, タイトル, URL）形式で即記載。脚注ではなく“その場で”明記。
  - 可能な限り一次情報（論文・公式Docs）を採用し、更新年・対象地域を本文に明示。
  - 事実不確実な場合は「要検証」や「不明」と明記して早期にTODO化。

- 目次（`book/manuscripts/toc.md`）
  - 章の追加・名称変更を行った場合は目次も同時に更新。
  - アンカーは見出しテキストに依存するため、見出し変更時はリンク確認を実施。

- ファイル命名・パス
  - 章本文：`book/manuscripts/01.md` のように2桁連番。
  - 画像：`book/manuscripts/images/01/` のように章番号で整理。

- 用語の基本方針（例）
  - LLM（大規模言語モデル）／プロンプト／ハルシネーション（幻覚）など、初出はカッコで補足。
  - 技術名は原語併記を推奨（例：自己反省（self-reflection））。

上記は実運用の中で随時アップデートします。修正提案はPRまたは `issue.md` へ追記してください。
