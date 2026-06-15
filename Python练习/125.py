from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ========== 全局默认样式 ==========
style = doc.styles['Normal']
style.font.name = '宋体'
style.font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(4)

for lv in range(1, 4):
    h = doc.styles[f'Heading {lv}']
    h.font.name = '黑体'
    h.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    h.font.color.rgb = RGBColor(0, 0, 0)
    h.font.bold = True
    h.font.size = {1: Pt(22), 2: Pt(16), 3: Pt(14)}[lv]
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(6)


# ========== 工具函数 ==========
def add_para(text, bold=False, italic=False, size=12, color=None, align=None):
    """添加普通段落"""
    p = doc.add_paragraph()
    if align:
        p.alignment = align
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.name = '宋体'
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    if color:
        run.font.color.rgb = color
    return p


def add_red_para(text, size=12):
    """添加红色高亮段落（黄底红字加粗）"""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = True
    run.font.color.rgb = RGBColor(204, 0, 0)
    run.font.name = '宋体'
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    # 黄色底色
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), 'FFFF00')
    run.element.rPr.append(shd)
    return p


def add_mixed_para(segments):
    """添加混合格式段落。segments = [(text, red_highlight), ...]"""
    p = doc.add_paragraph()
    for text, is_red in segments:
        run = p.add_run(text)
        run.font.size = Pt(12)
        run.font.name = '宋体'
        run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        if is_red:
            run.bold = True
            run.font.color.rgb = RGBColor(204, 0, 0)
            shd = OxmlElement('w:shd')
            shd.set(qn('w:val'), 'clear')
            shd.set(qn('w:color'), 'auto')
            shd.set(qn('w:fill'), 'FFFF00')
            run.element.rPr.append(shd)
    return p


def add_bullet(text, size=12):
    """添加项目符号段落"""
    p = doc.add_paragraph(text, style='List Bullet')
    for run in p.runs:
        run.font.size = Pt(size)
    return p


def add_table(headers, rows):
    """添加表格"""
    t = doc.add_table(rows=1 + len(rows), cols=len(headers), style='Light Grid Accent 1')
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = h
        for para in c.paragraphs:
            for run in para.runs:
                run.bold = True
                run.font.size = Pt(11)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            c = t.rows[ri + 1].cells[ci]
            c.text = val
            for para in c.paragraphs:
                for run in para.runs:
                    run.font.size = Pt(11)
    doc.add_paragraph()


# =====================================================
#                        封  面
# =====================================================
for _ in range(6):
    doc.add_paragraph()

