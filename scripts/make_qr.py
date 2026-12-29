#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把作品集 URL 生成二维码 PNG。

依赖：qrcode[pil]
用法：
  python scripts/make_qr.py --url https://example.com --out output/portfolio_qr.png
"""
import argparse
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description="生成作品集二维码 PNG")
    ap.add_argument("--url", required=True, help="二维码指向的 URL")
    ap.add_argument("--out", default="output/portfolio_qr.png", help="输出 PNG 路径")
    ap.add_argument("--box-size", type=int, default=10, help="每个模块像素数（默认 10）")
    ap.add_argument("--border", type=int, default=2, help="边框模块数（默认 2）")
    args = ap.parse_args()

    try:
        import qrcode
        from qrcode.constants import ERROR_CORRECT_M
    except ImportError:
        print("缺少依赖 qrcode[pil]。请先运行: pip install -r requirements.txt", file=sys.stderr)
        return 2

    if not args.url.strip():
        print("[error] --url 不能为空", file=sys.stderr)
        return 2

    out = Path(args.out).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_M,
        box_size=max(args.box_size, 1),
        border=max(args.border, 0),
    )
    qr.add_data(args.url.strip())
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(str(out))
    print(f"二维码已生成: {out}")
    print(f"内容: {args.url.strip()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())