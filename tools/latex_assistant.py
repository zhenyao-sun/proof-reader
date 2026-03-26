#!/usr/bin/env python3
"""
LaTeX Proofreading Assistant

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


def check_proofreading_state(tex_file: str) -> tuple[bool, str]:
    """
    Check if proofreading session is properly initialized.
    
    Args:
        tex_file: Path to the LaTeX file being edited
        
    Returns:
        Tuple of (ready: bool, error_message: str)
    """
    # Find state.json in same directory as this script
    script_dir = Path(__file__).parent
    state_file = script_dir / 'state.json'
    
    if not state_file.exists():
        return False, (
            "No proofreading session initialized.\n"
            "Run: bash tools/state.sh init <tex_file> first"
        )
    
    try:
        with open(state_file, 'r') as f:
            state = json.load(f)
        
        # Check if session is active
        if not state.get('active', False):
            return False, (
                "Proofreading session is not active.\n"
                "Run: bash tools/state.sh init <tex_file> first"
            )
        
        # Check state machine state
        session_state = state.get('state', 'IDLE')
        if session_state == 'WAITING':
            current_line = state.get('current_line', 'unknown')
            return False, (
                f"Session is WAITING for user confirmation on line {current_line}.\n"
                "Do NOT insert new footnote until user confirms. "
                "Wait for user to say 'next' or 'agree'."
            )
        
        if session_state not in ['READING', 'IDLE']:
            return False, (
                f"Session is in unexpected state: {session_state}\n"
                "Expected: READING or IDLE"
            )
        
        # Check if correct tex file
        if state.get('tex_file') and state['tex_file'] != tex_file:
            return False, (
                f"Session initialized for different file: {state.get('tex_file')}\n"
                f"Current file: {tex_file}\n"
                "Re-initialize with: bash tools/state.sh init <tex_file>"
            )
        
        return True, ""
        
    except json.JSONDecodeError:
        return False, "state.json is corrupted. Re-initialize session."
    except Exception as e:
        return False, f"Error reading state: {e}"


def insert_assessment(tex_file: str, line_number: int, assessment: str, wait: bool = True) -> bool:
    """
    Insert an AI assessment footnote at the end of the specified line.
    Automatically removes any existing AI footnotes first.
    Forward searches to the SENTENCE (not the footnote).

    Args:
        tex_file: Path to the LaTeX file
        line_number: Line number where the sentence ends (1-indexed)
        assessment: The assessment text (may contain LaTeX math)
        wait: If True, pause and wait for user confirmation before proceeding

    Returns:
        True if successful, False otherwise
    """
    # STATE GATE: Check proofreading session is properly initialized
    ready, error_msg = check_proofreading_state(tex_file)
    if not ready:
        print(f"❌ Error: {error_msg}")
        return False
    
    try:
        # Read the file
        with open(tex_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Remove any existing AI footnotes
        # Use brace-counting to properly handle nested braces like \ref{}, \eqref{}, etc.
        new_content = []
        i = 0
        while i < len(content):
            if content[i:i+20] == '\\footnote{\\textbf{[A':
                # Find the matching closing brace
                brace_count = 0
                j = i
                while j < len(content):
                    if content[j] == '{':
                        brace_count += 1
                    elif content[j] == '}':
                        brace_count -= 1
                        if brace_count == 0:
                            i = j + 1  # Skip past this footnote
                            break
                    j += 1
            else:
                new_content.append(content[i])
                i += 1
        content = ''.join(new_content)

        # Write back cleaned content
        with open(tex_file, 'w', encoding='utf-8') as f:
            f.write(content)

        # Re-read as lines
        with open(tex_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        # Validate line number
        if line_number < 1 or line_number > len(lines):
            print(f"Error: Line {line_number} is out of range (file has {len(lines)} lines)")
            return False

        # Create the assessment footnote
        footnote = create_assessment_box(assessment)

        # Insert at the END of the target line (before the newline)
        target_line = lines[line_number - 1].rstrip('\n')
        lines[line_number - 1] = target_line + footnote + '\n'

        # Write back
        with open(tex_file, 'w', encoding='utf-8') as f:
            f.writelines(lines)

        print(f"✓ Inserted assessment after line {line_number}")

        # Auto-compile
        compile_tex(tex_file)

        # Forward search to the SENTENCE (line_number - 1 to avoid footnote marker)
        pdf_file = tex_file.replace('.tex', '.pdf')
        forward_search(tex_file, pdf_file, line_number - 1)

        # WAIT PROTOCOL: Critical for sentence-by-sentence workflow
        if wait:
            print("")
            print("⏸️  " + "=" * 60)
            print("⏸️  WAITING FOR USER CONFIRMATION")
            print("⏸️  " + "=" * 60)
            print(f"   Skim should have jumped to line {line_number - 1}")
            print("   Read the footnote at the bottom of the page.")
            print("")
            print("   Reply in chat:")
            print("   • 'next' or 'agree' → Continue to next sentence")
            print("   • 'discuss' or 'comment' → Discuss this assessment")
            print("   • 'stop' or 'done' → End proofreading session")
            print("")
            print("   [AI: DO NOT PROCEED UNTIL USER RESPONDS]")
            print("⏸️  " + "=" * 60)

        return True

    except Exception as e:
        print(f"Error inserting assessment: {e}")
        return False


def create_assessment_box(text: str) -> str:
    r"""
    Create a LaTeX footnote assessment with [AI] marker.
    
    Uses standard \footnote{} which LaTeX places at the bottom of the page.
    Supports math mode directly.
    
    Args:
        text: Assessment text (may contain LaTeX math)
    
    Returns:
        LaTeX code for the footnote assessment
    """
    marker = "\\textbf{[AI]} "
    
    # Create the footnote
    # \footnote{content}
    footnote = f"\\footnote{{{marker}{text}}}"
    
    return footnote


def remove_assessment(tex_file: str, line_number: int) -> bool:
    r"""
    Remove an AI assessment footnote after the specified line.
    
    Looks for a line containing \footnote{ with [AI] marker.
    
    Args:
        tex_file: Path to the LaTeX file
        line_number: Line number after which to look for assessment (1-indexed)
    
    Returns:
        True if assessment was found and removed, False otherwise
    """
    try:
        # Read the file
        with open(tex_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Validate line number
        if line_number < 1 or line_number > len(lines):
            print(f"Error: Line {line_number} is out of range (file has {len(lines)} lines)")
            return False
        
        # Look for assessment footnote in the line after target
        # The footnote might be on line_number (0-indexed: line_number)
        # or split across multiple lines
        
        assessment_line_idx = line_number  # 0-indexed, this is the line after target
        
        if assessment_line_idx < len(lines):
            line_content = lines[assessment_line_idx]
            
            # Check if this line contains an AI assessment footnote
            if '\\footnote{' in line_content and '[AI]' in line_content:
                # Remove this line
                lines.pop(assessment_line_idx)
                
                # Write back
                with open(tex_file, 'w', encoding='utf-8') as f:
                    f.writelines(lines)
                
                print(f"✓ Removed assessment after line {line_number}")
                
                # Auto-compile
                compile_tex(tex_file)
                
                return True
            elif '\\footnote{' in line_content:
                # Might be a multi-line footnote starting on previous line
                # Check if next few lines complete the footnote with [AI]
                for i in range(assessment_line_idx, min(assessment_line_idx + 5, len(lines))):
                    if '[AI]' in lines[i]:
                        # Found it - remove all lines of the footnote
                        # For simplicity, just remove lines from assessment_line_idx to i
                        for _ in range(i - assessment_line_idx + 1):
                            lines.pop(assessment_line_idx)
                        
                        with open(tex_file, 'w', encoding='utf-8') as f:
                            f.writelines(lines)
                        
                        print(f"✓ Removed assessment after line {line_number}")
                        compile_tex(tex_file)
                        return True
        
        print(f"Note: No AI assessment found after line {line_number}")
        return False
        
    except Exception as e:
        print(f"Error removing assessment: {e}")
        return False


def compile_tex(tex_file: str, background: bool = False) -> bool:
    """
    Compile LaTeX file with pdflatex and SyncTeX.
    
    Args:
        tex_file: Path to the LaTeX file
        background: If True, run in background (not used for pdflatex)
    
    Returns:
        True if compilation started successfully
    """
    try:
        # Get absolute path
        tex_path = os.path.abspath(tex_file)
        tex_dir = os.path.dirname(tex_path)
        
        # Build command - use pdflatex with SyncTeX
        # -synctex=1: Enable SyncTeX for forward search
        # -interaction=nonstopmode: Don't stop for errors
        cmd = ['pdflatex', '-synctex=1', '-interaction=nonstopmode', tex_path]
        
        print(f"Compiling: {' '.join(cmd)}")
        
        # Run pdflatex
        process = subprocess.Popen(
            cmd,
            cwd=tex_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait for completion
        stdout, stderr = process.communicate()
        
        if process.returncode != 0:
            print(f"Compilation warning: {stderr[:200] if stderr else 'See log for details'}")
        
        print(f"✓ Compilation completed")
        return True
        
    except FileNotFoundError:
        print("Error: pdflatex not found. Please install MacTeX or texlive.")
        return False
    except Exception as e:
        print(f"Error during compilation: {e}")
        return False


def skim_forward_search(pdf_file: str, page_number: int) -> bool:
    """
    Trigger forward search in TeXShop to show specific line.
    
    Uses TeXShop's built-in SyncTeX support.
    
    Args:
        pdf_file: Path to the PDF file
        page_number: Page number to show (1-indexed)
    
    Returns:
        True if successful
    """
    try:
        pdf_path = os.path.abspath(pdf_file)
        
        # Open PDF in TeXShop (it will bring to front if already open)
        cmd = ['open', '-a', 'TeXShop', pdf_path]
        subprocess.run(cmd, check=True, capture_output=True)
        
        print(f"✓ Opened PDF in TeXShop")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Error opening TeXShop: {e}")
        return False
    except Exception as e:
        print(f"Error during forward search: {e}")
        return False


def forward_search(tex_file: str, pdf_file: str, line_number: int) -> bool:
    """
    Forward search in Skim.
    
    Uses Skim's displayline command which:
    - Opens/activates Skim
    - Jumps to the correct page
    - Highlights the line
    
    Args:
        tex_file: Path to the LaTeX source file
        pdf_file: Path to the PDF file  
        line_number: Line number to jump to (1-indexed)
    
    Returns:
        True if successful
    """
    try:
        tex_path = os.path.abspath(tex_file)
        pdf_path = os.path.abspath(pdf_file)
        
        # Skim's displayline command for forward search
        # -r: reverse search (tex → pdf)
        cmd = ['/Applications/Skim.app/Contents/SharedSupport/displayline',
               '-r', str(line_number), pdf_path, tex_path]
        
        subprocess.run(cmd, check=True, capture_output=True, timeout=5)
        
        print(f"✓ Forward search to line {line_number}")
        return True
        
    except Exception as e:
        print(f"Forward search error: {e}")
        # Fallback: just open the PDF
        try:
            subprocess.run(['open', '-a', 'Skim', pdf_file], 
                          capture_output=True, timeout=3)
            print(f"✓ PDF opened in Skim")
            return True
        except:
            return False


def find_sentence_line(tex_file: str, section_ref: str = None, start_line: int = None) -> int:
    """
    Find the line number for a section reference or starting point.
    
    Args:
        tex_file: Path to the LaTeX file
        section_ref: Section reference like "Section 3.2" or "3.2"
        start_line: Direct line number
    
    Returns:
        Line number (1-indexed), or None if not found
    """
    try:
        with open(tex_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        if start_line:
            return start_line
        
        if section_ref:
            # Parse section reference
            # Try to match \section, \subsection, etc.
            section_ref = section_ref.strip()
            
            # Remove "Section" prefix if present
            if section_ref.lower().startswith('section'):
                section_ref = section_ref[7:].strip()
            
            # Try to find \subsection{...} or \section{...} with matching number
            # This is a simplified approach - looks for the section number in comments or labels
            
            for i, line in enumerate(lines, 1):
                # Look for section commands
                match = re.search(r'\\(sub)?section\*?\{([^}]+)\}', line)
                if match:
                    # We found a section - but matching by number is hard without compiling
                    # For now, just look for the section title if user provided it
                    if section_ref.lower() in line.lower():
                        return i
            
            # Alternative: look for label like \label{sec:3.2} or \label{sec:something}
            label_pattern = r'\\label\{sec:([^}]+)\}'
            for i, line in enumerate(lines, 1):
                match = re.search(label_pattern, line)
                if match and section_ref.lower() in match.group(1).lower():
                    return i
        
        # Default: start from beginning
        return 1
        
    except Exception as e:
        print(f"Error finding sentence: {e}")
        return 1


def main():
    parser = argparse.ArgumentParser(
        description='LaTeX Proofreading Assistant - Insert/remove AI assessments'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # Insert command
    insert_parser = subparsers.add_parser('insert', help='Insert assessment box')
    insert_parser.add_argument('tex_file', help='LaTeX file path')
    insert_parser.add_argument('line', type=int, help='Line number after which to insert')
    insert_parser.add_argument('text', help='Assessment text')
    insert_parser.add_argument('--no-wait', action='store_true', 
                               help='Do not wait for user confirmation (batch mode)')
    
    # Remove command
    remove_parser = subparsers.add_parser('remove', help='Remove assessment box')
    remove_parser.add_argument('tex_file', help='LaTeX file path')
    remove_parser.add_argument('line', type=int, help='Line number after which to look for assessment')
    
    # Compile command
    compile_parser = subparsers.add_parser('compile', help='Compile LaTeX file')
    compile_parser.add_argument('tex_file', help='LaTeX file path')
    
    # Skim command
    skim_parser = subparsers.add_parser('skim', help='Forward search in Skim')
    skim_parser.add_argument('pdf_file', help='PDF file path')
    skim_parser.add_argument('page', type=int, help='Page number to show')
    
    # Find command
    find_parser = subparsers.add_parser('find', help='Find section/line')
    find_parser.add_argument('tex_file', help='LaTeX file path')
    find_parser.add_argument('--section', help='Section reference (e.g., "3.2" or "Section 3.2")')
    find_parser.add_argument('--line', type=int, help='Direct line number')
    
    args = parser.parse_args()
    
    if args.command == 'insert':
        # Default is to wait; --no-wait disables waiting
        wait = not args.no_wait
        success = insert_assessment(args.tex_file, args.line, args.text, wait=wait)
        sys.exit(0 if success else 1)
    
    elif args.command == 'remove':
        success = remove_assessment(args.tex_file, args.line)
        sys.exit(0 if success else 1)
    
    elif args.command == 'compile':
        success = compile_tex(args.tex_file)
        sys.exit(0 if success else 1)
    
    elif args.command == 'skim':
        success = skim_forward_search(args.pdf_file, args.page)
        sys.exit(0 if success else 1)
    
    elif args.command == 'find':
        line = find_sentence_line(args.tex_file, args.section, args.line)
        if line:
            print(f"Found at line {line}")
            sys.exit(0)
        else:
            print("Not found")
            sys.exit(1)
    
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
