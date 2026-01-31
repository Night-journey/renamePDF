import os
import re
import PyPDF2
from PyPDF2 import PdfReader
import subprocess
import sys

def check_tesseract_installed():
    """
    检查Tesseract OCR是否已安装
    """
    try:
        # 尝试运行tesseract命令
        result = subprocess.run(
            ["C:\\Program Files\\Tesseract-OCR\\tesseract.exe", "--version"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            shell=True
        )
        if result.returncode == 0:
            return True, "C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
        return False, None
    except Exception:
        return False, None

def extract_invoice_number_from_pdf(pdf_path):
    """
    从PDF文件中提取发票单号
    首先尝试直接提取文本，如果失败则使用OCR（如果可用）
    """
    try:
        # 首先尝试直接提取文本
        with open(pdf_path, 'rb') as file:
            pdf_reader = PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            
            # 尝试从直接提取的文本中查找发票单号
            invoice_number = find_invoice_number_in_text(text)
            if invoice_number:
                return invoice_number
        
        # 如果直接提取文本失败，尝试使用OCR（如果已安装）
        if check_tesseract_installed():
            print(f"直接文本提取失败，对 {os.path.basename(pdf_path)} 使用OCR...")
            return extract_invoice_number_with_ocr(pdf_path)
        else:
            print(f"警告: 无法从 {os.path.basename(pdf_path)} 中提取文本。")
            print("提示: PDF可能是图像格式，请安装Tesseract OCR以启用OCR功能。")
            print("安装指南请查看INSTALL.md文件。")
            return None
    except Exception as e:
        print(f"处理文件 {pdf_path} 时出错: {e}")
        return None

def find_invoice_number_in_text(text):
    """
    从文本中查找发票单号
    """
    if not text or not text.strip():
        return None
        
    # 使用正则表达式查找发票单号
    patterns = [
        r"发票单号[：:\s]*(\d+)",  # 发票单号：1234 或 发票单号 1234
        r"发票号码[：:\s]*(\d+)",  # 发票号码：1234 或 发票号码 1234
        r"发票代码[：:\s]*(\d+)",  # 发票代码：1234 或 发票代码 1234
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1)
    
    # 如果没有找到标准格式，尝试查找任何可能的数字序列
    # 这里假设发票单号是一个较长的数字序列（通常8位或更多）
    numbers = re.findall(r'\d{8,}', text)
    if numbers:
        return numbers[0]
        
    return None

def extract_invoice_number_with_ocr(pdf_path):
    """
    使用OCR从PDF中提取发票单号
    """
    try:
        # 动态导入OCR相关库，以避免在未安装Tesseract时出错
        global pytesseract, convert_from_path
        import pytesseract
        from pdf2image import convert_from_path
        
        # 检查Tesseract是否可用
        tesseract_available, tesseract_path = check_tesseract_installed()
        if not tesseract_available:
            return None
        
        # 设置Tesseract路径
        pytesseract.pytesseract.tesseract_cmd = tesseract_path
        
        # 将PDF转换为图像，指定poppler路径
        poppler_path = os.path.join(os.path.expanduser("~"), "poppler", "poppler-24.08.0", "Library", "bin")
        images = convert_from_path(pdf_path, poppler_path=poppler_path)
        
        # 对每个图像进行OCR处理
        for i, image in enumerate(images):
            # 使用pytesseract进行OCR识别
            text = pytesseract.image_to_string(image, lang='chi_sim+eng', config='--psm 6')  # 使用简体中文和英文识别
            
            # 从识别的文本中查找发票单号
            invoice_number = find_invoice_number_in_text(text)
            if invoice_number:
                return invoice_number
        
        return None
    except ImportError:
        print("错误: 缺少OCR相关库。请运行 'pip install -r requirements.txt' 安装依赖。")
        return None
    except Exception as e:
        print(f"OCR处理文件 {pdf_path} 时出错: {e}")
        return None

def rename_pdfs_with_invoice_numbers(folder_path):
    """
    重命名文件夹中的所有PDF文件，使用提取的发票单号作为新文件名
    递归处理所有子文件夹中的PDF文件
    """
    # 检查Tesseract是否安装
    if not check_tesseract_installed():
        print("警告: Tesseract OCR未安装。")
        print("对于图像型PDF，将无法提取文本。")
        print("请按照INSTALL.md中的指南安装Tesseract OCR。")
        print()
    
    # 递归获取文件夹及其子文件夹中的所有PDF文件
    pdf_files = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.pdf'):
                pdf_files.append((root, file))
    
    if not pdf_files:
        print("文件夹中没有找到PDF文件")
        return
    
    print(f"找到 {len(pdf_files)} 个PDF文件")
    
    # 处理每个PDF文件
    for root, pdf_file in pdf_files:
        old_path = os.path.join(root, pdf_file)
        print(f"正在处理: {os.path.relpath(old_path, folder_path)}")
        
        # 提取发票单号
        invoice_number = extract_invoice_number_from_pdf(old_path)
        
        if invoice_number:
            # 创建新文件名
            new_filename = f"{invoice_number}.pdf"
            new_path = os.path.join(root, new_filename)
            
            # 检查新文件名是否已存在
            if os.path.exists(new_path):
                print(f"警告: 文件 {new_filename} 已存在，跳过重命名 {pdf_file}")
                continue
            
            # 重命名文件
            try:
                os.rename(old_path, new_path)
                print(f"成功: {pdf_file} -> {new_filename}")
            except Exception as e:
                print(f"重命名 {pdf_file} 时出错: {e}")
        else:
            print(f"警告: 无法从 {pdf_file} 中提取发票单号")

if __name__ == "__main__":
    # 指定包含PDF文件的文件夹路径
    folder_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rename")
    
    print(f"开始处理文件夹: {folder_path}")
    rename_pdfs_with_invoice_numbers(folder_path)
    print("处理完成")