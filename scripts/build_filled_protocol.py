from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE

OUT = "/Users/fang/Downloads/伦理审查/研究方案_已填写.docx"

def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd'); tcPr.append(shd)
    shd.set(qn('w:fill'), fill)

def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m, v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        node = tcMar.find(qn('w:'+m))
        if node is None: node = OxmlElement('w:'+m); tcMar.append(node)
        node.set(qn('w:w'), str(v)); node.set(qn('w:type'), 'dxa')

def set_cell_text(cell, text, bold=False, color=None, size=9.5):
    cell.text = ''
    p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
    r = p.add_run(text); r.bold = bold; r.font.name = 'STSong'; r._element.rPr.rFonts.set(qn('w:eastAsia'), 'STSong'); r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor(*color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_margins(cell)

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr(); tblHeader = OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'), 'true'); trPr.append(tblHeader)

def add_table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers)); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.style = 'Table Grid'
    hdr = t.rows[0]; set_repeat_table_header(hdr)
    for i,h in enumerate(headers):
        set_cell_text(hdr.cells[i], h, True, (255,255,255), 9); set_cell_shading(hdr.cells[i], '376092')
    for row in rows:
        cells = t.add_row().cells
        for i,val in enumerate(row): set_cell_text(cells[i], str(val), False, None, 8.8)
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)
    return t

def add_bullet(doc, text):
    p=doc.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=Pt(2); p.paragraph_format.left_indent=Cm(0.65); p.paragraph_format.first_line_indent=Cm(-0.35); p.add_run(text)

def add_body(doc, text):
    p=doc.add_paragraph(); p.paragraph_format.first_line_indent=Cm(0.74); p.paragraph_format.space_after=Pt(4); p.add_run(text); return p

def add_heading(doc, text, level=1):
    p=doc.add_paragraph(style=f'Heading {level}'); p.add_run(text); return p

def add_note(doc, text):
    p=doc.add_paragraph(); p.paragraph_format.left_indent=Cm(0.35); p.paragraph_format.right_indent=Cm(0.35); p.paragraph_format.space_after=Pt(5)
    r=p.add_run(text); r.italic=True; r.font.color.rgb=RGBColor(89,89,89); r.font.size=Pt(9)

doc=Document()
sec=doc.sections[0]; sec.page_width=Cm(21); sec.page_height=Cm(29.7); sec.top_margin=Cm(2.0); sec.bottom_margin=Cm(1.8); sec.left_margin=Cm(2.2); sec.right_margin=Cm(2.2)
styles=doc.styles
normal=styles['Normal']; normal.font.name='STSong'; normal._element.rPr.rFonts.set(qn('w:eastAsia'),'STSong'); normal.font.size=Pt(10.5); normal.paragraph_format.line_spacing=1.18
for n,size,color in [('Heading 1',14,(31,78,121)),('Heading 2',11.5,(31,78,121))]:
    s=styles[n]; s.font.name='Heiti SC'; s._element.rPr.rFonts.set(qn('w:eastAsia'),'Heiti SC'); s.font.size=Pt(size); s.font.bold=True; s.font.color.rgb=RGBColor(*color); s.paragraph_format.space_before=Pt(8); s.paragraph_format.space_after=Pt(4); s.paragraph_format.keep_with_next=True
styles['List Bullet'].font.name='STSong'; styles['List Bullet']._element.rPr.rFonts.set(qn('w:eastAsia'),'STSong'); styles['List Bullet'].font.size=Pt(10)

# Header/footer
header=sec.header.paragraphs[0]; header.alignment=WD_ALIGN_PARAGRAPH.RIGHT; hr=header.add_run('研究方案（伦理审查申请稿）'); hr.font.size=Pt(8); hr.font.color.rgb=RGBColor(128,128,128)
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER; fr=footer.add_run('版本号：V1.0（伦理批准信息更新于2026年08月27日）'); fr.font.size=Pt(8); fr.font.color.rgb=RGBColor(128,128,128)

