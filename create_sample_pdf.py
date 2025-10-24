#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
サンプルPDFファイルを生成するスクリプト
"""

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont

def create_sample_pdf(filename):
    """サンプルPDFを生成"""
    # 日本語フォントを登録
    pdfmetrics.registerFont(UnicodeCIDFont('HeiseiMin-W3'))
    
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    # フォントを設定
    c.setFont('HeiseiMin-W3', 12)
    
    # タイトル
    c.setFont('HeiseiMin-W3', 16)
    c.drawString(100, height - 100, "サンプルPDFドキュメント")
    
    # 本文
    c.setFont('HeiseiMin-W3', 12)
    y = height - 150
    
    texts = [
        "これはテストPDFファイルです。",
        "Pythonプログラミング言語について",
        "PDFファイルの検索機能をテストします。",
        "",
        "このドキュメントには様々な文字列が含まれています。",
        "検索機能が正しく動作することを確認してください。",
    ]
    
    for text in texts:
        c.drawString(100, y, text)
        y -= 30
    
    c.save()
    print(f"サンプルPDFファイル '{filename}' を生成しました。")

if __name__ == "__main__":
    create_sample_pdf("examples/sample.pdf")
