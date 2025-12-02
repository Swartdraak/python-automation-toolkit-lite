#!/usr/bin/env python3
"""
PDF Merger - Lite Version
=========================
Merge multiple PDF files into a single document.

This is a simplified version. The full version includes:
- Directory scanning
- Page preview and counts
- More format options
- And more!

Usage:
    python pdf_merger.py file1.pdf file2.pdf -o output.pdf

Requirements:
    pip install PyPDF2
"""

import os
import argparse
from typing import List

try:
    from PyPDF2 import PdfMerger, PdfReader
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False


def merge_pdfs(files: List[str], output_path: str) -> bool:
    """Merge multiple PDF files into one."""
    if not PDF_AVAILABLE:
        print("❌ PyPDF2 not installed. Run: pip install PyPDF2")
        return False
    
    merger = PdfMerger()
    
    try:
        for file_path in files:
            print(f"  📄 Adding: {os.path.basename(file_path)}")
            merger.append(file_path)
        
        print(f"\n💾 Writing to: {output_path}")
        
        with open(output_path, "wb") as output_file:
            merger.write(output_file)
        
        merger.close()
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        merger.close()
        return False


def main() -> None:
    """Main function."""
    parser = argparse.ArgumentParser(
        description="PDF Merger (Lite) - Combine PDFs into one",
        epilog="💡 Upgrade to Full version for more features!"
    )
    
    parser.add_argument("files", nargs="+", help="PDF files to merge")
    parser.add_argument("-o", "--output", default="merged.pdf", help="Output filename")
    
    args = parser.parse_args()
    
    print("📑 PDF Merger (Lite Version)")
    print("=" * 40)
    
    if not PDF_AVAILABLE:
        print("❌ PyPDF2 not installed.")
        print("   Run: pip install PyPDF2")
        return
    
    # Validate files
    valid_files = []
    for f in args.files:
        if os.path.isfile(f) and f.lower().endswith(".pdf"):
            valid_files.append(f)
        else:
            print(f"⚠️  Skipping: {f}")
    
    if len(valid_files) < 2:
        print("❌ Need at least 2 valid PDFs to merge.")
        return
    
    print(f"📋 Merging {len(valid_files)} PDF(s)...")
    
    if merge_pdfs(valid_files, args.output):
        size_kb = os.path.getsize(args.output) / 1024
        print(f"\n✅ Merged successfully!")
        print(f"   📄 Output: {args.output}")
        print(f"   💾 Size: {size_kb:.1f} KB")
        print("\n📦 Full version: Directory scanning, page counts, and more!")
    else:
        print("❌ Merge failed.")


if __name__ == "__main__":
    main()