p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(18); p.paragraph_format.space_after=Pt(12)
r=p.add_run('研究方案'); r.bold=True; r.font.name='Heiti SC'; r._element.rPr.rFonts.set(qn('w:eastAsia'),'Heiti SC'); r.font.size=Pt(22); r.font.color.rgb=RGBColor(31,78,121)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('重症非创伤性蛛网膜下腔出血成人患者的早期生理表型与结局'); r.bold=True; r.font.size=Pt(15); r.font.name='STSong'; r._element.rPr.rFonts.set(qn('w:eastAsia'),'STSong')
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(18); r=p.add_run('回顾性、去标识化数据库研究'); r.font.size=Pt(11); r.font.color.rgb=RGBColor(89,89,89)
add_table(doc,['项目字段','填写内容'],[
['项目来源与编号','MIMIC-IV 3.1 / eICU-CRD 2.0；伦理批准号：2026298K'],
['组长单位','待补充'],['项目负责人','待补充'],['承担科室','待补充'],['联系电话','待补充'],['参加单位','主要研究单位：待补充；外部数据库为 PhysioNet 公开的认证访问资源'],['研究年限','待补充（建议按数据访问与伦理批准日期填写）'],['版本号 / 日期','V1.0 / 2026年08月13日（提交前由负责人确认）']], [4.2,12.2])
add_note(doc,'填写说明：本稿依据《重症非创伤性蛛网膜下腔出血成人患者的早期生理表型与结局》中文手稿及电子补充材料整理。伦理批准信息已按作者提供的批件更新；其他标注“待补充”的行政信息和研究团队信息仍需由申办/组长单位核实。')

add_heading(doc,'方 案 摘 要',1)
add_body(doc,'本研究为回顾性队列研究，使用经认证访问的去标识化重症监护数据库 MIMIC-IV 3.1，并以 eICU-CRD 2.0 开展探索性冻结分配评估。研究对象为成年、收治 ICU、符合非创伤性蛛网膜下腔出血（NSAH）识别条件且 ICU 住院至少24小时的患者。研究不改变临床诊疗，不增加检查、用药或随访，不接触患者。')
add_body(doc,'研究将在入 ICU 后0-48小时内提取8项常规生理指标，采用预先记录的缺失处理、变换、标准化、主成分分析（PCA）及 K-means 聚类方法，形成早期神经-全身生理表型。主要结局为住院死亡率；次要结局为 ICU 死亡率和住院时长。早期贫血和红细胞输注为探索性变量。')
add_body(doc,'MIMIC 推导队列包括1,173例独立患者、1,186次 ICU 住院；工作 K=3 分辨率下，P1/P2/P3 住院死亡率分别为6.34%、32.55%和61.11%。eICU 冻结分配评估纳入843例患者，组间住院死亡率呈相同的粗排序。上述结果为观察性关联和方法学探索，不能支持床旁预测、输血阈值决策或治疗因果效应。')

add_heading(doc,'一、研究背景',1)
add_body(doc,'非创伤性蛛网膜下腔出血是高危神经系统急症，常伴意识障碍、循环与呼吸不稳定、肾功能异常、凝血异常、贫血和血小板减少。现有 Hunt-Hess、WFNS 和 GCS 等分级主要描述神经功能，难以同时概括 ICU 中神经与全身生理状态。无监督学习已在脓毒症和急性呼吸窘迫综合征中用于识别具有不同临床特征的亚组，本研究拟将类似思路用于 NSAH 重症患者。')
add_body(doc,'本研究的价值在于：以常规 ICU 记录构建可复现的早期多模态生理表型；描述表型与住院/ICU死亡及住院时长的观察性关联；评估早期贫血关联估计对表型设定的敏感性；并在另一数据库中进行冻结参数的探索性迁移评估。研究结果仅用于科学研究和后续方案设计，不直接用于患者管理。')

add_heading(doc,'二、研究目的',1)
add_heading(doc,'1. 主要目的',2); add_body(doc,'在成年重症 NSAH ICU 住院中，基于入 ICU 后0-48小时的8项常规生理指标，数据驱动地识别早期神经-全身生理表型，并描述各表型与住院死亡率的观察性关联。')
add_heading(doc,'2. 次要目的',2)
for x in ['描述各表型与 ICU 死亡率、住院时长、早期贫血及0-48小时红细胞输注的关系。','探索性评估早期贫血与住院死亡的调整关联是否因表型是否纳入血红蛋白而改变。','将冻结的 MIMIC 来源预处理参数、PCA 投影和表型质心应用于 eICU，评估粗结局排序及结构一致性。','通过 K=2至K=5、完整病例、不同时间窗、去除血红蛋白/INR等敏感性分析评估结果稳健性。']:
    add_bullet(doc,x)

