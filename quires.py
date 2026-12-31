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
parser.add_argument(
        "-s",
        dest="sheets",
        type=int,
        default=4,
        help="number of a4 sheets in one signature")


# a4
A4_WIDTH = 841.89
A4_HEIGHT = 595.28

half_height = A4_HEIGHT / 2


def place_page(target, source, index, slot):
    target.show_pdf_page(
        slot,
        source,
        index,
        keep_proportion=True
    )

def impose_a5(source, output, sheets):
    pages_per_signature = 4*sheets
    pages_last = len(source) % pages_per_signature
    pages_need = (pages_per_signature - pages_last) if pages_last != 0 else 0
        
    left = pymupdf.Rect(0, 0, A4_WIDTH/2, A4_HEIGHT)
    right = pymupdf.Rect(A4_WIDTH/2, 0, A4_WIDTH, A4_HEIGHT)
    
    for i in range(pages_need):
        source.new_page()

    for signature in range(len(source) // pages_per_signature):
        start = signature*pages_per_signature
        for i in range(sheets):
            front_left = start + pages_per_signature - i*2 - 1
            front_right = start + i*2
            back_left = start + i*2 + 1
            back_right = start + pages_per_signature - i*2 - 2

            front = output.new_page(width=A4_WIDTH, height=A4_HEIGHT)
            place_page(front, source, front_left, left)
            place_page(front,source, front_right, right)
            back = output.new_page(width=A4_WIDTH, height=A4_HEIGHT)
            place_page(back, source, back_left, left)
            place_page(back,source, back_right, right)
    


def main():
    args = parser.parse_args()

    if args.sheets <= 0:
        parser.error("Number of signature sheets must be positive")
        
    input_pdf = pymupdf.open(args.input_path)
    output_pdf = pymupdf.open()

    if args.format == "A5":
        impose_a5(input_pdf, output_pdf, args.sheets)

    output_pdf.save(args.output_path)
    print("Done!")

if __name__ == "__main__":
    main()
