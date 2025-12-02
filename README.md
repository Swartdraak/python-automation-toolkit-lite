# Python Automation Toolkit - Lite Public Version

**Free Evaluation Version with 4 Sample Scripts**

This is the lite/demo version of the Python Automation Toolkit. It includes 4 sample scripts to help you evaluate the toolkit before purchasing the full commercial version.

---

## What's Included

```
Lite_Public/
├── src/
│   ├── bulk_file_renamer.py    # Rename files with prefix/suffix
│   ├── folder_organizer.py     # Sort files by type
│   ├── pdf_merger.py           # Merge PDF files
│   └── text_cleaner.py         # Clean text files
├── README.md                   # This file
├── LICENSE.md                  # Demo license
└── UPGRADE_TO_FULL.md          # Full version benefits
```

---

## Quick Start

### 1. Run a Script

```bash
cd src
python bulk_file_renamer.py --help
```

### 2. Try the Examples

```bash
# Rename files with prefix
python bulk_file_renamer.py ./my_folder --prefix "2024_"

# Organize files by type
python folder_organizer.py ~/Downloads

# Merge PDFs (requires: pip install PyPDF2)
python pdf_merger.py doc1.pdf doc2.pdf -o combined.pdf

# Clean a text file
python text_cleaner.py messy.txt --trim --remove-blank -o clean.txt
```

---

## Lite vs Full Version

| Feature | Lite | Full |
|---------|:----:|:----:|
| **Scripts Included** | 4 | 20 |
| **File Renamer** | Basic | Full (patterns, dates, numbers) |
| **Folder Organizer** | 4 categories | 8+ categories, customizable |
| **PDF Merger** | Basic merge | Directory scanning, page info |
| **Text Cleaner** | Basic | Smart quotes, encoding, case |
| **Documentation** | Basic | Complete guide + examples |
| **Sample Files** | ❌ | ✅ |
| **Commercial Use** | ❌ | ✅ |

### Scripts Only in Full Version

- csv_to_excel_converter.py
- simple_web_scraper.py
- website_status_checker.py
- email_format_validator.py
- duplicate_file_finder.py
- image_resizer_batch.py
- log_file_analyzer.py
- keyword_finder_in_files.py
- folder_size_report.py
- backup_folder_zipper.py
- simple_todo_cli.py
- env_template_generator.py
- markdown_to_html.py
- simple_rest_api_client.py
- json_to_csv_converter.py
- daily_notes_timestamped.py

---

## Limitations

This lite version:
- Contains simplified versions of 4 scripts
- Is for **evaluation purposes only**
- Cannot be used for commercial projects
- Cannot be used for client work
- Has limited features compared to full version

---

## Upgrade to Full Version

Ready to unlock all 20 scripts and commercial usage rights?

See **UPGRADE_TO_FULL.md** for details on what you get with the full version.

---

## License

This lite version is licensed for personal, non-commercial evaluation only.

See `LICENSE.md` for complete terms.

---

## Requirements

- Python 3.8 or higher
- PyPDF2 (for pdf_merger only): `pip install PyPDF2`

---

**Thank you for trying the Python Automation Toolkit!**
