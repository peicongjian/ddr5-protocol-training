import PyPDF2
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def compare_ddr4_ddr5():
    try:
        # 读取DDR4和DDR5的PDF文件
        ddr4_pdf = "/root/.openclaw/media/inbound/JESD79-4D_DDR4---11ccc646-d2a9-4d55-8aca-28144f76faa8.pdf"
        ddr5_pdf = "/root/.openclaw/media/inbound/JESD79-5C.01_v1.31_DDR5---ee6eba1f-d0c5-4042-9424-73e59d00ad4a.pdf"
        
        # 提取DDR4和DDR5的关键信息
        ddr4_info = extract_ddr_info(ddr4_pdf, "DDR4")
        ddr5_info = extract_ddr_info(ddr5_pdf, "DDR5")
        
        # 生成比较图表
        generate_comparison_charts(ddr4_info, ddr5_info)
        
        print("比较图表已生成")
    except Exception as e:
        print(f"错误：{e}")

def extract_ddr_info(pdf_path, ddr_version):
    info = {
        "version": ddr_version,
        "pages": 0,
        "mode_registers": 0,
        "commands": 0,
        "timing_parameters": 0,
        "on_die_ecc": False
    }
    
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            info["pages"] = len(reader.pages)
            
            # 读取目录页以提取模式寄存器、命令和时序参数的数量
            for page_num in range(min(info["pages"], 10)):
                page = reader.pages[page_num]
                text = page.extract_text()
                
                if "Mode Register" in text or "MR" in text:
                    info["mode_registers"] += text.count("MR")
                if "Command" in text:
                    info["commands"] += text.count("Command")
                if "Timing" in text or "tREFI" in text or "tRFC" in text:
                    info["timing_parameters"] += text.count("t")
                if "On-Die ECC" in text or "ECC" in text:
                    info["on_die_ecc"] = True
                    
    except Exception as e:
        print(f"提取{ddr_version}信息时出错：{e}")
        
    return info

def generate_comparison_charts(ddr4_info, ddr5_info):
    # 创建比较数据
    data = pd.DataFrame([ddr4_info, ddr5_info])
    
    # 设置图表风格
    sns.set_style("whitegrid")
    plt.rcParams["figure.figsize"] = (12, 8)
    
    # 绘制模式寄存器数量比较图表
    plt.figure()
    sns.barplot(x="version", y="mode_registers", data=data)
    plt.title("模式寄存器数量比较")
    plt.xlabel("DDR版本")
    plt.ylabel("模式寄存器数量")
    plt.savefig("/root/.openclaw/workspace/mode_registers_comparison.png")
    plt.close()
    
    # 绘制命令数量比较图表
    plt.figure()
    sns.barplot(x="version", y="commands", data=data)
    plt.title("命令数量比较")
    plt.xlabel("DDR版本")
    plt.ylabel("命令数量")
    plt.savefig("/root/.openclaw/workspace/commands_comparison.png")
    plt.close()
    
    # 绘制时序参数数量比较图表
    plt.figure()
    sns.barplot(x="version", y="timing_parameters", data=data)
    plt.title("时序参数数量比较")
    plt.xlabel("DDR版本")
    plt.ylabel("时序参数数量")
    plt.savefig("/root/.openclaw/workspace/timing_parameters_comparison.png")
    plt.close()
    
    # 绘制页面数量比较图表
    plt.figure()
    sns.barplot(x="version", y="pages", data=data)
    plt.title("页面数量比较")
    plt.xlabel("DDR版本")
    plt.ylabel("页面数量")
    plt.savefig("/root/.openclaw/workspace/pages_comparison.png")
    plt.close()
    
    # 绘制片上ECC支持比较图表
    plt.figure()
    sns.barplot(x="version", y="on_die_ecc", data=data)
    plt.title("片上ECC支持比较")
    plt.xlabel("DDR版本")
    plt.ylabel("是否支持片上ECC")
    plt.savefig("/root/.openclaw/workspace/on_die_ecc_comparison.png")
    plt.close()
    
    print("所有图表已生成")

if __name__ == "__main__":
    compare_ddr4_ddr5()
