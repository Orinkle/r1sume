---
name: r1sume
description: 简历全链路制作与长期维护：通过结构化访谈采集个人信息、竞赛与项目素材并清洗为可溯源知识库；选择或检索简历模板；解析目标岗位 JD 并调研目标企业；基于知识库定向组装简历并解释每条取舍；初稿后复盘迭代并回写经验；可选生成作品集网页并把二维码放到简历项目经历栏右侧。当用户要求制作/修改/定制简历、整理竞赛项目素材、针对 JD 改简历、调研目标企业、制作作品集网页或管理简历知识库时使用。
---

# r1sume

把“引导采集 → 知识库 → 模板 → JD/企业调研 → 理由化组装 → 复盘回写 → 排版体检 → 作品集”做成可长期复用的简历工作流。核心原则：**素材真实、事实可溯源、知识库是唯一真相源、一份简历对一家企业、每次使用都让系统更懂用户。**

## 启动与恢复

1. 确定工作区：用户指定路径则从其指定；否则使用当前目录下的 `resume_workspace/`。
2. 首次使用先运行 `python scripts/init_workspace.py --workspace <工作区>` 初始化目录与知识库模板文件。
3. 每次开始先 `Read` `<工作区>/resume_kb/STATE.md` 与 `INDEX.md`，按状态从上次中断处继续；**不要重复提问已入库信息**。
4. 每个阶段完成后立即更新 `STATE.md`、`INDEX.md` 与相关 KB 文件。

## 阶段路由

根据用户当前意图选择入口，不必每次从第 1 步重来：

- 没有知识库或素材很少 → 从 **1 引导采集**开始；
- 有素材但知识库不完整 → 从 **2 建库/更新**开始；
- 有知识库、缺模板 → **3 模板选择**；
- 有明确目标岗位或 JD → **4 JD 解析 → 5 企业调研 → 6 组装**；
- 已有初稿，用户要修改 → **7 复盘迭代**；
- 只要导出 Word/PDF/ATS 体检 → **8 排版体检**；
- 只要作品集网页或二维码 → **9 作品集与二维码**。

## 工作流

### 1. 引导采集（grill）

读 [`references/intake-grill.md`](references/intake-grill.md)。

- 一次只问 1–3 个最关键的问题，按轮推进，允许“跳过/不知道”，不要审讯式轰炸。
- 优先索要**原始素材**：文件、文件夹路径、截图、链接、口述。用户不必先写成品文案。
- 引导用户把竞赛、项目、成绩单、证书等资料放进 `<工作区>/raw/` 或给出路径。
- 每轮结束把新信息写入 `raw/` 清单、`resume_kb/interviews/` 与 `STATE.md`。

### 2. 建库/更新知识库

读 [`references/knowledge-base.md`](references/knowledge-base.md)。

- 把素材消化成**事实库 + 多角度候选 bullet + HR 价值点 + 来源标记**，写入 `resume_kb/`。
- 每个数字必须能回溯到素材或可复现计算，否则标 `【待核实】`；没有的项标 `【待补充】`，禁止编造。
- 更新 `resume_kb/INDEX.md`，让知识库成为 Agent 随时可查的索引。

### 3. 模板选择

读 [`references/templates.md`](references/templates.md)。

- 先问用户有没有现成简历模板（DOCX/LaTeX/HTML/PDF 均可）。
- 没有则检索 3–5 套 ATS 友好、可编辑、许可证清晰的模板，给预览和推荐理由，让用户选。
- 把模板来源、许可证、适用岗位记入 `templates/registry.md`。

### 4. 目标岗位与 JD 解析

读 [`references/jd-company.md`](references/jd-company.md)。

- 问清目标岗位、目标城市/行业、是否有具体公司 JD。
- 有 JD：解析企业类型、岗位性质、硬性条件、关键词、加分项，保存到 `resume_kb/jobs/`。
- 没有 JD：先按目标岗位生成“参考岗位画像”，必要时用公开招聘信息反推参考 JD，并标明来源。

### 5. 企业调研

读 [`references/jd-company.md`](references/jd-company.md) 的企业调研部分。

- 调研目标公司的业务/产品、近期动态、技术栈、招聘偏好、文化与风险点。
- 每条结论附来源链接；**事实与推断分开标**，查不到写未知，禁止用模型记忆补细节。
- 结果写入 `resume_kb/jobs/<企业>-<岗位>-<日期>.md`。

### 6. 组装初稿 + 组织理由

读 [`references/assembly-rationale.md`](references/assembly-rationale.md)。

- 实际 `Read` 知识库文件后再选材，不能凭记忆组装。
- 按 JD/企业偏好决定项目排序、角度版本、技能排序与自我评价版本。
- 先产出**文本草稿**，同时给 `rationale.md`：每个模块/每条 bullet 为什么选、对应 JD 哪条要求、证据来自哪里。
- 同时列出缺口清单（缺素材、缺关键词、建议补的内容），让用户确认后再排版。

### 7. 复盘迭代与回写

读 [`references/memory.md`](references/memory.md)。

- 基于初稿做差异式追问：排序、措辞、强弱、删减、岗位意向是否符合预期。
- 用户确认的偏好写入 `resume_kb/lessons.md` 或 `enterprise-map.md`，并更新 `INDEX.md`。
- **只追加经验，不自动改写核心 `SKILL.md`**；同一教训重复 2–3 次且用户明确同意后，才可晋升为规则。

### 8. 排版与 ATS 体检

读 [`references/render-ats.md`](references/render-ats.md)。

- 用 `scripts/build_resume_docx.py --json <content.json> --out <output.docx>` 生成 Word。
- 一页、单栏、标准模块标题、可复制文本；不把关键信息放进页眉页脚或纯图片。
- 导出 PDF 后用 `scripts/check_resume_pdf.py` 检查页数、文本层与关键词覆盖；发现问题先修排版再交付。

### 9. 作品集网页与二维码（可选）

读 [`references/portfolio-qr.md`](references/portfolio-qr.md)。

- 先问用户是否需要作品集网页；需要时基于知识库生成网页 idea，用户补充需求后再构建。
- 部署登录/授权必须由用户在浏览器中完成（takeover），不保存凭据；发布后验证 URL 可访问。
- 用 `scripts/make_qr.py` 生成二维码；在 Word 中通过 `side_qr` 放到“项目经历”栏右侧。必须测试打印与 ATS，保留纯文本链接兜底。

## 硬性纪律

- **不编造**：没有素材的奖项、课程、数字、技能不写；无内容标 `【待补充】`。
- **数字可溯源**：每个量化结果标注来源文件/截图/口述。
- **先草稿后排版**：除非用户明确要求直接出 Word。
- **一份简历对一家企业**：不同 JD 的版本分开保存，不混用。
- **企业调研先核实再使用**：没有来源就写“未核实”。
- **隐私最小化**：不主动索要身份证号等敏感信息；公开仓库/作品集不泄露电话、住址等隐私。
- **自进化有边界**：学习写进 `lessons.md`，不自动修改 `SKILL.md`。

## 脚本

| 脚本 | 用途 |
|---|---|
| `scripts/init_workspace.py` | 初始化工作区与知识库模板 |
| `scripts/build_resume_docx.py` | 按 JSON 生成一页 Word，可选项目经历右侧二维码 |
| `scripts/check_resume_pdf.py` | 检查 PDF 页数、文本层与关键词覆盖 |
| `scripts/make_qr.py` | 把作品集 URL 生成二维码 PNG |

依赖见 `requirements.txt`。脚本均可用 `--help` 查看参数。