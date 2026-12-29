#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把简历内容 JSON 渲染为一页 Word。

依赖：python-docx
用法：
  python scripts/build_resume_docx.py --json examples/resume.example.json --out output/resume.docx

JSON 结构：
{
  "name": "姓名",
  "contact": "电话：... ｜ 邮箱：...",
  "intent": "求职意向：...",
  "sections": [
    {
      "title": "项目经历",
      "side_qr": {"image": "output/portfolio_qr.png", "caption": "作品集", "width_cm": 1.9},
      "items": [
        {"type": "text",    "text": "...", "bold": false, "size": 9.5},
        {"type": "heading", "text": "【项目名】 ｜ 角度标签"},
        {"type": "bullet",  "text": "..."}
      ]
    }
  ]
}
"""
import argparse
import json
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("缺少依赖 python-docx。请先运行: pip install -r requirements.txt", file=sys.stderr)
    raise SystemExit(2)


def set_font(run, size, bold=False, color=None):
    run.font.name = "微软雅黑"
    run.font.size = Pt(size)
    run.font.bold = bold
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = rPr.makeelement(qn("w:rFonts"), {})
        rPr.append(rFonts)
    rFonts.set(qn("w:eastAsia"), "微软雅黑")


def add_para(container, align=None, before=None, after=None, line=None):
    p = container.add_paragraph()
    pf = p.paragraph_format
    if align is not None:
        p.alignment = align
    if before is not None:
        pf.space_before = Pt(before)
    if after is not None:
        pf.space_after = Pt(after)
    if line is not None:
        pf.line_spacing = line
    return p


def add_text(p, text, size, bold=False, color=None):
    r = p.add_run(text)
    set_font(r, size, bold, color)
    return r


def bottom_border(para, color="404040", sz="6"):
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    el = OxmlElement("w:bottom")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), sz)
    el.set(qn("w:space"), "2")
    el.set(qn("w:color"), color)
    pBdr.append(el)
    pPr.append(pBdr)


def remove_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "nil")
        borders.append(el)
    tblPr.append(borders)


def clear_cell(cell):
    for p in list(cell.paragraphs):
        p._element.getparent().remove(p._element)


def resolve_image(path_str, base_dir):
    p = Path(path_str).expanduser()
    candidates = [p] if p.is_absolute() else [base_dir / p, Path.cwd() / p]
    for c in candidates:
        if c.is_file():
            return c.resolve()
    return None


def render_items(container, items):
    for item in items:
        itype = item.get("type", "text")
        text = item.get("text", "")
        size = item.get("size", 9.5)
        bold = item.get("bold", False)
        if itype == "heading":
            p = add_para(container, after=1, line=1.15)
            add_text(p, text, size if size else 9.5, bold=True)
        elif itype == "bullet":
            p = add_para(container, after=1, line=1.15)
            add_text(p, "•  ", 9.5, bold=True)
            add_text(p, text, size, bold)
        else:
            p = add_para(container, after=1, line=1.15)
            add_text(p, text, size, bold)


def render_side_qr_table(doc, items, qr_path, qr_cfg):
    table = doc.add_table(rows=1, cols=2)
    table.autofit = False
    try:
        table.allow_autofit = False
    except Exception:
        pass
    remove_table_borders(table)
    left, right = table.rows[0].cells
    left.width = Cm(15.2)
    right.width = Cm(2.8)
    table.columns[0].width = Cm(15.2)
    table.columns[1].width = Cm(2.8)

    clear_cell(left)
    render_items(left, items)

    clear_cell(right)
    p = add_para(right, align=WD_ALIGN_PARAGRAPH.RIGHT, after=0, line=1.0)
    run = p.add_run()
    width_cm = float(qr_cfg.get("width_cm", 1.9))
    run.add_picture(str(qr_path), width=Cm(width_cm))
    caption = qr_cfg.get("caption", "作品集")
    if caption:
        p2 = add_para(right, align=WD_ALIGN_PARAGRAPH.RIGHT, after=0, line=1.0)
        add_text(p2, str(caption), 7.5, False, (100, 100, 100))


def render(doc, data, base_dir):
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.top_margin = Cm(0.9)
    sec.bottom_margin = Cm(0.9)
    sec.left_margin = Cm(1.4)
    sec.right_margin = Cm(1.4)

    # 头部
    p = add_para(doc, align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
    add_text(p, data.get("name", ""), 19, bold=True)
    if data.get("contact"):
        p = add_para(doc, align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
        add_text(p, data["contact"], 9.5)
    if data.get("intent"):
        p = add_para(doc, align=WD_ALIGN_PARAGRAPH.CENTER, after=3)
        add_text(p, data["intent"], 10.5, bold=True)

    # 各节
    for sec_data in data.get("sections", []):
        p = add_para(doc, before=6, after=2)
        add_text(p, sec_data.get("title", ""), 12.5, bold=True)
        bottom_border(p)

        items = sec_data.get("items", [])
        qr_cfg = sec_data.get("side_qr")
        if qr_cfg and qr_cfg.get("image"):
            qr_path = resolve_image(qr_cfg["image"], base_dir)
            if qr_path is None:
                print(f"[warn] 找不到二维码图片: {qr_cfg.get('image')}，本节按普通布局渲染", file=sys.stderr)
                render_items(doc, items)
            else:
                render_side_qr_table(doc, items, qr_path, qr_cfg)
        else:
            render_items(doc, items)


def main():
    ap = argparse.ArgumentParser(description="把简历内容 JSON 渲染为一页 Word")
    ap.add_argument("--json", required=True, help="简历内容 JSON 文件")
    ap.add_argument("--out", required=True, help="输出 docx 路径")
    args = ap.parse_args()

    json_path = Path(args.json).expanduser().resolve()
    if not json_path.is_file():
        print(f"[error] 找不到 JSON: {json_path}", file=sys.stderr)
        return 2
    with json_path.open(encoding="utf-8-sig") as f:
        data = json.load(f)

    out_path = Path(args.out).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    doc = Document()
    render(doc, data, json_path.parent)
    doc.save(str(out_path))
    print("saved:", out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())