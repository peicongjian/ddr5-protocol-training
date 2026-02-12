import PyPDF2
import sys

def extract_pdf_text(pdf_path):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            num_pages = len(reader.pages)
            
            print(f"PDF文件 {pdf_path} 包含 {num_pages} 页")
            
            # 读取前10页的内容
            for i in range(min(num_pages, 10)):
                page = reader.pages[i]
                text = page.extract_text()
                
                if text:
                    print(f"\n--- 第 {i + 1} 页 ---\n")
                    # 只输出前500个字符，避免输出太长
                    print(text[:500] + ("..." if len(text) > 500 else ""))
                else:
                    print(f"\n--- 第 {i + 1} 页 ---\n")
                    print("该页无文本内容")
                    
        print("\nPDF文件内容提取完成")
    except FileNotFoundError:
        print(f"错误：文件 {pdf_path} 未找到")
    except Exception as e:
        print(f"错误：{e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        extract_pdf_text(sys.argv[1])
    else:
        # 默认读取用户发送的PDF文件
        extract_pdf_text("/root/.openclaw/media/inbound/JESD79-5C.01_v1.31_DDR5---ee6eba1f-d0c5-4042-9424-73e59d00ad4a.pdf")
