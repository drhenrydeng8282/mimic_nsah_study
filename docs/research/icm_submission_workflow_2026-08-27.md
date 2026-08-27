# Intensive Care Medicine 初次投稿逐屏操作备忘录

**目标稿件：** *Early physiological phenotypes and outcomes in critically ill adults with non-traumatic subarachnoid hemorrhage*  
**目标文章类型：** Original Paper  
**核验日期：** 2026-08-27（Asia/Shanghai）  
**资料范围：** ICM、Springer Nature、Editorial Manager（EM）和 ICMJE 官方一手资料；项目文件仅作本地只读盘点。

## 先看结论：目前不要在公开的 ICM Editorial Manager 站点完成正式提交

ICM 官网当前仍把“Submit your manuscript”链接到 `https://www.editorialmanager.com/icme/default.aspx`，但该 EM 首页在 2026-08-27 明确显示：**“Site under development. Do not use for live manuscript submission.”** 这是当前可见的官方界面信息，不应忽略。

因此：

1. 从 ICM 官方投稿指南页重新点击 **Submit your manuscript**，不要使用搜索结果或旧书签。
2. 如果仍看到上述警告，停止在该站点正式提交或批准 PDF；不要尝试寻找未经 ICM 官方链接确认的替代站点。
3. 可联系 ICM Managing Editor（ICM 投稿指南公布的邮箱 `intensivecaremedicine@unimib.it`），询问 live submission 是否已经开放、应使用哪个入口。
4. 只有警告消失或编辑部确认入口后，才按照下述逐屏步骤操作。

> 官方已核实：ICM 官网链接、EM 首页警告。未核实：警告何时解除、是否正在迁移系统。不要据此推断一个替代投稿网址。

## 本项目当前投稿判定

**NOT READY / 暂勿上传。** 本备忘录只说明投稿操作，不替代项目内部的最终放行。当前至少还有以下阻断项：

- 2026-08-28 已通过仓库脚本从当前源重新生成英文 DOCX、英文/中文审阅 PDF、ESM PDF 和 STROBE PDF，并完成逐页视觉与结构检查。
- RECORD 目前只有 Markdown，尚无最终带页码映射的 PDF。
- 伦理/同意及更新后的 STROBE/RECORD 仍需全体作者最终审阅。
- 当前独立最终手稿复审 gate 为 `pending_independent_rereview`。
- reproducibility release 为 `blocked_external_actions`；需核实公开代码仓库与投稿版本同步、所需机构放行以及不可变 release。
- 当前代码声明只有 GitHub URL。Springer Nature 现行代码政策要求，对于为研究新开发且支持结论的代码，应提供 Code Availability Statement；官方政策还指出单独 GitHub URL 不构成永久标识符。投稿前应建立与稿件对应的不可变版本，并优先归档到可生成 DOI/PID 的仓库后引用。
- Cover letter 尚未出现在 `dist/` 文件清单中。
- 五份 ICMJE disclosure 文件虽已准备，但仍需每位作者核对、完成必要日期/确认，并按 live portal 的文件类型上传。

上述状态来自项目的 `dist/submission_manifest.md`、`dist/author_completion_checklist.md`、`reproducibility/bundles/manuscript-review.yaml` 和 `reproducibility/bundles/release.yaml`。

## ICM Original Paper 的硬性准备要求

ICM 当前投稿指南对 Original Papers 的公开要求为：

- 正文不超过 3,000 words；
- 主稿不超过 5 个 illustrations，指南括注为 3 figures 或 2 tables；本项目当前主文为 3 幅主图、无主表；
- structured abstract 不超过 250 words；结构为 Purpose、Methods、Results、Conclusion；
- 3–5 keywords（同一页面的通用 Keywords 段另写 4–6；本项目 5 个同时满足两处）；
- 不超过 30 references；
- 65-word Take-Home Message；
- 适当的 EQUATOR checklist；
- 伦理批准和知情同意说明应在 Methods 或文末单独部分；
- 每位作者各一份 ICMJE disclosure-of-interest form；
- 每次投稿和修回都要提供完整、可编辑的 source files，正文应使用 DOCX 或 LaTeX；ICM 的 Text 部分明确写 manuscripts should be submitted in Word；
- 图默认置于正文中；只有正文文件过大、上传有问题时才单独上传大图。

