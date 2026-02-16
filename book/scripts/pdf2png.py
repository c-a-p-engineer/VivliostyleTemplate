#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import time
import subprocess
import shutil
from pathlib import Path

def format_duration(sec: float) -> str:
    """
    秒数（float）を「0h 0m 0s」形式の文字列に変換して返す
    """
    total_sec = int(sec)
    h = total_sec // 3600
    m = (total_sec % 3600) // 60
    s = total_sec % 60
    return f"{h}h {m}m {s}s"

def get_page_count(pdf_path: str) -> int:
    """
    pdfinfo コマンドを使ってPDFの総ページ数を取得する
    （poppler-utils が必要）
    """
    try:
        proc = subprocess.run(
            ['pdfinfo', pdf_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True
        )
    except subprocess.CalledProcessError as e:
        print(f"PDF情報取得に失敗しました: {e.stderr.strip()}", file=sys.stderr)
        sys.exit(1)

    for line in proc.stdout.splitlines():
        if line.startswith('Pages:'):
            return int(line.split()[1])
    print("ページ数情報が見つかりませんでした。pdfinfo の出力を確認してください。", file=sys.stderr)
    sys.exit(1)

def find_converter() -> str:
    """
    GraphicsMagick の gm を優先し、なければ ImageMagick の convert を探す。
    ・gm があれば 'gm' を返す
    ・次に convert があれば 'convert' を返す
    見つからなければ終了
    """
    if shutil.which('gm'):
        return 'gm'
    elif shutil.which('convert'):
        return 'convert'
    else:
        print("Error: GraphicsMagick の gm もしくは ImageMagick の convert が見つかりません。", file=sys.stderr)
        sys.exit(1)

def convert_page(converter: str, pdf_path: str, page_num: int, out_path: str, density: int = 150):
    """
    1ページをPNGに変換して保存する。
    converter が 'gm' の場合は
      gm convert -density <density> "<pdf_path>[<page_index>]" <out_path>
    converter が 'convert' の場合は
      convert -density <density> "<pdf_path>[<page_index>]" <out_path>
    を実行する。
    """
    page_index = page_num - 1  # PDFは0オリジン
    if converter == 'gm':
        cmd = [
            'gm', 'convert',
            '-density', str(density),
            f"{pdf_path}[{page_index}]",
            out_path
        ]
    else:  # 'convert'
        cmd = [
            'convert',
            '-density', str(density),
            f"{pdf_path}[{page_index}]",
            out_path
        ]

    try:
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as e:
        errmsg = e.stderr.decode().strip() if isinstance(e.stderr, bytes) else str(e.stderr)
        print(f"ページ {page_num} の変換に失敗しました: {errmsg}", file=sys.stderr)
        sys.exit(1)

def main():
    # 引数チェック
    if len(sys.argv) < 2:
        print("Usage: python3 pdf2png.py <PDFファイルパス>")
        sys.exit(1)

    input_pdf = Path(sys.argv[1])
    if not input_pdf.exists() or input_pdf.suffix.lower() != ".pdf":
        print(f"指定されたファイルが存在しないか、PDFではありません: {input_pdf}", file=sys.stderr)
        sys.exit(1)

    # ファイルサイズ取得（KB）
    file_size_bytes = input_pdf.stat().st_size
    file_size_kb = file_size_bytes / 1024

    # 出力ディレクトリ：PDFと同じ場所に「ファイル名（拡張子なし）」フォルダ
    base_name = input_pdf.stem
    output_dir = input_pdf.parent / base_name
    output_dir.mkdir(exist_ok=True)

    print("========================================")
    print(f"元PDFファイル  : {input_pdf}")
    print(f"ファイルサイズ  : {file_size_kb:.2f} KB")
    print(f"出力フォルダ    : {output_dir}")
    print("========================================\n")

    # pdfinfo からページ数を取得
    total_pages = get_page_count(str(input_pdf))
    print(f"総ページ数      : {total_pages} ページ\n")

    # 使えるコンバータを探す
    converter = find_converter()
    print(f"使用するコンバータ: {converter}\n")

    processed = 0
    total_time = 0.0
    pad_width = len(str(total_pages))

    for page_num in range(1, total_pages + 1):
        t0 = time.time()

        # 出力ファイル名: 例 0001.png, 0002.png ...
        filename = f"{page_num:0{pad_width}d}.png"
        out_path = str(output_dir / filename)

        # 変換実行
        convert_page(converter, str(input_pdf), page_num, out_path, density=150)

        t1 = time.time()
        render_time = t1 - t0
        total_time += render_time
        processed += 1

        # 平均処理時間とETAを計算
        avg_time = total_time / processed
        remain = total_pages - processed
        eta_sec = avg_time * remain
        eta_time = time.localtime(time.time() + eta_sec)

        percent = (processed / total_pages) * 100

        # 情報を出力
        print(f"ページ {processed}/{total_pages} を処理完了")
        print(f"  └ 処理時間       : {format_duration(render_time)} (約 {render_time:.2f} sec)")
        print(f"  └ 平均処理時間   : {format_duration(avg_time)} (約 {avg_time:.2f} sec)")
        print(f"  └ 進捗           : {percent:.1f}%")
        print(f"  └ 残りページ数   : {remain}")
        print(f"  └ ETA（終了予定） : {time.strftime('%Y-%m-%d %H:%M:%S', eta_time)}")
        print(f"  └ 出力ファイル    : {out_path}\n")

    print("========================================")
    print("すべてのページの変換が完了しました。")
    print(f"出力フォルダ: {output_dir}")
    print("========================================")

if __name__ == "__main__":
    main()