add_para('人工智能结课报告', bold=True, size=28, align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
add_para('—— 从基础概念到应用场景的系统学习', italic=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER)

for _ in range(3):
    doc.add_paragraph()

for line in ['课程名称：_______________', '学生姓名：_______________', '学　　号：_______________', '提交日期：_______________']:
    add_para(line, size=14, align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# =====================================================
#                        目  录
# =====================================================
add_para('目  录', bold=True, size=22, align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()

toc = [
    ('上篇：人工智能基础理论', 1),
    ('  一、人工智能的定义与学派', 2),
    ('  二、人工智能的发展历程', 2),
    ('  三、AIGC：内容生产的范式变革', 2),
    ('  四、人工智能的展望与正确使用', 2),
    ('中篇：核心概念与技术基础', 1),
    ('  五、算法、算力与数据', 2),
    ('  六、机器学习与深度学习', 2),
    ('  七、大语言模型', 2),
    ('  八、智能体', 2),
    ('下篇：应用场景与实践', 1),
    ('  九、应用场景一：智能客服系统', 2),
    ('  十、应用场景二：智能数据分析与决策辅助', 2),
    ('  十一、应用场景三：智能内容创作与知识管理', 2),
    ('总结与展望', 1),
    ('  十二、总结', 2),
    ('  十三、展望', 2),
]
for item, lv in toc:
    add_para(item, bold=(lv == 1), size=13 if lv == 1 else 12)

doc.add_page_break()

# =====================================================
#           上篇：人工智能基础理论
# =====================================================
doc.add_heading('上篇：人工智能基础理论', level=1)

# ── 一、人工智能的定义与学派 ──
doc.add_heading('一、人工智能的定义与学派', level=2)

doc.add_heading('1.1 定义的起源与演变', level=3)
add_para('"人工智能"一词诞生于1956年达特茅斯会议，初始定义为"研究如何使机器表现得像人类一样聪明的一门科学和工程"。这一定义以人类智能为参照标准，将机器智能的目标锚定在对人类认知能力的模拟上。随着技术发展，人工智能的内涵不断扩展——它不再仅仅是技术问题，更成为社会治理问题。')

add_para('【个人看法】', bold=True)
add_para('经典定义以人类智能为唯一标尺存在局限。现代AI在数据处理、模式识别上早已超越人类，在常识推理和情感理解上又远不及人类。更准确的理解应是：人工智能是一种在特定维度上模拟、延伸甚至超越人类能力的技术系统，而非简单的"人造大脑"。')

doc.add_heading('1.2 三大学派', level=3)
add_para('围绕"如何实现智能"这一核心问题，学界形成了三大学派：')
add_bullet('符号主义：主张通过逻辑规则和知识表示实现智能，优势在于可解释性强，但难以处理不确定性。')
add_bullet('连接主义：以神经网络模拟人脑学习，深度学习的兴起正是其胜利，但"黑箱"特性使可解释性较弱。')
add_bullet('行为主义：强调智能体与环境的交互，通过感知—行动的直接映射实现智能行为，强化学习是其典型代表。')

add_para('【个人看法】', bold=True)
add_para('三大学派并非对立，而是互补。当前最前沿的AI系统往往是多学派融合——大语言模型以连接主义为基础，推理能力的增强则越来越多地借鉴符号主义思路。未来真正的通用人工智能，大概率需要三者的深度整合。')

add_red_para('🔴 需补充内容：PPT中关于认知科学六大学科（哲学、心理学、人类学、语言学、计算机科学、神经科学）如何具体影响AI研究未展开，建议查阅相关资料后补充。')

# ── 二、人工智能的发展历程 ──
doc.add_heading('二、人工智能的发展历程', level=2)

doc.add_heading('2.1 探索期（20世纪50年代—70年代末）', level=3)
add_para('以1956年达特茅斯会议为起点，诞生了第一个AI程序"逻辑理论家"和早期神经网络模型"感知机"。图灵于1950年提出的"图灵测试"——通过文字对话判断机器是否具有智能——至今仍是经典标准。这一阶段的乐观预期因计算能力限制和对智能复杂性的低估而很快遇冷。')

doc.add_heading('2.2 弱人工智能期（20世纪80年代初—21世纪10年代初）', level=3)
add_para('"弱"并非指能力弱，而是指专注于特定领域、不具备通用智能。1997年深蓝击败国际象棋冠军、2011年沃森在问答节目中战胜人类选手，证明了AI在特定任务上的强大能力，但其应用仍局限于狭窄领域。')

doc.add_heading('2.3 强人工智能期（21世纪10年代至今）', level=3)
add_para('以深度学习突破为标志，推动了自动驾驶、智能助手和生成式AI的广泛应用。大语言模型的出现已展现出令人惊叹的通用能力，但从严格意义上讲，当前AI仍处于从弱到强的过渡阶段。')

add_para('【个人看法】', bold=True)
add_para('弱人工智能期的最大贡献不是某个具体成果，而是确立了一个务实认知——在可预见的时间内，AI更适合作为"工具"而非"替代者"。这种认知比早期的过度乐观更有价值。')

# ── 三、AIGC ──
doc.add_heading('三、AIGC：内容生产的范式变革', level=2)

add_para('AIGC（人工智能生成内容）是指通过人工智能技术自动创作文字、图像、音频、视频等内容。《AIGC白皮书》将其定义为"既是一类内容，又是一种内容生产方式，还是用于内容自动化生成的一类技术集合"——这三重定义揭示了AIGC作为产品、方法和技术体系的多重属性。')

doc.add_heading('3.1 内容创作演进路径', level=3)
add_bullet('PGC（专业生产）：内容由专业机构垄断。')
add_bullet('UGC（用户生产）：互联网赋予每个人创作能力。')
add_bullet('AIGC（AI生产）：AI成为新的生产主体，大幅降低创作门槛和成本。')

add_para('【个人看法】', bold=True)
add_para('这三者并非替代关系，而是叠加共存。AIGC的优势在于效率和规模，但在创意性、情感深度和价值判断方面，人类创作者仍不可替代。真正需要警惕的是：当AIGC内容泛滥时，信息质量和真实性将成为严峻挑战。')

add_red_para('🔴 需补充内容：AIGC的核心技术原理（Transformer、扩散模型等）未详述，建议查阅相关资料后补充。')

# ── 四、展望与正确使用 ──
doc.add_heading('四、人工智能的展望与正确使用', level=2)

doc.add_heading('4.1 超人工智能与未来方向', level=3)
add_para('超人工智能是指在所有任务上表现都超越人类的AI系统，目前尚未实现。未来AI将在多模态内容创作、智能城市等领域深入应用，对生活的影响主要体现在以下四个方向：')
add_bullet('生活自动化')
add_bullet('教育个性化')
add_bullet('医疗公平化')
add_bullet('交通立体化')

add_para('【个人看法】', bold=True)
add_para('展望应保持审慎乐观。以教育个性化为例，AI可提供定制化学习路径，但教育的本质还包含社会化、情感发展和价值观塑造，这些是AI难以替代的。技术乐观主义需要与人文关怀相结合。')

doc.add_heading('4.2 正确使用AI', level=3)
add_para('正确使用AI的关键在于批判性思维——这不是对AI的否定，而是理性认知。AI的情感局限、偏见误导和伦理隐私风险是客观存在的，使用时既应善用其优势，也要保持警惕。AI是工具而非权威，是助手而非决策者。')

add_red_para('🔴 需补充内容：批判性看待AI的三个维度（情感局限、偏见误导、伦理隐私）各值得展开分析。建议查阅相关资料后补充。')

doc.add_page_break()

# =====================================================
#          中篇：核心概念与技术基础
# =====================================================
doc.add_heading('中篇：核心概念与技术基础', level=1)

# ── 五、算法、算力与数据 ──
doc.add_heading('五、算法、算力与数据', level=2)
add_para('人工智能的运行依赖三大核心要素：算法、算力与数据。')
add_bullet('算法：是人工智能的核心，决定了计算机如何从数据中学习、推理并做出决策。')
add_bullet('算力：是算法运行的物理基础，尤其GPU因其强大的并行计算能力，在模型训练中起到关键支撑作用。')
add_bullet('数据：是模型学习的原材料，其质量和多样性直接决定了模型的预测准确程度。')
add_para('三者缺一不可——没有优质数据，再精巧的算法也无法产出可靠结果；没有充足算力，再好的算法也只能停留在理论层面。')

# ── 六、机器学习与深度学习 ──
doc.add_heading('六、机器学习与深度学习', level=2)
add_para('机器学习是人工智能的重要分支，使计算机能够基于数据自动学习规律并做出预测或决策。深度学习作为机器学习的子集，其核心是利用多层神经网络自动从数据中提取高层次抽象特征。')
add_para('三者的关系可以概括为：机器学习是整体技术范式，深度学习是其中最有效的方法之一，而神经网络则是深度学习实现的核心工具。')
add_para('当前最具代表性的深度学习架构是Transformer，它通过自注意力机制捕捉数据中的长距离依赖关系，已成为大语言模型的底层技术基础。')

# ── 七、大语言模型 ──
doc.add_heading('七、大语言模型', level=2)
add_para('大语言模型（LLM）作为人工智能领域的核心技术，能够理解和生成自然语言。其工作流程包括：')
add_bullet('文本向量化')
add_bullet('特征提取')
add_bullet('概率预测与生成')
add_bullet('内容输出')

add_para('大语言模型的六个显著特点：', bold=True)
add_bullet('参数规模大')
add_bullet('预训练与微调')
add_bullet('上下文理解')
add_bullet('多模态融合')
add_bullet('涌现能力强')
add_bullet('应用场景广')

# ── 八、智能体 ──
doc.add_heading('八、智能体', level=2)
add_para('智能体代表了人工智能从工具向助手的进化方向。智能体是一种能够感知环境、分析信息并采取行动的系统，通过模拟人类的认知行为和决策方法来完成复杂任务。')

add_para('智能体的六大基本特征：', bold=True)
add_bullet('自主性')
add_bullet('互动性')
add_bullet('自主学习')
add_bullet('目标导向性')
add_bullet('适应性')
add_bullet('多模态融合性')

add_para('智能体的工作原理遵循"学习—感知—决策—执行"四个步骤，形成完整的闭环。与传统软件依赖固定规则和预设逻辑不同，智能体能够根据环境变化动态调整任务执行方式。')

doc.add_page_break()

# =====================================================
#          下篇：应用场景与实践
# =====================================================
doc.add_heading('下篇：应用场景与实践', level=1)

# ── 九、智能客服系统 ──
doc.add_heading('九、应用场景一：智能客服系统', level=2)

doc.add_heading('9.1 场景描述', level=3)
add_para('智能客服是大语言模型与智能体技术融合的典型应用场景。传统客服依赖人工坐席，面临响应慢、成本高、服务质量不稳定等问题。基于大语言模型的智能客服系统能够理解用户的自然语言输入，结合上下文进行多轮对话，并自主完成问题解答、工单创建、服务转接等任务。')

doc.add_heading('9.2 核心技术与工具', level=3)
add_bullet('大语言模型：作为智能客服的"大脑"，负责理解用户意图并生成回复。其上下文理解能力使客服能够处理多轮对话。')
add_bullet('提示词工程：通过设计结构化的提示词（明确任务、介绍背景、设定角色、规定限制条件等），将通用大语言模型定制为专业的客服助手。')
add_bullet('智能体架构：具备感知—决策—执行能力。它能感知用户情绪变化，决策是否需要转接人工，并自主执行查询订单、发起退款等操作。')

doc.add_heading('9.3 应用原理与优势', level=3)
add_red_para('🔴 （需结合本专业补充）在本专业领域中，智能客服系统的应用原理是：通过将专业领域知识嵌入大语言模型的提示词或微调数据中，使模型具备行业特定的问题解答能力。')
add_para('其核心优势在于：')
add_bullet('7×24小时不间断服务，突破了人工客服的时间限制。')
add_bullet('响应一致性，避免了人工客服因疲劳或情绪导致的服务质量波动。')
add_bullet('规模化处理能力，可同时响应大量用户请求。')

# ── 十、智能数据分析与决策辅助 ──
doc.add_heading('十、应用场景二：智能数据分析与决策辅助', level=2)

doc.add_heading('10.1 场景描述', level=3)
add_para('在各行业中，从业者需要面对大量数据并从中提取有价值的信息以支撑决策。传统的数据分析依赖专业人员使用统计工具手动完成，门槛高、效率低。基于大语言模型和智能体的数据分析系统，能够通过自然语言交互完成数据清洗、统计分析、趋势预测和报告生成等工作。')

doc.add_heading('10.2 核心技术与工具', level=3)
add_bullet('机器学习与深度学习：机器学习算法能够从历史数据中自动识别模式和规律；深度学习模型（如循环神经网络RNN）擅长处理时间序列数据中的长距离依赖关系，适用于趋势预测类任务。')
add_bullet('数据标注与预处理：高质量的数据是分析结果可靠性的前提。数据标注为原始数据添加明确标签，使模型能够从中学习到有意义的特征。结构化数据便于直接建模，非结构化数据则需要先进行向量化处理。')
add_bullet('大语言模型与提示词工程：用户通过自然语言描述分析需求，大语言模型将需求转化为具体的分析步骤。提示词工程中的"任务分解"技巧尤为重要。')

doc.add_heading('10.3 应用原理与优势', level=3)
add_red_para('🔴 （需结合本专业补充）在本专业中，智能数据分析的应用原理是：将本专业的数据特征与机器学习模型相结合，通过训练使模型学会识别数据中的专业模式。')
add_para('其优势在于：')
add_bullet('降低分析门槛：非技术人员也能通过自然语言完成复杂分析。')
add_bullet('提升分析效率：原本需要数小时的分析工作可在分钟级别完成。')
add_bullet('减少人为偏差：算法基于数据本身进行判断，避免了主观经验带来的分析盲区。')

# ── 十一、智能内容创作与知识管理 ──
doc.add_heading('十一、应用场景三：智能内容创作与知识管理', level=2)

doc.add_heading('11.1 场景描述', level=3)
add_para('在知识密集型行业中，从业者需要持续进行内容创作（撰写报告、方案、文案等）和知识管理（整理文档、归纳信息、建立知识库）。基于智能体的内容创作系统能够根据用户需求自动生成初稿、优化文本、整理知识结构，将从业者从重复性文字工作中解放出来。')

doc.add_heading('11.2 核心技术与工具', level=3)
add_bullet('大语言模型的文本生成能力：通过概率预测与生成机制，能够根据上文预测下一个最可能的词元，逐步生成连贯的文本内容。')
add_bullet('智能体的自主决策能力：智能体能够自主规划创作流程——先分析需求、再搜集资料、然后生成初稿、最后自我审查和优化。')
add_bullet('多模态融合：现代智能体平台支持文本、图像、音频等多种模态的输入与输出，使内容创作不再局限于纯文字。')

doc.add_heading('11.3 应用原理与优势', level=3)
add_red_para('🔴 （需结合本专业补充）在本专业中，智能内容创作的应用原理是：通过提示词工程将本专业的写作规范、术语体系和逻辑框架注入大语言模型，使其生成的内容符合专业标准。')
add_para('其优势在于：')
add_bullet('加速创作流程：初稿生成时间从数小时缩短至数分钟。')
add_bullet('知识沉淀与复用：智能体可将散落的专业知识系统化整理，形成可复用的知识库。')
add_bullet('质量基线保障：即使缺乏资深人员指导，智能体也能生成符合基本专业标准的内容。')

add_red_para('🔴 需补充内容：三个应用场景的优势和原理部分需要结合具体专业展开。此外，如专业有特定的行业软件或数据平台（如金融的Wind终端、医学的影像系统、工程的CAD工具等），也应补充到技术工具部分，使报告更具专业针对性。')

doc.add_page_break()

# =====================================================
#              总结与展望
# =====================================================
doc.add_heading('总结与展望', level=1)

# ── 十二、总结 ──
doc.add_heading('十二、总结', level=2)

doc.add_heading('12.1 理论认知的建立', level=3)
add_para('本课程从人工智能的基础概念出发，系统学习了其工作原理、大语言模型与提示词工程、智能体等核心内容。人工智能并非单一技术，而是由算法、算力与数据三大要素协同驱动的技术体系。在算法层面，机器学习、深度学习与神经网络构成了层层递进的技术栈。大语言模型通过Transformer架构实现了对语言复杂特性的深度捕捉，展现出参数规模大、上下文理解、多模态融合和涌现能力强等显著特点。智能体则代表了人工智能从工具向助手的进化方向，其"学习—感知—决策—执行"的闭环工作原理，使人工智能具备了自主完成复杂任务的能力。')

doc.add_heading('12.2 实践能力的培养', level=3)

add_para('（1）神经网络可视化实验', bold=True)
add_para('通过三阶段对比验证了深度学习的核心机制：线性模型无法拟合非线性可分数据；仅扩展输入特征维度无法替代模型内部的非线性变换；激活函数类型与隐含层容量的协同作用才是模型表达高阶非线性的关键。ReLU、Tanh、Sigmoid三种激活函数表现出截然不同的训练特性。当隐含层神经元增至12个后，ReLU模型的震荡明显抑制，验证了"非线性能力＝激活函数特性×模型容量"这一核心规律。')

add_para('（2）食物图片分类实验与年收入判断实验', bold=True)
add_para('食物分类实验基于轻量级MobileNet模型，通过图像缩放、归一化与数据增强等预处理手段，以交叉熵为损失函数、Adam优化器迭代更新参数，最终实现了多类别食物的准确分类。年收入判断实验则基于逻辑回归模型，通过缺失值填充、独热编码、特征标准化等特征工程手段，完成了二分类预测任务。两个实验共同揭示了一个重要规律：数据预处理和特征工程对模型性能的影响，往往不亚于模型选择本身。')

add_para('（3）Coze平台实验', bold=True)
add_para('知识卡片工作流实验展示了如何通过串联大模型节点、排版节点和图片生成节点，将简单的知识点输入自动转化为图文并茂的知识卡片。Python知识库搭建实验则实践了RAG（检索增强生成）技术，通过将PDF文档解析、分段、向量化后存入知识库，使智能体能够基于专业资料进行精准问答，有效解决了大语言模型"知识过时"和"幻觉"问题。')

doc.add_heading('12.3 思维层面的转变', level=3)
add_para('智能体的出现意味着用户不再需要掌握复杂的技术工具，只需用自然语言描述需求，AI便能自主规划并执行。这种变化的核心意义在于：专业知识的价值正在从"如何操作"转向"如何判断"——知道什么该做、什么不该做、结果是否合理，比知道如何具体执行变得更加重要。')
add_para('同时，课程也让我认识到人工智能并非万能。大语言模型存在"幻觉"问题，会生成看似合理但实际错误的内容；智能体虽然降低了使用门槛，但也带来了过度依赖和安全风险等新挑战。保持批判性思维，在善用AI优势的同时警惕其局限，是每一位AI使用者应有的态度。')

# ── 十三、展望 ──
doc.add_heading('十三、展望', level=2)

add_para('第一，从"通用工具"到"专业助手"的转变将加速。', bold=True)
add_para('随着RAG技术、工作流编排和多模态能力的进一步成熟，未来每个行业、每个岗位都将拥有高度定制化的AI助手。掌握"如何为自己的工作场景设计和优化AI工具"将成为一项通用的职业素养。')

add_para('第二，人机协作模式将从"指令—执行"进化为"目标—自治"。', bold=True)
add_para('智能体的自主决策能力正在不断增强，未来我们将更多地以"设定目标、监督结果"的方式与AI协作，而具体的执行过程将由AI自主完成。这对我们的判断力和监督能力提出了更高要求。')

add_para('第三，人工智能的伦理与治理将成为不可回避的议题。', bold=True)
add_para('随着AI能力的增强，数据隐私、算法偏见、信息真实性等问题将愈发突出。技术的发展必须与伦理规范和制度建设同步推进。')

add_para('【个人看法】', bold=True)
add_para('本课程最大的价值不在于教会了我某个具体的AI工具或技术，而在于建立了一种"AI思维方式"——面对问题时，先思考哪些环节可以借助AI提效，哪些环节需要人类判断把关，如何在人机协作中发挥各自优势。技术在快速迭代，但理解技术本质、善用技术工具、警惕技术风险的能力，是任何时代都不会过时的素养。')

# ========== 保存 ==========
filename = '人工智能结课报告.docx'
doc.save(filename)
print(f'文档已生成：{filename}')
