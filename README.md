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

#### A5 example

```bash
python quires.py -i input.pdf -o output.pdf -f A5 -s 2
```
input.pdf:
<img width="1630" height="1154" alt="screenshot_2026-12-31_13-37-29" src="https://github.com/user-attachments/assets/91292b4a-9186-4f07-934f-64dccc012d2e" />

output.pdf:
<img width="1491" height="992" alt="screenshot_2026-12-31_13-39-42" src="https://github.com/user-attachments/assets/c406f02e-416b-4689-8ae1-8fbe62a63222" />


## Limitations

- supports a5 input PDFs only (a6 is planned)
- a6 support and automatic padding are planned
