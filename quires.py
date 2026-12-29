import pymupdf
import sys

if len(sys.argv) != 3:
    print("Usage example: python quires.py input.pdf output.pdf")
    sys.exit(1)

input_pdf = pymupdf.open(sys.argv[1])
output_pdf = pymupdf.open()

# a4
A4_WIDTH = 595.28
A4_HEIGHT = 841.89

half_height = A4_HEIGHT / 2

def place_page(target, source, index, slot):
    target.show_pdf_page(
        slot,
        source,
        index,
        keep_proportion=True
    )

# 4 a5 -> 2 a4
if len(input_pdf) % 4 != 0:
    raise ValueError("The number of pages must be a multiply of 4")

for i in range(0, len(input_pdf), 4):
    top = pymupdf.Rect(0, 0, A4_WIDTH, half_height)
    bottom = pymupdf.Rect(0, half_height, A4_WIDTH, A4_HEIGHT)

    # front side
    front = output_pdf.new_page(
        width=A4_WIDTH,
        height=A4_HEIGHT
    )
    place_page(front, input_pdf, i, top)
    place_page(front, input_pdf, i + 2, bottom)

    # back side
    back = output_pdf.new_page(
        width=A4_WIDTH,
        height=A4_HEIGHT
    )
    place_page(back, input_pdf, i + 1, top)
    place_page(back, input_pdf, i + 3, bottom)

output_pdf.save(sys.argv[2])

print("Done!")