add_heading(doc,'三、研究设计类型、原则与试验步骤',1)
add_heading(doc,'1. 研究设计',2)
add_body(doc,'本研究为回顾性、非干预性、观察性队列研究，采用二次数据分析设计，不进行随机化、盲法、研究用药或临床操作。MIMIC-IV 3.1 用于表型推导；eICU-CRD 2.0 用于冻结迁移的探索性评估。研究分析单位主要为 ICU 住院；同一患者可贡献多次住院，重采样时按 subject_id 分组。')
add_body(doc,'计划样本量为 MIMIC 1,186 次 ICU 住院（1,173例独立患者）和 eICU 843例患者，均由数据库中符合条件且数据可用的全部病例构成，不进行传统前瞻性样本量计算。该样本量用于描述性和探索性模型，不保证验证性效能。')
add_heading(doc,'2. 研究步骤',2)
for x in ['归档本地伦理批准及知情同意豁免文件，并确认 MIMIC/eICU 数据使用培训和协议要求。','从认证访问数据库中按版本固定源表、队列识别算法、时间窗口和变量范围。','构建 NSAH ICU 队列，提取0-48小时8项特征，执行缺失处理、变换、标准化、PCA及 K-means。','冻结 K=3 工作分辨率及 K=2替代分辨率，描述表型特征和结局。','开展探索性 Logistic 关联分析、贫血去血红蛋白敏感性分析和预先列明的结构/时间窗敏感性分析。','将 MIMIC 冻结转换包用于 eICU，不在 eICU 上拟合、调参或再校准；形成去标识化汇总结果。','保存代码版本、哈希、BigQuery 作业溯源和汇总结果，完成研究报告。']:
    add_bullet(doc,x)

add_heading(doc,'四、病例选择',1)
add_heading(doc,'1. 入选标准',2)
for x in ['年龄≥18岁。','有 ICU 住院记录，且 ICU 住院时间至少24小时。','符合非创伤性蛛网膜下腔出血识别条件：MIMIC 使用 ICD-9 430 或 ICD-10 I60.x；eICU 使用 ICD-9 430、入院诊断文本或诊断表条目。','0-48小时8项核心生理变量中缺失不超过2项。','MIMIC 每次符合条件住院保留首次 ICU 住院；eICU 每位患者保留首次 ICU 住院。']:
    add_bullet(doc,x)
add_heading(doc,'2. 排除标准',2)
for x in ['有创伤性蛛网膜下腔出血证据。','MIMIC 中入 ICU 后24小时内记录红细胞输注至少5单位者；该阈值为研究特定排除规则，不作临床定义。eICU 因输血计量单位不一致，不设置该硬排除。','不符合数据使用协议、缺少必要住院/ICU连接键或无法完成去标识化分析者。']:
    add_bullet(doc,x)
add_heading(doc,'3. 剔除标准',2); add_body(doc,'提取后发现患者/住院连接错误、重复记录无法解析、关键时间戳不可信、核心变量超出预设临床合理范围且无法核对，或数据质量不满足分析要求者，予以剔除并记录数量和理由。')
add_heading(doc,'4. 终止研究标准',2); add_body(doc,'本研究不接触患者、不进行干预，因而不存在个体层面的治疗终止标准。若发现数据治理权限失效、隐私/安全事件、关键算法无法审计、源数据库版本变更导致不可比，或伦理委员会/数据提供方要求停止，立即暂停相关数据处理并按规定报告。')

