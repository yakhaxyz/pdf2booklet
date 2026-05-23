from pypdf import PaperSize, PdfReader, PdfWriter, Transformation
import math
import sys

reader = PdfReader(sys.argv[1])
source_number_of_pages = len(reader.pages)

writer = PdfWriter()

dest_number_of_pages = math.ceil(source_number_of_pages/2)

for left_page_num in range(dest_number_of_pages):
    destpage = writer.add_blank_page(width=PaperSize.A4.height, height=PaperSize.A4.width)

    left_source_page = reader.pages[left_page_num]
    transformation = Transformation().translate(PaperSize.A5.width,0)
    destpage.merge_transformed_page(left_source_page,transformation)

    right_page_num = dest_number_of_pages*2-1 - left_page_num

    if right_page_num < source_number_of_pages:
        right_source_page = reader.pages[right_page_num]
        destpage.merge_page(right_source_page)


writer.write(sys.argv[2])
