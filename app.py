import os
from PyPDF2 import PdfMerger, PdfReader, PdfWriter
import  fitz #PyMuPDF
import time

def get_pdf_order():
    pdf_list = input("Enter PDF file names in the desired order (comma separated): ")
    return [pdf.strip() for pdf in pdf_list.split(",")]

def validate_files(pdf_list):
    for pdf in pdf_list:
        if not os.path.exists(pdf):
            print(f"❌ Error: '{pdf}' does not exist.")
            return False
    return True

def remove_blank_pages(input_pdf, temp_output="temp_no_blank.pdf", threshold=0.99):
    """
    Removes visually blank (white or black) pages using PyMuPDF.
    threshold: 0.99 means 99% of pixels are same color (blank).
    """
    doc = fitz.open(input_pdf)
    new_doc = fitz.open()

    for i, page in enumerate(doc):
        pix = page.get_pixmap()
        pixel_bytes = pix.samples
        # Count how uniform pixels are
        avg_value = sum(pixel_bytes) / len(pixel_bytes)
        blank_ratio = sum(1 for b in pixel_bytes if abs(b - avg_value) < 3) / len(pixel_bytes)
        if blank_ratio < threshold:  # keep only non-blank pages
            new_doc.insert_pdf(doc, from_page=i, to_page=i)
        else:
            print(f"🗑️  Skipping blank page {i+1} in {input_pdf}")

    new_doc.save(temp_output)
    new_doc.close()
    doc.close()
    return temp_output

# import time

def merge_pdfs(pdf_list, output_file):
    merger = PdfMerger()
    for pdf in pdf_list:
        print(f" Checking '{pdf}' for blank pages...")
        cleaned_pdf = remove_blank_pages(pdf)

        # Ensure file is closed before merging
        with open(cleaned_pdf, "rb") as f:
            merger.append(f)

        # Wait a moment to ensure release
        time.sleep(0.2)
        
        try:
            os.remove(cleaned_pdf)
        except PermissionError:
            print(f" Couldn't delete temp file '{cleaned_pdf}' (still in use). Skipping cleanup.")
    
    merger.write(output_file)
    merger.close()
    print(f" Merged PDF saved as '{output_file}'")

def main():
    print(" Welcome to the Enhanced PDF Merger Tool (with Blank Page Removal)!\n")
    pdf_list = get_pdf_order()
    if validate_files(pdf_list):
        output_file = input("Enter the output file name (e.g., merged.pdf): ").strip()
        merge_pdfs(pdf_list, output_file)

if __name__ == "__main__":
    main()