当前项目清单记录为：正文 2,933 words、abstract 250 words、Take-Home Message 60 words、5 keywords、22 cited references、3 main figures；如正文再次修改，必须重算。

## 逐屏操作

EM 官方帮助说明，投稿步骤会随期刊配置和 article type 变化。其核心顺序是：Article Type Selection → Attach Files → General Information → Review Preferences → Additional Information → Comments → Manuscript Data → Build PDF for Approval。ICM 实际屏幕可能隐藏、改名或重排其中部分步骤；红色星号和页面内 Help 文本优先于本备忘录。

### 1. Article Type Selection

选择：**Original Paper**。

理由：该稿报告两个 ICU 数据库的原始观察性研究结果，符合 ICM 官网的 Original Papers 类别，不是 Review、Scientific Letter、Correspondence、Editorial 或 Image。

注意：

- ICM 公开指南的栏目标题是复数 **Original Papers**；live EM 下拉框若显示单数 **Original Paper**，选择该项。
- 如果 live EM 只显示相近但不同的标签，不要自行改选 Scientific Letter；先查看屏幕说明，必要时联系编辑部确认。
- 不选择 fast-track。ICM 把 fast-track 留给具有重大意义的大型前瞻性观察或干预研究，并要求事先联系编辑部；本稿是回顾性、探索性数据库二次分析。

### 2. Attach Files

EM 官方帮助说明：先上传 primary file，再为其他文件选择 Item Type；带星号的文件类型为该期刊、该 article type 的必需项。文件类型名称和是否必需属于 ICM 的动态配置，必须以 live screen 为准。

#### 建议的上传集合

| 屏幕文件类型（以 live portal 实际名称为准） | 本项目文件/动作 | 现在能否上传 | 说明 |
| :--- | :--- | :---: | :--- |
| Manuscript / Main Document | `dist/docx/manuscript_non_traumatic_sah_phenotypes_en.docx`，由 `scripts/convert_manuscript_to_docx.py` 从当前英文源生成 | 否 | 当前 13 页 Word 已通过逐页检查，包含题名页、Take-Home Message、structured abstract、正文、Declarations、references、主图及 legends。ICM 要求可编辑源文件。 |
| Title Page | 默认不另传；如果 live portal 明确要求独立 Title Page，则从最终 Word 拆出 | 待屏幕确认 | ICM 公开指南要求“title page contains…”，但没有公开要求“必须作为单独文件”或“必须盲化主稿”。不要擅自上传一份重复题名页，也不要自行盲化；仅在屏幕明确要求时拆分。 |
| Supplementary Information / ESM | `dist/pdf/electronic_supplementary_material.pdf` | 否 | 当前 24 页 PDF 已通过逐页检查。文本型 SI 应以 PDF 提交，且 SI 会按作者提交的原样发表。文件内已有题名、期刊、作者、单位和通讯作者信息。 |
| Reporting Checklist | 最终 STROBE PDF + RECORD PDF | 否 | ICM 要求适当 EQUATOR checklist。本项目是使用常规医疗数据库的观察性队列研究，应提交 STROBE 和 RECORD 映射。若 portal 只给一个 checklist 槽位，可合并为一个清晰的 `STROBE_RECORD_checklists.pdf`；不要把 checklist 冒充正文 ESM，除非屏幕只有 SI 可选。 |
| ICMJE Disclosure Form | 每位作者一份，共 5 份；使用 `dist/icmje/` 中经作者最终核对的文件或从 ICMJE 官方页重新下载填写的最新版 | 待作者确认 | ICM 明确要求每位作者一份。优先分别上传并准确标注作者姓名；只有 portal 限制单文件时才合并。 |
| Cover Letter | 新建最终 PDF 或 DOCX | 否 | ICM 页面只在超限申请、会议报告或材料重用等场景明确提到 cover letter；公开说明没有证明所有 Original Paper 一律强制，但应准备并在 portal 提供 Cover Letter 类型时上传。 |
| Main figures | 默认嵌入 Word 的 Fig. 1–3；仅在 portal 要求或 Word 过大时另传 | 待屏幕确认 | 不要把 `dist/figures/` 里的所有历史图一起传。当前主稿只使用 Fig. 1–3；Fig. 4、Fig. 5 以及未被最终 ESM 引用的旧图不要误传。单独上传时优先符合屏幕格式的矢量文件；如用位图，组合图至少 600 dpi，纯线图至少 1200 dpi。 |
| Ethics approval document | 默认不主动上传；编辑部或 live portal 要求时再上传 | 待屏幕确认 | ICM 公开初投稿要求是稿件中有伦理/同意声明，并未公开要求所有稿件初投都上传伦理批件。若被要求，提交未经修改的中文签字盖章扫描件，并附完整英文译文；可合并为一个 PDF。 |

