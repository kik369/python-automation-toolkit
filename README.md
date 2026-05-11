# Python Automation Toolkit

**5 production-ready Python scripts that save hours of manual work.**

Automate repetitive tasks: scrape data, manage PDFs, generate emails, organize files, and build reports — all from the command line.

## Scripts Included

### 1. Web Scraper to CSV
Scrape HTML tables from any website and save them as clean CSV files.
```bash
python scraper_to_csv.py https://example.com/data --output results.csv
```

### 2. PDF Merger & Splitter
Merge multiple PDFs, split into pages, or extract specific ranges.
```bash
python pdf_tool.py merge doc1.pdf doc2.pdf --output combined.pdf
python pdf_tool.py split document.pdf --output-dir pages/
```

### 3. Email Template Generator
Generate professional business emails from templates via CLI.
```bash
python email_templates.py --type followup --recipient "John Smith"
python email_templates.py --type cold_outreach --company "Acme Corp" --role "CTO"
```

### 4. File Organizer
Auto-sort messy folders into organized structures by type, date, or extension.
```bash
python file_organizer.py ~/Downloads --by type
python file_organizer.py ~/Photos --by date --dry-run
```

### 5. Report Generator
Create formatted reports in text, markdown, or HTML.
```bash
python report_generator.py --title "Monthly Report" --format markdown --output report.md
python report_generator.py --title "Analysis" --format html --output report.html
```

## Requirements

Most scripts use only Python standard library. Optional dependencies for specific scripts:

```bash
pip install pypdf pandas openpyxl
```

## Installation

```bash
# Clone or download the toolkit
cd python-automation-toolkit

# Install optional dependencies
pip install pypdf pandas openpyxl
```

## Use Cases

- **Freelancers:** Generate proposals, organize client files, scrape competitor data
- **Analysts:** Clean data, generate reports, merge PDFs
- **Developers:** Quick automation scripts for daily tasks
- **Students:** Organize research files, generate structured reports
- **Small Biz Owners:** Professional emails, PDF management, file organization

## License

MIT License — use freely for personal and commercial projects.

---

*Built with Python 3.8+. Works on Windows, macOS, and Linux.*
