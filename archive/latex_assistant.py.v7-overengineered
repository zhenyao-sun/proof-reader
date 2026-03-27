#!/usr/bin/env python3
"""
LaTeX Proofreading Assistant (Fixed for Project-Local State)

Inserts and removes AI assessment boxes in LaTeX files,
auto-compiles with latexmk, and triggers Skim forward search.

Usage:
    python3 latex_assistant.py insert <tex_file> <line_number> "<assessment_text>"
    python3 latex_assistant.py remove <tex_file> <line_number>
    python3 latex_assistant.py compile <tex_file>
    python3 latex_assistant.py skim <pdf_file> <page_number>

Example:
    python3 latex_assistant.py insert paper.tex 42 "Perfectly fine. The proof uses Banach fixed point with $L < 1$."
    python3 latex_assistant.py remove paper.tex 42
"""

import sys
import os
import re
import subprocess
import argparse
import json
from pathlib import Path


def get_state_file(tex_file: str) -> Path:
    """Get the project-local state file path."""
    tex_path = Path(tex_file).resolve()
    state_dir = tex_path.parent / ".proofreading"
    return state_dir / "state.json"


def check_proofreading_state(tex_file: str) -> tuple[bool, str]:
    """
    Check if proofreading session is properly initialized.

    Args:
        tex_file: Path to the LaTeX file being edited

    Returns:
        Tuple of (ready: bool, error_message: str)
    """
    state_file = get_state_file(tex_file)

    if not state_file.exists():
        return False, (
            "No proofreading session initialized.\n"
            "Run: bash tools/state.sh init <tex_file> first"
        )

    try:
        with open(state_file, 'r') as f:
            state = json.load(f)
        
        if not state.get('active', False):
            return False, "Proofreading session is not active. Run 'state.sh init' first."
            
        # Verify the session is for the correct file
        session_tex = state.get('tex_file', '')
        if session_tex != str(Path(tex_file).resolve()):
            return False, f"Active session is for {session_tex}, not {tex_file}"
            
        return True, ""
    except Exception as e:
        return False, f"Error reading state file: {e}"


