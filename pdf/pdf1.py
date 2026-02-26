import sys
import pypdf

inputs = sys.argv[1:]

writer = pypdf.PdfWriter()

for pdf in inputs:
    reader = pypdf.PdfReader(pdf)
    for page in reader.pages:
        writer.add_page(page)

with open("super.pdf", "wb") as f:
    writer.write(f)

print("PDF merged successfully!")