#### 不应上传

- 中文参考稿及中文 PDF；ICM 要求英文稿。
- MIMIC/eICU 患者级数据、查询结果、临床文本、ID、事件时间或受限样例。
- derived-sensitive transform bundle、模型权重、凭据、服务账号文件或密钥。
- 任何另存于本机其他位置、未由 2026-08-28 当前脚本重建的旧 DOCX/PDF 副本。
- 未在最终主稿或 ESM 中引用的图表、历史分析附件。

#### 主稿首页还要补查

ICM 公开指南要求题名页含标题、作者、单位、通讯作者有效邮箱和可用的 ORCID；还要求每位作者的角色在 byline 下方的第一页说明，并把 author-contribution statement 放在 title page。当前 Markdown 的 CRediT statement 位于文末 Declarations。生成最终 Word 前，应让第一页/独立 Title Page 满足该要求；是否同时在 Declarations 保留一份，以最终版式避免矛盾和无意义重复为准。Acknowledgements 也被 ICM 指南要求置于 title page；本项目为 `None`。

### 3. General Information

EM 官方帮助列举的常见字段是 Region of Origin、Section/Category 和 Classifications，但 ICM 是否展示及具体选项只能在 live screen 确认。

建议填写：

- **Section/Category：** 优先选择与 `Neurointensive care`、`Neurology` 或 `Clinical research` 最接近的栏目；没有神经重症选项时再选最接近的成人 ICU 临床研究类别。
- **Classifications：** 按屏幕词表选择与 subarachnoid hemorrhage、neurocritical care、clinical phenotypes、unsupervised learning/clustering、critical care databases、observational research、anemia 最接近的术语。
- **Region of Origin：** 先读页面 Help。作者和提交机构在中国；被分析的 MIMIC-IV/eICU-CRD 数据来自美国 ICU。若字段定义为 submitting/corresponding author origin，选 China/Asia；若字段定义为 study population/location，按说明选择 United States。不要把作者所在地和数据发生地混为一谈。

### 4. Review Preferences

EM 可能让作者 Suggest Reviewers、Oppose Reviewers 和/或 Request Editor；是否显示、最低人数均由期刊配置决定。

#### Suggested reviewers

按 live portal 要求的人数填写。每位建议审稿人应：

- 在 SAH/神经重症、ICU 数据库研究、无监督表型或临床统计方法中有直接专业能力；建议覆盖临床和方法两个维度，而非全部来自一个小领域；
- 与全部作者及本研究独立，没有参与研究、看过稿件或提供过实质性建议；
- 不来自作者所在机构；避免近期共同作者、导师/学生、共同基金或紧密合作者；
- 尽量来自不同机构和不同国家；
- 填写可验证的机构邮箱。若没有机构邮箱，Springer 官方建议在投稿信中提供主页、发表记录或 researcher/author ID 等身份核验信息。

ICM 没有在公开指南中公布固定建议人数，因此不要凭经验预填“必须 3 位”或“必须 5 位”；看 live screen 的最低数量。

#### Opposed reviewers

只在存在真实、可说明的利益冲突或偏倚风险时填写，并给出简短、事实性的理由，例如近期合作、同机构、共同基金或直接竞争项目中的具体冲突。不要仅因为对方可能严格、持不同学术观点或是领域竞争者就回避。

#### Request editor

如果出现该字段，选择与神经重症或临床数据科学最匹配且无利益冲突的 editor；若没有明显合适者，留空或选择 no preference。编辑和审稿人建议都只是 preference，最终由期刊决定。

### 5. Additional Information

这一屏通常是期刊自定义问卷。以下是本项目在相应问题出现时的建议答案；必须由通讯作者在点击提交当天再次确认事实没有变化。

