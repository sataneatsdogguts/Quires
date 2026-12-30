import pymupdf
import argparse

#argparse
parser = argparse.ArgumentParser(description = "Small tool for prepairing PDF files for booklet printing")
parser.add_argument(
        "-i", 
        dest="input_path", 
        required=True,
        help="input pdf path"
        )
parser.add_argument(
        "-o", 
        dest="output_path", 
        required=True,
        help="output pdf path"
        )
parser.add_argument(
        "-f",
        dest="format",
        default="A5",
        choices=["A5", "A6"],
        help="output book format"
        )
args = parser.parse_args()
print(args.input_path)
print(args.output_path)
print(args.format)

# a4
A4_WIDTH = 595.28
A4_HEIGHT = 841.89

half_height = A4_HEIGHT / 2

input_pdf = pymupdf.open(args.input_path)
output_pdf = pymupdf.open()

def place_page(target, source, index, slot):
    target.show_pdf_page(
        slot,
        source,
        index,
        keep_proportion=True
    )

output_pdf.save(args.output_path)

print("Done!")
