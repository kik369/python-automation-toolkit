"""
4. File Organizer
Sort files in a directory by type, date, or custom rules.
Moves files into organized folder structures automatically.

Usage:
    python file_organizer.py /path/to/messy/folder --by type
    python file_organizer.py /path/to/messy/folder --by date
    python file_organizer.py /path/to/messy/folder --by extension
    python file_organizer.py /path/to/messy/folder --dry-run
    python file_organizer.py /path/to/messy/folder --by type --exclude ".zip,.rar"
"""

import argparse
import os
import shutil
import sys
from pathlib import Path
from datetime import datetime
from collections import defaultdict


# File type categories
TYPE_MAP = {
    'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.svg', '.webp', '.ico', '.raw'],
    'documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.md', '.tex'],
    'spreadsheets': ['.xls', '.xlsx', '.csv', '.ods', '.tsv'],
    'presentations': ['.ppt', '.pptx', '.odp', '.key'],
    'code': ['.py', '.js', '.ts', '.html', '.css', '.java', '.cpp', '.c', '.h', '.rb', '.go', '.rs', '.php', '.sh'],
    'archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz'],
    'audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'],
    'video': ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm'],
    'data': ['.json', '.xml', '.yaml', '.yml', '.sql', '.db', '.sqlite'],
    'design': ['.ai', '.psd', '.fig', '.sketch', '.xd'],
    'executables': ['.exe', '.msi', '.dmg', '.app', '.deb', '.rpm'],
}

def get_extension_category(ext: str) -> str:
    """Get the category for a file extension."""
    ext = ext.lower()
    for category, extensions in TYPE_MAP.items():
        if ext in extensions:
            return category
    return 'other'


def organize_by_type(directory: str, dry_run: bool = False, exclude: list = None) -> list:
    """Organize files into type-based folders."""
    directory = Path(directory)
    moved = []
    exclude_exts = [e.lower() for e in (exclude or [])]
    
    for item in sorted(directory.iterdir()):
        if item.is_file():
            ext = item.suffix.lower()
            if ext in exclude_exts:
                continue
            
            category = get_extension_category(ext)
            target_dir = directory / category
            
            if not dry_run:
                target_dir.mkdir(exist_ok=True)
                shutil.move(str(item), str(target_dir / item.name))
            
            moved.append((item.name, category))
    
    return moved


def organize_by_date(directory: str, dry_run: bool = False, exclude: list = None) -> list:
    """Organize files into year/month-based folders."""
    directory = Path(directory)
    moved = []
    exclude_exts = [e.lower() for e in (exclude or [])]
    
    for item in sorted(directory.iterdir()):
        if item.is_file():
            ext = item.suffix.lower()
            if ext in exclude_exts:
                continue
            
            mtime = item.stat().st_mtime
            dt = datetime.fromtimestamp(mtime)
            year_month = f"{dt.year}_{dt.month:02d}"
            target_dir = directory / year_month
            
            if not dry_run:
                target_dir.mkdir(exist_ok=True)
                shutil.move(str(item), str(target_dir / item.name))
            
            moved.append((item.name, year_month))
    
    return moved


def organize_by_extension(directory: str, dry_run: bool = False, exclude: list = None) -> list:
    """Organize files into extension-based folders (.pdf/, .jpg/, etc.)."""
    directory = Path(directory)
    moved = []
    exclude_exts = [e.lower() for e in (exclude or [])]
    
    for item in sorted(directory.iterdir()):
        if item.is_file():
            ext = item.suffix.lower()
            if ext in exclude_exts:
                continue
            
            category = ext.lstrip('.') if ext else 'no_extension'
            target_dir = directory / category
            
            if not dry_run:
                target_dir.mkdir(exist_ok=True)
                shutil.move(str(item), str(target_dir / item.name))
            
            moved.append((item.name, category))
    
    return moved


def main():
    parser = argparse.ArgumentParser(description='Organize files in a directory')
    parser.add_argument('directory', help='Directory to organize')
    parser.add_argument('--by', choices=['type', 'date', 'extension'], default='type',
                       help='Organization method (default: type)')
    parser.add_argument('--dry-run', action='store_true', help='Show what would be moved without moving')
    parser.add_argument('--exclude', help='Comma-separated list of extensions to exclude (e.g., .zip,.rar)')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    
    args = parser.parse_args()
    
    if not os.path.isdir(args.directory):
        print(f"Error: Not a directory: {args.directory}")
        sys.exit(1)
    
    exclude = [e.strip().lstrip('.') for e in args.exclude.split(',')] if args.exclude else []
    
    if args.by == 'type':
        results = organize_by_type(args.directory, args.dry_run, exclude)
    elif args.by == 'date':
        results = organize_by_date(args.directory, args.dry_run, exclude)
    elif args.by == 'extension':
        results = organize_by_extension(args.directory, args.dry_run, exclude)
    
    mode = "DRY RUN - " if args.dry_run else ""
    print(f"\n{mode}Organized {len(results)} files by {args.by}:\n")
    
    # Group by category
    categories = defaultdict(list)
    for filename, category in results:
        categories[category].append(filename)
    
    for category, files in sorted(categories.items()):
        print(f"  {category}/ ({len(files)} files)")
        for f in files[:5]:
            print(f"    - {f}")
        if len(files) > 5:
            print(f"    ... and {len(files) - 5} more")
    
    if args.json:
        import json
        print(json.dumps(dict(categories), indent=2))


if __name__ == '__main__':
    main()
