# 📄 PDF Merge & Compress Tool

A simple Python-based utility for **merging multiple PDF files** and **compressing large PDFs** using Ghostscript.  
Designed for macOS (works on Linux/Windows with minor adjustments).

This project contains two standalone scripts:

- **`merge_files.py`** — merges multiple PDFs from a folder
- **`compress_pdf.py`** — compresses a PDF using Ghostscript with selectable quality levels

---

## 🚀 Features

### ✔ Merge PDF Files
- Automatically scans the `files/` directory
- Merges all PDFs into a single output file
- Supports **custom merge order**

### ✔ Compress PDF Files
- Uses Ghostscript to significantly reduce PDF file size
- Quality levels:
  - **screen** → maximum compression
  - **ebook** → balanced
  - **printer** → high quality
- Ideal for invoices, statements, and reports

### ✔ Easy Terminal Usage
Run both scripts independently from the command line.

---

## 📁 Project Structure
```
📁 project/
 ├── 📂 files/
 │    ├── 📄 file1.pdf
 │    ├── 📄 file2.pdf
 │    └── 📄 file3.pdf
 ├── 📂 output/
 │    └── 📄 merged.pdf
 ├── 🐍 merge_files.py
 ├── 🐍 compress_pdf.py
 └── 📘 README.md
```


---

## 🔧 Requirements

### **Python Libraries**
Install:

```bash
pip install PyPDF2
brew install ghostscript
gs --version
```

## 🧩 Usage

### **Merge PDF Files**
Place the PDFs you want to merge inside the files/ folder.
Order them using 01, 02, 03 ...
```bash
python3 merge_files.py
```
The merge file will be created at:
```bash
output/merged.pdf
```

### **Compress a PDF File**
```bash
python3 compress_pdf.py input.pdf output.pdf [quality]
```
*Quality options*:
- ebook (default) - medium compression
- screen - smallest file
- printer - higher quality

## 📝 Script Descriptions
**merge_files.py**
- Merges all .pdf files inside /files
- Creates the /output folder automatically
- Saves result as output/merged.pdf

**compress_pdf.py**
- Compresses a given PDF using Ghostscript
- Accepts CLI arguments for input, output, and quality
- Validates that the input file exists

## 📌 License
Free to use and modify.