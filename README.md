# r1sume

**面向 AI Agent 的简历全链路 Skill：从素材采集到可溯源知识库，再到定制简历、企业调研、复盘迭代与作品集网页。**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](requirements.txt)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-orange.svg)](SKILL.md)

---

## 为什么是 r1sume

大多数简历工具从“已经写好的简历”开始；r1sume 从“你做过什么”开始。

它把散落在竞赛材料、项目文档、成绩单、截图和口述里的经历，消化成一份**可溯源、可复用、越用越懂你的求职知识库**，再针对具体岗位组装简历，并解释每一项取舍。

- **素材 → 知识库**：竞赛、项目、科研、实习、证书、成绩单均可导入、提炼、入库
- **知识库 → 简历**：一份简历对一家企业，按 JD 选材、排序、重写角度
- **理由化组装**：每条 bullet 为什么写、对应 JD 哪条要求、证据来自哪里
- **复盘回写**：把用户纠正和投递反馈写进 `lessons.md`，不自动改坏核心规则
- **企业调研**：先核实再使用，事实与推断分离，来源可追溯
- **作品集网页 + 二维码**：可选模块，二维码放在简历“项目经历”栏右侧
- **中文校招语境**：面向中文简历、竞赛/项目素材与校招投递习惯

## 工作流

```text
1 引导采集 → 2 知识库 → 3 模板 → 4 JD解析 → 5 企业调研
      → 6 组装初稿 + 理由 → 7 复盘回写 → 8 排版/ATS体检
      → 9 作品集网页 + 二维码（可选）
```

### 每个阶段产出什么

| 阶段 | 关键产出 |
|---|---|
| 1 引导采集 | `raw/` 素材箱、访谈记录、待补清单 |
| 2 知识库 | 事实库 + 候选 bullet + HR 价值点 + 来源标记 |
| 3 模板 | 用户模板或 3–5 套候选模板 + 模板登记表 |
| 4 JD 解析 | 岗位要素表、关键词、匹配度与缺口 |
| 5 企业调研 | 企业档案（带来源）、对简历的启示 |
| 6 组装初稿 | 文本简历 + `rationale.md`（组织理由） |
| 7 复盘回写 | 修改记录、`lessons.md`、知识库索引更新 |
| 8 排版体检 | 一页 Word/PDF、ATS 检查报告 |
| 9 作品集 | 静态展示网页、部署链接、二维码 PNG |

## 与常见开源方案的区别

| 能力 | 常见工具 | r1sume |
|---|---|---|
| 素材 → 可溯源知识库 | 多为上传现成简历 | ✅ 竞赛/项目/截图/口述均可消化入库 |
| JD 定向组装 | ✅ 常见 | ✅ 并输出每条取舍理由与缺口 |
| 企业调研 | 少数项目有 | ✅ 来源可追溯、事实/推断分离 |
| 复盘回写 | 少见 | ✅ `lessons.md` + 企业地图持续积累 |
| 作品集网页 + 简历二维码 | 几乎没有 | ✅ 可选模块，带 ATS 兜底 |
| 中文校招语境 | 偏海外 LaTeX 项目较多 | ✅ 面向中文简历与校招 |

## 安装

### 作为 Agent Skill

把整个 `r1sume/` 文件夹放到你的 Agent Skills 目录即可：

```bash
git clone https://github.com/Orinkle/r1sume.git
```

- Claude Code / 通用 Agent：`~/.claude/skills/r1sume/`
- 豆包办公：`<workspace>/.user_skills/r1sume/`

确保文件夹根目录存在 `SKILL.md`。

### 脚本依赖（可选）

Word 生成、PDF 检查与二维码脚本需要 Python 3.10+：

```bash
pip install -r requirements.txt
```

| 依赖 | 用途 |
|---|---|
| `python-docx` | 生成 Word 简历，支持项目经历右侧二维码 |
| `pypdf` | 检查 PDF 页数与文本层 |
| `qrcode[pil]` | 生成作品集二维码 PNG |

## 快速开始

首次使用先初始化工作区：

```bash
python scripts/init_workspace.py --workspace ./resume_workspace
```

然后在对话里直接说：

- “用 r1sume 帮我从零做一份简历”
- “把这些竞赛和项目资料整理成简历知识库”
- “按这份 JD 改简历，并告诉我为什么这么排”
- “先调研这家公司，再做简历”
- “基于知识库给我的作品集网页出几个 idea”

## 工作区结构

`init_workspace.py` 会创建工作区与知识库模板：

