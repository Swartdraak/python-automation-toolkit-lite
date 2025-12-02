#!/usr/bin/env python3
"""
Folder Organizer - Lite Version
===============================
Sort files into folders by type.

This is a simplified version. The full version includes:
- More file categories
- Custom mappings
- Better duplicate handling
- And more!

Usage:
    python folder_organizer.py [directory] [options]
"""

import os
import shutil
import argparse
from typing import Dict, List, Set


# Simple categories for lite version
CATEGORIES: Dict[str, Set[str]] = {
    "Images": {".jpg", ".jpeg", ".png", ".gif"},
    "Documents": {".pdf", ".doc", ".docx", ".txt"},
    "Videos": {".mp4", ".avi", ".mkv", ".mov"},
    "Audio": {".mp3", ".wav", ".flac"},
}


def get_category(filename: str) -> str:
    """Get category for a file."""
    _, ext = os.path.splitext(filename)
    ext = ext.lower()
    
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    
    return "Other"


def scan_files(directory: str) -> List[str]:
    """Get all files in directory."""
    files = []
    
    for item in os.listdir(directory):
        path = os.path.join(directory, item)
        if os.path.isfile(path):
            files.append(path)
    
    return files


def preview(files: List[str]) -> Dict[str, List[str]]:
    """Preview organization."""
    organized = {}
    
    for file_path in files:
        filename = os.path.basename(file_path)
        category = get_category(filename)
        
        if category not in organized:
            organized[category] = []
        organized[category].append(file_path)
    
    return organized


def organize(organized: Dict[str, List[str]], base_dir: str) -> int:
    """Organize files into folders."""
    moved = 0
    
    for category, files in organized.items():
        category_path = os.path.join(base_dir, category)
        
        if not os.path.exists(category_path):
            os.makedirs(category_path)
        
        for file_path in files:
            filename = os.path.basename(file_path)
            dest = os.path.join(category_path, filename)
            
            try:
                shutil.move(file_path, dest)
                moved += 1
            except Exception as e:
                print(f"❌ Error moving {filename}: {e}")
    
    return moved


def main() -> None:
    """Main function."""
    parser = argparse.ArgumentParser(
        description="Folder Organizer (Lite) - Sort files by type",
        epilog="💡 Upgrade to Full version for more features!"
    )
    
    parser.add_argument("directory", help="Directory to organize")
    parser.add_argument("--execute", action="store_true", help="Actually move files")
    
    args = parser.parse_args()
    
    print("📂 Folder Organizer (Lite Version)")
    print("=" * 40)
    
    if not os.path.isdir(args.directory):
        print(f"❌ Not a directory: {args.directory}")
        return
    
    files = scan_files(args.directory)
    
    if not files:
        print("ℹ️  No files found.")
        return
    
    print(f"📁 Found {len(files)} file(s)")
    
    organized = preview(files)
    
    print("\n📋 Preview:")
    for category, category_files in organized.items():
        print(f"   📁 {category}/ ({len(category_files)} files)")
        for f in category_files[:3]:
            print(f"      └── {os.path.basename(f)}")
        if len(category_files) > 3:
            print(f"      └── ... and {len(category_files) - 3} more")
    
    if args.execute:
        print("\n🚀 Organizing files...")
        count = organize(organized, args.directory)
        print(f"✅ Moved {count} file(s)")
    else:
        print("\n💡 Use --execute to organize files.")
        print("📦 Full version: More categories, custom mappings, and more!")


if __name__ == "__main__":
    main()
