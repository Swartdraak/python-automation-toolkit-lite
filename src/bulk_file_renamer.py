#!/usr/bin/env python3
"""
Bulk File Renamer - Lite Version
================================
Rename multiple files in a directory with prefix or suffix.

This lite version supports:
- Add prefix to filenames
- Add suffix before extension

The full version adds:
- Replace text patterns
- Sequential numbering
- Date-based renaming
- Extension filtering
- And more!

Usage:
    python bulk_file_renamer.py [directory] [options]
"""

import os
import argparse
from typing import List, Tuple


def get_files_in_directory(directory: str) -> List[str]:
    """Get all files in a directory."""
    files = []
    
    if not os.path.isdir(directory):
        raise ValueError(f"Directory not found: {directory}")
    
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        if os.path.isfile(item_path):
            files.append(item_path)
    
    return sorted(files)


def add_prefix(filename: str, prefix: str) -> str:
    """Add a prefix to a filename."""
    return f"{prefix}{filename}"


def add_suffix(filename: str, suffix: str) -> str:
    """Add a suffix to a filename (before extension)."""
    name, ext = os.path.splitext(filename)
    return f"{name}{suffix}{ext}"


def preview_renames(rename_pairs: List[Tuple[str, str]]) -> None:
    """Display a preview of rename operations."""
    print("\n📋 Rename Preview:")
    print("-" * 50)
    
    for old_path, new_path in rename_pairs:
        old_name = os.path.basename(old_path)
        new_name = os.path.basename(new_path)
        print(f"  {old_name} → {new_name}")
    
    print("-" * 50)
    print(f"Total files: {len(rename_pairs)}")


def execute_renames(rename_pairs: List[Tuple[str, str]]) -> int:
    """Execute the rename operations."""
    success_count = 0
    
    for old_path, new_path in rename_pairs:
        try:
            if os.path.exists(new_path):
                print(f"⚠️  Skipping (exists): {os.path.basename(new_path)}")
                continue
            
            os.rename(old_path, new_path)
            success_count += 1
        except OSError as e:
            print(f"❌ Error renaming {os.path.basename(old_path)}: {e}")
    
    return success_count


def main() -> None:
    """Main function."""
    parser = argparse.ArgumentParser(
        description="Bulk File Renamer (Lite) - Rename multiple files",
        epilog="💡 Upgrade to Full version for more features!"
    )
    
    parser.add_argument("directory", help="Directory containing files")
    parser.add_argument("--prefix", help="Add prefix to filenames")
    parser.add_argument("--suffix", help="Add suffix before extension")
    parser.add_argument("--execute", action="store_true", help="Actually rename")
    
    args = parser.parse_args()
    
    print("🔄 Bulk File Renamer (Lite Version)")
    print("=" * 40)
    
    try:
        files = get_files_in_directory(args.directory)
        
        if not files:
            print("❌ No files found.")
            return
        
        print(f"📁 Found {len(files)} file(s)")
        
        rename_pairs = []
        
        for file_path in files:
            directory = os.path.dirname(file_path)
            filename = os.path.basename(file_path)
            new_filename = filename
            
            if args.prefix:
                new_filename = add_prefix(new_filename, args.prefix)
            
            if args.suffix:
                new_filename = add_suffix(new_filename, args.suffix)
            
            if new_filename != filename:
                new_path = os.path.join(directory, new_filename)
                rename_pairs.append((file_path, new_path))
        
        if not rename_pairs:
            print("ℹ️  No renames needed.")
            return
        
        preview_renames(rename_pairs)
        
        if args.execute:
            print("\n🚀 Executing renames...")
            count = execute_renames(rename_pairs)
            print(f"✅ Renamed {count} file(s)")
        else:
            print("\n💡 Use --execute to rename files.")
            print("📦 Full version: Replace text, numbering, dates, and more!")
            
    except ValueError as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