add_heading(doc,'五、研究方法与技术路线',1)
add_heading(doc,'1. 研究用药名称和规格（如涉及用药）',2); add_body(doc,'不涉及研究用药、对照药、安慰剂或研究器械。既往临床治疗记录仅作为观察性协变量或描述性变量，不由本研究分配或改变。')
add_heading(doc,'2. 治疗方案',2); add_body(doc,'不适用。本研究不改变患者接受的诊疗方案，不设治疗组、对照组或干预疗程。')
add_heading(doc,'3. 合并用药',2); add_body(doc,'不适用。数据库中已存在的药物、输液、输血和操作记录仅在必要时用于描述或探索性审计；不得据此向临床提出新的用药或输血建议。')
add_heading(doc,'4. 核心特征与分析流程',2)
add_table(doc,['领域','0-48小时汇总特征','处理/用途'],[
['神经','最低 GCS 运动评分','反映早期神经功能；纳入聚类'],['循环','最低 MAP、最大休克指数','临床范围过滤后纳入聚类'],['呼吸','最低 SpO2','纳入聚类'],['肾脏','最大肌酐','log1p变换后纳入聚类'],['凝血','最大 INR','log1p变换后纳入聚类'],['血液','最低血红蛋白、最低血小板计数','纳入聚类；血红蛋白另用于贫血敏感性分析']], [3.0,5.2,8.2])
add_body(doc,'缺失值使用 MIMIC 推导队列中位数插补；肌酐和 INR 进行 log1p 变换；所有变量使用推导队列均值和标准差标准化。PCA 保留3个主成分（解释56.41%总变异），K-means 使用 random_state=42、n_init=100。工作 K=3 并非唯一最优解，K=2 为结构可接受的替代分辨率。')

add_heading(doc,'六、观察项目与检测时点',1)
add_table(doc,['观察项目','检测/汇总时点','说明'],[
['人口学及住院信息','入 ICU 前或入 ICU 时','年龄、性别、入院类型、住院/ICU标识'],['核心生理特征','入 ICU 后0-48小时','8项变量的预设极值/汇总值'],['病因相关证据','既往诊断/住院记录','NSAH证据等级、动脉瘤诊断/处置证据；作分层或敏感性变量'],['主要结局','同次住院结束时','住院死亡'],['次要结局','同次 ICU/住院结束时','ICU死亡、住院时长'],['探索性暴露','入 ICU 后0-48小时','早期贫血：最低血红蛋白<10 g/dL；红细胞输注记录'],['安全性/隐私','全研究期间','不新增检查；监测数据权限、脱敏和访问日志']], [3.2,4.0,9.2])
add_note(doc,'重要时间边界：死亡或出院可能发生在0-48小时特征判定期间，因此住院死亡分析仅解释为住院期观察关联，不是以48小时为地标的预后预测；不报告从 ICU 入院开始的 Cox 估计。')

add_heading(doc,'七、疗效评定标准',1)
add_body(doc,'本研究为非干预性观察研究，不设“疗效”或治疗成功率。有效性评价替换为研究目标的统计评价：主要为表型组间住院死亡率及其调整后 OR；次要为 ICU 死亡率和住院时长；探索性为贫血/输血描述及贫血-死亡调整关联。')
add_body(doc,'工作 K=3 结果：P1 694次、P2 384次、P3 108次 ICU 住院，住院死亡率分别为6.34%、32.55%、61.11%；以 P1 为参照，P2 和 P3 调整后 OR 分别为7.59（95%CI 5.07-11.36）和21.21（95%CI 12.08-37.26）。eICU 冻结分配后住院死亡率为 P1 5.4%、P2 25.7%、P3 42.7%，仅作探索性迁移描述。')
add_body(doc,'安全性评价不适用药物试验框架；不收集新增不良事件。研究风险评价聚焦于数据隐私、访问权限、误分类和结果误读风险。')

add_heading(doc,'八、不良事件的观察',1)
add_body(doc,'本研究不进行干预、不接触受试者、不增加检查和用药，因此不预期发生由研究程序导致的身体不良事件，也不开展药物因果关系判断。若数据处理过程中发现隐私泄露、未经授权访问、重新识别风险或数据库治理违规，视为数据安全事件，立即停止相关处理、保留审计记录，并按本地伦理委员会、数据提供方和机构信息安全制度报告和处置。')

