#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF文字列検索プログラム

PDFファイルから特定の文字列があるかどうか判定するプログラム
検出対象の文字列は一行ごとのテキストファイルで渡される
"""

import sys
import argparse
from pathlib import Path
from typing import List, Dict
import pdfplumber


def read_search_strings(filepath: str) -> List[str]:
    """
    テキストファイルから検索文字列を読み込む（一行ごと）
    
    Args:
        filepath: 検索文字列が記載されたテキストファイルのパス
        
    Returns:
        検索文字列のリスト
    """
    search_strings = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                stripped_line = line.strip()
                if stripped_line:  # 空行は無視
                    search_strings.append(stripped_line)
    except FileNotFoundError:
        print(f"エラー: ファイル '{filepath}' が見つかりません", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"エラー: ファイル読み込み中にエラーが発生しました: {e}", file=sys.stderr)
        sys.exit(1)
    
    return search_strings


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    PDFファイルからテキストを抽出する
    
    Args:
        pdf_path: PDFファイルのパス
        
    Returns:
        抽出されたテキスト
    """
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
            return text
    except FileNotFoundError:
        print(f"エラー: PDFファイル '{pdf_path}' が見つかりません", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"エラー: PDF読み込み中にエラーが発生しました: {e}", file=sys.stderr)
        sys.exit(1)


def search_strings_in_pdf(pdf_path: str, search_strings: List[str]) -> Dict[str, bool]:
    """
    PDFファイル内で文字列を検索する
    
    Args:
        pdf_path: PDFファイルのパス
        search_strings: 検索する文字列のリスト
        
    Returns:
        検索文字列をキー、検出結果（True/False）を値とする辞書
    """
    pdf_text = extract_text_from_pdf(pdf_path)
    results = {}
    
    for search_str in search_strings:
        results[search_str] = search_str in pdf_text
    
    return results


def print_results(results: Dict[str, bool], verbose: bool = False):
    """
    検索結果を出力する
    
    Args:
        results: 検索結果の辞書
        verbose: 詳細出力モード
    """
    print("=" * 60)
    print("検索結果")
    print("=" * 60)
    
    found_count = sum(1 for found in results.values() if found)
    total_count = len(results)
    
    for search_str, found in results.items():
        status = "○ 検出" if found else "× 未検出"
        print(f"{status}: {search_str}")
    
    print("=" * 60)
    print(f"検出: {found_count}/{total_count} 件")
    print("=" * 60)


def main():
    """メイン関数"""
    parser = argparse.ArgumentParser(
        description='PDFファイルから特定の文字列があるかどうか判定するプログラム',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
  %(prog)s input.pdf search_strings.txt
  %(prog)s document.pdf keywords.txt -v
        """
    )
    
    parser.add_argument(
        'pdf_file',
        help='検索対象のPDFファイルのパス'
    )
    
    parser.add_argument(
        'search_file',
        help='検索文字列が記載されたテキストファイルのパス（一行ごと）'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='詳細な出力を表示'
    )
    
    args = parser.parse_args()
    
    # ファイルの存在確認
    if not Path(args.pdf_file).exists():
        print(f"エラー: PDFファイル '{args.pdf_file}' が見つかりません", file=sys.stderr)
        sys.exit(1)
    
    if not Path(args.search_file).exists():
        print(f"エラー: 検索文字列ファイル '{args.search_file}' が見つかりません", file=sys.stderr)
        sys.exit(1)
    
    # 検索文字列の読み込み
    search_strings = read_search_strings(args.search_file)
    
    if not search_strings:
        print("警告: 検索文字列が見つかりませんでした", file=sys.stderr)
        sys.exit(0)
    
    if args.verbose:
        print(f"PDFファイル: {args.pdf_file}")
        print(f"検索文字列ファイル: {args.search_file}")
        print(f"検索文字列数: {len(search_strings)}")
        print()
    
    # PDF内の文字列を検索
    results = search_strings_in_pdf(args.pdf_file, search_strings)
    
    # 結果を出力
    print_results(results, args.verbose)


if __name__ == "__main__":
    main()