```text
resume_workspace/
├── raw/                  # 用户放入的原始素材
├── resume_kb/            # 知识库（唯一真相源）
│   ├── INDEX.md          # 知识库索引
│   ├── STATE.md          # 当前进度
│   ├── profile.md        # 画像与目标
│   ├── education.md      # 教育背景
│   ├── projects.md       # 项目/竞赛事实库与候选写法
│   ├── awards.md         # 奖项与证书
│   ├── skills.md         # 技能矩阵
│   ├── summary.md        # 自我评价多版本
│   ├── enterprise-map.md # 企业类别 × 模块适配
│   ├── lessons.md        # 错题本 / 经验库
│   ├── sources.md        # 素材来源清单
│   ├── interviews/       # 访谈记录
│   └── jobs/             # JD 与企业调研归档
├── templates/            # 用户模板、已选模板与登记表
├── output/               # 导出的简历/PDF/二维码
└── portfolio/            # 作品集网页
```

## 脚本用法

### 生成 Word

```bash
python scripts/build_resume_docx.py \
  --json examples/resume.example.json \
  --out output/resume.docx
```

JSON 结构见 [`examples/resume.example.json`](examples/resume.example.json)。其中 `side_qr` 可选：

```json
{
  "title": "项目经历",
  "side_qr": {
    "image": "output/portfolio_qr.png",
    "caption": "作品集",
    "width_cm": 1.9
  },
  "items": []
}
```

`image` 路径可相对 JSON 文件或当前工作目录解析；找不到图片时会自动回退为普通单栏布局。

### 检查 PDF

```bash
python scripts/check_resume_pdf.py \
  --pdf output/resume.pdf \
  --keywords "Python,SQL,Agent"
```

也可以传入 JD 文本文件自动抽取关键词：

```bash
python scripts/check_resume_pdf.py --pdf output/resume.pdf --jd jd.txt
```

### 生成二维码

```bash
python scripts/make_qr.py \
  --url https://example.com \
  --out output/portfolio_qr.png
```

## 目录说明

| 路径 | 作用 |
|---|---|
| [`SKILL.md`](SKILL.md) | Skill 主控：阶段路由、硬规则、脚本入口 |
| [`references/intake-grill.md`](references/intake-grill.md) | 结构化访谈问题库与节奏控制 |
| [`references/knowledge-base.md`](references/knowledge-base.md) | 知识库结构与回写规范 |
| [`references/templates.md`](references/templates.md) | 模板选择、检索与许可证检查 |
| [`references/jd-company.md`](references/jd-company.md) | JD 解析与企业调研 |
| [`references/assembly-rationale.md`](references/assembly-rationale.md) | 选材排序与理由输出 |
| [`references/render-ats.md`](references/render-ats.md) | Word/PDF 排版与 ATS 体检 |
| [`references/portfolio-qr.md`](references/portfolio-qr.md) | 作品集网页、部署与二维码植入 |
| [`references/memory.md`](references/memory.md) | 错题本、经验晋升与索引维护 |
| [`assets/kb-template/`](assets/kb-template/) | 初始化工作区用的知识库模板 |
| [`scripts/`](scripts/) | 确定性脚本 |
| [`examples/resume.example.json`](examples/resume.example.json) | 虚构示例数据 |

## 隐私与边界

- 所有知识库与素材默认保存在用户本地工作区，**不随仓库提交**。
- `.gitignore` 已忽略 `resume_workspace/`、`raw/`、`output/`、`portfolio/` 等个人数据目录。
- 不把真实电话、住址、身份证号、账号凭据写入仓库或作品集。
- 企业调研必须附来源；“事实”和“推断”分开标注，查不到写未知。
- 作品集部署的登录/授权由用户本人完成，Skill 不保存凭据。
- 不编造经历、数字、技能或奖项；无素材项标 `【待补充】`。

## 设计原则

1. **知识库是唯一真相源**：简历版本可变，事实只存一份。
2. **先草稿后排版**：先确认内容与理由，再进入 Word/PDF。
3. **一份简历对一家企业**：不同 JD 分开保存，不混用。
4. **自进化有边界**：单次偏好写 `lessons.md`，反复验证且用户确认后才晋升为规则。
5. **失败可降级**：二维码影响 ATS 时回退为纯文本链接；企业信息查不到就写未知。

## 路线图

- [x] 核心工作流与知识库模板
- [x] Word 生成（含项目经历右侧二维码）
- [x] PDF/ATS 基础检查
- [x] 作品集二维码生成
- [ ] 目标部署平台（如 cdf page）的登录引导与部署流程细化
- [ ] 更多中文校招模板登记

## License

[MIT](LICENSE)