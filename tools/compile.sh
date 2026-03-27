#!/bin/bash
# Simple LaTeX compilation wrapper
# Usage: ./compile.sh <tex_file>

TEX_FILE="$1"
if [ -z "$TEX_FILE" ]; then
    echo "Usage: $0 <tex_file>"
    exit 1
fi

echo "Compiling: pdflatex -synctex=1 -interaction=nonstopmode $TEX_FILE"
pdflatex -synctex=1 -interaction=nonstopmode "$TEX_FILE"