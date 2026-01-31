# PDF发票重命名工具 - 安装指南

## 必需软件安装

### 1. 安装Tesseract OCR

Tesseract OCR是OCR功能所必需的引擎。请按照以下步骤安装：

#### Windows系统：
1. 下载Tesseract安装程序：
   - 访问 https://github.com/UB-Mannheim/tesseract/wiki
   - 下载适用于Windows的安装程序（例如：tesseract-ocr-w64-setup-5.3.0.20221222.exe）

2. 运行安装程序：
   - 在安装过程中，请确保选择"Chinese (Simplified)"语言包
   - 记住安装路径（通常为 C:\Program Files\Tesseract-OCR）

3. 添加Tesseract到系统环境变量PATH：
   - 右键点击"此电脑"或"计算机"，选择"属性"
   - 点击"高级系统设置"
   - 点击"环境变量"
   - 在"系统变量"中找到"Path"，点击"编辑"
   - 点击"新建"，添加Tesseract的安装路径（例如：C:\Program Files\Tesseract-OCR）
   - 或者创建一个新的系统变量，变量名为`tesseract`，变量值为`C:\Program Files\Tesseract-OCR`
   - 点击"确定"保存所有设置

4. 验证安装：
   - 打开新的命令提示符或PowerShell窗口
   - 输入 `tesseract --version` 验证安装

### 2. 安装Poppler

Poppler是用于PDF渲染的库，`pdf2image`需要它来将PDF转换为图像。

#### Windows系统安装步骤：

1. 下载Poppler：
   - 访问 [Poppler for Windows](http://blog.alivate.com.au/poppler-windows/) 下载预编译的二进制文件
   - 或者从 [Poppler官方仓库](https://github.com/oschwartz10612/poppler-windows/releases/) 下载最新版本

2. 安装Poppler：
   - 下载ZIP文件并解压到一个固定位置（例如：C:\Program Files\poppler）
   - 记住解压路径

3. 配置环境变量：
   - 右键点击"此电脑"或"计算机"，选择"属性"
   - 点击"高级系统设置"
   - 点击"环境变量"
   - 在"系统变量"中，找到并编辑"Path"变量
   - 点击"新建"，添加Poppler的bin目录路径（例如：C:\Program Files\poppler\bin）
   - 或者创建一个新的系统变量，变量名为`poppler`，变量值为`C:\Program Files\poppler\bin`

4. 验证安装：
   - 打开命令提示符或PowerShell
   - 运行命令：`pdfinfo --version`
   - 如果显示版本信息，则表示安装成功

### 3. 安装Python依赖包

在命令提示符或PowerShell中，导航到项目目录并运行：

```
pip install -r requirements.txt
```

## 使用方法

1. 确保所有PDF文件位于rename文件夹中
2. 运行脚本：
   ```
   python rename_pdf.py
   ```
3. 脚本将自动处理所有PDF文件，并根据发票单号重命名它们

## 故障排除

### Tesseract相关问题

**问题**: 运行脚本时提示"Tesseract not found"或类似错误
**解决**: 确保Tesseract已正确安装并添加到系统PATH中

**问题**: OCR识别效果不佳
**解决**: 
- 确保安装了中文语言包(chi_sim)
- 尝试调整OCR参数，在脚本中修改`pytesseract.image_to_string`的参数

### Poppler相关问题

**问题**: 运行脚本时提示"Unable to get page count. Is poppler installed and in PATH?"
**解决**: 确保Poppler已正确安装并添加到系统PATH中

### 其他问题

如果遇到问题，请检查：
1. Tesseract OCR是否正确安装并添加到PATH
2. 是否安装了中文语言包
3. PDF文件是否为图像格式（非文本PDF）
4. 发票单号是否在图像中清晰可见
5. Poppler是否正确安装并添加到PATH