| 可能出现的问题 | 本项目建议答案 |
| :--- | :--- |
| Article type | Original Paper |
| Is the work original / under consideration elsewhere? | Yes, original；No, not under consideration elsewhere。项目记录显示作者此前已确认无同时投稿。 |
| Have all authors approved the submission? | 只有在 2026-08-27 更新后的最终 DOCX、ESM 和 checklists 经全体作者确认后才能选 Yes；现在该最终确认仍是 open item。 |
| Prior publication, preprint, congress presentation, related manuscript or overlap? | 项目现有记录为 none。提交当天再次核对；若发生变化必须如实披露到 portal、cover letter 和 manuscript。 |
| Clinical trial / registration | No / Not applicable。该研究是既有去标识化数据库的回顾性二次分析，没有前瞻性分配干预，不是临床试验。 |
| Human participants or human data? | Yes，研究涉及人类患者数据；不要因为数据已去标识化而选 No。 |
| Ethics approval | Yes。粘贴与主稿一致的委员会全名、批准号和日期：Medical Ethics Committee, Zhongnan Hospital of Wuhan University；2026298K；19 August 2026。 |
| Consent to participate | Requirement waived by the ethics committee。理由和措辞必须与稿件一致：对既有去标识化数据作回顾性二次分析，无直接接触或干预。 |
| Consent to publish | Not applicable / no identifiable individual information or images are reported。不要把 consent to publish 与 waived consent to participate 混写。 |
| Funding | No funding was received。若 portal 使用 funder registry，不添加虚构资助方。 |
| Competing interests | The authors have no relevant financial or non-financial interests to disclose；同时上传 5 份作者各自的 ICMJE form。 |
| Data availability | MIMIC-IV 3.1 与 eICU-CRD 2.0 通过 PhysioNet 向完成资格认证、培训和 DUA 的用户提供；作者不能把受限患者级数据作为“available from authors on request”重新分发。汇总结果在 manuscript/ESM。 |
| Code availability | Yes, with conditions。只有公开仓库与投稿 release 同步、完成所需放行并取得不可变 release/PID 后，才粘贴最终 URL、version/tag、DOI/PID、license 和运行说明。derived-sensitive transform 不公开再分发，受权用户可在自己的合规环境重建。 |
| Generative AI / LLM use | Yes。Google Gemini 和 OpenAI Codex 的实质性辅助用途已在 Methods 的 “Use of artificial intelligence-assisted tools” 中披露；不应误选为仅 copy editing。portal 文本必须与 Methods 保持一致。 |
| AI-generated figures/images | No。项目记录为提交图由 Python/Matplotlib 从经披露审核的汇总结果确定性生成，未用生成式 AI 创建或修改。 |
| Reporting guideline | STROBE + RECORD；checklist mappings separately uploaded。 |
| Fast track | No，除非事先获得编辑部确认。 |
| Open access / APC / waiver | ICM 是 hybrid journal；Springer 说明出版模式、权利和可能费用通常在接收后确认。若初投屏幕提前询问，不要替作者决定 OA 或 waiver，应按作者/机构资助情况选择。 |

### 6. Comments

如果只提供一个给编辑部的 Comments 文本框：

- 已上传 cover letter 时，可简写 `Please see the accompanying cover letter.`；
- 没有额外事项且字段非必填时可留空；
- 不要在这里贴一段与 cover letter、manuscript 或 portal declarations 不一致的新声明。

#### Cover letter 应包含

1. 稿件题目和 `Original Paper` 类型；
2. 临床问题、主要贡献和与成人重症医学读者的相关性；
3. 用词保持谨慎：MIMIC 为 derivation，eICU 为 exploratory frozen transport/assignment assessment；不要写成“confirmed external validation”或临床预测工具；
4. 原创、未同时投稿、全体作者批准；
5. 是否存在 preprint、会议报告、相关稿件和数据/队列重叠；当前记录为无，但提交日再次确认；
6. 伦理批准和知情同意豁免的简短说明；
7. 数据受限获取、可公开代码 release、无资助、无相关利益冲突、ICMJE forms 已提供；
8. Gemini/Codex 的透明披露和作者承担完整责任；
9. 本稿当前没有请求超出 Original Paper 篇幅/图表/参考文献限额的例外，也不申请 fast-track。

使用 `Dear Editor-in-Chief` 比写一个可能变动的人名更稳妥。

