import PyPDF2 

def extract_text_from_pdf(pdf_path):
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        number_of_pages = len(reader.pages)
        print(f"Number of pages: {number_of_pages}")
        text = ""
        for i in range(number_of_pages):
            page = reader.pages[i]
            text += page.extract_text()
    return text

