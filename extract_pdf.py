import PyPDF2
import sys
import os

def extract_text_from_pdf(pdf_path):
    if not os.path.exists(pdf_path):
        return f"File not found: {pdf_path}"
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            print("---START EXTRACT---")
            print(text)
            print("---END EXTRACT---")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    # Use raw string for path to avoid escape issues
    pdf_path = r"c:\Users\sadad\OneDrive\Desktop\Portfolio\S Dilleswari-Resume.pdf"
    extract_text_from_pdf(pdf_path)