### 7. Manuscript Data

EM 可能从 primary file 自动提取 metadata；官方帮助明确要求作者逐项核对，不能假设自动提取正确。

#### 应填的核心值

- **Full title：** `Early physiological phenotypes and outcomes in critically ill adults with non-traumatic subarachnoid hemorrhage`
- **Suggested short title（若出现）：** `Physiological phenotypes in non-traumatic SAH`
- **Abstract：** 从最终英文稿粘贴 250-word structured abstract，并保留 Purpose、Methods、Results、Conclusion 四个标签。
- **Keywords：** `subarachnoid hemorrhage`; `critical care`; `phenotyping`; `unsupervised learning`; `transportability`
- **Author order：** Bin Deng；Muhammad Ehsan；Li He；Wenwen Wu；Zhiyong Peng。姓名拼写、学位、单位、邮箱和 ORCID 必须逐人同最终 Word 一致。
- **Equal contribution：** Bin Deng 和 Muhammad Ehsan share first authorship；在 portal 有 author note/equal contribution 字段时填写，且与 title page 一致。
- **Co-correspondence：** 稿件列 Wenwen Wu 和 Zhiyong Peng 为 co-corresponding authors。
- **Funding Information：** No funding；不要为了通过字段而添加 funder。
- **Waiver Request：** 不在没有 OA 决定或资格依据时随意申请。

#### Portal 只能指定一位 Corresponding Author 时

EM 官方帮助说明：提交者默认成为 Corresponding Author，但可以更换；系统 Corresponding Author 必须是已注册 EM 用户，更换后，稿件在 build PDF 后会转到新 Corresponding Author 账户，由其完成/批准。

因此应在 build 前由作者组确认一个**系统操作通讯作者**。按当前题名页顺序，选择 Zhiyong Peng 作为 EM Corresponding Author、在稿件保留 Wenwen Wu 为 co-corresponding author，是一种一致做法，但必须由作者组确认；如果作者组决定由 Wenwen Wu 作为 portal owner，也应在 build 前完成其账户注册和权限确认。不要让无意成为通讯作者的提交账号保留默认 designation。

### 8. Build PDF for Approval

EM 官方步骤是：

1. 完成所有带红色星号的字段，点击 **Build PDF for my Approval / Build PDF for Approval**。
2. 等待构建完成；系统可能显示处理中并发邮件通知。
3. 进入 **Submissions Waiting for Approval by Author**。
4. 点击 **View Submission**。官方要求必须查看生成的 PDF。
5. 逐页核查后点击 **Approve Submission** 并确认；只有这一步后，投稿才真正完成。

#### 批准前逐项核查

- 文章类型是 Original Paper；题目、short title、abstract、keywords 与最终 Word 完全一致。
- 五位作者的顺序、拼写、单位、共同第一/共同通讯说明、ORCID 和系统 Corresponding Author 正确。
- 3 幅主图清晰、顺序正确、没有重复；figure legends 完整；无错误上传的历史 Fig. 4/5。
- ESM 是最新 PDF，且 ESM 内 Table S1–S16、Fig. S1–S5 的引用、书签/页码和显示正常。
- STROBE/RECORD 页码映射基于最终生成稿，而不是旧页码。
- Funding、Competing interests、Ethics approval、Consent to participate、Data availability、Code availability、Author contributions 和 AI disclosure 均存在且与 portal 回答一致。
- ICMJE forms 的作者、日期和内容正确；确认它们没有被错误拼进给审稿人的主文 PDF（具体处理由 live item type 决定）。
- 没有患者级数据、受限 transform、凭据、隐藏批注、tracked changes、个人文件路径或过期附件。
- 若首页仍显示 “Site under development. Do not use for live manuscript submission.”，不要点击最终 Approve。

发现错误时选择 **Edit Submission**，更正后重新 build 和查看；不要为了“先拿稿号”批准一个已知错误的 PDF。

### 9. 批准之后

- 保存 manuscript number、确认邮件和最终上传文件清单；
- 在 Author Main Menu 确认稿件已进入正式 submission folder，而不是仍停留在 Incomplete Submissions 或 Waiting for Approval；
- 记录提交日期、portal URL、文章类型、各文件版本/hash、代码 release DOI/PID 和最终通讯作者；
- ICM 官网说明接下来先做 initial guideline check，然后由 Editor-in-Chief/Editors 预评估是否送外审；这不等于投稿后自动进入 peer review。