def update_state(tex_file: str, key: str, value):
    """Update state value using the state.sh script."""
    state_script = Path(__file__).parent / "state.sh"
    cmd = ["bash", str(state_script), "update", tex_file, key, str(value)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Warning: Failed to update state: {result.stderr}", file=sys.stderr)


def get_state_value(tex_file: str, key: str):
    """Get state value using the state.sh script."""
    state_script = Path(__file__).parent / "state.sh"
    cmd = ["bash", str(state_script), "get", tex_file, key]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        return result.stdout.strip()
    return None


def remove_old_ai_footnotes(content: str) -> str:
    """
    Remove existing AI footnotes from LaTeX content.
    
    Args:
        content: LaTeX file content
        
    Returns:
        Content with AI footnotes removed
    """
    # Pattern to match AI footnotes
    ai_footnote_pattern = r'\\footnote\{\\textbf\{\[AI\]\}[^}]*\}'
    
    # Remove all AI footnotes
    cleaned_content = re.sub(ai_footnote_pattern, '', content)
    
    return cleaned_content


def insert_ai_footnote(tex_file: str, line_number: int, assessment: str):
    """
    Insert AI assessment as footnote after specified line.
    
    Args:
        tex_file: Path to LaTeX file
        line_number: Line number to insert after (1-indexed)
        assessment: Assessment text to insert
    """
    # Read the file
    with open(tex_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Adjust for 0-indexing
    insert_pos = line_number - 1
    
    # Ensure we don't go out of bounds
    if insert_pos < 0 or insert_pos >= len(lines):
        raise ValueError(f"Line number {line_number} is out of range for file with {len(lines)} lines")
    
    # Get the line to modify
    target_line = lines[insert_pos]
    
    # Remove any existing AI footnotes from this line
    target_line = re.sub(r'\\footnote\{\\textbf\{\[AI\]\}[^}]*\}', '', target_line)
    
    # Add the new AI footnote
    ai_footnote = f'\\footnote{{\\textbf{{[AI]}} {assessment}}}'
    
    # Find the best place to insert the footnote
    # Look for sentence-ending punctuation
    sentence_end_pattern = r'[.!?](\s*)'
    if re.search(sentence_end_pattern, target_line):
        # Insert before the sentence-ending punctuation
        target_line = re.sub(sentence_end_pattern, f'{ai_footnote}\\1', target_line, count=1)
    else:
        # Append at the end of the line
        target_line = target_line.rstrip('\n') + ai_footnote + '\n'
    
    # Update the line
    lines[insert_pos] = target_line
    
    # Write back to file
    with open(tex_file, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print(f"✓ Inserted assessment after line {line_number}")


def compile_latex(tex_file: str):
    """
    Compile LaTeX file with pdflatex.
    
    Args:
        tex_file: Path to LaTeX file
    """
    print(f"Compiling: pdflatex -synctex=1 -interaction=nonstopmode {tex_file}")
    
    # Change to the directory containing the tex file
    tex_dir = Path(tex_file).parent
    original_dir = Path.cwd()
    
    try:
        os.chdir(tex_dir)
        result = subprocess.run([
            'pdflatex', '-synctex=1', '-interaction=nonstopmode', 
            Path(tex_file).name
        ], capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"Error during compilation: {result.stderr[:200]}...")
        else:
            print("✓ Compilation completed")
    finally:
        os.chdir(original_dir)


def skim_forward_search(pdf_file: str, line_number: int):
    """
    Trigger Skim forward search to specified line.
    
    Args:
        pdf_file: Path to PDF file
        line_number: Line number in source file
    """
    tex_file = Path(pdf_file).with_suffix('.tex')
    
    try:
        subprocess.run([
            'displayline', '-r', str(line_number), 
            str(pdf_file), str(tex_file)
        ], check=True)
        print(f"✓ Forward search to line {line_number}")
    except subprocess.CalledProcessError as e:
        print(f"Warning: Skim forward search failed: {e}", file=sys.stderr)
    except FileNotFoundError:
        print("Warning: 'displayline' command not found. Make sure Skim is installed.", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description="LaTeX Proofreading Assistant")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Insert command
    insert_parser = subparsers.add_parser('insert', help='Insert AI assessment')
    insert_parser.add_argument('tex_file', help='LaTeX file path')
    insert_parser.add_argument('line_number', type=int, help='Line number to insert after')
    insert_parser.add_argument('assessment', help='Assessment text')
    
    # Remove command
    remove_parser = subparsers.add_parser('remove', help='Remove AI assessment')
    remove_parser.add_argument('tex_file', help='LaTeX file path')
    remove_parser.add_argument('line_number', type=int, help='Line number to clean')
    
    # Compile command
    compile_parser = subparsers.add_parser('compile', help='Compile LaTeX file')
    compile_parser.add_argument('tex_file', help='LaTeX file path')
    
    # Skim command
    skim_parser = subparsers.add_parser('skim', help='Trigger Skim forward search')
    skim_parser.add_argument('pdf_file', help='PDF file path')
    skim_parser.add_argument('line_number', type=int, help='Line number')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    if args.command == 'insert':
        # Check if session is ready
        ready, error_msg = check_proofreading_state(args.tex_file)
        if not ready:
            print(f"❌ Error: {error_msg}")
            sys.exit(1)
        
        try:
            # Insert the assessment
            insert_ai_footnote(args.tex_file, args.line_number, args.assessment)
            
            # Update state
            update_state(args.tex_file, 'current_line', args.line_number)
            update_state(args.tex_file, 'last_assessment', args.assessment)
            update_state(args.tex_file, 'waiting_for_confirmation', 'true')
            
            # Compile
            compile_latex(args.tex_file)
            
            # Forward search
            pdf_file = Path(args.tex_file).with_suffix('.pdf')
            skim_forward_search(str(pdf_file), args.line_number - 1)  # Go to sentence start
            
            # Wait message
            print("\n⏸️  ============================================================")
            print("⏸️  WAITING FOR USER CONFIRMATION")
            print("⏸️  ============================================================")
            print("   Skim should have jumped to line", args.line_number - 1)
            print("   Read the footnote at the bottom of the page.")
            print("")
            print("   Reply in chat:")
            print("   • 'next' or 'agree' → Continue to next sentence")
            print("   • 'discuss' or 'comment' → Discuss this assessment")  
            print("   • 'stop' or 'done' → End proofreading session")
            print("")
            print("   [AI: DO NOT PROCEED UNTIL USER RESPONDS]")
            print("⏸️  ============================================================")
            
        except Exception as e:
            print(f"❌ Error during insertion: {e}")
            sys.exit(1)
    
    elif args.command == 'remove':
        try:
            with open(args.tex_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            cleaned_content = remove_old_ai_footnotes(content)
            
            with open(args.tex_file, 'w', encoding='utf-8') as f:
                f.write(cleaned_content)
            
            print(f"✓ Removed AI footnotes from {args.tex_file}")
        except Exception as e:
            print(f"❌ Error during removal: {e}")
            sys.exit(1)
    
    elif args.command == 'compile':
        compile_latex(args.tex_file)
    
    elif args.command == 'skim':
        skim_forward_search(args.pdf_file, args.line_number)


if __name__ == '__main__':
    main()