add_heading(doc,'九、研究的质量控制与质量保证',1)
for x in ['使用固定的 MIMIC-IV 3.1 和 eICU-CRD 2.0 版本、显式 SQL/Python 脚本和阶段化流程；不把关键逻辑仅放在 notebook 中。','对完整表名、连接键、时间窗口、临床合理范围、缺失比例和队列流程计数执行审计。','在聚类前冻结8项特征、预处理规则和 K=2至K=5结构复核方案；死亡率不进入聚类或标签排序。','使用随机种子42、n_init=100、200次按患者分组 bootstrap 和100个替代随机种子进行可复现性评估。','eICU 仅加载版本化 MIMIC 转换参数和质心，不拟合、调参或再校准；转换包不发布患者级数据。','提交前完成代码语法检查、SQL一致性检查、结果汇总和隐私审查；由研究负责人复核最终报告。']:
    add_bullet(doc,x)

add_heading(doc,'十、数据安全监查',1)
add_body(doc,'研究仅使用去标识化、认证访问数据库。研究团队应完成相应培训并遵守 PhysioNet 数据使用协议及本机构信息安全制度。患者级数据不复制到公共仓库，不提交凭据、服务账号密钥或大规模本地导出。公开发布仅限汇总统计、可审计代码和不含敏感转换参数的复现契约；MIMIC 来源转换包作为受访问控制的衍生敏感工件保存，并登记哈希、来源提交和运行溯源。')
add_body(doc,'研究负责人定期检查授权人员、访问日志、脚本版本、输出文件和异常事件。任何可能导致重新识别或未授权披露的事件，立即暂停输出和共享，通知机构数据安全/伦理管理部门及数据提供方，并按要求完成调查、纠正和报告。')

add_heading(doc,'十一、统计学处理',1)
add_body(doc,'统计软件：Python（具体版本在最终运行环境记录中冻结），主要使用 pandas、numpy、scikit-learn、statsmodels 及项目脚本；队列提取使用 BigQuery SQL。分析集为符合队列标准且8项特征缺失不超过2项的 ICU 住院。')
for x in ['连续变量按总体及表型组报告中位数和四分位距；分类变量报告例数和百分比；死亡率使用 Wilson 置信区间。','聚类前执行中位数插补、log1p变换、标准化和 PCA；K-means 比较 K=2-5，报告 silhouette、Calinski-Harabasz、Davies-Bouldin、最小簇大小、bootstrap ARI/Jaccard和随机种子稳定性。','使用探索性 Logistic 回归估计表型、早期贫血及预设协变量与住院死亡的调整 OR 和95%CI；协变量包括年龄、性别、入院类型、NSAH 证据等级、动脉瘤诊断和早期贫血。','因最低血红蛋白同时用于表型和贫血定义，另行去除血红蛋白后重建表型并重复贫血模型；该分析为事后敏感性分析。','所有检验双侧，P值不作多重性校正，解释以效应量、置信区间、敏感性分析和局限性为主；不作因果推断，不估计治疗效应。','eICU 采用冻结分配，仅报告粗结局排序、医院整群 bootstrap 和逐一删除医院结果；de novo 聚类仅作结构敏感性分析，不作为确认性外部验证。']:
    add_bullet(doc,x)

add_heading(doc,'十二、临床研究的伦理学',1)
add_body(doc,'本研究遵循《赫尔辛基宣言》、适用的个人信息保护和数据安全要求，以及 MIMIC-IV/eICU-CRD 的数据使用协议。研究仅使用去标识化二次数据，不接触受试者、不改变诊疗、不新增风险。本项回顾性二次分析经武汉大学中南医院医学伦理委员会批准（批准号：2026298K；批准日期：2026年8月19日）。该伦理委员会豁免了获取个体知情同意的要求，因为研究仅对既有去标识化数据进行二次分析，不涉及直接接触或干预研究参与者。数据保存期限、授权人员范围和本地隐私措辞以批准文件及机构要求为准。')
add_body(doc,'研究结果只作群体层面汇总，不报告可识别个体信息；任何发表、共享或代码发布均需经过隐私和机构合规审查。研究不能用于床旁诊断、预后预测、输血阈值制定或个体治疗决策。')