## “官方已核实”与“必须按屏幕确认”对照

| 项目 | 状态 |
| :--- | :--- |
| ICM 文章类别有 Original Papers；本研究应作为 Original Paper 提交 | 官方已核实 |
| 3,000-word、250-word abstract、30 references、65-word Take-Home Message、主文图表限额 | 官方已核实 |
| 每位作者一份 ICMJE disclosure form | 官方已核实 |
| Word/可编辑 source files、题名页信息、Declarations、ESM PDF 和图形规范 | 官方已核实 |
| EM 核心步骤及必须 View + Approve PDF 才完成投稿 | EM 官方帮助已核实 |
| ICM 官网当前指向的 EM 站显示“under development / do not use for live submission” | 当前官方界面已核实 |
| 下拉框究竟写 Original Paper 还是 Original Papers | live screen 确认 |
| ICM 当前是否要求单独 Title Page 或 blinded manuscript | 公开指南未核实；live screen 确认 |
| Cover Letter 在普通 Original Paper 初投时是否是必传项 | 公开指南未证明一律必传；live screen 确认 |
| STROBE/RECORD 应分别上传、合并上传，还是使用哪个 Item Type | live screen 确认 |
| Suggested/Opposed reviewers 是否出现、要求几位 | live screen 确认 |
| Section、classifications、Additional Information 的确切选项 | live screen 确认 |
| 初投是否要求上传伦理批件扫描件 | 公开指南未核实；live screen/编辑部要求为准 |
| OA/APC/waiver 是否在初投出现 | live screen 确认；不要替作者决定 |

## 官方来源登记

均于 2026-08-27 访问；除另注外，页面未显示一个可用于本次核验的明确“last updated”日期。

1. [Intensive Care Medicine — Submission guidelines](https://link.springer.com/journal/134/submission-guidelines)  
   用于 article type、篇幅/摘要/关键词/参考文献/Take-Home Message、ICMJE forms、伦理与 consent、title page、Word/source files、figures、SI、AI、Declarations 和投稿入口。
2. [Intensive Care Medicine — official Editorial Manager entry](https://www.editorialmanager.com/icme/default.aspx)  
   用于核实当前 ICM 站点和 “Site under development. Do not use for live manuscript submission.” 警告。
3. [Editorial Manager Help — Submit a Manuscript](https://emhelp.editorialmanager.com/robohelp/Submit_a_Manuscript.htm)  
   用于 Article Type Selection 起的核心逐屏流程、动态配置说明、作者/通讯作者规则和 Build/View/Approve PDF。
4. [Springer Nature — Research data policy](https://www.springernature.com/gp/authors/research-data-policy)  
   用于 original articles 的 Data Availability Statement、第三方/受限数据访问条件和审稿人可请求数据的原则。
5. [Springer Nature — Code Policy](https://www.springernature.com/gp/open-science/code-policy)  
   用于 Code Availability Statement、公开代码、永久标识符和 GitHub-only 不足的现行说明。
6. [Springer Nature — AI guidance for researchers and communities](https://group.springernature.com/gp/group/ai/ai-guidance-for-our-researchers-and-communities)  
   用于人类责任、AI 非作者、实质性生成式 AI 披露和生成式图像边界；ICM 自身投稿指南也在 Title Page/AI 段给出相同方向的要求。
7. [Springer — Before you start](https://www.springer.com/us/authors-editors/journal-author/journal-author-helpdesk/before-you-start)  
   用于作者建议/回避审稿人的独立性、机构邮箱/身份核验和跨机构/跨国家建议。
8. [ICMJE — Disclosure of Interest](https://www.icmje.org/disclosure-of-interest/)  
   ICM 投稿指南直接链接的官方表单来源；页面注明 completed form 不提交给 ICMJE，而按目标期刊说明提交。页面标注 Updated February 2021。

## 证据边界

本备忘录没有登录作者账户、没有创建 submission、没有上传文件或改变外部状态。ICM 的 article-type-specific EM 配置只能由已开放的 live author interface 展示；因此所有动态字段均明确标注为“按屏幕确认”，没有把其他 Springer 期刊的流程当成 ICM 的当前配置。
