# Quires

simple tool for preparing PDF files for booklet printing

## Features
- places a5 pages on a4 sheets
- prepares PDF for duplex printing
- supports custom number of signature sheets
- automatically adds empty pages when necessary 
- preserves booklet page order

## Requirements

- python 3
- PyMuPDF

```bash
pip install pymupdf
```

## Usage example

```bash
python quires.py -i input.pdf -o output.pdf -f A5 -s 3
```

## Limitations

- supports a5 input PDFs only (a6 is planned)
- a6 support and automatic padding are planned
