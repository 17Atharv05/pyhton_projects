import pypdf

template = pypdf.PdfReader(open("super.pdf", "rb"))
watermark = pypdf.PdfReader(open("blankwatermark.pdf", "rb"))
output = pypdf.PdfWriter()

watermark_page = watermark.pages[0]

for page in template.pages:
    page.merge_page(watermark_page)
    output.add_page(page)

with open("wtrmrk_output.pdf", "wb") as file:
    output.write(file)

print("Watermark added successfully!")