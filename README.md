# PDF Merger Automation

A simple, user-friendly Python program that allows you to merge multiple PDF files from a folder. Perfect for combining documents, reports, or any PDF files you need to consolidate into a single file.

## ✨ Features

- **Interactive Interface**: Easy-to-use command-line interface with clear prompts
- **Selective Merging**: Choose specific PDF files to merge from a folder
- **Custom Order**: Merge PDFs in any order you specify
- **Smart Validation**: Comprehensive error handling for invalid inputs
- **Progress Tracking**: Real-time feedback during the merging process
- **Overwrite Protection**: Warns before overwriting existing files
- **Beginner-Friendly**: Well-commented code with detailed explanations

## 📋 Prerequisites

- Python 3.6 or higher
- `pypdf` or `PyPDF2` library

## 🚀 Installation

1. **Clone or download this repository**

2. **Install the required library**:
   ```bash
   pip install pypdf
   ```
   
   Or if you prefer PyPDF2:
   ```bash
   pip install PyPDF2
   ```

## 💻 Usage

1. **Run the program**:
   ```bash
   python pdf_merger.py
   ```

2. **Follow the interactive prompts**:
   - Enter the folder path containing your PDF files
   - View the list of available PDF files
   - Select which files to merge by entering their numbers (comma-separated)
   - Enter a name for the output file
   - The merged PDF will be saved in the same folder

## 📖 Example

```
============================================================
PDF MERGER AUTOMATION
============================================================

Enter the folder path containing PDF files: C:\Users\Documents\PDFs

Scanning folder for PDF files...
Found 5 PDF file(s).

============================================================
Available PDF Files:
============================================================
1. document1.pdf
2. document2.pdf
3. report.pdf
4. summary.pdf
5. notes.pdf
============================================================

Enter the numbers of PDFs to merge (comma separated, e.g., 1,3,2): 1,3,5

You selected 3 file(s) to merge:
  1. document1.pdf
  2. report.pdf
  3. notes.pdf

Enter the output PDF filename (without extension): merged_documents

------------------------------------------------------------
Merging PDFs...
------------------------------------------------------------
[1/3] Adding: document1.pdf
[2/3] Adding: report.pdf
[3/3] Adding: notes.pdf
------------------------------------------------------------
✓ Success! Merged PDF saved as: merged_documents.pdf
  Location: C:\Users\Documents\PDFs\merged_documents.pdf
------------------------------------------------------------

Thank you for using PDF Merger Automation!
```

## 🛠️ Features in Detail

### Error Handling

The program gracefully handles various error scenarios:
- ✅ Invalid folder paths
- ✅ Empty folders (no PDF files)
- ✅ Invalid file number selections
- ✅ Permission errors
- ✅ File already exists warnings
- ✅ Empty output filenames
- ✅ Invalid characters in filenames

### File Selection

- Enter file numbers separated by commas: `1,3,5`
- Merge files in any order you want: `3,1,5`
- Select as many files as needed (minimum 2 files required)

### Output File

- The program automatically adds `.pdf` extension
- Invalid filename characters are replaced with underscores
- Asks for confirmation before overwriting existing files

## 🔧 Troubleshooting

### "Error: pypdf or PyPDF2 library is not installed"
**Solution**: Install the required library using:
```bash
pip install pypdf
```

### "Error: Folder not found"
**Solution**: Make sure you enter the complete, correct path to your folder. You can copy the path from File Explorer.

### "Error: No PDF files found"
**Solution**: Ensure the folder contains at least one `.pdf` file.

### "Error: Please select at least 2 PDF files to merge"
**Solution**: You need to select at least 2 PDF files to perform a merge operation.

## 📁 Project Structure

```
PDF Merger Automation/
│
├── pdf_merger.py          # Main program file
└── README.md              # This file
```

## 🎯 Use Cases

- Combine multiple invoice PDFs into one file
- Merge chapters of a document
- Consolidate reports from different sources
- Combine scanned pages into a single document
- Merge presentation slides

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements!

## 📝 Notes

- PDF files are merged in the exact order you specify
- The original PDF files remain unchanged
- The merged PDF is saved in the same folder as the source files
- Large PDF files may take longer to merge

## ⚠️ Important

- Always keep backups of important PDF files before merging
- Check the merged PDF to ensure all pages are included correctly
- The program does not modify the original PDF files

## 📄 License

This project is open source and available for personal and educational use.

## 🆘 Support

If you encounter any issues or have questions, please review the error messages carefully. The program provides detailed error messages to help diagnose problems.

---

**Made with ❤️ for easy PDF management**
