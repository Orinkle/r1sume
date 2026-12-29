# 排版与 ATS 体检

## Word 生成

使用脚本：

```bash
python scripts/build_resume_docx.py --json output/resume_content.json --out output/resume.docx
```

`resume_content.json` 结构见 `examples/resume.example.json`：

```json
{
  "name": "姓名",
  "contact": "电话：... ｜ 邮箱：... ｜ 城市：...",
  "intent": "求职意向：...",
  "sections": [
    {
      "title": "教育背景",
      "items": [
        {"type": "text", "text": "...", "bold": false, "size": 9.5},
        {"type": "heading", "text": "【项目名】 ｜ 角度标签"},
        {"type": "bullet", "text": "..."}
      ]
    }
  ]
}
```

### 版式默认值

- A4，上下 0.9cm、左右 1.4cm
- 微软雅黑
- 姓名 19pt 居中，正文 9.5pt
- 一页、无照片（除非用户提供并明确要求）
- 模块标题 12.5pt 加粗 + 下边框

### 溢出处理

1. 先压字号/行距/段距；
2. 再精简措辞；
3. 最后才删低相关内容；
4. 不得删关键事实与数字。

## ATS 体检

导出 PDF 后运行：

```bash
python scripts/check_resume_pdf.py --pdf output/resume.pdf --keywords "Python,SQL,Agent"
```

检查项：

- 页数是否为 1（校招默认）；
- PDF 文本能否正常提取；
- 是否包含联系方式 / 常见模块标题；
- 关键词覆盖率（来自 JD 的 must-have）；
- 是否有乱码/替换字符。

人工检查：

- 单栏、阅读顺序正常；
- 关键信息不在页眉页脚、文本框或图片里；
- 日期格式一致；
- 没有错别字、错误公司名/岗位名；
- 一页内信息密度合理。

## 关于二维码

- 若在“项目经历”栏右侧放二维码，JSON 中给该 section 加 `side_qr`。
- 二维码宽度建议 1.8–2.0cm，Caption 可写“作品集”。
- 放二维码后必须重新检查：页数、PDF 文本层、打印清晰度。
- 如果 ATS 文本提取变差，去掉二维码，改为联系方式里的纯文本链接。

## 交付

- 最终 deliverable：Word、PDF（用户需要时）、rationale、二维码（可选）。
- 保存到 `output/`，命名：`意向岗位-姓名-学校专业-电话.docx`（邮箱投递）或 `姓名-学校专业-电话.docx`。
- 用户确认后再交付；不要把中间文件当最终产物。