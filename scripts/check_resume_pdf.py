#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查简历 PDF 的页数、文本层与关键词覆盖。

依赖：pypdf
用法：
  python scripts/check_resume_pdf.py --pdf output/resume.pdf --keywords "Python,SQL,Agent"
  python scripts/check_resume_pdf.py --pdf output/resume.pdf --jd jd.txt --out output/ats_report.md
"""
import argparse
import re
import sys
from pathlib import Path


def extract_keywords_from_jd(text: str, limit: int = 40):
    # ASCII 技术词 + 中文词块，去重保序
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9+#./-]{1,}|[\u4e00-\u9fff]{2,6}", text)
    stop = {
        "the", "and", "for", "with", "you", "are", "our", "will", "that", "this",
        "岗位", "要求", "负责", "优先", "熟悉", "具备", "能力", "工作", "我们",
    }
    seen, out = set(), []
    for t in tokens:
        low = t.lower()
        if low in stop or low in seen:
            continue
        seen.add(low)
        out.append(t)
        if len(out) >= limit:
            break
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="检查简历 PDF 的页数、文本层与关键词覆盖")
    ap.add_argument("--pdf", required=True, help="PDF 文件路径")
    ap.add_argument("--keywords", default="", help="逗号分隔的关键词，例如 Python,SQL,Agent")
    ap.add_argument("--jd", default="", help="可选：JD 文本文件路径，自动抽取关键词")
    ap.add_argument("--out", default="", help="可选：输出 Markdown 报告路径")
    args = ap.parse_args()

    try:
        from pypdf import PdfReader
    except ImportError:
        print("缺少依赖 pypdf。请先运行: pip install -r requirements.txt", file=sys.stderr)
        return 2

    pdf_path = Path(args.pdf).expanduser().resolve()
    if not pdf_path.is_file():
        print(f"[error] 找不到 PDF: {pdf_path}", file=sys.stderr)
        return 2

    reader = PdfReader(str(pdf_path))
    page_count = len(reader.pages)
    text_parts = []
    for page in reader.pages:
        try:
            text_parts.append(page.extract_text() or "")
        except Exception:
            text_parts.append("")
    text = "\n".join(text_parts)
    clean = re.sub(r"\s+", " ", text).strip()

    keywords = []
    if args.keywords.strip():
        keywords.extend([k.strip() for k in args.keywords.split(",") if k.strip()])
    if args.jd:
        jd_path = Path(args.jd).expanduser().resolve()
        if jd_path.is_file():
            keywords.extend(extract_keywords_from_jd(jd_path.read_text(encoding="utf-8", errors="ignore")))
        else:
            print(f"[warn] 找不到 JD 文件: {jd_path}", file=sys.stderr)
    # 去重保序
    seen, merged = set(), []
    for k in keywords:
        low = k.lower()
        if low not in seen:
            seen.add(low)
            merged.append(k)
    keywords = merged

    lower_text = clean.lower()
    matched = [k for k in keywords if k.lower() in lower_text]
    missing = [k for k in keywords if k.lower() not in lower_text]

    phone_found = bool(re.search(r"(?:1[3-9]\d{9}|\d{3,4}-\d{7,8})", text))
    email_found = "@" in text
    has_replacement = "\ufffd" in text

    lines = []
    lines.append("# ATS 检查报告")
    lines.append("")
    lines.append(f"- 文件：`{pdf_path.name}`")
    lines.append(f"- 页数：**{page_count}**" + ("（校招默认应为一页）" if page_count != 1 else "（符合一页要求）"))
    lines.append(f"- 可提取文本长度：**{len(clean)}** 字符" + ("" if len(clean) >= 100 else "（文本层可能异常）"))
    lines.append(f"- 含替换字符（乱码迹象）：**{'是' if has_replacement else '否'}**")
    lines.append(f"- 联系方式线索：电话 `{'有' if phone_found else '未检出'}`；邮箱 `{'有' if email_found else '未检出'}`")
    if keywords:
        cov = len(matched) / len(keywords) * 100 if keywords else 0
        lines.append(f"- 关键词覆盖：**{len(matched)}/{len(keywords)}（{cov:.0f}%）**")
        lines.append("")
        lines.append("## 已覆盖关键词")
        lines.append(", ".join(matched) if matched else "（无）")
        lines.append("")
        lines.append("## 未覆盖关键词")
        lines.append(", ".join(missing) if missing else "（无）")
    else:
        lines.append("- 关键词覆盖：未提供 `--keywords` 或 `--jd`")

    report = "\n".join(lines) + "\n"
    print(report)
    if args.out:
        out = Path(args.out).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report, encoding="utf-8")
        print(f"报告已保存: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())