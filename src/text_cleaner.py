#!/usr/bin/env python3
"""
Text Cleaner - Lite Version
===========================
Clean and normalize text files.

This is a simplified version. The full version includes:
- Smart quote fixing
- Non-ASCII removal
- Case conversion
- Encoding normalization
- And more!

Usage:
    python text_cleaner.py input.txt -o output.txt
"""

import os
import argparse


def read_file(file_path: str) -> str:
    """Read a text file."""
    if not os.path.isfile(file_path):
        raise ValueError(f"File not found: {file_path}")
    
    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def write_file(file_path: str, content: str) -> None:
    """Write content to a file."""
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)


def remove_extra_whitespace(text: str) -> str:
    """Replace multiple spaces with single space."""
    import re
    lines = text.split("\n")
    cleaned = [re.sub(r" +", " ", line) for line in lines]
    return "\n".join(cleaned)


def remove_blank_lines(text: str) -> str:
    """Remove blank lines."""
    lines = text.split("\n")
    return "\n".join(line for line in lines if line.strip())


def trim_lines(text: str) -> str:
    """Trim whitespace from each line."""
    lines = text.split("\n")
    return "\n".join(line.strip() for line in lines)


def get_stats(text: str) -> dict:
    """Get text statistics."""
    lines = text.split("\n")
    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": len(lines),
        "blank_lines": sum(1 for l in lines if not l.strip())
    }


def main() -> None:
    """Main function."""
    parser = argparse.ArgumentParser(
        description="Text Cleaner (Lite) - Clean text files",
        epilog="💡 Upgrade to Full version for more features!"
    )
    
    parser.add_argument("input", help="Input text file")
    parser.add_argument("-o", "--output", help="Output file")
    parser.add_argument("--trim", action="store_true", help="Trim whitespace")
    parser.add_argument("--remove-blank", action="store_true", help="Remove blank lines")
    parser.add_argument("--normalize-whitespace", action="store_true", help="Normalize spaces")
    parser.add_argument("--preview", action="store_true", help="Preview only")
    
    args = parser.parse_args()
    
    print("🧹 Text Cleaner (Lite Version)")
    print("=" * 40)
    
    try:
        text = read_file(args.input)
        original_stats = get_stats(text)
        
        operations = []
        
        if args.normalize_whitespace:
            text = remove_extra_whitespace(text)
            operations.append("Normalized whitespace")
        
        if args.remove_blank:
            text = remove_blank_lines(text)
            operations.append("Removed blank lines")
        
        if args.trim:
            text = trim_lines(text)
            operations.append("Trimmed lines")
        
        if operations:
            print("\n📋 Operations:")
            for op in operations:
                print(f"   ✅ {op}")
        else:
            print("\nℹ️  No options specified. Use --help.")
        
        new_stats = get_stats(text)
        print(f"\n📊 Stats: {original_stats['lines']} → {new_stats['lines']} lines")
        
        if args.preview:
            print("\n📄 Preview (first 300 chars):")
            print("-" * 40)
            print(text[:300])
            print("-" * 40)
        elif args.output or not operations:
            output = args.output if args.output else args.input
            write_file(output, text)
            print(f"\n✅ Saved to: {output}")
        
        print("\n📦 Full version: Smart quotes, encoding fixes, case conversion!")
        
    except ValueError as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
