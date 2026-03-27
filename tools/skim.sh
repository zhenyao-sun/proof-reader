#!/bin/bash
# Simple Skim forward search wrapper
# Usage: ./skim.sh <line_number> <pdf_file>

LINE_NUMBER="$1"
PDF_FILE="$2"

if [ -z "$LINE_NUMBER" ] || [ -z "$PDF_FILE" ]; then
    echo "Usage: $0 <line_number> <pdf_file>"
    exit 1
fi

TEX_FILE="${PDF_FILE%.pdf}.tex"
echo "Forward search: displayline -r $LINE_NUMBER $PDF_FILE $TEX_FILE"
displayline -r "$LINE_NUMBER" "$PDF_FILE" "$TEX_FILE"