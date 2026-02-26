import pypdf

with open('file1.pdf', 'rb') as file:
    reader=pypdf.PdfReader(file)
    print(len(reader.pages))