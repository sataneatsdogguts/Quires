# Quires

simple tool for preparing PDF files for booklet printing

## Features
- places a5 pages on a4 sheets
- prepares PDF for duplex printing
- preserves booklet page order

## Requirements

- python 3
- PyMuPDF

```bash
pip install pymupdf
```

## Usage example

```bash
python quires.py input.pdf output.pdf
```

## Limitations

- supports a5 input PDFs only
- the number of input PDF pages must be a multiple of 4
- a6 support and automatic padding are planned
