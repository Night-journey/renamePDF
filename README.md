# PDF发票重命名工具

## 项目简介

这个工具用于自动重命名PDF发票文件，根据PDF中的发票单号来命名文件。它会扫描指定文件夹中的所有PDF文件，提取发票单号，然后将文件重命名为发票单号.pdf。

## 功能特点

- 自动扫描文件夹中的所有PDF文件
- 尝试直接从PDF中提取文本
- 如果直接提取失败，使用OCR技术从图像中提取文本（需要安装Tesseract OCR）
- 支持多种发票单号格式（发票单号、发票号码、发票代码）
- 自动重命名文件，避免文件名冲突

## 安装和使用

### 1. 安装依赖

首先，确保已安装Python 3.7或更高版本。然后安装所需的Python包：

```bash
pip install -r requirements.txt
```

### 2. 安装Tesseract OCR和Poppler（可选但推荐）

如果您的PDF文件是图像格式（扫描件），则需要安装Tesseract OCR引擎和Poppler库。请按照INSTALL.md文件中的指南进行安装。

或者，您可以运行以下命令自动安装Poppler：

```bash
python install_poppler.py
```

此脚本会自动下载并安装Poppler到您的用户目录下。

### 3. 运行脚本

将所有PDF发票文件放入6month文件夹中，然后运行：

```bash
python rename_pdf.py
```

## 文件结构

```
renamePDF/
├── 6month/              # 存放PDF发票文件的文件夹
├── rename_pdf.py        # 主脚本文件
├── install_poppler.py   # Poppler自动安装脚本
├── requirements.txt     # Python依赖包列表
├── INSTALL.md          # Tesseract OCR和Poppler安装指南
└── README.md           # 项目说明文件
```

## 注意事项

1. 确保发票单号在PDF中清晰可见
2. 对于图像型PDF，必须安装Tesseract OCR和Poppler才能提取文本
3. 脚本会跳过已存在的文件名，避免覆盖
4. 如果无法提取发票单号，文件将保持原名不变
5. Poppler会自动安装到用户目录下，无需管理员权限

## 故障排除

如果遇到问题，请检查：

1. 是否已安装所有Python依赖包
2. 对于图像型PDF，是否已安装Tesseract OCR和Poppler
3. 发票单号是否在PDF中清晰可见
4. PDF文件是否损坏
5. 如果出现"Unable to get page count. Is poppler installed and in PATH?"错误，请运行`python install_poppler.py`安装Poppler

## 自定义配置

如果需要修改发票单号的识别模式，可以编辑rename_pdf.py文件中的patterns列表：

```python
patterns = [
    r"发票单号[：:\s]*(\d+)",  # 发票单号：1234 或 发票单号 1234
    r"发票号码[：:\s]*(\d+)",  # 发票号码：1234 或 发票号码 1234
    r"发票代码[：:\s]*(\d+)",  # 发票代码：1234 或 发票代码 1234
    # 添加更多模式...
]
```

如果需要修改Poppler的安装路径，可以编辑rename_pdf.py文件中的poppler_path变量：

```python
poppler_path = os.path.join(os.path.expanduser("~"), "poppler", "poppler-24.08.0", "Library", "bin")
```

## 许可证

此项目采用MIT许可证。