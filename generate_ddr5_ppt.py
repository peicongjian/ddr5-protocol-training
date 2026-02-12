from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR
from pptx.enum.shapes import MSO_SHAPE_TYPE

import PyPDF2
import re

def generate_ppt():
    # 创建一个PPT文档
    prs = Presentation()

    # 添加封面页
    slide_cover = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide_cover.shapes.title
    title.text = "DDR5 SDRAM 协议培训"
    subtitle = slide_cover.placeholders[1]
    subtitle.text = "基于JESD79-5C.01_v1.31标准"

    # 添加目录页
    slide_index = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_index.shapes.title
    title.text = "目录"
    body_shape = slide_index.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "1. DDR5简介\n2. 封装和引脚定义\n3. 功能定义\n4. 模式寄存器列表\n5. 命令和功能列表\n6. 片上ECC\n7. 时序参数\n8. 总结"

    # 添加简介页
    slide_intro = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_intro.shapes.title
    title.text = "DDR5简介"
    body_shape = slide_intro.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "DDR5是第五代双倍数据速率同步动态随机存取存储器（DDR SDRAM），是DDR4的继任者。它在性能、能效和可靠性方面都有显著提升。\n\n主要改进：\n- 更高的工作频率和内存带宽\n- 引入了Bank Group概念\n- 支持片上ECC\n- 引入了命令/地址奇偶校验\n- 支持温度传感器\n- 降低了工作电压"

    # 添加封装和引脚定义页
    slide_package = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_package.shapes.title
    title.text = "封装和引脚定义"
    body_shape = slide_package.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "DDR5 SDRAM主要采用FBGA封装，支持多种封装尺寸，包括78球、96球、100球等。\n\n工作电压：1.1V（较DDR4降低）\n\n引脚定义：\n- 数据引脚：DQ\n- 地址引脚：A\n- 控制引脚：CS_n、RAS_n、CAS_n、WE_n\n- 时钟引脚：CK_t、CK_c"

    # 添加功能定义页
    slide_features = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_features.shapes.title
    title.text = "功能定义"
    body_shape = slide_features.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "DDR5支持以下功能：\n- 单端和差分信号\n- 数据掩码（DM）和数据选通（DQS）\n- 自动刷新和自刷新\n- 电源管理模式\n- Bank Group概念\n- 片上ECC（On-Die ECC）\n- 命令/地址奇偶校验\n- 温度传感器"

    # 添加模式寄存器列表页
    slide_mode_registers = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_mode_registers.shapes.title
    title.text = "模式寄存器列表"
    body_shape = slide_mode_registers.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "DDR5共有约166个模式寄存器（MR），用于配置内存的各种功能。\n\n主要模式寄存器：\n- MR0：基本配置\n- MR1：时序配置\n- MR2：刷新配置\n- MR3：电源管理配置\n- MR4：突发长度配置\n- MR5-MR166：支持各种高级功能"

    # 添加命令和功能列表页
    slide_commands = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_commands.shapes.title
    title.text = "命令和功能列表"
    body_shape = slide_commands.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "DDR5支持约40个命令，用于控制内存的各种功能。\n\n主要命令：\n- 激活命令（ACT）\n- 预充电命令（PRE）\n- 读命令（READ）\n- 写命令（WRITE）\n- 刷新命令（REF）\n- 自刷新命令（SREF）\n- 其他命令：支持各种高级功能"

    # 添加片上ECC页
    slide_ecc = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_ecc.shapes.title
    title.text = "片上ECC"
    body_shape = slide_ecc.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "DDR5支持片上ECC（On-Die ECC），提供单比特错误纠正（SEC）和双比特错误检测（DED）功能。\n\n片上ECC的优势：\n- 增强了内存的可靠性和数据完整性\n- 可以在正常操作中自动检测和纠正错误\n- 减少了系统级ECC的复杂度"

    # 添加时序参数页
    slide_timing = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_timing.shapes.title
    title.text = "时序参数"
    body_shape = slide_timing.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "DDR5共有约150个时序参数，用于控制内存的各种操作。\n\n主要时序参数：\n- tREFI：刷新间隔时间\n- tRFC：刷新周期时间\n- tRAS：行激活到预充电的时间\n- tRCD：行激活到列访问的时间\n- tCAS：列访问延迟"

    # 添加总结页
    slide_summary = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide_summary.shapes.title
    title.text = "总结"
    body_shape = slide_summary.shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "DDR5是第五代双倍数据速率同步动态随机存取存储器，是DDR4的继任者。它在性能、能效和可靠性方面都有显著提升。\n\n主要改进：\n- 更高的工作频率和内存带宽\n- 引入了Bank Group概念\n- 支持片上ECC\n- 引入了命令/地址奇偶校验\n- 支持温度传感器\n- 降低了工作电压"

    # 保存PPT文档
    prs.save('ddr5_protocol_training.pptx')

if __name__ == "__main__":
    generate_ppt()
