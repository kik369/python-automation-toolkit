"""
2. PDF Merger & Splitter
Merge multiple PDFs into one, or split a PDF into individual pages.

Usage:
    python pdf_tool.py merge file1.pdf file2.pdf file3.pdf --output merged.pdf
    python pdf_tool.py split document.pdf --output-dir split_pages/
    python pdf_tool.py split document.pdf --pages 1-5 --output selected.pdf
"""

import argparse
import os
import sys


def pdf_merge(input_files: list, output_path: str) -> None:
    """Merge multiple PDF files into one."""
    try:
        from pypdf import PdfMerger
    except ImportError:
        try:
            from PyPDF2 import PdfMerger
        except ImportError:
            print("Error: Install with 'pip install pypdf' or 'pip install PyPDF2'")
            sys.exit(1)
    
    merger = PdfMerger()
    for f in input_files:
        if not os.path.exists(f):
            print(f"File not found: {f}")
            sys.exit(1)
        merger.append(f)
        print(f"  Added: {f}")
    
    merger.write(output_path)
    merger.close()
    print(f"Merged {len(input_files)} files into {output_path}")


def pdf_split_full(input_file: str, output_dir: str) -> None:
    """Split PDF into individual pages."""
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        try:
            from PyPDF2 import PdfReader, PdfWriter
        except ImportError:
            print("Error: Install with 'pip install pypdf' or 'pip install PyPDF2'")
            sys.exit(1)
    
    if not os.path.exists(input_file):
        print(f"File not found: {input_file}")
        sys.exit(1)
    
    os.makedirs(output_dir, exist_ok=True)
    reader = PdfReader(input_file)
    num_pages = len(reader.pages)
    
    for i in range(num_pages):
        writer = PdfWriter()
        writer.add_page(reader.pages[i])
        out_path = os.path.join(output_dir, f"page_{i+1:03d}.pdf")
        with open(out_path, 'wb') as f:
            writer.write(f)
    
    print(f"Split {input_file} into {num_pages} pages in {output_dir}/")


def pdf_extract_pages(input_file: str, page_range: str, output_path: str) -> None:
    """Extract specific page range from a PDF."""
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        try:
            from PyPDF2 import PdfReader, PdfWriter
        except ImportError:
            print("Error: Install with 'pip install pypdf' or 'pip install PyPDF2'")
            sys.exit(1)
    
    reader = PdfReader(input_file)
    writer = PdfWriter()
    
    start, end = map(int, page_range.split('-'))
    for i in range(start - 1, end):
        writer.add_page(reader.pages[i])
    
    with open(output_path, 'wb') as f:
        writer.write(f)
    
    print(f"Extracted pages {start}-{end} from {input_file} -> {output_path}")


def main():
    parser = argparse.ArgumentParser(description='PDF Merge, Split, and Extract tool')
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # Merge
    merge_parser = subparsers.add_parser('merge', help='Merge PDF files')
    merge_parser.add_argument('files', nargs='+', help='PDF files to merge')
    merge_parser.add_argument('-o', '--output', default='merged.pdf', help='Output file')
    
    # Split all
    split_parser = subparsers.add_parser('split', help='Split PDF into pages')
    split_parser.add_argument('file', help='PDF file to split')
    split_parser.add_argument('-o', '--output-dir', default='split_pages', help='Output directory')
    split_parser.add_argument('--pages', help='Page range to extract (e.g., 1-5)')
    split_parser.add_argument('--output', help='Output file (for page range extract)')
    
    args = parser.parse_args()
    
    if args.command == 'merge':
        pdf_merge(args.files, args.output)
    elif args.command == 'split':
        if args.pages and args.output:
            pdf_extract_pages(args.file, args.pages, args.output)
        else:
            pdf_split_full(args.file, args.output_dir)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