add_heading(doc,'十三、研究进度',1)
add_table(doc,['阶段','时间','工作内容'],[
['准备与伦理','2026年8月','归档伦理批准/知情同意豁免文件，核验数据协议和培训记录，并补充单位/负责人行政信息'],['队列与变量提取','待补充','执行版本固定的 SQL 队列和0-48小时特征提取，完成 QC'],['表型与统计分析','待补充','完成 PCA/K-means、稳定性、回归和敏感性分析'],['迁移评估与报告','待补充','执行 eICU 冻结分配、汇总结果、隐私审查和研究报告'],['结题与归档','待补充','归档代码、哈希、作业溯源和伦理要求的研究资料']], [3.0,3.4,10.0])

add_heading(doc,'十四、参加人员',1)
add_note(doc,'以下人员信息未出现在参考材料中，请由项目负责人补充后提交。')
add_table(doc,['姓名','职称/专业','任务','GCP培训（时间）'],[['待补充','待补充','项目负责人/总体负责','待补充'],['待补充','待补充','临床方案与伦理联络','待补充'],['待补充','待补充','队列构建与数据质量控制','待补充'],['待补充','待补充','统计分析与结果复核','待补充'],['待补充','待补充','数据安全与合规审查','待补充']], [3.0,3.6,6.0,3.8])

add_heading(doc,'十五、参考文献',1)
refs=[
'Macdonald RL, Schweizer TA. Spontaneous subarachnoid haemorrhage. Lancet. 2017;389:655-666.',
'Hoh BL, et al. 2023 Guideline for the Management of Patients With Aneurysmal Subarachnoid Hemorrhage. Stroke. 2023;54:e314-e370.',
'Chai C-Z, Ho U-C, Kuo L-T. Systemic Inflammation after Aneurysmal Subarachnoid Hemorrhage. Int J Mol Sci. 2023;24:10943.',
'Rosenberg NF, Koht A, Naidech AM. Anemia and transfusion after aneurysmal subarachnoid hemorrhage. J Neurosurg Anesthesiol. 2013;25:66-74.',
'English SW, et al. Liberal or Restrictive Transfusion Strategy in Aneurysmal Subarachnoid Hemorrhage. N Engl J Med. 2025;392:1079-1088.',
'Seymour CW, et al. Derivation, Validation, and Potential Treatment Implications of Novel Clinical Phenotypes for Sepsis. JAMA. 2019;321:2003-2017.',
'Calfee CS, et al. Subphenotypes in acute respiratory distress syndrome. Lancet Respir Med. 2014;2:611-620.',
'Johnson AEW, et al. MIMIC-IV, a freely accessible electronic health record dataset. Sci Data. 2023;10:1.',
'Johnson A, et al. MIMIC-IV, Version 3.1. PhysioNet. 2024. doi:10.13026/kpb9-mt58.',
'Pollard TJ, et al. The eICU Collaborative Research Database. Sci Data. 2018;5:180178.',
'Pollard T, et al. eICU Collaborative Research Database, Version 2.0. PhysioNet. 2019. doi:10.13026/C2WM1R.',
'Hunt WE, Hess RM. Surgical risk as related to time of intervention in the repair of intracranial aneurysms. J Neurosurg. 1968;28:14-20.',
'Teasdale G, Jennett B. Assessment of coma and impaired consciousness. Lancet. 1974;2:81-84.',
'Vincent JL, et al. The SOFA score. Intensive Care Med. 1996;22:707-710.',
'Knaus WA, et al. APACHE II. Crit Care Med. 1985;13:818-829.',
'von Elm E, et al. The STROBE statement. Lancet. 2007;370:1453-1457.',
'Benchimol EI, et al. The RECORD statement. PLoS Med. 2015;12:e1001885.'
]
for i,x in enumerate(refs,1):
    p=doc.add_paragraph(); p.paragraph_format.left_indent=Cm(0.5); p.paragraph_format.first_line_indent=Cm(-0.5); p.paragraph_format.space_after=Pt(2); p.add_run(f'{i}. {x}')

# core properties
doc.core_properties.title='重症非创伤性蛛网膜下腔出血成人患者的早期生理表型与结局：研究方案'
doc.core_properties.subject='伦理审查申请稿'
doc.core_properties.author='待补充'
doc.save(OUT)
print(OUT)
